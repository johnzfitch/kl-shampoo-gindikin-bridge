"""
R2 -- Repairs to the CANS analysis.

Seven corrections, each with the replacement number.

  R2.1  Fixed point is a+b = +-1, not a+b = 1.  Step 0 does not belong to the
        quoted [1.16, 3.76] range: (a_0+b_0)^2 = 1.94e-5, so the first map
        CRUSHES the identity toward zero rather than nudging it.
  R2.2  "Self-correction switched off for eight steps" is not what the schedule
        does.  A nonstationary composition is designed as a composition; the
        composite log-derivative over the design interval maxes at ~0.17.
  R2.3  "Reach = prod a_k^2" is F'(0), the small-p slope, not a reachable
        condition number.  The tolerance-based definition and its table.
  R2.4  Relative output error is |sqrt(p) - 1|, not |p^{-1/2} - 1|.
  R2.5  The propagation law Lambda_k is the DIAGONAL specialization of a
        two-index law; closed form derived and checked against a numerical
        Frechet derivative.  Separately: T6.4 never tested either law.  It
        injects an absolute Frobenius-normed perturbation, which relative to the
        bottom of P_k's spectrum is of size u*kappa(P_k) -- up to 2.2 at k = 3.
        That is a nonlinear, order-one perturbation, and the table is a
        nonlinear response, not a gain.
  R2.6  max_k kappa(P_k) = 3.047e4 is a sampled maximum on a 4001-point grid,
        and because k=0 is included, max_k kappa(P_k) >= kappa(S) always -- so
        above kappa ~ 1e5 CANS ties classical rather than beating it.
  R2.7  The first CANS polynomial has a zero at p = -a_0/b_0 = 1.000851.  A
        normalizer that UNDERestimates lambda_max walks the top of the spectrum
        into it.  Power iteration gives a lower estimate; x1.05 does not make
        it an upper bound.
"""
import math

import numpy as np
from mpmath import mp, mpf

mp.dps = 40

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
CLASSIC = [(1.5, -0.5)]


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def F(p, coeffs):
    for (a, b) in coeffs:
        p = p * (a + b * p) ** 2
    return p


# ─────────────────────────────────────────────────────────────────────────────
sep("R2.1  Fixed points, and what step 0 actually does to the identity")
print("P = I is fixed by step k iff f_k(1) = (a_k+b_k)^2 = 1, i.e. a_k+b_k = +-1.")
print("The positive inverse-root branch needs +1; the -1 branch is Q = -I and no")
print("published schedule sits on it.  Stating the condition as 'a+b = 1' is not an iff.")
print()
print(f"{'k':>3} {'a_k':>21} {'b_k':>21} {'a_k+b_k':>13} {'(a_k+b_k)^2':>14} {'a_k+3b_k':>12}")
print("-" * 90)
for k, (a, b) in enumerate(CANS):
    print(f"{k:>3} {a:>21.15f} {b:>21.15f} {a+b:>13.10f} {(a+b)**2:>14.6e} {a+3*b:>12.6f}")
print()
f0 = (CANS[0][0] + CANS[0][1]) ** 2
rest = [(a + b) ** 2 for (a, b) in CANS[1:8]]
print(f"step 0:      f_0(1) = {f0:.6e}   -- the identity is crushed by ~5e4, not moved by 1.16-3.76")
print(f"steps 1-7:   f_k(1) in [{min(rest):.4f}, {max(rest):.4f}]  <- this is the interval the note quoted")
print("step 8:      f_8(1) = %.10f   (a+b-1 = %.3e)" % ((CANS[8][0]+CANS[8][1])**2,
                                                        CANS[8][0]+CANS[8][1]-1))
