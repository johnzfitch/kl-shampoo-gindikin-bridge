"""
T1 -- The P-variable of Scaled CANS is autonomous, and it is exactly the
      Thompson-metric backward error.

Tilde's iteration (Appendix D):
    P_k = Z_k Y_k ;  Q_k = a_k I + b_k P_k ;  Y_{k+1} = Y_k Q_k ;  Z_{k+1} = Q_k Z_k
with Y_0 = S/L, Z_0 = I.

Facts proved by hand and checked here numerically:
  (i)  Y_k = (S/L) Z_k for all k  (exact invariant),
       hence P_k = Z_k (S/L) Z_k = W_k S W_k  with W_k = Z_k/sqrt(L).
  (ii) P_{k+1} = P_k Q_k^2, i.e. the scalar map p |-> p (a + b p)^2 -- autonomous,
       no reference to Y or Z.
  (iii) Thompson (log-spectral sup) metric d(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_inf.
        Backward error  d(S, W^{-2}) = || log P ||_inf   EXACTLY.
        Forward  error  d(W, S^{-1/2}) = (1/2) || log P ||_inf   EXACTLY.
        No constants, no condition number.
  (iv) The reach of the scheme is  kappa_max = prod_k a_k^2  (derivative at 0).
"""
import numpy as np
from mpmath import mp, mpf, log as mlog
mp.dps = 50

CANS = [
    (5.182503604966906, -5.178098480082684),
    (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178),
    (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716),
    (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968),
    (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799),
    (1.5, -0.5),
]
CLASSIC = [(1.5, -0.5)] * 25

Z_MAX = [1.0, 5.183, 13.403, 34.409, 86.731, 209.09, 457.55, 850.85, 1352.0, 2035.0, 3052.5]
Y_MAX = [1.0, 1.297, 1.726, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 1.0, 1.0]
P_MAX = [1.0, 3.98, 3.95, 3.88, 3.71, 3.32, 2.60, 1.73, 1.15, 1.008, 1.0]


def orbit_p(p0, coeffs):
    """Full P-orbit under p -> p (a + b p)^2."""
    out = [p0]
    p = p0
    for (a, b) in coeffs:
        p = p * (a + b * p) ** 2
        out.append(p)
    return out


def orbit_yz(p0, coeffs):
    """Track y_k, z_k too (scalar), with y_0 = p0, z_0 = 1."""
    y, z = p0, 1.0
    ys, zs, ps = [y], [z], [p0]
    for (a, b) in coeffs:
        p = z * y
        q = a + b * p
        y, z = y * q, q * z
        ys.append(y); zs.append(z); ps.append(z * y)
    return ys, zs, ps


def map_max(a, b):
    """argmax and max of p(a+bp)^2 on p>0 (b<0)."""
    pstar = -a / (3 * b)
    return pstar, pstar * (a + b * pstar) ** 2


def sep(t):
    print("\n" + "=" * 100)
    print(t)
    print("=" * 100)


sep("T1.1  Per-step interior maximum of the CANS map p -> p(a+bp)^2, vs Tilde's hardcoded _P_MAX")
print(f"{'k':>3} {'a_k':>20} {'b_k':>20} {'argmax p*':>14} {'max f(p)':>14} {'_P_MAX[k+1]':>13} {'ratio':>10}")
print("-" * 100)
for k, (a, b) in enumerate(CANS):
    ps, fm = map_max(a, b)
    tab = P_MAX[k + 1]
    print(f"{k:>3} {a:>20.15f} {b:>20.15f} {ps:>14.9f} {fm:>14.9f} {tab:>13} {fm/tab:>10.6f}")

sep("T1.2  Forward orbit of the P-variable, seeded at p0 = lambda/L across 13 decades")
grid = [10.0 ** (-e) for e in range(0, 13)]
hdr = f"{'p0=lam/L':>12} " + " ".join(f"{'P'+str(k+1):>12}" for k in range(10))
print(hdr)
print("-" * len(hdr))
final = {}
for p0 in grid:
    o = orbit_p(p0, CANS)
    final[p0] = o[-1]
    print(f"{p0:>12.3e} " + " ".join(f"{v:>12.6e}" for v in o[1:]))

sep("T1.3  Thompson backward / forward error at step 10, and Tilde's own Frobenius residual")
print("Backward d_T(S, W^-2) = |log P|   Forward d_T(W, S^-1/2) = |log P| / 2   (both exact, per eigenvalue)")
print(f"{'p0=lam/L':>12} {'P_10':>16} {'|log P_10|':>16} {'backward':>14} {'forward':>14} {'|1-P_10| (Frob-like)':>22}")
print("-" * 100)
for p0 in grid:
    P = final[p0]
    lg = abs(np.log(P)) if P > 0 else float('inf')
    print(f"{p0:>12.3e} {P:>16.10f} {lg:>16.6e} {lg:>14.6e} {lg/2:>14.6e} {abs(1-P):>22.6e}")

