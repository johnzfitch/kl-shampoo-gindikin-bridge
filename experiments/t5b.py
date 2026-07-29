import numpy as np
def ws(A):
    n=A.shape[0]; m=np.trace(A)/n; s2=max(0.,np.sum(A*A)/n-m*m)
    return m+np.sqrt(s2)*np.sqrt(n-1)
def minc(A):
    a=np.abs(A); d=np.maximum(a.sum(1),1e-300); return np.max((a@d)/d)
rng=np.random.default_rng(5)
m=256; n=256; b2=0.9482
# proper OKLS-like EMA with isotropic A_t
S=np.eye(m)
v=rng.normal(size=m); v/=np.linalg.norm(v)
print(f"{'step':>5} {'lam_max':>10} "+" ".join(f"{'pow'+str(k):>9}" for k in (1,2,3,5))+f" {'alg L/lam':>10}")
print("-"*74)
for t in range(15):
    A=rng.normal(size=(m,n))
    S=b2*S+(1-b2)/n*(A@A.T); S=(S+S.T)/2
    lm=np.linalg.eigvalsh(S).max()
    ests={}
    for kmax in (1,2,3,5):
        w=v.copy()
        for _ in range(kmax):
            w=S@w; w/=np.linalg.norm(w)
        ests[kmax]=float(w@S@w)
    # persist the 2-step vector as the warm start
    w=v.copy()
    for _ in range(2): w=S@w; w/=np.linalg.norm(w)
    v=w
    print(f"{t:>5} {lm:>10.6f} "+" ".join(f"{ests[k]/lm:>9.5f}" for k in (1,2,3,5))
          +f" {1.01*min(ws(S),minc(S))/lm:>10.3f}")
print()
print("columns pow_k are (k-step warm-started power estimate)/lam_max; alg L/lam is Tilde's bound.")
