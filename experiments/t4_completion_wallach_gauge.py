"""
T4 -- three items.

(A) MINIMAL COMPLETION.  The blind sector Skew (x) Skew is reached by ONE extra
    term  A_a (x) A_b  with A skew.  In update form that is a skew sandwich
        U  =  P_a N P_b  -  (1/2) A_a N A_b^T ,     A_a^T = -A_a,  A_b^T = -A_b,
    i.e. an infinitesimal ROTATION of the update on both legs, where the Shampoo
    term is a RESCALING.  Two extra GEMMs, two skew matrices of state
    (m(m-1)/2 + n(n-1)/2, cheaper than the symmetric packing already used).

(B) WALLACH / GINDIKIN FLOOR ON beta2.  S_a is a weighted Wishart on the rank-m
    symmetric cone Sym+(m) (d=1, h=1/2).  Gindikin's theorem: the Riesz measure at
    parameter s is positive iff  2s in {0,1,...,m-1} u (m-1, oo)  -- the Wallach set.
    The EMA has effective dof nu = n(1+b2)/(1-b2).  Continuum membership requires
        nu > m-1   <=>   b2 > (m-1-n)/(m-1+n).
    Below that the preconditioner is a SINGULAR Wishart living on a boundary orbit
    and the ridge epsilon is doing the inversion, not the data.

(C) THE SCALAR GAUGE.  (S_a, S_b) -> (c S_a, c^{-1} S_b) leaves S_b (x) S_a and the
    update U = S_a^{-1/2} N S_b^{-1/2} exactly invariant, and the OKLS EMA is exactly
    equivariant, so c is a conserved fibre coordinate.  Tilde's warm start silently
    gauge-fixes to tr S_a/m = tr S_b/n.  The ridge +epsilon I is NOT gauge covariant,
    so once epsilon > 0 the gauge becomes physical and is an untuned hyperparameter.
"""
import numpy as np

np.set_printoptions(linewidth=200)


def T1(Sig, m, n):
    return Sig.reshape(m, n, m, n).transpose(2, 1, 0, 3).reshape(m * n, m * n)


def split(Sig, m, n):
    return (Sig + T1(Sig, m, n)) / 2, (Sig - T1(Sig, m, n)) / 2


def rearrange(R, m, n):
    """Van Loan-Pitsianis: ||R - kron(A,B)||_F = ||Rt - vec(A) vec(B)^T||_F."""
    return R.reshape(m, n, m, n).transpose(0, 2, 1, 3).reshape(m * m, n * n)


def unrearrange(Rt, m, n):
    return Rt.reshape(m, m, n, n).transpose(0, 2, 1, 3).reshape(m * n, m * n)


def best_kron(R, m, n, sym=True, rank=1):
    Rt = rearrange(R, m, n)
    U, s, Vt = np.linalg.svd(Rt)
    out = np.zeros_like(R)
    used = []
    for r in range(rank):
        A = (np.sqrt(s[r]) * U[:, r]).reshape(m, m)
        Bm = (np.sqrt(s[r]) * Vt[r]).reshape(n, n)
        if sym:
            A, Bm = (A + A.T) / 2, (Bm + Bm.T) / 2
        else:
            A, Bm = (A - A.T) / 2, (Bm - Bm.T) / 2
        out += np.kron(A, Bm)
        used.append((A, Bm))
    return out, used, s


def flipflop(Sig, m, n, iters=300):
    Sa, Sb = np.eye(m), np.eye(n)
    R = Sig.reshape(m, n, m, n)
    for _ in range(iters):
        Sa = np.einsum('ijkl,jl->ik', R, np.linalg.inv(Sb)) / n
        Sa = (Sa + Sa.T) / 2
        Sb = np.einsum('ijkl,ik->jl', R, np.linalg.inv(Sa)) / m
        Sb = (Sb + Sb.T) / 2
    return Sa, Sb


def sep(t):
    print("\n" + "=" * 106)
    print(t)
    print("=" * 106)


# ---------------------------------------------------------------- (A)
sep("T4.A  Minimal skew completion: how much of the Kronecker gap does ONE skew pair close?")
m, n, B, N = 8, 6, 8, 30000


def build(coup, seed):
    r = np.random.default_rng(seed)
    M = np.zeros((m, n)); M[:min(m, n), :min(m, n)] = np.eye(min(m, n))
    Sig = np.zeros((m * n, m * n))
    for _ in range(N):
        V = r.normal(size=(B, n))
        U = coup * (V @ M.T) + np.sqrt(max(1e-12, 1 - coup ** 2)) * r.normal(size=(B, m))
        v = (U.T @ V).ravel()
        Sig += np.outer(v, v)
    return Sig / N


