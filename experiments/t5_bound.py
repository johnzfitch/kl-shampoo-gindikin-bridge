"""
T5 -- L = 1.01 * min(Wolkowicz-Styan, Minc-Sainte-Marie) is the normaliser in
ScaledCANS.  Every factor of overestimate in L shifts the WHOLE spectrum down by
that factor in the P-variable, which costs CANS steps at the bottom end and eats
FP16 dynamic range where the accuracy is already worst.

At the OKLS operating point S is near-isotropic (Marchenko-Pastur), and both bounds
are known to be worst-case-tight only for spiked spectra.  Measure the slack.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]


def ws_bound(A):
    n = A.shape[0]
    m = np.trace(A) / n
    s2 = max(0.0, np.sum(A * A) / n - m ** 2)
    return m + np.sqrt(s2) * np.sqrt(n - 1)


def minc_bound(A):
    a = np.abs(A)
    d = a.sum(axis=1)
    d = np.maximum(d, 1e-300)
    y = a @ d
    return np.max(y / d)


def run(p0, coeffs, k):
    p = np.asarray(p0, float)
    for (a, b) in coeffs[:k]:
        p = p * (a + b * p) ** 2
    return p


def mp_matrix(m, nu, rng):
    X = rng.normal(size=(m, int(nu)))
    return X @ X.T / nu


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


sep("T5.1  Slack of the O(n^2) upper bound on lambda_max, on Marchenko-Pastur spectra")
print("nu = n(1+b2)/(1-b2) at b2=0.9482 gives nu/m ~ 37.6 for square blocks.")
print()
print(f"{'m':>7} {'nu/m':>7} {'lam_max':>10} {'WS bound':>11} {'Minc bound':>12} "
      f"{'L/lam_max':>11} {'log2 slack':>11} {'CANS steps lost':>16}")
print("-" * 100)
rng = np.random.default_rng(0)
for m in [64, 128, 256, 512, 1024]:
    for ratio in [37.6, 9.4, 150.0]:
        nu = max(m + 2, int(ratio * m))
        A = mp_matrix(m, nu, rng)
        lm = np.linalg.eigvalsh(A).max()
        wb, mb = ws_bound(A), minc_bound(A)
        L = 1.01 * min(wb, mb)
        slack = L / lm
        # cost: how many extra CANS steps to recover the same bottom-end reach
        lost = np.log(slack) / np.log(CANS[0][0] ** 2)
        print(f"{m:>7} {ratio:>7.1f} {lm:>10.5f} {wb:>11.4f} {mb:>12.4f} {slack:>11.3f} "
              f"{np.log2(slack):>11.3f} {lost:>16.3f}")

sep("T5.2  Same, for spiked / heavy-tailed spectra (where the bounds are meant to be used)")
print(f"{'spectrum':>28} {'m':>6} {'lam_max':>10} {'WS':>11} {'Minc':>11} {'L/lam_max':>11}")
print("-" * 82)
for name, gen in [
    ("logspace kappa=1e4", lambda m, r: np.logspace(-4, 0, m)),
    ("logspace kappa=1e6", lambda m, r: np.logspace(-6, 0, m)),
    ("one spike + flat", lambda m, r: np.concatenate([[1.0], 1e-3 * np.ones(m - 1)])),
    ("MP nu/m=37.6", None),
]:
    for m in [128, 512]:
        r = np.random.default_rng(1)
        if gen is None:
            A = mp_matrix(m, int(37.6 * m), r)
        else:
            Q, _ = np.linalg.qr(r.normal(size=(m, m)))
            A = Q @ np.diag(gen(m, r)) @ Q.T
            A = (A + A.T) / 2
        lm = np.linalg.eigvalsh(A).max()
        wb, mb = ws_bound(A), minc_bound(A)
        print(f"{name:>28} {m:>6} {lm:>10.5f} {wb:>11.4f} {mb:>11.4f} {1.01*min(wb,mb)/lm:>11.3f}")

sep("T5.3  What the slack costs: accuracy of 10-step CANS with an inflated L")
print("Spectrum = MP at nu/m = 37.6 (so true kappa ~ 1.93).  Compare exact L = 1.01 lam_max")
print("against the algebraic bound actually used.")
print()
rng = np.random.default_rng(2)
print(f"{'m':>7} {'L/lam_max':>11} {'max|logP| exact L':>19} {'max|logP| algebraic L':>23} "
      f"{'rel err exact':>14} {'rel err algebraic':>18}")
print("-" * 100)
for m in [64, 128, 256, 512, 1024]:
    A = mp_matrix(m, int(37.6 * m), rng)
    lam = np.linalg.eigvalsh(A)
    for tag, L in (("exact", 1.01 * lam.max()),
                   ("algebraic", 1.01 * min(ws_bound(A), minc_bound(A)))):
        P = run(lam / L, CANS, 10)
        if tag == "exact":
            e0, r0, L0 = np.max(np.abs(np.log(P))), np.max(np.abs(P ** -0.5 - 1)), L
        else:
            e1, r1, L1 = np.max(np.abs(np.log(P))), np.max(np.abs(P ** -0.5 - 1)), L
    print(f"{m:>7} {L1/lam.max():>11.3f} {e0:>19.6e} {e1:>23.6e} {r0:>14.6e} {r1:>18.6e}")

sep("T5.4  Cheap replacement: 2 power-iteration steps warm-started from the previous L")
print("S drifts slowly across an optimizer step even though the PRECONDITIONER does not;")
print("the top eigenvector is the one quantity where staleness is safe.")
print()
rng = np.random.default_rng(3)
m, nu, b2 = 256, int(37.6 * 256), 0.9482
A = mp_matrix(m, nu, rng)
v = rng.normal(size=m); v /= np.linalg.norm(v)
print(f"{'step':>5} {'true lam_max':>13} {'2-step power (warm)':>21} {'rel err':>11} "
       f"{'algebraic L/lam':>17}")
print("-" * 72)
for t in range(12):
    X = rng.normal(size=(m, int(nu / 20)))
    A = b2 * A + (1 - b2) / (nu / 20) * (X @ X.T) * (nu / 20) / (nu / 20)
    A = (A + A.T) / 2
    for _ in range(2):
        v = A @ v
        v /= np.linalg.norm(v)
    est = float(v @ A @ v)
    lm = np.linalg.eigvalsh(A).max()
    print(f"{t:>5} {lm:>13.6f} {est:>21.6f} {abs(est/lm-1):>11.3e} "
          f"{1.01*min(ws_bound(A),minc_bound(A))/lm:>17.3f}")
