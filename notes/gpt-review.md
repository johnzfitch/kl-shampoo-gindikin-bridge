Math Review Request

_Exported from chatgpt on 2026-07-29T00:51:05.520Z._

## User

Rohan-gindikin.zipZip ArchivePlease review the math on this

## Assistant

Mathematical verdict
There is a strong paper hiding inside this archive, but okls-bridge.md is not mathematically safe to circulate as written.
Three pieces survive:

The exact residual geometry of coupled Newton--Schulz is real and stronger than the note states.

The partial-transpose decomposition gives a genuine obstruction for symmetric-factor Kronecker covariance models.

The scalar gauge of Online KL Shampoo is exact when the ridge is absent.

Two central extrapolations fail:

There is no hard Wallach lower bound on β2\beta_2β2. Section 4 is false.

Changing the matrix-root exponent is not scalar gauge, and the Gindikin nonintegral-rank obstruction does not constrain ordinary SPD functional calculus. The second half of Section 5 is false.

The promised low-precision backward-stability theorem is also not yet proved. What you have is an exact, precision-independent a posteriori backward-error certificate. That is valuable, but it is not the same theorem. Mathematics remains annoyingly particular about nouns.
1. The strongest theorem in the archive
Let S∈Sym++(d)S\in\operatorname{Sym}_{++}(d)S∈Sym++(d), and consider exact-arithmetic iterates
Y0=SL,Z0=I,Pk=ZkYk,Qk=akI+bkPk,Y_0=\frac SL,\qquad Z_0=I,\qquad
P_k=Z_kY_k,\qquad Q_k=a_kI+b_kP_k,Y0=LS,Z0=I,Pk=ZkYk,Qk=akI+bkPk,
Yk+1=YkQk,Zk+1=QkZk.Y_{k+1}=Y_kQ_k,\qquad Z_{k+1}=Q_kZ_k.Yk+1=YkQk,Zk+1=QkZk.
Then the following is correct.
Exact invariant and scalar autonomy
For every kkk,
Yk=SLZk.Y_k=\frac SL Z_k.Yk=LSZk.
Indeed, Y0=(S/L)Z0Y_0=(S/L)Z_0Y0=(S/L)Z0, and all iterates are polynomials in SSS, hence commute. Therefore
Yk+1=YkQk=SLZkQk=SLQkZk=SLZk+1.Y_{k+1}
 =Y_kQ_k
 =\frac SL Z_kQ_k
 =\frac SL Q_kZ_k
 =\frac SL Z_{k+1}.Yk+1=YkQk=LSZkQk=LSQkZk=LSZk+1.
Writing
Wk=ZkL,W_k=\frac{Z_k}{\sqrt L},Wk=LZk,
gives
Pk=WkSWk.P_k=W_kSW_k.Pk=WkSWk.
Furthermore,
Pk+1=Zk+1Yk+1=QkPkQk=PkQk2,P_{k+1}
 =Z_{k+1}Y_{k+1}
 =Q_kP_kQ_k
 =P_kQ_k^2,Pk+1=Zk+1Yk+1=QkPkQk=PkQk2,
so every eigenvalue evolves by
pk+1=fk(pk),fk(p)=p(ak+bkp)2.p_{k+1}=f_k(p_k),
\qquad
f_k(p)=p(a_k+b_kp)^2.pk+1=fk(pk),fk(p)=p(ak+bkp)2.
That part should remain almost unchanged.
The universal Thompson certificate
There is a cleaner theorem that does not require Newton--Schulz at all.

Theorem. Let S,W∈Sym++(d)S,W\in\operatorname{Sym}_{++}(d)S,W∈Sym++(d), and define
η(W;S)=∥log(WSW)∥op.\eta(W;S)=\bigl\|\log(WSW)\bigr\|_{\mathrm{op}}.η(W;S)=log(WSW)op.
Then WWW is the exact inverse square root of
S~=W-2,\widetilde S=W^{-2},S=W-2,
and
dT(S,S~)=η(W;S).d_T(S,\widetilde S)=\eta(W;S).dT(S,S)=η(W;S).
Moreover,
dT (W,S-1/2)≤12η(W;S).d_T\!\left(W,S^{-1/2}\right)
\leq \frac12\eta(W;S).dT(W,S-1/2)≤21η(W;S).
Equality holds when WWW commutes with SSS.

The backward identity follows immediately from congruence invariance:
dT(S,W-2)=dT(WSW,I)=∥log(WSW)∥op.d_T(S,W^{-2})
 =d_T(WSW,I)
 =\|\log(WSW)\|_{\mathrm{op}}.dT(S,W-2)=dT(WSW,I)=∥log(WSW)∥op.
