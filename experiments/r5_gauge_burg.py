"""
R5 -- The gauge, and the cone geometry that explains it.

The gauge section of the note is correct and survives; what it lacked was the
reason.  The reason is that the objective OKLS minimizes IS the log-det (Burg)
divergence on the SPD cone, and that divergence is invariant under simultaneous
congruence.  The Kronecker factor map (S_a, S_b) -> S_b (x) S_a has central
kernel (S_a, S_b) ~ (c S_a, c^{-1} S_b), and THAT is the gauge -- not an
accident of the EMA, a property of the parameterization.

  R5.1  2 D_KL(N(0,Sigma) || N(0,K)) = tr(K^-1 Sigma) - logdet(K^-1 Sigma) - d,
        the log-det/Burg divergence, invariant under (Sigma,K) -> (G Sigma G^T, G K G^T).
  R5.2  The central kernel of the factor map is exactly the scalar gauge, and the
        OKLS EMA is equivariant under it.
  R5.3  The ridge breaks it; measured as a function of eps.
  R5.4  The warm start gauge-fixes to the symmetric point, pre-ridge.
  R5.5  Changing the ROOT EXPONENT is not a gauge transformation.  Explicit
        counterexample, and the reason: gauge moves an overall scale, the
        exponent moves eigenvalue RATIOS.  S^{-alpha} exists for every real
        alpha by spectral calculus, with no determinant or carrier involved,
        so no rank-continuation obstruction binds it.
"""
import math

import numpy as np


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def burg(Sig, K):
    d = Sig.shape[0]
    M = np.linalg.solve(K, Sig)
    _, ld = np.linalg.slogdet(M)
    return float(np.trace(M) - ld - d)


rng = np.random.default_rng(0)

# ─────────────────────────────────────────────────────────────────────────────
sep("R5.1  The OKLS objective is the log-det (Burg) divergence, and it is")
print("      invariant under simultaneous congruence.")
print()
print("  2 D_KL( N(0,Sigma) || N(0,K) ) = tr(K^-1 Sigma) - log det(K^-1 Sigma) - d.")
print()
print("Under (Sigma, K) -> (G Sigma G^T, G K G^T) both terms are unchanged, because")
print("K^-1 Sigma -> G^-T (K^-1 Sigma) G^T is a similarity.  Checked:")
print()
d = 12
A = rng.normal(size=(d, d))
Sig = A @ A.T + d * np.eye(d)
Bq = rng.normal(size=(d, d))
K = Bq @ Bq.T + d * np.eye(d)
print(f"{'transform G':>34} {'2 D_KL(Sigma || K)':>22} {'abs change':>14}")
print("-" * 74)
base = burg(Sig, K)
print(f"{'identity':>34} {base:>22.12f} {0.0:>14.1e}")
for label in ("random invertible", "random orthogonal", "diagonal scaling 1e3"):
    if label == "random invertible":
        G = rng.normal(size=(d, d))
    elif label == "random orthogonal":
        G, _ = np.linalg.qr(rng.normal(size=(d, d)))
    else:
        G = np.diag(np.logspace(-1.5, 1.5, d))
    v = burg(G @ Sig @ G.T, G @ K @ G.T)
    print(f"{label:>34} {v:>22.12f} {abs(v-base):>14.1e}")
print()
print("This is the reason the whole construction is scale-free, and it is a")
print("statement about the SPD cone, not about Kronecker structure.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R5.2  The gauge IS the central kernel of the Kronecker factor map")
print("The map (S_a, S_b) -> S_b (x) S_a is not injective: its kernel is exactly")
print("    (S_a, S_b) ~ (c S_a, c^{-1} S_b),   c > 0.")
print("Everything downstream of the Kronecker product must therefore be invariant")
print("under it, and the update U = S_a^{-1/2} N S_b^{-1/2} is:")
print("    S_a^{-1/2} -> c^{-1/2} S_a^{-1/2},   S_b^{-1/2} -> c^{1/2} S_b^{-1/2}.")
print()
m, n = 24, 16