print("step 9:      f_9(1) = %.10f   (exact; classical (3/2,-1/2))" % ((CANS[9][0]+CANS[9][1])**2))
print()
print("Zero derivative at p=1 needs f'(1) = (a+b)(a+3b) = 0 separately.  Classical")
print("(3/2,-1/2) satisfies both a+b=1 and a+3b=0; step 8 satisfies both to ~4e-3.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.2  The composition self-corrects even though the stages do not")
print("Judging a nonstationary stage by whether it individually fixes p=1 is like")
print("rejecting a Runge-Kutta stage for not individually solving the ODE.  The")
print("object designed is the composite F = f_9 o ... o f_0.  Its log-derivative")
print("over the actual normalized interval p0 in [1e-6, 1/1.01]:")
print()


def logderiv(p0, coeffs):
    d, p = 1.0, p0
    for (a, b) in coeffs:
        d *= (a + 3 * b * p) / (a + b * p)
        p = p * (a + b * p) ** 2
    return d


for N in (4001, 40001, 400001, 2000001):
    grid = np.logspace(-6, math.log10(1 / 1.01), N)
    vals = np.abs([logderiv(p, CANS) for p in grid])
    i = int(np.argmax(vals))
    print(f"  {N:>8}-point grid: max |dlogF/dlogp| = {vals[i]:.6f} at p = {grid[i]:.6e}")
print()
print("Per-step log-derivatives at p=1, for contrast (the 'switched off' reading):")
print("  " + "  ".join(f"{(a+3*b)/(a+b):.3f}" for (a, b) in CANS))
print()
print("So the composite contracts log-perturbations by ~6x over the design interval.")
print("'Self-correction is switched off for the first eight steps' does not describe it.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.3  Reach, done as reach and not as a slope at the origin")
A = mpf(1)
for (a, b) in CANS:
    A *= mpf(a) ** 2
print(f"F'(0) = prod a_k^2 = {mp.nstr(A, 12)}   [log10 = {mp.nstr(mp.log10(A), 8)}]")
print("This is the small-p amplification, i.e. the slope of the composite at the")
print("origin.  It is not a condition number the schedule 'reaches'.  At p0 = 1/F'(0):")
p0 = float(1 / A)
Fp = F(p0, CANS)
print(f"  p0 = 1/F'(0) = {p0:.6e}   ->   F(p0) = {Fp:.6f}")
print(f"  relative inverse-root error there = |sqrt(F)-1| = {abs(math.sqrt(Fp)-1):.4f}"
      f"   ({100*abs(math.sqrt(Fp)-1):.1f} %)")
print()
print("The honest definition, at tolerance eps on the Thompson backward error:")
print("  kappa_max(eps) = sup { kappa : sup_{p in [1/(1.01 kappa), 1/1.01]} |log F(p)| <= 2 eps }")
print()


def kappa_max(coeffs, eps, lo=1.0, hi=1e12):
    """largest kappa whose whole normalized spectrum lands within |log F| <= 2 eps."""
    def ok(kappa):
        grid = np.logspace(-math.log10(1.01 * kappa), math.log10(1 / 1.01), 20001)
        v = F(grid, coeffs)
        if np.any(v <= 0):
            return False
        return np.max(np.abs(np.log(v))) <= 2 * eps
    if not ok(lo):
        return 0.0
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


print(f"{'tolerance eps':>15} {'kappa_max CANS-10':>20} {'classic steps for same':>24}")
print("-" * 62)
for eps in (1e-2, 1e-3, 1e-4, 6e-5, 3e-5, 1e-5):
    km = kappa_max(CANS, eps)
    if km == 0.0:
        print(f"{eps:>15.0e} {'unreachable':>20} "
              f"{'(below the 5.89e-05 floor)':>24}")
        continue
    ncl = None
    for n in range(1, 60):
        if kappa_max(CLASSIC * n, eps) >= km * 0.999:
            ncl = n
            break
    print(f"{eps:>15.0e} {km:>20.4e} {str(ncl):>24}")