For the forward inequality, write η=dT(S,W-2)\eta=d_T(S,W^{-2})η=dT(S,W-2). Then
e-ηS⪯W-2⪯eηS.e^{-\eta}S\preceq W^{-2}\preceq e^\eta S.e-ηS⪯W-2⪯eηS.
After inversion,
e-ηS-1⪯W2⪯eηS-1.e^{-\eta}S^{-1}\preceq W^2\preceq e^\eta S^{-1}.e-ηS-1⪯W2⪯eηS-1.
The operator monotonicity of the square root gives
e-η/2S-1/2⪯W⪯eη/2S-1/2,e^{-\eta/2}S^{-1/2}
 \preceq W
 \preceq e^{\eta/2}S^{-1/2},e-η/2S-1/2⪯W⪯eη/2S-1/2,
which is exactly the claimed factor 1/21/21/2.
For the exact coupled iterates, WkW_kWk commutes with SSS, so the inequality becomes the equality stated in the note:
dT(Wk,S-1/2)=12∥logPk∥op.d_T(W_k,S^{-1/2})
 =\frac12\|\log P_k\|_{\mathrm{op}}.dT(Wk,S-1/2)=21∥logPk∥op.
This is the right universal extension. The inverse-square-root map is globally 1/21/21/2-Lipschitz in the Thompson metric. The iteration itself is not globally a contraction with constant 1/21/21/2.
For classical Newton--Schulz,
f(p)=p(3-p)24,f(p)=\frac{p(3-p)^2}{4},f(p)=4p(3-p)2,
and its logarithmic derivative is
dlogf(p)dlogp=3(1-p)3-p.\frac{d\log f(p)}{d\log p}
 =\frac{3(1-p)}{3-p}.dlogpdlogf(p)=3-p3(1-p).
On 0<p≤10<p\leq10<p≤1, this approaches 111 as p↓0p\downarrow0p↓0. It is at most 1/21/21/2 only after p≥3/5p\geq3/5p≥3/5. Thus:

the factor 1/21/21/2 in the forward/backward comparison is exact;

a global Newton--Schulz contraction constant 1/21/21/2 is false;

an eventual 1/21/21/2-contraction statement after the spectrum enters [3/5,1][3/5,1][3/5,1] is correct for the classical scalar map.

That distinction should be made brutally explicit.
2. What is and is not a backward-stability theorem
The certificate
dT(S,W-2)=∥log(WSW)∥opd_T(S,W^{-2})=\|\log(WSW)\|_{\mathrm{op}}dT(S,W-2)=∥log(WSW)∥op
is precision-independent and remains true for any computed SPD output WWW. That is excellent.
But backward stability requires an estimate such as
∥log(W^SW^)∥op≤C(d,k) u+O(u2),\|\log(\widehat W S\widehat W)\|_{\mathrm{op}}
 \leq C(d,k)\,u+O(u^2),∥log(WSW)∥op≤C(d,k)u+O(u2),
or preferably a modest dimension-independent variant. The archive never proves such a bound.
In finite precision:

Y^k=(S/L)Z^k\widehat Y_k=(S/L)\widehat Z_kYk=(S/L)Zk no longer holds exactly;

Y^k,Z^k,S\widehat Y_k,\widehat Z_k,SYk,Zk,S need not commute;

the computed P^k\widehat P_kPk need not equal W^kSW^k\widehat W_kS\widehat W_kWkSWk;

separate FP16 input roundings enter each GEMM;

final symmetrization creates another discrepancy;

positivity of the final symmetric WWW must be checked, not assumed.

The actual optimized implementation also does not form P10P_{10}P10. It forms P9P_9P9, performs the final ZZZ-only update, rescales and symmetrizes the returned WWW. Thus the claim in E1 that "P10P_{10}P10 is already formed" and the Thompson monitor is free is false. Tilde Research
The theorem should therefore be advertised as:

Exact Thompson backward-error representation and a posteriori certificate for inverse square roots.

It should not yet be advertised as:

Low-precision backward stability of Scaled CANS.

A rigorous low-precision theorem must track at least the invariant defect
Dk=Y^k-SLZ^k,D_k=\widehat Y_k-\frac SL\widehat Z_k,Dk=Yk-LSZk,
the commutator defect
Ck=[Z^k,S],C_k=[\widehat Z_k,S],Ck=[Zk,S],
the skew defect of P^k\widehat P_kPk, and the local mixed-precision GEMM errors. Alternatively, the paper can remain a posteriori and directly evaluate or bound the final residual
R=W^SW^.R=\widehat W S\widehat W.R=WSW.
A useful certified surrogate is: if
δ=∥I-R∥op<1,\delta=\|I-R\|_{\mathrm{op}}<1,δ=∥I-R∥op<1,
then
∥logR∥op≤-log(1-δ).\|\log R\|_{\mathrm{op}}
 \leq -\log(1-\delta).∥logR∥op≤-log(1-δ).
