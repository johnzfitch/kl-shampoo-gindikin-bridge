"""
T3 -- The sector every Kronecker optimizer is structurally blind to.

Let Sigma = E[vec(G) vec(G)^T] on R^m (x) R^n, and let T1 be partial transpose on
the m-leg.  Facts:

  (1) Sym(mn) = (Sym_m (x) Sym_n)  +  (Skew_m (x) Skew_n),  an exact direct sum,
      and it is the +1/-1 eigendecomposition of T1 restricted to Sym(mn).
      dims:  m(m+1)n(n+1)/4  +  m(m-1)n(n-1)/4  =  mn(mn+1)/2.
  (2) EVERY Kronecker product S_b (x) S_a of symmetric factors is T1-fixed.  So is
      every sum of them.  Hence the T1-ODD part of Sigma
              Pi_- Sigma = (Sigma - T1 Sigma)/2  in  Skew (x) Skew
      is unreachable by Shampoo, SOAP, KL-Shampoo, K-FAC, OKLS, at any Kronecker
      rank, under any divergence.  It is a linear obstruction, not an approximation
      error.
  (3) Asymptotically it is HALF the dimensions:
              dim(Skew (x) Skew)/dim Sym(mn) = (m-1)(n-1) / (2(mn+1)) -> 1/2.
  (4) For a layer gradient G = sum_t u_t v_t^T (per-token outer products),
              Pi_- Sigma = sum_{t<s} (v_t ^ v_s) (x) (u_t ^ u_s),
      a sum of pure WEDGE-times-WEDGE terms.  It vanishes identically for a single
      token, and in expectation for i.i.d. zero-mean tokens.  It is exactly the
      cross-token interference of the batch.
"""
import numpy as np
from itertools import combinations

np.set_printoptions(linewidth=200)


def T1(Sig, m, n):
    """partial transpose on the m-leg; vec is column-major-free: index = i*n + j."""
    A = Sig.reshape(m, n, m, n)
    return A.transpose(2, 1, 0, 3).reshape(m * n, m * n)


def split(Sig, m, n):
    S = (Sig + T1(Sig, m, n)) / 2
    K = (Sig - T1(Sig, m, n)) / 2
    return S, K


def frac(Sig, m, n):
    S, K = split(Sig, m, n)
    a, b = np.linalg.norm(S) ** 2, np.linalg.norm(K) ** 2
    return b / (a + b)


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


sep("T3.1  Dimension accounting of the blind sector")
print(f"{'m':>7} {'n':>7} {'dim Sym(mn)':>14} {'dim S(x)S':>14} {'dim L(x)L':>14} {'blind frac':>12}")
print("-" * 76)
for (m, n) in [(2, 2), (3, 3), (4, 4), (8, 8), (16, 16), (64, 64), (512, 512),
               (2048, 2048), (2048, 512), (8192, 2048), (64000, 2048), (2048, 1)]:
    dS = m * (m + 1) * n * (n + 1) // 4
    dK = m * (m - 1) * n * (n - 1) // 4
    tot = m * n * (m * n + 1) // 2
    print(f"{m:>7} {n:>7} {tot:>14} {dS:>14} {dK:>14} {dK/tot:>12.6f}")
print()
print("closed form: dim(Skew(x)Skew)/dim Sym(mn) = (m-1)(n-1)/(2(mn+1))  ->  1/2")
print("note m x 1 (a vector parameter): blind fraction is exactly 0 -- Kronecker is complete there.")

sep("T3.2  Verification that every Kronecker product is T1-fixed, and the direct sum is exact")
rng = np.random.default_rng(0)
m, n = 5, 4
for trial in range(3):
    A = rng.normal(size=(m, m)); A = A + A.T
    B = rng.normal(size=(n, n)); B = B + B.T
    K = np.kron(A, B)          # index (i,j) -> i*n+j  so this is A on m-leg, B on n-leg
    print(f"  trial {trial}: ||S_b (x) S_a - T1(S_b (x) S_a)||_F = {np.linalg.norm(K - T1(K, m, n)):.3e}")
X = rng.normal(size=(m * n, m * n)); X = X + X.T
S, Kk = split(X, m, n)
print(f"  generic symmetric X: ||X - (S+K)||_F = {np.linalg.norm(X - S - Kk):.3e}"
      f"   <S,K>_F = {np.sum(S*Kk):.3e}   (orthogonal split)")
# rank check that S lives in Sym(x)Sym and K in Skew(x)Skew
basisS = []
for i in range(m):
    for j in range(i, m):
        Ea = np.zeros((m, m)); Ea[i, j] = Ea[j, i] = 1
        for k in range(n):
            for l in range(k, n):
                Eb = np.zeros((n, n)); Eb[k, l] = Eb[l, k] = 1
                basisS.append(np.kron(Ea, Eb).ravel())
BS = np.array(basisS)
res = np.linalg.lstsq(BS.T, S.ravel(), rcond=None)
print(f"  residual of S in span(Sym(x)Sym): {np.linalg.norm(BS.T@res[0]-S.ravel()):.3e}"
      f"   (basis rank {np.linalg.matrix_rank(BS)}, dim {m*(m+1)*n*(n+1)//4})")

sep("T3.3  The wedge formula: Pi_- Sigma = sum_{t<s} (v_t ^ v_s) (x) (u_t ^ u_s)")
m, n, B = 6, 5, 7
rng = np.random.default_rng(1)
U = rng.normal(size=(B, m)); V = rng.normal(size=(B, n))
G = sum(np.outer(U[t], V[t]) for t in range(B))
Sig = np.outer(G.ravel(), G.ravel())
_, Kk = split(Sig, m, n)
W = np.zeros_like(Kk)
for t, s in combinations(range(B), 2):
    wu = np.outer(U[t], U[s]) - np.outer(U[s], U[t])
    wv = np.outer(V[t], V[s]) - np.outer(V[s], V[t])
    W += np.kron(wu, wv) / 2
