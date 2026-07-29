"""
R3 -- Repairs to the parity/wedge section.  The core result survives and gets
      sharper; six surrounding statements were wrong.

The decomposition is the Cauchy formula for the second symmetric power of a
tensor product:

    S^2(V (x) W)  ~=  (S^2 V (x) S^2 W)  +  (Lambda^2 V (x) Lambda^2 W).

After choosing Euclidean structures this reads

    Sym(mn) = (Sym_m (x) Sym_n)  +  (Skew_m (x) Skew_n),

the +1 and -1 eigenspaces of partial transpose, Frobenius-orthogonal.  That is
what the note called a Peirce/Iwasawa/cohomology statement.  It is none of
those: it is Cauchy's formula with a Z/2 grading, and it needs no apology.

Corrections, each checked:
  R3.1  "Every Kronecker product is T1-fixed" is FALSE.  Only symmetric-factor
        products are.  Skew (x) Skew is a Kronecker product of skew factors and
        it is a symmetric matrix sitting in the ODD sector.
  R3.2  The exact Frobenius theorem: inf over the even subspace of ||Sigma - K||_F
        equals ||Pi_- Sigma||_F, attained at Pi_+ Sigma.  The obstruction is
        quantitative for FROBENIUS; for a general strict divergence a nonzero odd
        part only rules out exact equality.
  R3.3  The wedge formula needs a factor 1/2.
  R3.4  "It vanishes in expectation for i.i.d. zero-mean tokens" is insufficient.
        The odd expectation is governed by Lambda^2 C with C = E[u v^T], and
        vanishes iff rank C <= 1.
  R3.5  Evenness is NOT preserved by inversion.  A sum of two even Kronecker
        terms has an inverse with an odd part at second order, t^2/2 [A,C](x)[B,D].
        So the blindness theorem binds the covariance MODEL, not automatically
        every preconditioner built from it.
  R3.6  The "skew sandwich" A N B^T is a bilinear cross term of two infinitesimal
        rotations, not itself one; one term is not a general completion (up to
        min(C(m,2), C(n,2)) terms may be needed); and any odd correction must
        satisfy an explicit SPD-preservation condition.
  R3.7  The 31.2% figure mixed three objectives.  Pick one and report it.
"""
import math
from itertools import combinations

import numpy as np


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def T1(Sig, m, n):
    """Partial transpose on the m-leg.  vec index = i*n + j."""
    A = Sig.reshape(m, n, m, n)
    return A.transpose(2, 1, 0, 3).reshape(m * n, m * n)


def split(Sig, m, n):
    t = T1(Sig, m, n)
    return (Sig + t) / 2, (Sig - t) / 2


# ─────────────────────────────────────────────────────────────────────────────
sep("R3.1  Only SYMMETRIC-factor Kronecker products are partial-transpose fixed")
rng = np.random.default_rng(0)
m, n = 5, 4
print(f"{'A':>10} {'B':>10} {'A(x)B symmetric?':>18} {'T1-parity':>12} {'||A(x)B - T1(A(x)B)||':>22}")
print("-" * 78)
for na, nb in [("sym", "sym"), ("skew", "skew"), ("sym", "skew"), ("skew", "sym")]:
    A = rng.normal(size=(m, m))
    A = A + A.T if na == "sym" else A - A.T
    B = rng.normal(size=(n, n))
    B = B + B.T if nb == "sym" else B - B.T
    K = np.kron(A, B)
    issym = np.linalg.norm(K - K.T) < 1e-10 * max(1.0, np.linalg.norm(K))
    d = np.linalg.norm(K - T1(K, m, n))
    par = "+1 (even)" if d < 1e-10 * np.linalg.norm(K) else (
        "-1 (odd)" if np.linalg.norm(K + T1(K, m, n)) < 1e-10 * np.linalg.norm(K)
        else "mixed")
    print(f"{na:>10} {nb:>10} {str(issym):>18} {par:>12} {d:>22.4e}")