The Frobenius norm supplies the sufficient bound δ≤∥I-R∥F\delta\leq\|I-R\|_Fδ≤∥I-R∥F, although forming RRR is not free.
Also replace the notation ∥logP∥∞\|\log P\|_\infty∥logP∥∞ by either
∥logP∥op\|\log P\|_{\mathrm{op}}∥logP∥op
or
maxi∣logλi(P)∣.\max_i|\log\lambda_i(P)|.imax∣logλi(P)∣.
Otherwise readers may interpret ∥⋅∥∞\|\cdot\|_\infty∥⋅∥∞ as the matrix maximum-row-sum norm.
3. The CANS criticism needs substantial repair
The note says the Tilde post applies the zero-Fréchet-derivative argument to the CANS stages. That is not a fair reading. The post makes the zero-derivative statement in its classical coupled Newton--Schulz subsection, then introduces CANS separately as a nonstationary sequence whose composed polynomial is optimized for a fixed iteration budget. Tilde Research+1
Per-stage fixedness is not required for a Chebyshev-type nonstationary composition. Judging CANS by whether every intermediate map fixes 111 is rather like rejecting a Runge--Kutta stage because it does not individually solve the differential equation.
There are also several concrete mathematical errors.
Fixed-point condition
For the PPP-map,
f(1)=(a+b)2.f(1)=(a+b)^2.f(1)=(a+b)2.
Thus P=IP=IP=I is fixed iff
a+b=±1.a+b=\pm1.a+b=±1.
The positive inverse-root branch requires a+b=1a+b=1a+b=1, but the statement as written omits the negative branch.
Zero derivative at p=1p=1p=1 separately requires
f'(1)=(a+b)(a+3b)=0.f'(1)=(a+b)(a+3b)=0.f'(1)=(a+b)(a+3b)=0.
Classical Newton--Schulz satisfies both a+b=1a+b=1a+b=1 and a+3b=0a+3b=0a+3b=0. Step 9 does so exactly. Step 8 does so only approximately.
The stated factor range omits step 0
The note claims that steps 000 through 777 move III by a factor in [1.16,3.76][1.16,3.76][1.16,3.76]. But for step 0,
a0+b0≈0.0044051,a_0+b_0\approx0.0044051,a0+b0≈0.0044051,
hence
f0(1)≈1.94×10-5.f_0(1)\approx1.94\times10^{-5}.f0(1)≈1.94×10-5.
The interval [1.16,3.76][1.16,3.76][1.16,3.76] covers steps 111 through 777, not steps 000 through 777.
Lack of stagewise fixedness does not imply lack of composite correction
Using the published coefficients, my dense scalar recomputation on the actual normalized interval
p0∈[10-6,1/1.01]p_0\in[10^{-6},1/1.01]p0∈[10-6,1/1.01]
found the largest sampled value of
∣dlogF(p0)dlogp0∣,F=f9∘⋯∘f0,\left|\frac{d\log F(p_0)}{d\log p_0}\right|,
\qquad
F=f_9\circ\cdots\circ f_0,dlogp0dlogF(p0),F=f9∘⋯∘f0,
to be approximately 0.17040.17040.1704. That is numerical evidence, not a certified supremum, but it already shows that the rhetoric "self-correction is switched off for the first eight steps" does not describe the full composition.
The propagation formula is scalar and infinitesimal
The formula
Λk=∏j≥kaj+3bjpjaj+bjpj\Lambda_k
 =
\prod_{j\geq k}
 \frac{a_j+3b_jp_j}{a_j+b_jp_j}Λk=j≥k∏aj+bjpjaj+3bjpj
is the derivative of the scalar log-orbit. It is correct for an infinitesimal perturbation of one commuting eigenvalue.
It is not an exact gain for:

finite perturbations;

arbitrary matrix perturbations;

off-diagonal eigenspace modes;

errors injected separately into YYY, ZZZ, and PPP;

final Thompson error after invariant drift.

For
F(P)=P(aI+bP)2=a2P+2abP2+b2P3,F(P)=P(aI+bP)^2
     =a^2P+2abP^2+b^2P^3,F(P)=P(aI+bP)2=a2P+2abP2+b2P3,
the full Fréchet derivative is
DFP[E]=a2E+2ab(PE+EP)+b2(P2E+PEP+EP2).DF_P[E]
 =
a^2E
 +2ab(PE+EP)
 +b^2(P^2E+PEP+EP^2).DFP[E]=a2E+2ab(PE+EP)+b2(P2E+PEP+EP2).
