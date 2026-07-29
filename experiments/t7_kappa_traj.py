import numpy as np
CANS=[(5.182503604966906,-5.178098480082684),(2.586120737395915,-0.6479542005271643),
 (2.567364126726186,-0.6454968804392178),(2.520560084348265,-0.6393528082067044),
 (2.410759275435182,-0.6248683598710716),(2.1883348130094173,-0.5952022073798908),
 (1.8595760874873613,-0.5504490972723968),(1.589020160467417,-0.5126569802066718),
 (1.5051653981684994,-0.5007377068751799),(1.5,-0.5)]
NS=[(1.5,-0.5)]*10
def traj(kappa,co,npts=4001):
    lam=np.logspace(-np.log10(kappa),0,npts); L=1.01*lam.max(); p=lam/L
    out=[(p.max(),p.min(),p.max()/p.min())]
    for (a,b) in co:
        p=p*(a+b*p)**2
        out.append((p.max(),p.min(),p.max()/p.min()))
    return out
print("="*104)
print("T7  Condition number of the P-variable ALONG the iteration.  kappa(P_k) is the factor")
print("    converting an absolute (FP16) rounding of P into a relative error on the worst")
print("    eigen-direction.  CANS is designed for large input kappa; fed a small one it")
print("    MANUFACTURES ill-conditioning in the middle of the run.")
print("="*104)
for co,name in ((CANS,"CANS-10"),(NS,"classic-10")):
    print(f"\n--- {name}:  kappa(P_k) for k = 0..10 ---")
    print(f"{'input kappa':>12} "+" ".join(f"{'k='+str(k):>11}" for k in range(11))+f" {'max over k':>12}")
    print("-"*(13+12*11+13))
    for kappa in [1.5,2,3,10,100,1e3,1e4,1e5,1e6]:
        t=traj(kappa,co)
        ks=[x[2] for x in t]
        print(f"{kappa:>12.3g} "+" ".join(f"{v:>11.4g}" for v in ks)+f" {max(ks):>12.4g}")
print()
print("="*104)
print("T7.2  Worst-case relative-error amplification of one FP16 rounding, = max_k kappa(P_k)")
print("      (an absolute perturbation of size u*||P||_2 becomes a relative perturbation")
print("       u*kappa(P_k) on the smallest eigen-direction of P_k)")
print("="*104)
print(f"{'input kappa':>12} {'CANS max kappa(P)':>20} {'classic max kappa(P)':>22} {'ratio':>10}")
print("-"*68)
for kappa in [1.5,2,3,5,10,30,100,1e3,1e4,1e5,1e6]:
    a=max(x[2] for x in traj(kappa,CANS)); b=max(x[2] for x in traj(kappa,NS))
    print(f"{kappa:>12.3g} {a:>20.4g} {b:>22.4g} {a/b:>10.4g}")
print()
print("Step-0 of CANS alone, applied to a well-conditioned input:")
for kappa in [1.5,2,3,10]:
    lam=np.logspace(-np.log10(kappa),0,4001); L=1.01; p=lam/L
    a,b=CANS[0]; p1=p*(a+b*p)**2
    print(f"  kappa_in={kappa:>6.3g}  ->  kappa(P_1)={p1.max()/p1.min():>12.4g}"
          f"   [p1 range {p1.min():.4e} .. {p1.max():.4e}]")