print()
print("So skew (x) skew IS a Kronecker product, IS symmetric, and lives entirely in")
print("the odd sector.  The correct claim is about symmetric factors -- which is all")
print("Shampoo/SOAP/K-FAC/OKLS ever build, so the obstruction stands; but the")
print("sentence 'every Kronecker product is T1-fixed' is false as written.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.2  The exact Frobenius theorem, and the limit of the quantitative claim")
print("E = span(Sym_m (x) Sym_n) is a linear subspace and Pi_+ is the orthogonal")
print("projector onto it, so")
print("    inf_{K in E} ||Sigma - K||_F  =  ||Pi_- Sigma||_F,   attained at K = Pi_+ Sigma.")
print()
m, n = 6, 5
Sig = rng.normal(size=(m * n, m * n))
Sig = Sig @ Sig.T
even, odd = split(Sig, m, n)
# brute-force least squares over the even subspace
basis = []
for i in range(m):
    for j in range(i, m):
        Ea = np.zeros((m, m)); Ea[i, j] = Ea[j, i] = 1
        for k in range(n):
            for l in range(k, n):
                Eb = np.zeros((n, n)); Eb[k, l] = Eb[l, k] = 1
                basis.append(np.kron(Ea, Eb).ravel())
B = np.array(basis).T
coef, *_ = np.linalg.lstsq(B, Sig.ravel(), rcond=None)
best = B @ coef
print(f"  ||Sigma - Pi_+ Sigma||_F         = {np.linalg.norm(odd):.10f}")
print(f"  ||Sigma - argmin over E||_F      = {np.linalg.norm(Sig.ravel()-best):.10f}")
print(f"  ||Pi_+ Sigma - argmin over E||_F = {np.linalg.norm(even.ravel()-best):.3e}")
print(f"  <Pi_+ Sigma, Pi_- Sigma>_F       = {np.sum(even*odd):.3e}   (orthogonal)")
print()
print("Scope, which the note did not attach: this is a FROBENIUS statement.  Under a")
print("general strict divergence, a nonzero odd part still rules out exact equality")
print("with any even model, but ||Pi_- Sigma||_F is not that divergence's gap.")
print("Requiring K > 0 or bounded Kronecker rank only shrinks the feasible set, so")
print("||Pi_- Sigma||_F remains a valid LOWER bound in those cases.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.3  The wedge formula carries a factor 1/2")
m, n, Bt = 6, 5, 7
r = np.random.default_rng(1)
U = r.normal(size=(Bt, m))
V = r.normal(size=(Bt, n))
G = sum(np.outer(U[t], V[t]) for t in range(Bt))
Sig = np.outer(G.ravel(), G.ravel())
_, odd = split(Sig, m, n)
Wsum = np.zeros_like(odd)
for t, s in combinations(range(Bt), 2):
    wu = np.outer(U[t], U[s]) - np.outer(U[s], U[t])
    wv = np.outer(V[t], V[s]) - np.outer(V[s], V[t])
    Wsum += np.kron(wu, wv)
print(f"  ||Pi_- Sigma - (1/2) sum (u^u')(x)(v^v')||_F = {np.linalg.norm(odd - Wsum/2):.4e}")
print(f"  ||Pi_- Sigma -       sum (u^u')(x)(v^v')||_F = {np.linalg.norm(odd - Wsum):.4e}")
print(f"  ||Pi_- Sigma||_F                             = {np.linalg.norm(odd):.4e}")
print()
print("The t3 script has the 1/2; the manuscript's displayed formula and its summary")
print("bullet did not.  With u ^ u' := u u'^T - u' u^T the correct statement is")
print("    Pi_-(g g^T) = (1/2) sum_{t<s} (u_t ^ u_s) (x) (v_t ^ v_s).")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.4  i.i.d. and zero mean do NOT make the odd part vanish in expectation")
print("Derivation.  G = sum_t u_t v_t^T with (u_t,v_t) i.i.d. across t.  Writing")
print("C = E[u v^T] and splitting the double sum into t = s and t != s,")
print("    2 (Pi_- Sigma)_{(ij),(kl)} = E[G_ij G_kl] - E[G_kj G_il]")
print("                               = B(B-1) (C_ij C_kl - C_kj C_il)  +  B * 0,")
print("because the same-token term E[u_i v_j u_k v_l] is symmetric under i <-> k.")
print("So the expected odd part is B(B-1) times the 2x2 minors of C, i.e. Lambda^2 C:")
print()
print("    E[Pi_- Sigma] = 0   <=>   rank C <= 1   (or B = 1).")
print()
print("Independent centered u and v give C = 0, which is the corner case the note")
print("quoted.  Dependence with rank C = 1 also kills it; rank C >= 2 turns it on.")
print()
m, n, Bt = 6, 5, 4