sep("T1.4  Reach law: derivative of the composed polynomial at p=0 is prod a_k^2 = kappa_max")
prod_cans = mpf(1)
for (a, b) in CANS:
    prod_cans *= mpf(a) ** 2
print(f"CANS 10-step   prod a_k^2 = {mp.nstr(prod_cans, 12)}   log10 = {mp.nstr(mp.log10(prod_cans),8)}")
for N in (10, 15, 18, 21, 25):
    v = (mpf(9) / 4) ** N
    print(f"classic {N:>2}-step (9/4)^{N:<3}= {mp.nstr(v,12):>18}   log10 = {mp.nstr(mp.log10(v),8)}")
print()
print("Read: CANS reaches lambda/L down to ~1/prod a_k^2 in 10 steps.")
print("Classic NS needs (9/4)^N >= same reach ->  N = log(reach)/log(9/4).")
need = mp.log(prod_cans) / mp.log(mpf(9) / 4)
print(f"Equivalent classic step count for the same reach: N = {mp.nstr(need, 8)}  [Tilde reports 21]")

sep("T1.5  Steps-to-tolerance as a function of the input condition number kappa = L/lambda_min")
print("Criterion: |log P_k| <= tol for every eigenvalue, spectrum = logspace(1/kappa, 1).")
tols = [1e-2, 1e-3, 1e-4, 1e-6]
print(f"{'kappa':>10} " + " ".join(f"{'CANS@'+f'{t:g}':>12}" for t in tols)
      + " " + " ".join(f"{'NS@'+f'{t:g}':>12}" for t in tols))
print("-" * 110)
rows = []
for kexp in range(0, 9):
    kappa = 10.0 ** kexp
    lam = np.logspace(-kexp, 0, 400) if kexp > 0 else np.array([1.0])
    line = f"{kappa:>10.0e} "
    rec = [kappa]
    for coeffs, nmax in ((CANS, 10), (CLASSIC, 25)):
        for tol in tols:
            hit = None
            for k in range(1, nmax + 1):
                P = np.array([orbit_p(l, coeffs[:k])[-1] for l in lam])
                if np.max(np.abs(np.log(np.maximum(P, 1e-300)))) <= tol:
                    hit = k
                    break
            rec.append(hit if hit else nmax + 1)
        if coeffs is CANS:
            line += " ".join(f"{(r if r<=10 else '>10'):>12}" for r in rec[1:5])
            line += " "
    for r in rec[5:]:
        line += f"{(r if r<=25 else '>25'):>12} "
    print(line)
    rows.append(rec)

sep("T1.6  Matrix confirmation: invariants Y_k = (S/L) Z_k and P_k = W_k S W_k")
rng = np.random.default_rng(0)
d = 64
Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
lam = np.logspace(-4, 0, d)
S = Q @ np.diag(lam) @ Q.T
S = (S + S.T) / 2
L = 1.01 * lam.max()
Y = S / L
Z = np.eye(d)
print(f"{'k':>3} {'||Y_k-(S/L)Z_k||_F':>22} {'||P_k - W_k S W_k||_F':>24} {'min eig P':>14} {'max eig P':>14} {'|log P|_inf':>14}")
print("-" * 100)
for k, (a, b) in enumerate(CANS):
    P = Z @ Y
    Qm = a * np.eye(d) + b * P
    Y, Z = Y @ Qm, Qm @ Z
    W = Z / np.sqrt(L)
    Pn = Z @ Y
    e = np.linalg.eigvalsh((Pn + Pn.T) / 2)
    print(f"{k+1:>3} {np.linalg.norm(Y - (S/L)@Z):>22.6e} {np.linalg.norm(Pn - W@S@W):>24.6e} "
          f"{e.min():>14.8f} {e.max():>14.8f} {np.max(np.abs(np.log(np.abs(e)))):>14.6e}")
W = Z / np.sqrt(L)
exact = Q @ np.diag(lam ** -0.5) @ Q.T
lg = np.max(np.abs(np.log(np.linalg.eigvalsh(W @ S @ W))))
fwd = np.max(np.abs(np.log(np.linalg.eigvalsh(
    np.linalg.solve(exact, W)))))
print()
print(f"measured  || log(W S W) ||_inf                 = {lg:.10e}   (backward)")
print(f"measured  || log( W . (S^-1/2)^-1 ) ||_inf     = {fwd:.10e}   (forward)")
print(f"predicted forward = backward/2                 = {lg/2:.10e}")
print(f"ratio forward/backward                         = {fwd/lg:.12f}   [theory 1/2]")
print()
print(f"Tilde's Frobenius residual ||I-WSW||_F/sqrt(d) = {np.linalg.norm(np.eye(d)-W@S@W)/np.sqrt(d):.6e}")