If P=diag(pi)P=\operatorname{diag}(p_i)P=diag(pi), the (i,j)(i,j)(i,j)-mode is multiplied by
a2+2ab(pi+pj)+b2(pi2+pipj+pj2).a^2
+2ab(p_i+p_j)
+b^2(p_i^2+p_ip_j+p_j^2).a2+2ab(pi+pj)+b2(pi2+pipj+pj2).
The archive's scalar multiplier is only the i=ji=ji=j specialization after converting to relative log coordinates.
The archive's own T6.4 already demonstrates the failure of the claimed exact matrix propagation law. For steps 111 through 666, the scalar prediction is approximately 0.610.610.61, while the measured Δ/u\Delta/uΔ/u ranges from 1.341.341.34 to 11.5211.5211.52. That is not a small discrepancy. The experiment is actually evidence that the scalar formula is insufficient.
Moreover, T6.4 does not simulate FP16 GEMM rounding. It adds a random symmetric perturbation with prescribed Frobenius norm to PPP. Actual Scaled CANS has quantized FP16 operands, FP32 accumulation, structured multiplication errors, possible cancellation, and separate errors in YYY and ZZZ.
"Reach" is only the derivative at zero
The quantity
A=∏kak2=9,317,915.918…A=\prod_k a_k^2=9{,}317{,}915.918\ldotsA=k∏ak2=9,317,915.918…
is
F'(0),F'(0),F'(0),
the small-ppp amplification of the composite. It is not an exact reachable condition number.
For example, at
p0=A-1,p_0=A^{-1},p0=A-1,
direct evaluation gives
F(p0)≈0.635674,F(p_0)\approx0.635674,F(p0)≈0.635674,
which corresponds to roughly 20%20\%20% relative inverse-root error. That is hardly "reached" in any ordinary accuracy sense.
The exact reach for tolerance ε\varepsilonε should be defined by
κmax(ε)=sup{κ:supp∈[1/(1.01κ), 1/1.01]∣logF(p)∣≤2ε}.\kappa_{\max}(\varepsilon)
 =
\sup\left\{
\kappa:
\sup_{p\in[1/(1.01\kappa),\,1/1.01]}
|\log F(p)|
\leq 2\varepsilon
\right\}.κmax(ε)=sup{κ:p∈[1/(1.01κ),1/1.01]sup∣logF(p)∣≤2ε}.
Likewise, "equivalent classical steps" should compare the two schemes at the same interval and tolerance, not equate their derivatives at zero.
The reported output error uses the wrong formula
For an exact commuting iterate,
P=WSW.P=WSW.P=WSW.
In an eigen-direction,
wcomputedwexact=p.\frac{w_{\mathrm{computed}}}{w_{\mathrm{exact}}}
 =\sqrt p.wexactwcomputed=p.
Thus the relative output error is
∣p-1∣,|\sqrt p-1|,∣p-1∣,
not
∣p-1/2-1∣.|p^{-1/2}-1|.∣p-1/2-1∣.
Near p=1p=1p=1 the numerical difference is tiny, so the tables are not materially altered, but the formula should be corrected.
The internal-conditioning plateau is not "exact"
t7_kappa_traj.py uses a 4,001-point logarithmic grid. Consequently, 3.047×1043.047\times10^43.047×104 is a sampled maximum, not an exact extremum.
Also, because k=0k=0k=0 is included,
maxkκ(Pk)≥κ(P0)=κ(S).\max_k\kappa(P_k)\geq\kappa(P_0)=\kappa(S).kmaxκ(Pk)≥κ(P0)=κ(S).
Above the sampled plateau, CANS is therefore equal to classical at the initial stage, not "strictly better" in the stated max-over-kkk sense.
Finally, κ(Pk)\kappa(P_k)κ(Pk) is not by itself the FP16 amplification factor. It converts a chosen normwise absolute perturbation into a worst relative small-eigenvalue perturbation. The actual GEMM error also depends on ∥Yk∥\|Y_k\|∥Yk∥, ∥Zk∥\|Z_k\|∥Zk∥, entrywise cancellation, scaling, dimension, and operand quantization.
One extra classical step remains a good experiment
The extra (3/2,-1/2)(3/2,-1/2)(3/2,-1/2) step is a sensible and cheap ablation. The exact scalar recurrence for e=P-Ie=P-Ie=P-I is
e'=-34e2+14e3.e'=-\frac34e^2+\frac14e^3.e'=-43e2+41e3.
So the four-order improvement is credible in exact arithmetic.
What does not follow is that a 3×10-53\times10^{-5}3×10-5 error accumulates coherently over 12,500 optimizer steps. The approximation is deterministic and appears one-sided over the design interval, but the matrices, eigenspaces, normalizers, momentum, and gradients all change. Call it a per-call approximation bias, not an accumulated training bias until training evidence supports that language.
4. The MP/ESS operating-point model is heuristic, not exact
The effective sample count
Neff=1∑twt2=1+β21-β2N_{\mathrm{eff}}
 =\frac{1}{\sum_t w_t^2}
 =\frac{1+\beta_2}{1-\beta_2}Neff=∑twt21=1-β21+β2
for normalized geometric weights is correct. Multiplication by nnn gives the usual Satterthwaite moment-matched degrees of freedom.
But a geometrically weighted sum of Wisharts is not itself a Wishart with fractional degrees of freedom. If
S=∑twtAtAt⊤S=\sum_t w_t A_tA_t^\topS=t∑wtAtAt⊤
with independent Gaussian At∈Rm×nA_t\in\mathbb R^{m\times n}At∈Rm×n, its Laplace transform has the form
∏tdet(I+2wtΘ)-n/2,\prod_t\det(I+2w_t\Theta)^{-n/2},t∏det(I+2wtΘ)-n/2,
not
det(I+2Θ)-νeff/2.\det(I+2\Theta)^{-\nu_{\mathrm{eff}}/2}.det(I+2Θ)-νeff/2.
The full weight distribution matters. ESS matches moments; it does not determine the spectral edge.
Consequently:

