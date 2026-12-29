"""Float64 values quoted in reading-the-residual.tex that are not in REPAIR_TABLES.txt.
Written on 22 December 2026 from the paper's formulas. It runs no third-party kernel; the ten (a,b) pairs are the
published CANS coefficients (arXiv:2506.10935). Needs numpy and scipy, about a minute:  python float64_checks.py"""
import math, numpy as np
C=[(5.182503604966906,-5.178098480082684),(2.586120737395915,-.6479542005271643),(2.567364126726186,-.6454968804392178),(2.520560084348265,-.6393528082067044),(2.410759275435182,-.6248683598710716),(2.1883348130094173,-.5952022073798908),(1.8595760874873613,-.5504490972723968),(1.589020160467417,-.5126569802066718),(1.5051653981684994,-.5007377068751799),(1.5,-.5)]
def f(p,cs):
    for a,b in cs: p=p*(a+b*p)**2
    return p
p=np.logspace(-6,0,400001)/1.01;F=f(p,C)
for k in (1e2,1e4,1e6): print('floor kappa %g: 10 steps %.4g  11 steps %.4g'%(k,np.abs(np.log(F[p>=1/1.01/k])).max(),np.abs(np.log(f(p,C+[(1.5,-.5)])[p>=1/1.01/k])).max()))
print('S=I: 10 steps',abs(math.log(f(1/1.01,C))),'11',abs(math.log(f(1/1.01,C+[(1.5,-.5)]))))
print('max|dlogF/dlogp|',np.abs(np.gradient(np.log(F),np.log(p))).max())
pr=np.prod([a*a for a,b in C]);v=f(1/pr,C);print('prod a^2',pr,'F',v,'root rel err',1-math.sqrt(v));print('a+b',[round(a+b,5) for a,b in C])
def reach(cs,eps):
    q=np.logspace(-9,0,300001)/1.01;bad=np.where(np.abs(np.log(f(q,cs)))>2*eps)[0]
    return 0 if len(bad) and bad[-1]+1>=len(q) else 1/(1.01*q[bad[-1]+1])
for e in (.1,.01,.001,1e-4,5e-5): r=reach(C,e);print('eps',e,'CANS reach %.4g'%r,'classical steps needed',next((n for n in range(5,40) if reach([(1.5,-.5)]*n,e)>=r),None))
g=3*(1-.6)/(3-.6);print('gain at 3/5',g)
# spectral edges of the stationary one-sided EMA (free-convolution formula) against MP(nu_eff)
b=.9482;w=(1-b)*b**np.arange(2000);N=(1+b)/(1-b)
from scipy.optimize import minimize_scalar
for c in (.25,1,2,4):
    z=lambda g,W:1/g+np.sum(W/(1-c*W*g)); up=minimize_scalar(lambda g:z(g,w),bounds=(1e-6,1/(c*w[0])*(1-1e-9)),method='bounded',options=dict(xatol=1e-12)).fun
    lo=-minimize_scalar(lambda t:-(z(-math.exp(t),w)),bounds=(-15,15),method='bounded',options=dict(xatol=1e-12)).fun
    y=c/N;print('m/n',c,'exact edges %.4f %.4f kappa %.4f | MP %.4f %.4f kappa %.4f'%(lo,up,up/lo,(1-y**.5)**2,(1+y**.5)**2,((1+y**.5)/(1-y**.5))**2))
# parity figure, right panel: population value and Monte Carlo floor
m,n,B=12,10,8
def odd(S): S=S.reshape(m,n,m,n);P=(S-S.transpose(2,1,0,3))/2;return (P**2).sum()/(S**2).sum()
M=np.zeros((m,n));M[:10,:10]=np.eye(10)
def pop(c):  # exact covariance, Gaussian tokens: Wick
    Cuv=c*M;Suu=c*c*M@M.T+(1-c*c)*np.eye(m);Svv=np.eye(n)
    same=np.einsum('ij,kl->ikjl',Suu,Svv);cr=np.einsum('ik,jl->ikjl',Cuv,Cuv);sw=np.einsum('il,jk->ikjl',Cuv,Cuv)
    return (B*(same+cr+sw)+B*(B-1)*cr).reshape(m*n,m*n)
def mc(c,N,seed):
    r=np.random.default_rng(seed);S=np.zeros((m*n,m*n))
    for _ in range(N//2000):
        V=r.normal(size=(2000,B,n));U=c*(V@M.T)+math.sqrt(1-c*c)*r.normal(size=(2000,B,m));g=np.einsum('bti,btj->bij',U,V).reshape(2000,-1);S+=g.T@g
    return odd(S/N)
for c in (0,.2,.4,.6,.8,.9,.95,.99): print('c',c,'population odd fraction %.3e'%odd(pop(c)),'MC N=30000 %.3e'%mc(c,30000,7),'MC N=120000 %.3e'%mc(c,120000,8))

for c in (.2,.4,.6,.8,.9,.95,.99): assert abs(odd(pop(c))-441*c**4/(24+28*c**2+1336*c**4))<1e-13
print('closed form 441c^4/(24+28c^2+1336c^4) equals the population odd fraction')
# expectation of the odd part, by exact enumeration of a finite token law: E[Pi_- gg^T] = B(B-1)/2 Lambda^2 C
import itertools
r=np.random.default_rng(0);a,b,K=3,2,3;us=r.normal(size=(K,a));vs=r.normal(size=(K,b));pr=r.dirichlet(np.ones(K));Cm=np.einsum('k,ki,kj->ij',pr,us,vs)
lam=np.einsum('ik,jl->ikjl',Cm,Cm)-np.einsum('il,jk->ikjl',Cm,Cm)
for BB in (2,3):
    Sg=np.zeros((a*b,a*b))
    for s in itertools.product(range(K),repeat=BB):
        g=sum(np.kron(us[k],vs[k]) for k in s);Sg+=np.prod(pr[list(s)])*np.outer(g,g)
    X=Sg.reshape(a,b,a,b);od=(X-X.transpose(2,1,0,3))/2
    print('B',BB,'max |odd part - B(B-1)/2 Lambda^2 C|',np.abs(od-BB*(BB-1)/2*lam).max())
