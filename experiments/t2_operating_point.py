"""
T2 -- What condition number does Scaled CANS actually see inside a running OKLS?

Tilde benchmark S with eigenvalues logspace(-log10 kappa, 0, d), kappa up to 1e6.
But OKLS's own fixed point whitens G before forming S_a:
      A_t = G_t P_b ,   S_a <- b2 S_a + (1-b2)/n A_t A_t^T .
If the whitening is doing its job, A_t is isotropic, and S_a is a weighted Wishart
with effective sample count
      nu_eff = n (1+b2)/(1-b2)
(Satterthwaite ESS of the EMA weights, times n rank-one pieces per step).
Hence spec(S_a) ~ Marchenko-Pastur with ratio
      gamma = m / nu_eff = (m/n) (1-b2)/(1+b2),
support [(1-sqrt g)^2, (1+sqrt g)^2], and
      kappa_ss = ((1+sqrt g)/(1-sqrt g))^2 .
That is an O(1) number, not 1e6.

This file: closed-form table, direct EMA simulation, and the CANS/classic crossover.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]
NS = [(1.5, -0.5)] * 30


def run(p0, coeffs, k):
    p = np.asarray(p0, dtype=float)
    for (a, b) in coeffs[:k]:
        p = p * (a + b * p) ** 2
    return p


def steps_needed(lams, coeffs, tol, nmax):
    """smallest k with max |log P_k| <= tol over the given normalised spectrum"""
    L = 1.01 * lams.max()
    p0 = lams / L
    for k in range(1, nmax + 1):
        P = run(p0, coeffs, k)
        P = np.maximum(P, 1e-300)
        if np.max(np.abs(np.log(P))) <= tol:
            return k
    return None


def sep(t):
    print("\n" + "=" * 108)
    print(t)
    print("=" * 108)


sep("T2.1  Closed-form steady-state condition number of S_a and S_b under the OKLS EMA")
print("gamma_a = (m/n)(1-b2)/(1+b2)   gamma_b = (n/m)(1-b2)/(1+b2)   kappa = ((1+sqrt g)/(1-sqrt g))^2")
print()
hdr = (f"{'shape m x n':>16} {'beta2':>8} {'nu_eff/m':>10} {'gamma_a':>10} {'kappa_a':>10} "
       f"{'gamma_b':>10} {'kappa_b':>10} {'CANS k':>7} {'NS k':>6}")
print(hdr); print("-" * len(hdr))
shapes = [(768, 768), (1024, 1024), (1536, 1536), (2048, 2048),
          (2048, 512), (512, 2048), (8192, 2048), (2048, 8192),
          (2048, 256), (64000, 2048), (5504, 2048), (2048, 5504)]
b2s = [0.9482, 0.9378, 0.99, 0.9, 0.8, 0.5]
rows = []
for (m, n) in shapes:
    for b2 in b2s:
        w = (1 - b2) / (1 + b2)
        ga, gb = (m / n) * w, (n / m) * w
        ka = ((1 + np.sqrt(ga)) / (1 - np.sqrt(ga))) ** 2 if ga < 1 else np.inf
        kb = ((1 + np.sqrt(gb)) / (1 - np.sqrt(gb))) ** 2 if gb < 1 else np.inf
        kk = max(ka, kb)
        if np.isfinite(kk):
            lam = np.linspace(1.0 / kk, 1.0, 300)
            ck = steps_needed(lam, CANS, 1e-3, 10)
            nk = steps_needed(lam, NS, 1e-3, 30)
        else:
            ck = nk = None
        print(f"{m:>7} x {n:<6} {b2:>8.4f} {n*(1+b2)/((1-b2)*m):>10.1f} {ga:>10.4f} "
              f"{ka:>10.3f} {gb:>10.4f} {kb:>10.3f} {str(ck):>7} {str(nk):>6}")
        rows.append((m, n, b2, ga, ka, gb, kb, ck, nk))
    print("-" * len(hdr))

sep("T2.2  Direct simulation of the OKLS preconditioner EMA (isotropic gradients)")
print("Runs the actual two-sided update  S_a <- b2 S_a + (1-b2)/n (G P_b)(G P_b)^T,")
print("S_b <- b2 S_b + (1-b2)/m (P_a G)^T (P_a G), with P = S^{-1/2} by exact eigh,")
print("warm start exactly as in Tilde's Appendix C. Reports kappa at the end.")
print()
rng = np.random.default_rng(7)


def okls_sim(m, n, b2, T, eps=1e-9, seed=0, aniso=None):
    r = np.random.default_rng(seed)

    def G():
        X = r.normal(size=(m, n))
        if aniso is not None:
            X = aniso[0] @ X @ aniso[1]
        return X

    G0 = G()
    nf = np.linalg.norm(G0) ** 2
    Sa = np.sqrt(m / (n * nf)) * (G0 @ G0.T)
    Sa = Sa + (np.linalg.norm(Sa) / np.sqrt(m) + eps) * np.eye(m)
    Sb = np.sqrt(n / (m * nf)) * (G0.T @ G0)
    Sb = Sb + (np.linalg.norm(Sb) / np.sqrt(n) + eps) * np.eye(n)

    def invsqrt(S):
        w, V = np.linalg.eigh((S + S.T) / 2)
        w = np.maximum(w, 1e-300)
        return (V * w ** -0.5) @ V.T
    Pa, Pb = invsqrt(Sa), invsqrt(Sb)
    hist = []
    for t in range(T):
        Gt = G()
        A = Gt @ Pb
        Sa = b2 * Sa + (1 - b2) / n * (A @ A.T)
        Sa = (Sa + Sa.T) / 2 + eps * np.eye(m)
        B = Pa @ Gt
        Sb = b2 * Sb + (1 - b2) / m * (B.T @ B)
        Sb = (Sb + Sb.T) / 2 + eps * np.eye(n)
        Pa, Pb = invsqrt(Sa), invsqrt(Sb)
        wa = np.linalg.eigvalsh(Sa); wb = np.linalg.eigvalsh(Sb)
        hist.append((t, wa.max() / wa.min(), wb.max() / wb.min(),
                     wa.min(), wa.max(), wb.min(), wb.max()))
    return hist


for (m, n, b2) in [(128, 128, 0.9482), (128, 128, 0.9), (128, 32, 0.9482),
                   (32, 128, 0.9482), (256, 64, 0.9482), (128, 128, 0.99)]:
    h = okls_sim(m, n, b2, T=400, seed=11)
    w = (1 - b2) / (1 + b2)
    ga, gb = (m / n) * w, (n / m) * w
    ka = ((1 + np.sqrt(ga)) / (1 - np.sqrt(ga))) ** 2 if ga < 1 else np.inf
    kb = ((1 + np.sqrt(gb)) / (1 - np.sqrt(gb))) ** 2 if gb < 1 else np.inf
    tail = h[-100:]
    ma = np.mean([x[1] for x in tail]); mb = np.mean([x[2] for x in tail])
    print(f"m={m:>4} n={n:<4} b2={b2:<7} | measured kappa_a={ma:>9.3f} (MP pred {ka:>9.3f})"
          f" | measured kappa_b={mb:>9.3f} (MP pred {kb:>9.3f})")

sep("T2.3  Anisotropic-gradient stress: does the whitening still land on MP?")
print("G = R_left X R_right with R having log-uniform spectra of condition c.")
print("If OKLS whitens, S_a's steady-state kappa should stay near the MP value regardless of c.")
print()
m = n = 128
b2 = 0.9482
w = (1 - b2) / (1 + b2)
kmp = ((1 + np.sqrt(w)) / (1 - np.sqrt(w))) ** 2
print(f"MP prediction at m=n=128, beta2={b2}:  kappa = {kmp:.4f}")
print(f"{'cond(R_left)':>14} {'cond(R_right)':>14} {'kappa_a (tail mean)':>22} {'kappa_b (tail mean)':>22}")
print("-" * 78)
for c in [1, 10, 100, 1e4, 1e6]:
    r = np.random.default_rng(3)
    QL, _ = np.linalg.qr(r.normal(size=(m, m)))
    QR, _ = np.linalg.qr(r.normal(size=(n, n)))
    RL = QL @ np.diag(np.logspace(-np.log10(c), 0, m)) @ QL.T
    RR = QR @ np.diag(np.logspace(-np.log10(c), 0, n)) @ QR.T
    h = okls_sim(m, n, b2, T=500, seed=5, aniso=(RL, RR))
    tail = h[-120:]
    print(f"{c:>14.0e} {c:>14.0e} {np.mean([x[1] for x in tail]):>22.4f} "
          f"{np.mean([x[2] for x in tail]):>22.4f}")

sep("T2.4  CANS vs classical coupled NS: GEMM cost at a given operating kappa")
print("CANS costs 3 GEMMs/step after step 0 (P, Y, Z); Tilde reports 27 GEMMs for 10 steps.")
print("Classical coupled NS has the same per-step cost. Cost = 27 * (k/10) as a proxy.")
print()
print(f"{'kappa':>10} {'CANS steps':>12} {'CANS GEMMs':>12} {'NS steps':>10} {'NS GEMMs':>10} {'winner':>10}")
print("-" * 74)
for kappa in [1.5, 2, 3, 5, 10, 30, 100, 300, 1e3, 1e4, 1e5, 1e6, 1e7]:
    lam = np.logspace(-np.log10(kappa), 0, 400)
    ck = steps_needed(lam, CANS, 1e-3, 10)
    nk = steps_needed(lam, NS, 1e-3, 30)
    cg = None if ck is None else round(27 * ck / 10)
    ng = None if nk is None else round(27 * nk / 10)
    win = "-" if (cg is None or ng is None) else ("classic NS" if ng < cg else ("CANS" if cg < ng else "tie"))
    if cg is None:
        win = "classic NS"
    print(f"{kappa:>10.3g} {str(ck):>12} {str(cg):>12} {str(nk):>10} {str(ng):>10} {win:>10}")

sep("T2.5  Accuracy floor of the published 10-step CANS over its own design range")
for lo in [1e-2, 1e-4, 1e-6, 1e-7]:
    p0 = np.logspace(np.log10(lo), 0, 20001)
    for name, co, k in (("CANS-10", CANS, 10), ("classic-21", NS, 21), ("classic-25", NS, 25),
                        ("CANS-11(+1 classic)", CANS + [(1.5, -0.5)], 11)):
        P = run(p0, co, k)
        rel = np.abs(P ** -0.5 - 1)          # relative error of the output eigenvalue
        print(f"range lam/L in [{lo:.0e},1]  {name:>20}:  max|log P| = {np.max(np.abs(np.log(P))):.4e}"
              f"   max rel err = {rel.max():.4e}   at lam/L = {p0[np.argmax(rel)]:.3e}")
    print()