the Marchenko--Pastur formula is a useful approximation in the tested isotropic regime;

it is not an exact spectral law;

it is not a hard condition-number floor;

population anisotropy and finite-sample noise do not combine by simply taking a maximum;

condition number alone need not determine CANS cost for a folded nonmonotone schedule.

The simulations support "the ESS-based MP approximation is reasonably accurate in these cases." They do not support the equalities in lines 157--183.
Neither κ(Pk)\kappa(P_k)κ(Pk) nor ∥logPk∥op\|\log P_k\|_{\mathrm{op}}∥logPk∥op is free merely because PkP_kPk has been formed. Both require extremal eigenvalue information or certified bounds. Gershgorin requires entire absolute row sums, not merely "extreme entries," and its lower bound is frequently negative even when the matrix is SPD.
5. The normalizer replacement is not certified
Power iteration and a Rayleigh quotient produce a lower estimate of λmax\lambda_{\max}λmax. Multiplying an observed ratio by 1.051.051.05 does not turn that estimate into a valid upper bound.
The official implementation deliberately uses a strict algebraic upper bound before multiplying by 1.011.011.01. Tilde Research
That safeguard is particularly important here because the first CANS polynomial has a zero near
p=-a0/b0≈1.00085.p=-a_0/b_0\approx1.00085.p=-a0/b0≈1.00085.
A sufficiently underestimated LLL can move the top eigenvalue close to or past that zero. "Staleness is safe" therefore requires an actual matrix-drift or residual bound. It is not a consequence of a few observed power-iteration ratios.
Keep the strict upper bound unless the replacement is accompanied by a certified enclosure, for example a rigorous Lanczos or residual-plus-gap bound.
6. The partial-transpose result is genuinely strong
The clean representation-theoretic statement is
S2(V⊗W)≅(S2V⊗S2W)⊕(Λ2V⊗Λ2W).S^2(V\otimes W)
 \cong
\bigl(S^2V\otimes S^2W\bigr)
\oplus
\bigl(\Lambda^2V\otimes\Lambda^2W\bigr).S2(V⊗W)≅(S2V⊗S2W)⊕(Λ2V⊗Λ2W).
After choosing Euclidean structures, this becomes
Sym(mn)=(Symm⊗Symn)⊕(Skewm⊗Skewn).\operatorname{Sym}(mn)
 =
(\operatorname{Sym}_m\otimes\operatorname{Sym}_n)
\oplus
(\operatorname{Skew}_m\otimes\operatorname{Skew}_n).Sym(mn)=(Symm⊗Symn)⊕(Skewm⊗Skewn).
These are the +1+1+1 and -1-1-1 eigenspaces of partial transpose, and they are Frobenius-orthogonal.
Therefore, for the even linear subspace
E=Symm⊗Symn,\mathcal E
 =\operatorname{Sym}_m\otimes\operatorname{Sym}_n,E=Symm⊗Symn,
one has the exact Frobenius theorem
infK∈E∥Σ-K∥F=∥Π-Σ∥F,\inf_{K\in\mathcal E}\|\Sigma-K\|_F
 =\|\Pi_-\Sigma\|_F,K∈Einf∥Σ-K∥F=∥Π-Σ∥F,
with minimizer K=Π+ΣK=\Pi_+\SigmaK=Π+Σ. If one further requires K≻0K\succ0K≻0 or bounded Kronecker rank, the right-hand side remains a lower bound.
This is worth publishing.
Several surrounding statements nevertheless need correction.
Only symmetric-factor Kronecker products are even
The summary says "every Kronecker product is T1T_1T1-fixed." That is false.
The correct statement is:
A⊗B∈Ewhen A,B are symmetric.A\otimes B\in\mathcal E
\quad\text{when }A,B\text{ are symmetric}.A⊗B∈Ewhen A,B are symmetric.
If A,BA,BA,B are skew, then A⊗BA\otimes BA⊗B is in the odd sector.
Quantitative obstruction is Frobenius-specific
A nonzero odd part rules out exact equality with an even covariance model under any strict divergence. But
∥Π-Σ∥F\|\Pi_-\Sigma\|_F∥Π-Σ∥F
is a quantitative lower bound specifically for Frobenius approximation.
The claimed 31.2%31.2\%31.2% "of the KL-Kronecker gap" is not established. The script:

computes flip-flop factors associated with the KL or matrix-normal objective;

rescales their Kronecker product for Frobenius fit;

reports a Frobenius residual.

That is neither the KL gap nor necessarily the best rank-one Frobenius Kronecker gap. Choose one objective and solve/report that objective consistently.
The wedge formula is missing a factor 1/21/21/2
With
u∧u'=uu'⊤-u'u⊤,u\wedge u'=uu'^\top-u'u^\top,u∧u'=uu'⊤-u'u⊤,
the correct formula is
Π-(gg⊤)=12∑t<s(ut∧us)⊗(vt∧vs),\Pi_-(gg^\top)
 =