hdr = (f"{'coupling c':>11} {'||Sig||':>10} {'gap: KL-Kron':>13} {'+1 sym Kron':>12} "
       f"{'+1 SKEW pair':>13} {'+both':>10} {'skew closes':>12}")
print(hdr); print("-" * len(hdr))
store = {}
for c in [0.0, 0.3, 0.6, 0.9, 0.99]:
    Sig = build(c, seed=int(100 * c) + 5)
    Sa, Sb = flipflop(Sig, m, n)
    K0 = np.kron(Sa, Sb); K0 *= np.sum(Sig * K0) / np.sum(K0 * K0)
    R = Sig - K0
    Rev, Rod = split(R, m, n)
    Ksym, _, _ = best_kron(Rev, m, n, sym=True, rank=1)
    Kskw, skewpair, _ = best_kron(Rod, m, n, sym=False, rank=1)
    g0 = np.linalg.norm(R)
    print(f"{c:>11.2f} {np.linalg.norm(Sig):>10.3f} {g0:>13.5f} "
          f"{np.linalg.norm(R - Ksym):>12.5f} {np.linalg.norm(R - Kskw):>13.5f} "
          f"{np.linalg.norm(R - Ksym - Kskw):>10.5f} "
          f"{1 - np.linalg.norm(R - Kskw)**2/g0**2:>12.5f}")
    store[c] = (Sig, Sa, Sb, skewpair)

print()
print("Kronecker-rank spectrum of the residue, even vs odd sector (singular values of the")
print("Van Loan-Pitsianis rearrangement) -- how many terms each sector actually needs:")
Sig, Sa, Sb, _ = store[0.9]
K0 = np.kron(Sa, Sb); K0 *= np.sum(Sig * K0) / np.sum(K0 * K0)
R = Sig - K0
Rev, Rod = split(R, m, n)
_, _, sev = best_kron(Rev, m, n, True, 1)
_, _, sod = best_kron(Rod, m, n, False, 1)
print(f"  even sector top-8 sing. values: {np.array2string(sev[:8], precision=4)}")
print(f"  odd  sector top-8 sing. values: {np.array2string(sod[:8], precision=4)}")

print()
print("Update form check: (A (x) B) vec(N) = vec(A N B^T)  with row-major vec")
r = np.random.default_rng(2)
A = r.normal(size=(m, m)); A = A - A.T
Bm = r.normal(size=(n, n)); Bm = Bm - Bm.T
Nmat = r.normal(size=(m, n))
lhs = np.kron(A, Bm) @ Nmat.ravel()
rhs = (A @ Nmat @ Bm.T).ravel()
print(f"  ||kron(A,B)vec(N) - vec(A N B^T)||  = {np.linalg.norm(lhs-rhs):.3e}")
print(f"  A skew, B skew  =>  A N B^T is the skew sandwich; two GEMMs.")
print(f"  state cost: m(m-1)/2 + n(n-1)/2 = {m*(m-1)//2 + n*(n-1)//2}"
      f"   vs symmetric packing m(m+1)/2 + n(n+1)/2 = {m*(m+1)//2 + n*(n+1)//2}")

# ---------------------------------------------------------------- (B)
sep("T4.B  Wallach / Gindikin floor on beta2 by parameter shape")
print("nu_eff = n(1+b2)/(1-b2);  continuum of the Wallach set needs nu_eff > m-1")
print("   <=>   b2 > b2_min = (m-1-n)/(m-1+n).")
print("Below b2_min the left factor S_a is a SINGULAR Wishart on a boundary orbit of Sym+(m):")
print("its rank is nu_eff < m and the inverse root is supplied by the ridge, not the data.")
print()
hdr = (f"{'role':>26} {'m':>7} {'n':>7} {'b2_min (left S_a)':>19} {'b2_min (right S_b)':>20} "
       f"{'Tilde b2=0.9482 ok?':>21}")
print(hdr); print("-" * len(hdr))
cases = [("d=768 square (qkv/o/mlp-ish)", 768, 768), ("d=1024 square", 1024, 1024),
         ("d=1536 square", 1536, 1536), ("d=2048 square", 2048, 2048),
         ("GQA 4:1 K/V proj (out=d/4)", 512, 2048), ("GQA 4:1 K/V proj (in=d/4)", 2048, 512),
         ("MLP up 2048->5504", 5504, 2048), ("MLP down 5504->2048", 2048, 5504),
         ("MLP up 2048->8192", 8192, 2048),
         ("untied LM head 64k x 2048", 64000, 2048),
         ("embedding 64k x 2048", 64000, 2048),
         ("d=512 model, mlp 1536", 1536, 512)]