print(f"  ||Pi_- Sigma - sum_(t<s) (u_t ^ u_s)(x)(v_t ^ v_s)||_F = {np.linalg.norm(Kk - W):.6e}")
print(f"  ||Pi_- Sigma||_F = {np.linalg.norm(Kk):.6e}")
print("  single token B=1:", end=" ")
G1 = np.outer(U[0], V[0]); S1 = np.outer(G1.ravel(), G1.ravel())
print(f"||Pi_- Sigma||_F = {np.linalg.norm(split(S1, m, n)[1]):.3e}   (exactly zero)")

sep("T3.4  Blind-sector energy fraction: i.i.d. tokens vs correlated sequences vs coupled u,v")
print("Sigma estimated from N batches of B tokens; layer gradient G = sum_t u_t v_t^T.")
print("Reported: ||Pi_- Sigma||_F^2 / ||Sigma||_F^2 .")
print()
m, n = 12, 10
N = 40000


def build(mode, B, rho=0.0, coup=0.0, seed=0):
    r = np.random.default_rng(seed)
    Sig = np.zeros((m * n, m * n))
    for _ in range(N):
        if mode == "iid":
            U = r.normal(size=(B, m)); V = r.normal(size=(B, n))
        elif mode == "ar1":                       # tokens correlated along the sequence
            U = np.empty((B, m)); V = np.empty((B, n))
            U[0] = r.normal(size=m); V[0] = r.normal(size=n)
            for t in range(1, B):
                U[t] = rho * U[t-1] + np.sqrt(1 - rho**2) * r.normal(size=m)
                V[t] = rho * V[t-1] + np.sqrt(1 - rho**2) * r.normal(size=n)
        elif mode == "coupled":                   # error depends on the input
            V = r.normal(size=(B, n))
            M = np.zeros((m, n)); M[:min(m, n), :min(m, n)] = np.eye(min(m, n))
            U = coup * (V @ M.T) + np.sqrt(max(1e-12, 1 - coup**2)) * r.normal(size=(B, m))
        G = U.T @ V
        v = G.ravel()
        Sig += np.outer(v, v)
    return Sig / N


print(f"{'regime':>28} {'B':>4} {'param':>8} {'blind energy frac':>20}")
print("-" * 66)
for B in [1, 2, 4, 8, 16]:
    print(f"{'iid tokens':>28} {B:>4} {'-':>8} {frac(build('iid', B, seed=B), m, n):>20.6e}")
print("-" * 66)
for rho in [0.0, 0.3, 0.6, 0.9, 0.99]:
    print(f"{'AR(1) sequence, B=8':>28} {8:>4} {'rho='+f'{rho:.2f}':>8} "
          f"{frac(build('ar1', 8, rho=rho, seed=int(100*rho)+3), m, n):>20.6e}")
print("-" * 66)
for c in [0.0, 0.3, 0.6, 0.9, 0.99]:
    print(f"{'u = c*Mv + noise, B=8':>28} {8:>4} {'c='+f'{c:.2f}':>8} "
          f"{frac(build('coupled', 8, coup=c, seed=int(100*c)+7), m, n):>20.6e}")

sep("T3.5  Ceiling on any Kronecker optimizer: best achievable KL/Frobenius gap")
print("For each Sigma, compare:")
print("  (a) best single Kronecker product  (flip-flop / matrix-normal MLE, = KL-optimal)")
print("  (b) best element of span(Sym(x)Sym) = the whole T1-even sector")
print("  (c) the T1-odd residue, which (b) cannot touch either")
print()


def flipflop(Sig, m, n, iters=200):
    Sa = np.eye(m); Sb = np.eye(n)
    R = Sig.reshape(m, n, m, n)
    for _ in range(iters):
        # Sa = (1/n) sum_{j,l} Sigma[i,j,k,l] (Sb^-1)[j,l]
        Sbi = np.linalg.inv(Sb)
        Sa = np.einsum('ijkl,jl->ik', R, Sbi) / n
        Sa = (Sa + Sa.T) / 2
        Sai = np.linalg.inv(Sa)
        Sb = np.einsum('ijkl,ik->jl', R, Sai) / m
        Sb = (Sb + Sb.T) / 2
    return Sa, Sb


m, n = 8, 6
print(f"{'regime':>26} {'||Sig||_F':>12} {'||Sig-Kron||_F':>15} {'||Pi_- Sig||_F':>15} "
      f"{'odd/total':>11} {'kron-gap explained by odd':>26}")
print("-" * 112)
for name, mode, kw in [("iid tokens B=8", "iid", {}),
                       ("AR(1) rho=0.9 B=8", "ar1", dict(rho=0.9)),
                       ("coupled c=0.9 B=8", "coupled", dict(coup=0.9)),
                       ("coupled c=0.99 B=8", "coupled", dict(coup=0.99))]:
    N = 20000
    Sig = build(mode, 8, seed=17, **kw)
    Sa, Sb = flipflop(Sig, m, n)
    Kr = np.kron(Sa, Sb)
    Kr *= np.sum(Sig * Kr) / np.sum(Kr * Kr)
    _, odd = split(Sig, m, n)
    gap = np.linalg.norm(Sig - Kr)
    print(f"{name:>26} {np.linalg.norm(Sig):>12.5f} {gap:>15.5f} {np.linalg.norm(odd):>15.5f} "
          f"{np.linalg.norm(odd)**2/np.linalg.norm(Sig)**2:>11.5f} "
          f"{np.linalg.norm(odd)**2/gap**2:>26.5f}")