print()
print("Compare at EQUAL tolerance and EQUAL interval -- not by equating F'(0) with")
print("(9/4)^N.  Done that way, CANS-10 is worth 21 classical steps, which is what")
print("the post says.  The note's 19.789 came from equating slopes at the origin,")
print("and the post was right.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.4  The relative output error is |sqrt(p) - 1|")
print("For commuting iterates P = W S W, so in an eigen-direction")
print("  w_computed / w_exact = sqrt(p),   hence relative error = |sqrt(p) - 1|.")
print("The note used |p^{-1/2} - 1|.  Numerically close near p = 1, wrong as written.")
print()
print(f"{'p':>14} {'|sqrt(p)-1|':>15} {'|p^-1/2 - 1|':>15} {'|log p| / 2':>15}")
print("-" * 62)
for p in (0.5, 0.9, 0.99, 0.9999, 1.0000589, 1.5, 2.0):
    print(f"{p:>14.7f} {abs(math.sqrt(p)-1):>15.6e} {abs(p**-0.5-1):>15.6e} "
          f"{abs(math.log(p))/2:>15.6e}")
print()
lo, hi = 1e-6, 1 / 1.01
grid = np.logspace(math.log10(lo), math.log10(hi), 400001)
v = F(grid, CANS)
print(f"CANS-10 exact-arithmetic floor over lambda/L in [1e-6, 1]:")
print(f"  max |log P|     = {np.max(np.abs(np.log(v))):.6e}")
print(f"  max |sqrt(P)-1| = {np.max(np.abs(np.sqrt(v)-1)):.6e}   <- corrected relative error")
v11 = F(grid, CANS + CLASSIC)
print(f"CANS-10 + one classical step:")
print(f"  max |log P|     = {np.max(np.abs(np.log(v11))):.6e}")
print(f"  max |sqrt(P)-1| = {np.max(np.abs(np.sqrt(v11)-1)):.6e}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.5  The propagation law has two indices; the note's is the diagonal one")
print("F(P) = P(aI+bP)^2 is a polynomial in P, so it does not rotate eigenvectors.")
print("Its Frechet derivative acts diagonally on the modes E_ij of that fixed basis:")
print()
print("    DF_P[E]_ij = mu(p_i,p_j) E_ij,")
print("    mu(p_i,p_j) = a^2 + 2ab(p_i+p_j) + b^2(p_i^2 + p_i p_j + p_j^2).")
print()
print("The Thompson-relevant object is P^{-1/2} E P^{-1/2}, whose (i,j) entry carries")
print("1/sqrt(p_i p_j).  So the RELATIVE (log-coordinate) gain of mode (i,j) is")
print()
print("    Lambda_ij = mu(p_i,p_j) / [ (a + b p_i)(a + b p_j) ],")
print()
print("and Lambda_ii = (a + 3 b p_i)/(a + b p_i) -- exactly the note's scalar law.")
print("The gain that governs a MATRIX perturbation is max over (i,j), not the diagonal.")
print()


def mu(a, b, pi, pj):
    return a * a + 2 * a * b * (pi + pj) + b * b * (pi * pi + pi * pj + pj * pj)


def lam_ij(a, b, pi, pj):
    return mu(a, b, pi, pj) / ((a + b * pi) * (a + b * pj))


# verify the closed form against a numerical Frechet derivative
rng = np.random.default_rng(0)
d = 24
p = np.sort(rng.uniform(0.02, 0.9, d))
P = np.diag(p)
a, b = CANS[3]
E = rng.normal(size=(d, d))
E = (E + E.T) / 2
h = 1e-7


def Fm(M):
    return M @ (a * np.eye(d) + b * M) @ (a * np.eye(d) + b * M)


num = (Fm(P + h * E) - Fm(P - h * E)) / (2 * h)
pred = np.array([[mu(a, b, p[i], p[j]) * E[i, j] for j in range(d)] for i in range(d)])
print(f"  closed-form mu vs numerical Frechet derivative: "
      f"rel err {np.linalg.norm(num-pred)/np.linalg.norm(num):.3e}")