def odd_energy(rank_M, coup, N, seed=0, indep=False):
    rr = np.random.default_rng(seed)
    acc = np.zeros((m * n, m * n))
    M = np.zeros((m, n))
    k = min(rank_M, m, n)
    M[:k, :k] = np.eye(k)
    for _ in range(N):
        V = rr.normal(size=(Bt, n))
        U = (rr.normal(size=(Bt, m)) if indep else
             coup * (V @ M.T) + math.sqrt(max(1e-12, 1 - coup ** 2)) * rr.normal(size=(Bt, m)))
        v = (U.T @ V).ravel()
        acc += np.outer(v, v)
    acc /= N
    _, o = split(acc, m, n)
    return np.linalg.norm(o) ** 2 / np.linalg.norm(acc) ** 2, coup * M


print(f"{'generator':>36} {'rank C':>7} {'||Lambda^2 C||_F':>17} "
      f"{'odd frac N=1e4':>15} {'N=1e5':>12} {'ratio':>7}")
print("-" * 100)
for label, kw in [("u,v independent and centered", dict(rank_M=1, coup=0.0, indep=True)),
                  ("u = 0.9 M v + noise, rank(M)=1", dict(rank_M=1, coup=0.9)),
                  ("u = 0.9 M v + noise, rank(M)=2", dict(rank_M=2, coup=0.9)),
                  ("u = 0.9 M v + noise, rank(M)=5", dict(rank_M=5, coup=0.9))]:
    f1, C = odd_energy(N=10000, seed=3, **kw)
    f2, _ = odd_energy(N=100000, seed=3, **kw)
    if kw.get("indep"):
        C = np.zeros((m, n))
    l2 = np.array([[C[i, k] * C[j, l] - C[i, l] * C[j, k]
                    for k in range(n) for l in range(n)]
                   for i in range(m) for j in range(m)])
    rk = int(np.linalg.matrix_rank(C, tol=1e-9))
    print(f"{label:>36} {rk:>7} {np.linalg.norm(l2):>17.4e} {f1:>15.3e} "
          f"{f2:>12.3e} {f1/f2:>7.2f}")
print()
print("Read the last column.  Where the theory says E[Pi_- Sigma] = 0, the measured")
print("odd energy falls by ~10x when N goes up 10x -- it is pure sampling noise, as")
print("a vanishing expectation should be.  Where rank C >= 2 it does not fall: it is")
print("a real population quantity.  Note the rank-1 DEPENDENT case behaves like the")
print("independent one, which is the part 'i.i.d. and zero mean' does not capture.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.5  Evenness survives sums, but NOT inversion")
print("Partial transpose is not an algebra automorphism.  With A,B,C,D symmetric,")
print("K = I + t(A(x)B + C(x)D) is even, but K^{-1} has an odd part at order t^2:")
print("    Pi_- K^{-1} = (t^2/2) [A,C] (x) [B,D] + O(t^3).")
print()
rr = np.random.default_rng(2)
mm = 3
A = rr.normal(size=(mm, mm)); A = A + A.T
Bm = rr.normal(size=(mm, mm)); Bm = Bm + Bm.T
Cm = rr.normal(size=(mm, mm)); Cm = Cm + Cm.T
D = rr.normal(size=(mm, mm)); D = D + D.T
print(f"{'t':>10} {'||Pi_- K||':>14} {'||Pi_- K^-1||':>16} {'rel err vs t^2/2 pred':>23} "
      f"{'err/t':>10}")