\frac12
\sum_{t<s}
(u_t\wedge u_s)\otimes(v_t\wedge v_s),Π-(gg⊤)=21t<s∑(ut∧us)⊗(vt∧vs),
up to the ordering convention in vec. The script includes the factor 1/21/21/2; the manuscript and final summary omit it.
IID and zero mean are insufficient
The odd expectation does not vanish merely because tokens are iid and centered.
Let
C=E[uv⊤].C=\mathbb E[uv^\top].C=E[uv⊤].
For two independent token indices, the expected wedge contribution is governed by the 2×22\times22×2 minors
CikCjℓ-CiℓCjk,C_{ik}C_{j\ell}-C_{i\ell}C_{jk},CikCjℓ-CiℓCjk,
that is, by Λ2C\Lambda^2CΛ2C. It vanishes iff
rankC≤1.\operatorname{rank}C\leq1.rankC≤1.
In particular it vanishes when uuu and vvv are independent and centered, since then C=0C=0C=0. It need not vanish when uuu and vvv are dependent. The manuscript's own coupled iid generator is an example.
Vector shape removes only this obstruction
For n=1n=1n=1, the odd sector vanishes. It does not follow that per-coordinate methods "lose nothing." They can still miss ordinary off-diagonal covariance inside the even sector. The correct sentence is:

This particular partial-transpose obstruction vanishes for vector-shaped parameters.

A sum of even Kronecker terms can acquire odd inverse terms
Partial transpose is not an algebra automorphism. Hence evenness is not generally preserved by inversion or inverse square root.
For example, let
K=I+t(A⊗B+C⊗D),K=I+t(A\otimes B+C\otimes D),K=I+t(A⊗B+C⊗D),
with A,B,C,DA,B,C,DA,B,C,D symmetric. At order t2t^2t2, K-1K^{-1}K-1 contains the odd term
t22[A,C]⊗[B,D].\frac{t^2}{2}[A,C]\otimes[B,D].2t2[A,C]⊗[B,D].
Thus the covariance approximation KKK remains even, but its inverse or inverse square root can contain odd components. The strongest "blindness" theorem applies to a single symmetric-factor Kronecker product and to the covariance model itself. It does not automatically apply to every nonlinear preconditioner built from an arbitrary sum of Kronecker terms.
The skew sandwich is not an infinitesimal rotation
For skew AAA and BBB, A⊗BA\otimes BA⊗B is symmetric and generally indefinite. It is not a Lie-algebra generator.
The infinitesimal O(m)×O(n)O(m)\times O(n)O(m)×O(n) action on matrices is
N⟼AN+NB⊤,N\longmapsto A N+N B^\top,N⟼AN+NB⊤,
corresponding to
A⊗I+I⊗B.A\otimes I+I\otimes B.A⊗I+I⊗B.
The sandwich
N⟼ANB⊤N\longmapsto ANB^\topN⟼ANB⊤
is bilinear in the two infinitesimal rotations. It is a second-order cross term, not itself an infinitesimal rotation.
Also, one decomposable tensor A⊗BA\otimes BA⊗B is not a general completion of the odd sector. A general odd tensor may require as many as
min{(m2),(n2)}\min\left\{\binom m2,\binom n2\right\}min{(2m),(2n)}
terms, according to the rank of its rearrangement between skew bases.
Any such correction must also preserve positivity. A sufficient condition for adding an odd correction HHH to an SPD operator K0K_0K0 is
∥K0-1/2HK0-1/2∥op<1.\left\|K_0^{-1/2}HK_0^{-1/2}\right\|_{\mathrm{op}}<1.K0-1/2HK0-1/2op<1.
None of this is addressed in E8.
The Jordan/Iwasawa/cohomology discussion should be replaced by the exact Cauchy decomposition and its Z/2\mathbb Z/2Z/2-grading. After choosing metrics,
Λ2V≃so(V),\Lambda^2V\simeq\mathfrak{so}(V),Λ2V≃so(V),
so the odd sector is a tensor product of infinitesimal-rotation spaces as a representation. Its individual elements are still symmetric operators, not derivations or compact generators. No chain complex or cocycle map is defined in the current note, so the coboundary/cocycle equivalence is metaphor, not mathematics.
7. The Wallach β2\beta_2β2 floor is false
This is the most serious error.
Ignoring the ridge, a finite EMA can be written as
ST=∑t=1TwtAtAt⊤=A~A~⊤,S_T
 =
\sum_{t=1}^T w_tA_tA_t^\top
 =
\widetilde A\widetilde A^\top,ST=t=1∑TwtAtAt⊤=AA⊤,
where
A~=[w1A1⋯wTAT].\widetilde A
 =