print()
print("Reconciling T6.4.  That experiment injects E with ||E||_F = u ||P_k||_F -- an")
print("ABSOLUTE perturbation sized to the top of the spectrum.  Lambda is the gain for")
print("a RELATIVE one.  The two differ by exactly the internal conditioning of P_k,")
print("which is the T7 quantity.  So T6.4 was never a test of Lambda.")
print()
print("There is one more subtlety, and the note missed it too.  T6.4 perturbs P only")
print("where it feeds Q -- the state Y_k, Z_k is left clean.  So at the injection step")
print("    P_{k+1} = Qt P Qt   with  Qt = aI + b(P+E),   NOT  F(P+E),")
print("giving the injection-step multiplier")
print("    nu_ij = b [ p_i(a + b p_i) + p_j(a + b p_j) ],")
print("after which the iteration resumes the true map, multiplier mu.  So")
print("    M_ij = nu_ij(step k) * prod_{j'=k+1..9} mu(a_j', b_j'; p_i^(j'), p_j^(j')),")
print("and delta P_10 = M o E entrywise in the (fixed) eigenbasis.  Measured:")
print()


def nu(a, b, pi, pj):
    return b * (pi * (a + b * pi) + pj * (a + b * pj))


T64 = {0: 0.7838, 1: 1.3375, 2: 5.3977, 3: 11.5225, 4: 5.0325, 5: 2.4386,
       6: 1.1187, 7: 0.3335, 8: 0.0508, 9: 1.8796}
dd = 96
rr = np.random.default_rng(0)
Xm = rr.normal(size=(dd, int(37.6 * dd)))
Smat = Xm @ Xm.T / (37.6 * dd)
Smat = (Smat + Smat.T) / 2
lam_s, V_s = np.linalg.eigh(Smat)
Lnorm = 1.01 * lam_s.max()
u = 2.0 ** -11
orbit = [lam_s / Lnorm]
for (a_, b_) in CANS:
    orbit.append(orbit[-1] * (a_ + b_ * orbit[-1]) ** 2)


def run_mat(inject_at, seed):
    r = np.random.default_rng(seed)
    Y, Z = Smat / Lnorm, np.eye(dd)
    for k, (a_, b_) in enumerate(CANS):
        P = Z @ Y
        if inject_at == k:
            E = r.normal(size=(dd, dd))
            E = (E + E.T) / 2
            E *= u * np.linalg.norm(P) / np.linalg.norm(E)
            P = P + E
        Qm = a_ * np.eye(dd) + b_ * P
        Y, Z = Y @ Qm, Qm @ Z
    W = Z / math.sqrt(Lnorm)
    return float(np.max(np.abs(np.log(np.abs(np.linalg.eigvalsh(W @ Smat @ W))))))


def gain_matrix(k, pk):
    """M_ij for an injection at step k, in the fixed eigenbasis."""
    PI, PJ = np.meshgrid(pk, pk, indexing="ij")
    a_, b_ = CANS[k]
    M = nu(a_, b_, PI, PJ)
    PI = PI * (a_ + b_ * PI) ** 2
    PJ = PJ * (a_ + b_ * PJ) ** 2
    for j in range(k + 1, 10):
        a_, b_ = CANS[j]
        M = M * mu(a_, b_, PI, PJ)
        PI = PI * (a_ + b_ * PI) ** 2
        PJ = PJ * (a_ + b_ * PJ) ** 2
    return M


def _unused_measure(k, scale, seed):
    """Rerun with the injection scaled by `scale` relative to T6.4's u."""
    r = np.random.default_rng(seed)
    Y, Z = Smat / Lnorm, np.eye(dd)
    for kk, (a_, b_) in enumerate(CANS):
        P = Z @ Y
        if kk == k:
            E = r.normal(size=(dd, dd))
            E = (E + E.T) / 2
            E *= scale * u * np.linalg.norm(P) / np.linalg.norm(E)
            P = P + E
        Qm = a_ * np.eye(dd) + b_ * P
        Y, Z = Y @ Qm, Qm @ Z
    W = Z / math.sqrt(Lnorm)
    return float(np.max(np.abs(np.log(np.abs(np.linalg.eigvalsh(W @ Smat @ W))))))