print("-" * 78)
for t in (1e-1, 1e-2, 1e-3, 1e-4):
    K = np.eye(mm * mm) + t * (np.kron(A, Bm) + np.kron(Cm, D))
    Ki = np.linalg.inv(K)
    _, oK = split(K, mm, mm)
    _, oKi = split(Ki, mm, mm)
    pred = 0.5 * t * t * np.kron(A @ Cm - Cm @ A, Bm @ D - D @ Bm)
    rel = np.linalg.norm(oKi - pred) / np.linalg.norm(oKi)
    print(f"{t:>10.0e} {np.linalg.norm(oK):>14.3e} {np.linalg.norm(oKi):>16.3e} "
          f"{rel:>23.3e} {rel/t:>10.2f}")
print("  (rel err / t is constant: the t^2/2 term is exact, the remainder is O(t^3).)")
print()
print("Same for the inverse square root, which is what an optimizer actually applies:")
print()
print(f"{'t':>10} {'||Pi_- K||':>14} {'||Pi_- K^-1/2||':>18} {'odd energy frac of K^-1/2':>27}")
print("-" * 72)
for t in (1e-1, 1e-2, 1e-3):
    K = np.eye(mm * mm) + t * (np.kron(A, Bm) + np.kron(Cm, D))
    e, Vv = np.linalg.eigh((K + K.T) / 2)
    Kh = Vv @ np.diag(np.abs(e) ** -0.5) @ Vv.T
    ev, od = split(Kh, mm, mm)
    _, oK = split(K, mm, mm)
    print(f"{t:>10.0e} {np.linalg.norm(oK):>14.3e} {np.linalg.norm(od):>18.3e} "
          f"{np.linalg.norm(od)**2/(np.linalg.norm(ev)**2+np.linalg.norm(od)**2):>27.3e}")
print()
print("So the sharp statement is about the COVARIANCE MODEL: a single symmetric-factor")
print("Kronecker product, or any sum of them, is even, and cannot represent Pi_- Sigma.")
print("It does not follow that every nonlinear preconditioner built from such a sum is")
print("even.  Nothing in the OKLS ansatz uses a SUM, so the obstruction still binds")
print("there -- but the general claim needs the qualifier.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.6  The skew sandwich: what it is, how many terms, and when it stays SPD")
print("(A (x) B) vec(N) = vec(A N B^T).  With A, B skew this is symmetric and odd.")
print("But it is NOT an infinitesimal rotation.  The infinitesimal O(m) x O(n) action")
print("on matrices is N -> A N + N B^T, i.e. A (x) I + I (x) B.  The sandwich N -> A N B^T")
print("is bilinear in the two generators -- a second-order cross term.")
print()
mm, nn = 6, 5
X = rr.normal(size=(mm, mm)); X = X - X.T
Yk = rr.normal(size=(nn, nn)); Yk = Yk - Yk.T
gen = np.kron(X, np.eye(nn)) + np.kron(np.eye(mm), Yk)
sand = np.kron(X, Yk)
print(f"  ||gen + gen^T||_F  (a generator is SKEW)      = {np.linalg.norm(gen+gen.T):.3e}")
print(f"  ||sand - sand^T||_F (the sandwich is SYMMETRIC)= {np.linalg.norm(sand-sand.T):.3e}")
print(f"  min/max eig of the sandwich                    = "
      f"{np.linalg.eigvalsh(sand).min():.3f} / {np.linalg.eigvalsh(sand).max():.3f}"
      f"   (indefinite)")
print()
print("How many terms a general odd tensor needs: the Kronecker rank of Pi_- Sigma")
print("in skew bases, at most min(C(m,2), C(n,2)).  Measured on the coupled generator:")
print()