\begin{bmatrix}
\sqrt{w_1}A_1&\cdots&\sqrt{w_T}A_T
\end{bmatrix}.A=[w1A1⋯wTAT].
For positive weights and generic continuously distributed At∈Rm×nA_t\in\mathbb R^{m\times n}At∈Rm×n,
rankST=min(m,nT)\operatorname{rank}S_T=\min(m,nT)rankST=min(m,nT)
almost surely. This rank is independent of the Satterthwaite ESS. Once nT≥mnT\geq mnT≥m, the matrix is generically full rank for every β2>0\beta_2>0β2>0.
A concrete counterexample is enough to end the proposed theorem:
m=4,n=1,β2=0.1,T=4.m=4,\qquad n=1,\qquad \beta_2=0.1,\qquad T=4.m=4,n=1,β2=0.1,T=4.
The asymptotic ESS is
νeff=1+β21-β2≈1.222<3=m-1,\nu_{\mathrm{eff}}
 =\frac{1+\beta_2}{1-\beta_2}
 \approx1.222<3=m-1,νeff=1-β21+β2≈1.222<3=m-1,
so the note predicts singularity. But four generic positively weighted vectors in R4\mathbb R^4R4 span R4\mathbb R^4R4, and S4S_4S4 is positive definite almost surely.
With an explicit ridge or SPD warm start, the factor is positive definite immediately.
The Wallach set classifies positivity of a particular Riesz or determinant-power family. The geometrically weighted EMA is a convolution of differently scaled integer-degree Wisharts. It is already a positive probability law. Replacing it by a single fractional-degree Wishart using ESS is a moment-matching approximation, not an identity.
The one valid conclusion is:

Below the proposed threshold, the single-Wishart ESS surrogate cannot be an exact Riesz/Wishart representation.

It does not follow that:

the actual EMA is singular;

its rank equals νeff\nu_{\mathrm{eff}}νeff;

the inverse root is supplied only by ϵ\epsilonϵ;

the warm start is escaping a Wallach boundary orbit;

the Moore--Penrose inverse is the correct optimizer object;

β2\beta_2β2 has a hard per-leg floor.

Delete Section 4, the β2min\beta_2^{\min}β2min table, the coincidence with β12\beta_1^2β12, and E7. A generalized weighted-covariance spectral analysis may replace it, but it must depend on the full geometric weight law, not only ESS.
8. The gauge theorem is correct; the exponent theorem is not
For ϵ=0\epsilon=0ϵ=0, the transformation
(Sa,Sb)⟼(cSa,c-1Sb)(S_a,S_b)\longmapsto(cS_a,c^{-1}S_b)(Sa,Sb)⟼(cSa,c-1Sb)
leaves
Sb⊗SaS_b\otimes S_aSb⊗Sa
unchanged. It also sends
Sa-1/2⟼c-1/2Sa-1/2,Sb-1/2⟼c1/2Sb-1/2,S_a^{-1/2}\longmapsto c^{-1/2}S_a^{-1/2},
\qquad
S_b^{-1/2}\longmapsto c^{1/2}S_b^{-1/2},Sa-1/2⟼c-1/2Sa-1/2,Sb-1/2⟼c1/2Sb-1/2,
so
Sa-1/2NSb-1/2S_a^{-1/2}NS_b^{-1/2}Sa-1/2NSb-1/2
is invariant. The online EMA equations are equivariant under the same transformation. The trace-balanced warm start is therefore a genuine gauge choice, and the ridge breaks the symmetry.
Keep lines 381--410. They are good.
Changing the exponent is not gauge.
Take
Sa=diag(1,16),Sb=I.S_a=\operatorname{diag}(1,16),
\qquad
S_b=I.Sa=diag(1,16),Sb=I.
Then
Sa-1/4=diag(1,1/2),S_a^{-1/4}
 =\operatorname{diag}(1,1/2),Sa-1/4=diag(1,1/2),
whereas
Sa-1/2=diag(1,1/4).S_a^{-1/2}
 =\operatorname{diag}(1,1/4).Sa-1/2=diag(1,1/4).
No scalar ccc turns one into the other. Gauge changes an overall factor; exponent changes eigenvalue ratios. These are different degrees of freedom.
Nor does a real exponent represent a "fractional number of Kronecker legs." For every SPD SSS, the power
S-αS^{-\alpha}S-α
is well-defined for every real α\alphaα by spectral functional calculus. No polynomial determinant carrier is required.
The bundled Gindikin manuscript is exceptionally careful about this. Its theorem is titled "Compatibility forces nonnegative integral rank" and is explicitly limited to normalization-compatible finite-dimensional reductive prehomogeneous polynomial determinant carriers. The following paragraph says that the theorem denies such a determinant carrier, not the analytic function, and does not say that noninteger rank is meaningless.
The bridge discards all of those scope restrictions and then interprets an optimizer exponent as formal rank. No map establishing that identification is supplied.
Likewise, the bounded fractional-rank positivity band in the Gindikin paper concerns a formal Jack--Riesz pairing. It does not imply a two-sided numerical-stability window for matrix-root exponents.
Delete lines 412--436. At most, retain one clearly labeled speculative analogy.
9. The rigorous cone bridge that should replace it
There is already a clean cone-theoretic bridge, without forcing Wallach theory into a job it did not apply for.
For centered Gaussians with covariance matrices Σ,K∈Sym++(mn)\Sigma,K\in\operatorname{Sym}_{++}(mn)Σ,K∈Sym++(mn),
2DKL(N(0,Σ) ∥ N(0,K))=tr(K-1Σ)-logdet(K-1Σ)-mn.2D_{\mathrm{KL}}
 \bigl(\mathcal N(0,\Sigma)\,\|\,\mathcal N(0,K)\bigr)
 =