base = run_mat(None, 0)
print(f"{'inject at k':>12} {'kappa(P_k)':>12} {'scalar Lambda_k':>16} "
      f"{'linear pred /u':>15} {'measured /u':>13} {'pred/meas':>10}")
print("-" * 84)
for k in range(10):
    pk = orbit[k]
    diag = np.ones_like(pk)
    q = pk.copy()
    for j in range(k, 10):
        a_, b_ = CANS[j]
        diag = diag * (a_ + 3 * b_ * q) / (a_ + b_ * q)
        q = q * (a_ + b_ * q) ** 2
    M = gain_matrix(k, pk)
    preds, meas = [], []
    for seed in range(6):
        r = np.random.default_rng(seed)
        E = r.normal(size=(dd, dd))
        E = (E + E.T) / 2
        normP = math.sqrt(float(np.sum(pk ** 2)))          # ||P_k||_F, P_k SPD
        E *= u * normP / np.linalg.norm(E)
        Eeig = V_s.T @ E @ V_s                              # into the P_k eigenbasis
        preds.append(np.linalg.norm(M * Eeig, 2))
        meas.append(abs(run_mat(k, seed) - base))
    pm, mm = float(np.mean(preds)), float(np.mean(meas))
    print(f"{k:>12} {pk.max()/pk.min():>12.4g} {np.max(np.abs(diag)):>16.4f} "
          f"{pm/u:>15.4f} {mm/u:>13.4f} {pm/mm:>10.3f}")
print()
print("No column here predicts another, and that is the point.  T6.4 sets")
print("||E||_F = u ||P_k||_F, an ABSOLUTE size fixed by the TOP of P_k's spectrum.")
print("Measured against the BOTTOM -- which is where the Thompson error lives -- the")
print("same injection is a relative perturbation of size u * kappa(P_k):")
print()
print(f"{'k':>4} {'kappa(P_k)':>12} {'u*kappa(P_k)':>14} {'T6.4 delta/u':>14}")
print("-" * 48)
for k in range(10):
    pk = orbit[k]
    kap = pk.max() / pk.min()
    print(f"{k:>4} {kap:>12.4g} {u*kap:>14.4f} {T64[k]:>14.4f}")
print()
print("Both peak at k = 3, and at that step u*kappa(P_3) = 2.2 -- a 220 % perturbation")
print("of the smallest eigenvalue.  T6.4 therefore measures a large, NONLINEAR")
print("response, and it measures the change in a maximum rather than the norm of a")
print("perturbation.  It is not a propagation gain in any regime, and neither the")
print("scalar law nor the matrix law should be validated against it -- the note used")
print("it as confirmation of the scalar law and it is nothing of the kind.")
print()
print("Two separate true statements, then, where the note had one overloaded one:")
print("  (i) the infinitesimal relative gain of a single commuting eigen-direction is")
print("      Lambda_k, and the matrix generalization is the two-index law above;")
print(" (ii) the internal conditioning kappa(P_k) is what converts an absolute")
print("      rounding into a relative one, and it is the T7 quantity.")
print("The honest end-to-end measurement is neither: it is running the actual kernel,")
print("which R1b does.")
print()
print("Note also that T6.4 does not simulate FP16 GEMM rounding at all: it adds a")
print("random symmetric matrix of prescribed Frobenius norm to P.  Actual FP16 has")
print("quantized operands, structured multiplication error, cancellation, and separate")
print("errors in Y and Z.  R1b measures the real thing.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.6  The internal-conditioning plateau is a SAMPLED maximum, and k=0 counts")