def build(mode, Bt, coup=0.0, seed=0, N=20000, m=8, n=6):
    rr2 = np.random.default_rng(seed)
    Sg = np.zeros((m * n, m * n))
    M = np.zeros((m, n))
    M[:min(m, n), :min(m, n)] = np.eye(min(m, n))
    for _ in range(N):
        V = rr2.normal(size=(Bt, n))
        U = (coup * (V @ M.T) + math.sqrt(max(1e-12, 1 - coup ** 2)) * rr2.normal(size=(Bt, m))
             if mode == "coupled" else rr2.normal(size=(Bt, m)))
        v = (U.T @ V).ravel()
        Sg += np.outer(v, v)
    return Sg / N


def vlp_spectrum(M, m, n):
    """Van Loan-Pitsianis rearrangement singular values: Kronecker-rank spectrum."""
    R = M.reshape(m, n, m, n).transpose(0, 2, 1, 3).reshape(m * m, n * n)
    return np.linalg.svd(R, compute_uv=False)


m8, n6 = 8, 6
Sig = build("coupled", 8, coup=0.9, seed=17, m=m8, n=n6)
ev, od = split(Sig, m8, n6)
se, so = vlp_spectrum(ev, m8, n6), vlp_spectrum(od, m8, n6)
print(f"  even sector, top 8 rearrangement svals: " + " ".join(f"{v:7.3f}" for v in se[:8]))
print(f"  odd  sector, top 8 rearrangement svals: " + " ".join(f"{v:7.3f}" for v in so[:8]))
print(f"  max possible odd terms = min(C(m,2), C(n,2)) = "
      f"min({m8*(m8-1)//2}, {n6*(n6-1)//2}) = {min(m8*(m8-1)//2, n6*(n6-1)//2)}")
print(f"  fraction of odd energy in the top 1 / 2 / 4 terms: "
      f"{so[0]**2/np.sum(so**2):.4f} / {np.sum(so[:2]**2)/np.sum(so**2):.4f} / "
      f"{np.sum(so[:4]**2)/np.sum(so**2):.4f}")
print()
print("Positivity.  K_0 + eta H stays SPD iff eta * lambda_min(K_0^{-1/2} H K_0^{-1/2}) > -1.")
print("The operator-norm form || K_0^{-1/2} H K_0^{-1/2} ||_op < 1 is SUFFICIENT and")
print("two-sided; the sharp one-sided threshold uses the most negative eigenvalue.")
print("Either way it is a constraint E8 did not have:")
print()
K0 = np.eye(m8 * n6) * float(np.trace(Sig)) / (m8 * n6)
e0, V0 = np.linalg.eigh(K0)
K0ih = V0 @ np.diag(e0 ** -0.5) @ V0.T
Hn = K0ih @ od @ K0ih
ev_H = np.linalg.eigvalsh((Hn + Hn.T) / 2)
nrm, lmin = float(np.max(np.abs(ev_H))), float(ev_H.min())
print(f"  || K0^-1/2 H K0^-1/2 ||_op            = {nrm:.4f}   -> sufficient eta < {1/nrm:.4f}")
print(f"  lambda_min(K0^-1/2 H K0^-1/2)         = {lmin:.4f}   -> sharp      eta < {-1/lmin:.4f}")
print()
for eta in (0.5 / nrm, -0.5 / lmin, -0.99 / lmin, -1.02 / lmin, -1.5 / lmin):
    mn = np.linalg.eigvalsh(K0 + eta * od).min()
    print(f"    eta_s = {eta:8.4f}  ->  min eig(K0 + eta_s H) = {mn:+.6e}"
          f"   {'SPD' if mn > 0 else 'NOT SPD'}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R3.7  One objective at a time: the 31% figure disentangled")
print("The old number mixed three things: flip-flop factors fitted under the KL/")
print("matrix-normal objective, then rescaled for a Frobenius fit, then a Frobenius")
print("residual reported as a fraction of 'the KL-Kronecker gap'.  Below, each")
print("objective is solved and reported in its own units.")
print()


def flipflop(Sig, m, n, iters=300):
    Sa, Sb = np.eye(m), np.eye(n)
    R = Sig.reshape(m, n, m, n)
    for _ in range(iters):
        Sa = np.einsum('ijkl,jl->ik', R, np.linalg.inv(Sb)) / n
        Sa = (Sa + Sa.T) / 2
        Sb = np.einsum('ijkl,ik->jl', R, np.linalg.inv(Sa)) / m
        Sb = (Sb + Sb.T) / 2
    return Sa, Sb