\operatorname{tr}(K^{-1}\Sigma)
 -\log\det(K^{-1}\Sigma)
 -mn.2DKL(N(0,Σ)∥N(0,K))=tr(K-1Σ)-logdet(K-1Σ)-mn.
This is the log-determinant or Burg divergence on the SPD cone. It is invariant under simultaneous congruence
(Σ,K)⟼(GΣG⊤,GKG⊤).(\Sigma,K)\longmapsto
(G\Sigma G^\top,GKG^\top).(Σ,K)⟼(GΣG⊤,GKG⊤).
For a Kronecker factorization
K=Sb⊗Sa,K=S_b\otimes S_a,K=Sb⊗Sa,
the factor map has the central kernel
(Sa,Sb)∼(cSa,c-1Sb).(S_a,S_b)\sim(cS_a,c^{-1}S_b).(Sa,Sb)∼(cSa,c-1Sb).
That explains the scalar gauge exactly.
Together with the Thompson theorem,
dT(S,W-2)=∥log(WSW)∥op,dT(W,S-1/2)≤12dT(S,W-2),d_T(S,W^{-2})
 =\|\log(WSW)\|_{\mathrm{op}},
\qquad
d_T(W,S^{-1/2})
 \leq\frac12d_T(S,W^{-2}),dT(S,W-2)=∥log(WSW)∥op,dT(W,S-1/2)≤21dT(S,W-2),
this gives a coherent symmetric-cone narrative:

KL supplies the invariant covariance objective;

the central quotient supplies factor scale invariance;

Thompson geometry supplies an exact inverse-root certificate;

the Cauchy decomposition supplies the Kronecker expressivity obstruction.

That is already a serious bridge. It does not require the false β2\beta_2β2 floor, fractional-leg language, or undefined cohomology.
10. Disposition of the proposed experiments
E1: Keep, but compute or bound the residual from the returned WWW. It is not free, and internal P9P_9P9 is not the final residual.
E2: Keep condition-number logging as an empirical diagnostic. Remove "MP lower bound," "equal to true anisotropy," and "nearly free."
E3: Keep the extra-classical-step ablation. Describe it as testing whether inverse-root approximation accuracy matters, not whether a cumulative deterministic training bias has been present.
E4: Keep adaptive budgets, but use a certified residual proxy. The κ≈300\kappa\approx300κ≈300 switch is specific to the chosen schedule, interval, and tolerance, not a universal theorem.
E5: Keep selective-precision testing, but first replace the artificial random-PPP perturbation experiment with actual mixed-precision executions and per-GEMM error logging.
E6: This is the strongest experiment. Correct the wedge factor, report the Frobenius obstruction, and separately solve the KL approximation problem.
E7: Delete. Its mathematical premise is false.
E8: Rebuild. Fit several odd-sector terms if warranted, impose an SPD-preserving parameterization, and stop calling ANB⊤ANB^\topANB⊤ an infinitesimal rotation.
Recommended paper structure
A circulable version should be reorganized as:

Exact residual geometry of nonstationary coupled inverse-root iterations

invariant;

scalar autonomy;

universal Thompson certificate;

forward/backward 1/21/21/2 theorem.

What finite precision breaks

invariant, commutator, and skew defects;

matrix Fréchet derivative;

actual mixed-precision experiments;

a posteriori versus a priori stability.

A parity obstruction for symmetric Kronecker covariance models

Cauchy decomposition;

exact Frobenius lower bound;

corrected wedge formula;

empirical parity spectra.

Gauge and invariant KL geometry

log-det divergence;

congruence invariance;

scalar central quotient;

ridge-induced gauge breaking.

Empirical optimizer consequences

residual-guided iteration budgets;

extra Newton step;

selective precision;

real-gradient parity measurements.

The strongest headline is therefore not:

CANS is a Thompson contraction with constant 1/21/21/2.

It is:

Every SPD inverse-root output admits an exact Thompson backward certificate; exact coupled iterates expose that certificate through their internal residual, and inverse square root converts backward error to forward error with a universal factor 1/21/21/2.

That statement is correct, clean, and broader than OKLS. The current Wallach and exponent claims would only give readers something dramatic to discover during peer review, which is traditionally considered less charming than discovering it before circulation.

## Export Context

### Tools

- Total activity: 0