def okls_run(c, eps, T=60, seed=1):
    r = np.random.default_rng(seed)
    G0 = r.normal(size=(m, n))
    fro = np.linalg.norm(G0) ** 2
    Sa = math.sqrt(m / (n * fro + eps)) * (G0 @ G0.T)
    Sa = (Sa + Sa.T) / 2
    Sa += (np.linalg.norm(Sa) / math.sqrt(m) + eps) * np.eye(m)
    Sb = math.sqrt(n / (m * fro + eps)) * (G0.T @ G0)
    Sb = (Sb + Sb.T) / 2
    Sb += (np.linalg.norm(Sb) / math.sqrt(n) + eps) * np.eye(n)
    Sa, Sb = c * Sa, Sb / c
    Us, tr = [], []
    b2 = 0.9482
    for t in range(T):
        ea, Va = np.linalg.eigh(Sa)
        eb, Vb = np.linalg.eigh(Sb)
        Pa = Va @ np.diag(ea ** -0.5) @ Va.T
        Pb = Vb @ np.diag(eb ** -0.5) @ Vb.T
        G = r.normal(size=(m, n))
        Us.append(Pa @ G @ Pb)
        tr.append((float(np.trace(Sa)) / m, float(np.trace(Sb)) / n))
        GPb, PaG = G @ Pb, Pa @ G
        Sa = b2 * Sa + (1 - b2) / n * (GPb @ GPb.T)
        Sb = b2 * Sb + (1 - b2) / m * (PaG.T @ PaG)
        Sa, Sb = (Sa + Sa.T) / 2, (Sb + Sb.T) / 2
        Sa += eps * np.eye(m)
        Sb += eps * np.eye(n)
    return Us, tr


print(f"{'eps':>10} " + " ".join(f"{'c=1e'+f'{e:+d}':>14}" for e in (-2, -1, 1, 2)))
print("       (reported: max_t ||U_t(c) - U_t(1)|| / ||U_t(1)||)")
print("-" * 74)
for eps in (0.0, 1e-9, 1e-6, 1e-3, 1e-1):
    U1, _ = okls_run(1.0, eps)
    row = []
    for e in (-2, -1, 1, 2):
        Uc, _ = okls_run(10.0 ** e, eps)
        row.append(max(np.linalg.norm(a - b) / np.linalg.norm(b) for a, b in zip(Uc, U1)))
    print(f"{eps:>10.0e} " + " ".join(f"{v:>14.3e}" for v in row))
print()
print("At eps = 0 the gauge is exact to machine precision.  It is a conserved fibre")
print("coordinate, not a dynamical variable.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R5.3 / R5.4  The ridge breaks the gauge; the warm start silently fixes it")
print("+eps I_m and +eps I_n are not gauge-covariant: under (S_a,S_b)->(cS_a,c^-1 S_b)")
print("the ridge would have to scale as (c eps, c^-1 eps) to keep up, and it does not.")
print()
print("The warm start, PRE-ridge, sets tr S_a/m = tr S_b/n = ||G_0||_F/sqrt(mn),")
print("which is the gauge-fixing to the symmetric point c = 1.  Post-ridge they differ:")
print()
print(f"{'eps':>10} {'tr S_a/m (t=0)':>18} {'tr S_b/n (t=0)':>18} {'ratio':>10}")
print("-" * 60)
for eps in (0.0, 1e-9, 1e-6, 1e-3, 1e-1):
    _, tr = okls_run(1.0, eps, T=1)
    ta, tb = tr[0]
    print(f"{eps:>10.0e} {ta:>18.6f} {tb:>18.6f} {ta/tb:>10.6f}")