def burg(Sig, K):
    """2 D_KL(N(0,Sig) || N(0,K)) = tr(K^-1 Sig) - logdet(K^-1 Sig) - d."""
    d = Sig.shape[0]
    Ki = np.linalg.inv(K)
    M = Ki @ Sig
    s, ld = np.linalg.slogdet(M)
    return float(np.trace(M) - ld - d)


def best_frobenius_kron(Sig, m, n):
    """Rank-1 Frobenius Kronecker fit = top singular pair of the VLP rearrangement."""
    R = Sig.reshape(m, n, m, n).transpose(0, 2, 1, 3).reshape(m * m, n * n)
    U_, s_, Vt_ = np.linalg.svd(R)
    A = (s_[0] * U_[:, 0]).reshape(m, m)
    Bq = Vt_[0].reshape(n, n)
    return np.kron(A, Bq)


print(f"{'regime':>21} {'Frob rank-1 gap':>16} {'Frob even-sector':>17} {'odd/Frob':>9} "
      f"{'logdet flipflop':>16} {'Pi_+ SPD?':>10} {'odd energy':>11}")
print("-" * 106)
for name, kw in (("iid B=8", dict(mode="iid", Bt=8)),
                 ("coupled c=0.9 B=8", dict(mode="coupled", Bt=8, coup=0.9)),
                 ("coupled c=0.99 B=8", dict(mode="coupled", Bt=8, coup=0.99))):
    Sg = build(seed=17, m=m8, n=n6, **kw)
    Sg = Sg + 1e-6 * np.trace(Sg) / (m8 * n6) * np.eye(m8 * n6)
    ev, od = split(Sg, m8, n6)
    gf = np.linalg.norm(Sg - best_frobenius_kron(Sg, m8, n6)) ** 2
    ge = np.linalg.norm(od) ** 2
    Sa, Sb = flipflop(Sg, m8, n6)
    gk = burg(Sg, np.kron(Sa, Sb))
    evspd = np.linalg.eigvalsh((ev + ev.T) / 2).min() > 0
    print(f"{name:>21} {gf:>16.4f} {ge:>17.4f} {ge/gf:>9.4f} {gk:>16.4f} "
          f"{('yes' if evspd else 'NO'):>10} "
          f"{np.linalg.norm(od)**2/np.linalg.norm(Sg)**2:>11.5f}")
print()
print("Three separate quantities, three separate meanings:")
print()
print("  * odd/Frob = the odd sector's share of the best RANK-1 Frobenius Kronecker")
print("    gap.  This is ~0.31, and it is the number the note reported -- but it")
print("    reported it as a share of the KL gap, which it is not.  Worse, read the")
print("    column: it is also ~0.32 in the i.i.d. regime, where the odd sector holds")
print("    0.08 % of the covariance energy and the Kronecker fit is excellent.  The")
print("    ratio is nearly regime-independent, so it never carried the signal the")
print("    note read into it.  What does move -- by a factor of 330 across these")
print("    regimes -- is the odd ENERGY fraction in the last column.")
print("  * The KL (log-det) gap is in different units entirely (nats, not squared")
print("    Frobenius), so no share of it is computed here.  Computing one would need")
print("    the log-det-optimal model over the whole even cone, which is an unsolved")
print("    optimization -- another reason not to quote a share of it.")
print("  * Pi_+ Sigma, the Frobenius-optimal even approximant, is NOT positive")
print("    definite in the coupled regimes.  So even the Frobenius optimum over the")
print("    even sector is not a usable covariance model, and the exact-equality")
print("    obstruction is the robust statement, not the quantitative share.")
print()
print("The unconditional statement, needing no objective at all, is the last column:")
print("the fraction of total covariance energy in the odd sector, which no")
print("symmetric-factor Kronecker model of any rank can represent, under any divergence.")
