"""
T6 -- Forward and backward error of the coupled iteration, exactly, in the right
      coordinate.

Everything commutes, so the whole thing is the scalar map f_k(p) = p (a_k + b_k p)^2
on the P-variable, and P = W S W is the Thompson backward error:
    d_T(S, W^{-2}) = |log P|,     d_T(W, S^{-1/2}) = |log P| / 2.

A rounding error injected at step k is a RELATIVE perturbation of P_k.  Its effect
on the final backward error is therefore governed by the LOG-derivative chain

    Lambda_k = prod_{j >= k}  ( p_j f_j'(p_j) / f_j(p_j) )
             = prod_{j >= k}  ( a_j + 3 b_j p_j ) / ( a_j + b_j p_j ) .

Two facts fall straight out:
  * at p = 0 every factor is exactly 1: errors on the smallest eigenvalues are
    transported with NO amplification and NO damping;
  * at p = 1 with the classical (3/2, -1/2) coefficients the factor is exactly 0:
    converged directions annihilate injected error.  That is Tilde's "Frechet
    derivative is zero at the solution".
  * BUT a_k + b_k = 1 (the condition for P = I to be a fixed point at all) holds
    only for CANS steps 8 and 9.  For steps 0..7,  a_k + b_k != 1, so the
    self-correcting property that motivates coupled Newton-Schulz is SUSPENDED for
    eight of the ten steps and is restored only at the end.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]
NS = [(1.5, -0.5)] * 10


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


sep("T6.1  Fixed-point defect  a_k + b_k - 1  (zero <=> P = I is a fixed point of step k)")
print(f"{'k':>3} {'a_k':>18} {'b_k':>18} {'a_k+b_k':>14} {'defect':>14} {'log-gain at p=1':>17}")
print("-" * 92)
for k, (a, b) in enumerate(CANS):
    g1 = (a + 3 * b) / (a + b)
    print(f"{k:>3} {a:>18.12f} {b:>18.12f} {a+b:>14.9f} {a+b-1:>14.6e} {g1:>17.9f}")
print()
print("classical (3/2,-1/2):  a+b = 1 exactly, log-gain at p=1 is exactly 0.")

sep("T6.2  Per-step log-coordinate gain along the CANS orbit, by input eigenvalue")
print("gain_k(p) = (a_k + 3 b_k p)/(a_k + b_k p).  |gain| > 1 means the step AMPLIFIES a")
print("relative error already present in that eigen-direction.")
print()
for p0 in [1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    p = p0
    gains = []
    ps = [p]
    for (a, b) in CANS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
        ps.append(p)
    tot = np.prod(gains)
    print(f"p0={p0:<9.3e} " + " ".join(f"{g:>8.4f}" for g in gains)
          + f"   | prod = {tot:>11.4e}  |prod| = {abs(tot):>10.4e}")
print()
print("Same for 10 classical steps:")
for p0 in [1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    p = p0
    gains = []
    for (a, b) in NS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
    print(f"p0={p0:<9.3e} " + " ".join(f"{g:>8.4f}" for g in gains)
          + f"   | prod = {np.prod(gains):>11.4e}")

sep("T6.3  Injection table: relative error injected at step k -> final backward error")
print("Lambda_k = prod_{j>=k} gain_j .  This is the exact condition number of step k's")
print("rounding with respect to the final Thompson backward error.")
print()
hdr = f"{'p0 = lam/L':>12} " + " ".join(f"{'inj@'+str(k):>11}" for k in range(10))
print(hdr); print("-" * len(hdr))
worst = np.zeros(10)
for p0 in [10.0 ** -e for e in range(0, 8)]:
    p = p0
    gains = []
    for (a, b) in CANS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
    lam = [abs(np.prod(gains[k:])) for k in range(10)]
    worst = np.maximum(worst, lam)
    print(f"{p0:>12.1e} " + " ".join(f"{v:>11.4e}" for v in lam))
print("-" * len(hdr))
print(f"{'WORST':>12} " + " ".join(f"{v:>11.4e}" for v in worst))
print()
print("Read: the largest amplification of a step-k rounding is at the TOP of the spectrum")
print("early on and moves down as the iteration proceeds.  The total is bounded, which is")
print("why FP16 with FP32 accumulation survives -- but the bound is not 1, and it is not")
print("the zero-derivative argument, which only applies to the last two steps.")

sep("T6.4  Empirical: inject a relative perturbation of size u at each step, measure the effect")
print("Matrix test, d = 96, MP spectrum, u = 2^-11 (FP16 mantissa).")
rng = np.random.default_rng(0)
d = 96
X = rng.normal(size=(d, int(37.6 * d)))
S = X @ X.T / (37.6 * d)
S = (S + S.T) / 2
lam = np.linalg.eigvalsh(S)
L = 1.01 * lam.max()
u = 2.0 ** -11


def run_mat(inject_at=None, seed=0):
    r = np.random.default_rng(seed)
    Y, Z = S / L, np.eye(d)
    for k, (a, b) in enumerate(CANS):
        P = Z @ Y
        if inject_at == k:
            E = r.normal(size=(d, d)); E = (E + E.T) / 2
            E *= u * np.linalg.norm(P) / np.linalg.norm(E)
            P = P + E
        Q = a * np.eye(d) + b * P
        Y, Z = Y @ Q, Q @ Z
    W = Z / np.sqrt(L)
    return np.max(np.abs(np.log(np.abs(np.linalg.eigvalsh(W @ S @ W)))))


base = run_mat(None)
print(f"\nclean run: Thompson backward error |log P|_inf = {base:.6e}")
print(f"{'inject at step':>16} {'|log P|_inf':>16} {'delta':>16} {'delta/u':>12} {'predicted Lambda_k':>20}")
print("-" * 86)
p = lam.min() / L
for k in range(10):
    vals = [run_mat(k, seed=s) for s in range(6)]
    v = float(np.mean(vals))
    print(f"{k:>16} {v:>16.6e} {abs(v-base):>16.6e} {abs(v-base)/u:>12.4f} {worst[k]:>20.4e}")

sep("T6.5  The provable statement, spelled out")
print("""
  Setting.  S in Sym+(d).  Coupled iteration Y_0 = S/L, Z_0 = I,
  P_k = Z_k Y_k, Q_k = a_k I + b_k P_k, Y_{k+1} = Y_k Q_k, Z_{k+1} = Q_k Z_k.

  Lemma 1 (exact invariant).  Y_k = (S/L) Z_k for every k.  Hence with
  W_k = Z_k / sqrt(L),  P_k = W_k S W_k.  [verified to 1e-13 in T1.6]

  Lemma 2 (autonomy).  P_{k+1} = P_k Q_k^2, i.e. every eigenvalue of P follows the
  scalar map p -> p (a_k + b_k p)^2 independently.  No reference to Y or Z.

  Theorem (error identities).  In the Thompson metric
  d_T(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_inf ,
      backward error   d_T( S , W_k^{-2} )     =        || log P_k ||_inf ,
      forward  error   d_T( W_k , S^{-1/2} )   = (1/2)  || log P_k ||_inf .
  Both are equalities.  No constants, no dimension, no condition number.
  [ratio verified = 0.499999999974 in T1.6]

  Corollary (free monitor).  || log P_k ||_inf is available at zero cost -- P_k is
  already formed at every step -- and it is the exact backward error, whereas the
  reported residual || I - W S W ||_F / sqrt(d) is a Frobenius average of the same
  object and understates the worst direction.

  Theorem (propagation).  A relative perturbation injected into P_k propagates to
  the final backward error with exact gain
      Lambda_k = prod_{j >= k} (a_j + 3 b_j p_j) / (a_j + b_j p_j) ,
  evaluated along the orbit.  At p = 0 every factor is 1; at p = 1 with a+b = 1 the
  factor is (a+3b)/(a+b) = 1 + 2b, which is 0 exactly when b = -1/2.

  Corollary (what CANS trades).  a_k + b_k = 1 fails for CANS steps 0..7.  The
  self-correction that justifies coupled Newton-Schulz in FP16 is therefore active
  only at steps 8 and 9; the first eight steps are a plain polynomial acceleration
  and are protected by the per-step FP16 rescaling instead.  That is consistent with
  the ablation in which unscaled FP16 diverges immediately.
""")