def traj(kappa, co, npts):
    lam = np.logspace(-math.log10(kappa), 0, npts)
    L = 1.01 * lam.max()
    p = lam / L
    ks = [p.max() / p.min()]
    for (a, b) in co:
        p = p * (a + b * p) ** 2
        ks.append(p.max() / p.min())
    return ks


print("max_k kappa(P_k) as the grid refines -- the plateau moves:")
print()
print(f"{'input kappa':>12} " + " ".join(f"{'N='+str(n):>13}" for n in (4001, 40001, 400001)))
print("-" * 58)
for kappa in (2.0, 3.0, 1e2, 1e4, 1e5, 1e6):
    print(f"{kappa:>12.3g} " + " ".join(
        f"{max(traj(kappa, CANS, n)):>13.6g}" for n in (4001, 40001, 400001)))
print()
print("And because k=0 is in the maximum, max_k kappa(P_k) >= kappa(P_0) = kappa(S)")
print("for BOTH schedules.  Head to head, including k=0:")
print()
print(f"{'input kappa':>12} {'CANS max_k':>14} {'classic max_k':>15} {'verdict':>28}")
print("-" * 72)
for kappa in (1.5, 2, 3, 10, 1e2, 1e3, 1e4, 3e4, 1e5, 1e6):
    c = max(traj(kappa, CANS, 400001))
    n = max(traj(kappa, [(1.5, -0.5)] * 10, 400001))
    v = ("CANS worse" if c > n * 1.001 else
         ("tie (k=0 dominates both)" if abs(c - n) <= n * 1e-3 else "CANS better"))
    print(f"{kappa:>12.3g} {c:>14.5g} {n:>15.5g} {v:>28}")
print()
print("So the correct statement is: the CANS schedule has an internal ceiling of")
print("~3.05e4 attained for input kappa roughly in [3, 1e4]; below that range it is")
print("still far worse-conditioned internally than classical; above 1e5 the input")
print("itself dominates and the two TIE.  'Strictly better above 3e4' is not right.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R2.7  The zero of the first CANS polynomial, and why the strict bound stays")
a0, b0 = CANS[0]
z = -a0 / b0
print(f"f_0(p) = p(a_0 + b_0 p)^2 has a double zero at p = -a_0/b_0 = {z:.9f}")
print(f"The normalizer targets the spectrum into (0, 1/1.01] = (0, {1/1.01:.6f}],")
print(f"leaving a margin of only {z - 1/1.01:.6f} in p before the annihilating zero.")
print()
print("Effect of an UNDERestimated L (what a power-iteration estimate gives):")
print()
print(f"{'L / lambda_max':>15} {'top p_0':>12} {'f_0(top)':>14} {'||log P_10||':>15} {'status':>12}")
print("-" * 74)
for ratio in (1.01, 1.00, 0.999, 0.995, 0.99, 0.98, 0.95):
    lam = np.logspace(-4, 0, 20001)
    L = ratio * lam.max()
    p = lam / L
    top = p.max()
    v = F(p, CANS)
    ok = np.all(v > 0)
    val = np.max(np.abs(np.log(np.maximum(v, 1e-300)))) if ok else float("inf")
    print(f"{ratio:>15.4f} {top:>12.6f} {top*(a0+b0*top)**2:>14.6e} {val:>15.6e} "
          f"{('ok' if ok else 'SIGN FLIP'):>12}")
print()
print("Power iteration plus a Rayleigh quotient returns a LOWER estimate of lambda_max.")
print("Multiplying an observed ratio by 1.05 does not convert it into an upper bound;")
print("it is a heuristic margin.  The shipped kernel uses a strict algebraic bound,")
print("min(Wolkowicz-Styan, Minc-Sainte-Marie), before its 1.01 factor.  Given the")
print("zero at 1.000851, that safeguard should stay unless a certified enclosure")
print("(rigorous Lanczos, or residual-plus-gap) replaces it.")