for name, m_, n_ in cases:
    b_left = max(0.0, (m_ - 1 - n_) / (m_ - 1 + n_))
    b_right = max(0.0, (n_ - 1 - m_) / (n_ - 1 + m_))
    ok = "yes" if 0.9482 > max(b_left, b_right) else "NO -- singular"
    print(f"{name:>26} {m_:>7} {n_:>7} {b_left:>19.6f} {b_right:>20.6f} {ok:>21}")
print()
print("Discrete Wallach ladder for Sym+(m) is {0, 1/2, ..., (m-1)/2} in the Riesz parameter s=nu/2;")
print("the warm start uses a SINGLE gradient, nu = min(m,n) exactly, which sits at a ladder point")
print("when min(m,n) <= m-1 -- i.e. always for m > n.  The +(||S_a||_F/sqrt m) I term in the warm")
print("start is precisely the move off the boundary orbit.")
print()
print("Effective dof at Tilde's tuned beta2 = 0.9482 (nu = n * 37.61):")
print(f"{'shape':>18} {'nu_eff':>12} {'m-1':>8} {'nu/(m-1)':>10} {'MP gamma':>10} {'kappa floor':>12}")
print("-" * 76)
for name, m_, n_ in cases:
    nu = n_ * (1 + 0.9482) / (1 - 0.9482)
    g = m_ / nu
    k = ((1 + np.sqrt(g)) / (1 - np.sqrt(g))) ** 2 if g < 1 else np.inf
    print(f"{str(m_)+'x'+str(n_):>18} {nu:>12.0f} {m_-1:>8} {nu/(m_-1):>10.2f} {g:>10.4f} {k:>12.3f}")

# ---------------------------------------------------------------- (C)
sep("T4.C  The scalar gauge c: exactly conserved without the ridge, physical with it")
m_, n_ = 24, 16
b2 = 0.9482


def okls(Sa, Sb, Gs, eps):
    hist = []
    for G in Gs:
        Pb = invsqrt(Sb); Pa = invsqrt(Sa)
        A = G @ Pb
        Sa = b2 * Sa + (1 - b2) / n_ * (A @ A.T)
        Sa = (Sa + Sa.T) / 2 + eps * np.eye(m_)
        Bm = Pa @ G
        Sb = b2 * Sb + (1 - b2) / m_ * (Bm.T @ Bm)
        Sb = (Sb + Sb.T) / 2 + eps * np.eye(n_)
        U = invsqrt(Sa) @ G @ invsqrt(Sb)
        hist.append((Sa.copy(), Sb.copy(), U.copy()))
    return hist


def invsqrt(S):
    w, V = np.linalg.eigh((S + S.T) / 2)
    return (V * np.maximum(w, 1e-300) ** -0.5) @ V.T


r = np.random.default_rng(4)
Gs = [r.normal(size=(m_, n_)) for _ in range(60)]
G0 = Gs[0]
nf = np.linalg.norm(G0) ** 2
Sa0 = np.sqrt(m_ / (n_ * nf)) * (G0 @ G0.T) + (np.linalg.norm(np.sqrt(m_/(n_*nf))*(G0@G0.T)) / np.sqrt(m_)) * np.eye(m_)
Sb0 = np.sqrt(n_ / (m_ * nf)) * (G0.T @ G0) + (np.linalg.norm(np.sqrt(n_/(m_*nf))*(G0.T@G0)) / np.sqrt(n_)) * np.eye(n_)
print(f"warm-start gauge check:  tr(S_a)/m = {np.trace(Sa0)/m_:.8f}   tr(S_b)/n = {np.trace(Sb0)/n_:.8f}"
      f"   ||G0||_F/sqrt(mn) = {np.linalg.norm(G0)/np.sqrt(m_*n_):.8f}")
print("(the m/n asymmetry in Tilde's warm-start normalisation IS the gauge fixing to the symmetric point)")
print()
print(f"{'eps':>10} {'c':>8} {'max_t ||U_t(c) - U_t(1)||_F / ||U_t(1)||_F':>44}")
print("-" * 66)
for eps in [0.0, 1e-9, 1e-6, 1e-3, 1e-1]:
    base = okls(Sa0.copy(), Sb0.copy(), Gs, eps)
    for c in [1e-2, 1.0, 1e2]:
        h = okls(c * Sa0.copy(), Sb0.copy() / c, Gs, eps)
        d = max(np.linalg.norm(a[2] - b[2]) / np.linalg.norm(b[2]) for a, b in zip(h, base))
        print(f"{eps:>10.0e} {c:>8.0e} {d:>44.6e}")
    print("-" * 66)
print("Read: at eps = 0 the gauge is an exact symmetry (identical updates, machine zero).")
print("Any eps > 0 makes the gauge a real, currently untuned, shape-dependent hyperparameter.")