print()
print("Pre-ridge check (the warm start with the ridge term removed):")
r = np.random.default_rng(1)
G0 = r.normal(size=(m, n))
fro = np.linalg.norm(G0) ** 2
Sa0 = math.sqrt(m / (n * fro)) * (G0 @ G0.T)
Sb0 = math.sqrt(n / (m * fro)) * (G0.T @ G0)
print(f"    tr S_a/m = {np.trace(Sa0)/m:.10f}")
print(f"    tr S_b/n = {np.trace(Sb0)/n:.10f}")
print(f"    ||G_0||_F/sqrt(mn) = {math.sqrt(fro)/math.sqrt(m*n):.10f}")
print()
print("So the symmetric point is a CHOICE, made by the sqrt(m/n) and sqrt(n/m)")
print("asymmetry in the normalization, and it is untuned.  For rectangular blocks")
print("there is no argument that c = 1 is the right fibre coordinate.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R5.5  Changing the exponent is NOT a gauge transformation")
print("The note claimed the Shampoo -1/4 vs KL-Shampoo -1/2 difference was the gauge")
print("'wearing the exponent's clothes'.  It is not.  Gauge multiplies a factor by a")
print("scalar; the exponent changes eigenvalue RATIOS.  One counterexample suffices:")
print()
Sa = np.diag([1.0, 16.0])
print("    S_a = diag(1, 16)")
print(f"    S_a^-1/2 = diag({1.0**-0.5:.4f}, {16.0**-0.5:.4f})    ratio {16.0**0.5:.4f}")
print(f"    S_a^-1/4 = diag({1.0**-0.25:.4f}, {16.0**-0.25:.4f})    ratio {16.0**0.25:.4f}")
print()
print("No scalar c satisfies c * S_a^{-1/2} = S_a^{-1/4}: the eigenvalue ratios are")
print(f"{16.0**0.5:.0f} and {16.0**0.25:.0f}, and a scalar preserves ratios.  Explicitly, the two")
print("candidate c values from the two diagonal entries are:")
print(f"    from entry 1: c = {1.0**-0.25/1.0**-0.5:.4f}")
print(f"    from entry 2: c = {16.0**-0.25/16.0**-0.5:.4f}")
print()
print("They disagree, so no such c exists.  Gauge and exponent are different degrees")
print("of freedom: one is the central kernel of the factor map (a single scalar per")
print("block), the other reshapes the spectrum.")
print()
print("And there is no rank obstruction on the exponent.  For SPD S, the power")
print("S^{-alpha} is defined for EVERY real alpha by spectral functional calculus:")
print()
print(f"{'alpha':>10} {'S^-alpha eigenvalues':>34} {'SPD?':>7}")
print("-" * 56)
S3 = np.diag([0.25, 1.0, 9.0])
for al in (0.1, 0.25, 1 / 3, 0.5, 0.7071, 1.0, 2.5):
    e = np.diag(S3) ** (-al)
    print(f"{al:>10.4f} {np.array2string(e, precision=5):>34} "
          f"{('yes' if np.all(e>0) else 'no'):>7}")
print()
print("Irrational, transcendental, arbitrary -- all fine, all SPD.  No polynomial")
print("determinant carrier is required, so the rank-continuation obstruction (which")
print("is a statement about polynomial Bernstein-Sato data) does not bind here.  The")
print("'fractional number of Kronecker legs' reading and the two-sided stability")
print("window it predicted have no derivation behind them and are withdrawn.")
print()
print(f"{'scheme':>22} {'factors':>26} {'per-leg exp':>12} {'as a power of K':>17}")
print("-" * 82)
print(f"{'classical Shampoo':>22} {'L=E[GG^T], R=E[G^T G]':>26} {-0.25:>12.2f} "
      f"{'(R (x) L)^{-1/4}':>17}")
print(f"{'KL-Shampoo / OKLS':>22} {'flip-flop fixed point':>26} {-0.5:>12.2f} "
      f"{'(S_b (x) S_a)^{-1/2}':>17}")
print()
print("The note said both give total Kronecker weight -1/2.  Read as a power of the")
print("full preconditioner K they are -1/4 and -1/2, and the factors are different")
print("objects besides: Shampoo's are raw second moments, OKLS's are each whitened by")
print("the other side.  So the comparison is not well-formed as an exponent")
print("comparison at all -- and whatever it is, it is not a scalar gauge shift,")
print("because a scalar cannot change eigenvalue ratios.")
print()
print("What survives, and it is the useful part: for a FIXED total weight, the SPLIT")
print("between the two legs is a genuine, untuned, shape-dependent degree of freedom,")
print("and that split is exactly the gauge coordinate c.  Sweeping one shared")
print("exponent moves the total and the split together, which is why such sweeps are")
print("hard to read.  Sweeping c at fixed total is the clean experiment, and at")
print("eps = 0 it is provably a no-op -- so any effect it has is an eps effect.")
