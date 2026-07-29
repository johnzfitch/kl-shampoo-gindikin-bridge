# Online KL Shampoo, read from the cone

John Zachary Fitch — working note, for circulation

Everything numbered `R*` is reproduced by `r1`–`r5` in this directory; the raw
dumps are in `REPAIR_TABLES.txt`. Numbers carried over from the earlier `t1`–`t7`
scripts are marked `T*` and their dumps are in `ALL_TABLES.txt`.

---

## 0. The line to hand over

**Every SPD inverse-root output carries an exact backward-error certificate.
Coupled Newton–Schulz computes that certificate internally and throws it away.
And at the shipped precision the certificate says the error is a hundred to two
thousand times larger than the schedule's own accuracy floor.**

Three claims, in increasing order of how much they cost to check.

### The universal theorem

Let `S, W ∈ Sym₊₊(d)`. Then `W` is the *exact* inverse square root of
`S̃ = W⁻²`, and in the Thompson metric `d_T(A,B) = ‖log(A^{-1/2} B A^{-1/2})‖_op`:

```
    backward error   d_T(S, W⁻²)      =   ‖log(W S W)‖_op          (identity, always)
    forward  error   d_T(W, S^{-1/2}) ≤   ½ ‖log(W S W)‖_op        (always)
```

with equality in the second when `W` commutes with `S`.

The identity is congruence invariance: `d_T(S, W⁻²) = d_T(WSW, I) = ‖log(WSW)‖_op`.
The inequality is operator monotonicity of the square root: from
`e^{-η}S ⪯ W⁻² ⪯ e^{η}S` one gets `e^{-η/2}S^{-1/2} ⪯ W ⪯ e^{η/2}S^{-1/2}`.

Two things this is not. It is not a property of Newton–Schulz — no iteration
appears in the statement, and it holds for `W` produced by any method at any
precision. And the `½` belongs to the inverse-square-root *map*, not to the
dynamics: for classical NS the per-step log-spectral gain is
`d log f/d log p = 3(1−p)/(3−p)`, which tends to `1` as `p → 0` and only reaches
`½` at `p = 3/5` exactly (R1.3). **A global `½`-contraction of the iteration is
false**; the earlier draft of this note asserted it.

Notation: `‖·‖_op`, or `maxᵢ|log λᵢ|`. Not `‖·‖_∞`, which reads as the maximum
row sum.

### It is a receipt, not a warranty

This is an exact *a posteriori* certificate, precision-independent, valid for any
computed SPD `W`. It is **not** a backward-stability theorem, which would require
an a priori bound `‖log(Ŵ S Ŵ)‖_op ≤ C(d,k)·u + O(u²)`. That is not proved here.

In finite precision the exact-arithmetic scaffolding collapses: `Ŷₖ = (S/L)Ẑₖ`
fails, nothing commutes, and the internally formed `P̂ₖ` is no longer `ŴSŴ`.
Reading the receipt means forming `W S W` from the *returned* `W`.

A certified surrogate, when a spectrum is unwelcome: if `δ = ‖I − R‖_op < 1` with
`R = WSW`, then `‖log R‖_op ≤ −log(1−δ)`, and `‖I−R‖_op ≤ ‖I−R‖_F` makes the
Frobenius residual already sufficient. Measured, the surrogate is tight to three
digits (R1.4).

### The monitor is not free, and here is what it reports

The shipped kernel (`okls/scaled_cans_coupled_ns.py`) runs `_ALPHA_P[0..7]` in
its loop, forming `P₁…P₈`; then forms `P₉`, does a **Z-only** final update,
rescales by `1/√L`, and symmetrizes. **`P₁₀` is never formed.** So the residual of
the returned `W` costs two extra GEMMs against 27 — about 7 %, not zero.

Spent, it buys this (R1.5, R1b, d = 256 unless noted):

```
                                        exact float64      shipped FP16     ratio
 kappa = 1     (S = I)                     3.39e-05          2.31e-02         681
 kappa = 1e2                               5.89e-05          2.16e-02         367
 kappa = 1e4                               5.89e-05          1.36e-01        2308
 kappa = 1e6                               5.89e-05          2.91e+00       49358

 real operating point, m=n=256, b2=.9482   5.89e-05          1.00e-01        1697
 real operating point, m=512 n=128         5.89e-05          7.5e-03          128
```

Over eight steady-state runs the shipped kernel's backward error has median
`5.3e-2`, range `[7.3e-3, 1.1e-1]`. **Rounding, not the polynomial schedule, sets
the accuracy of the shipped root — by two to three orders of magnitude.** FP32
GEMMs at the same normalizer track the float64 floor (R1b.2); bf16 is worse than
fp16; the unscaled FP16 iteration diverges outright at `κ ≥ 10⁴`, which is what
the per-step magnitude scaling is for.

The reported Frobenius residual understates this by a median factor of `3.4×`
(range 3.07–3.87, R1b.5), because it averages over directions.

Whether `5×10⁻²` of worst-direction backward error — so `≤ 2.5×10⁻²` forward —
is *too much* for an optimizer is an open empirical question. The point is that
nobody currently knows the number, and it is not the number the note or the post
assumed.

---

## 1. What the CANS schedule actually trades

Six corrections to the earlier draft, and one thing it got right.

**Fixed points are `a+b = ±1`, not `a+b = 1`.** `f(1) = (a+b)²`, so `P = I` is
fixed iff `a+b = ±1`; the positive inverse-root branch needs `+1` and no
published schedule sits on `−1`, but the "iff" as written was wrong. Zero
derivative at `p=1` is the separate condition `f'(1) = (a+b)(a+3b) = 0`.

**Step 0 was misdescribed.** `a₀+b₀ = 0.0044051`, so `f₀(1) = 1.94×10⁻⁵`: the
first map *crushes* the identity by a factor of 5×10⁴. The quoted range
`(a+b)² ∈ [1.16, 3.76]` describes steps **1–7**, not 0–7.

**"Self-correction switched off for eight steps" does not describe the
schedule.** A nonstationary composition is designed as a composition — judging a
stage by whether it individually fixes `p=1` is like rejecting a Runge–Kutta
stage for not individually solving the ODE. The composite
`F = f₉ ∘ ⋯ ∘ f₀` has

```
    max |d log F / d log p| ≈ 0.172   over p₀ ∈ [10⁻⁶, 1/1.01]
```

(R2.2; sampled on a 2×10⁶-point grid, still a sampled max). The composition
contracts log-perturbations by about `6×`. That rhetoric is withdrawn.

**Reach was a slope at the origin, not a reach.** `∏aₖ² = 9 317 915.919` is
`F'(0)`. At `p₀ = 1/F'(0)` the composite returns `F = 0.6357`, a **20.3 %**
relative inverse-root error — hardly "reached." The honest definition is
tolerance-based,

```
    κ_max(ε) = sup { κ : sup_{p ∈ [1/(1.01κ), 1/1.01]} |log F(p)| ≤ 2ε },
```

and comparing schemes at *equal tolerance and equal interval* (R2.3):

```
   tolerance ε     κ_max(CANS-10)     classical steps for the same
      1e-2            2.54e6                     21
      1e-3            1.75e6                     21
      1e-4            1.45e6                     21
      3e-5            1.37e6                     21
      1e-5          unreachable (below the 5.89e-05 floor)
```

**CANS-10 is worth 21 classical steps.** That is the post's number. The earlier
"19.789" came from equating `F'(0)` with `(9/4)^N`, and the post was right.

**The relative output error is `|√p − 1|`,** not `|p^{-1/2} − 1|`: for commuting
iterates `P = WSW`, so `w_computed/w_exact = √p`. Numerically close near `p = 1`
— the exact-arithmetic floor is `2.947×10⁻⁵` either way — but wrong as written.

**The internal-conditioning plateau is a sampled maximum, and `k=0` counts.**
Refining the grid moves `3.047×10⁴` to `3.04711×10⁴`; and since `max_k κ(Pₖ) ≥ κ(P₀) = κ(S)`
for *both* schedules, the correct head-to-head is (R2.6):

```
   input κ      CANS max_k κ(Pₖ)    classic       verdict
    1.5 – 3e4      4.5e3 – 3.05e4    = input      CANS strictly worse
    ≥ 1e5          = input           = input      tie (k=0 dominates both)
```

So: the schedule has an internal ceiling of `3.047×10⁴`, attained for input `κ`
roughly in `[3, 10⁴]`; below that it is far worse-conditioned internally than
classical; above `10⁵` the two **tie**. "Strictly better above `3×10⁴`" was wrong.

**The propagation law is scalar, and T6.4 never tested it.** Two separate facts
where the earlier draft had one overloaded one.

*The law.* `F(P) = P(aI+bP)²` is a polynomial in `P`, so it preserves
eigenvectors and its Fréchet derivative acts diagonally on the modes `E_ij`:

```
    DF_P[E]_ij = μ(pᵢ,pⱼ) E_ij ,    μ(pᵢ,pⱼ) = a² + 2ab(pᵢ+pⱼ) + b²(pᵢ² + pᵢpⱼ + pⱼ²)
```

verified against numerical differentiation to `2.5×10⁻¹⁰` (R2.5). In Thompson
(log) coordinates the relative gain of mode `(i,j)` is
`Λ_ij = μ(pᵢ,pⱼ)/[(a+bpᵢ)(a+bpⱼ)]`, whose diagonal `Λ_ii = (a+3bpᵢ)/(a+bpᵢ)` is
exactly the scalar law quoted before. So the old formula is correct **for an
infinitesimal relative perturbation of one commuting eigenvalue**, and that
scope was missing.

*The experiment.* T6.4 injects `E` with `‖E‖_F = u‖Pₖ‖_F` — an *absolute* size
fixed by the top of the spectrum. Measured against the bottom, where the
Thompson error lives, that is a relative perturbation of size `u·κ(Pₖ)`:

```
   k                0      1      2      3      4      5      6      7      8      9
   κ(Pₖ)         1.88   1036    193   4438    668    105   17.6   3.69   1.36   1.02
   u·κ(Pₖ)      0.001  0.506  0.094  2.167  0.326  0.052  0.009  0.002  0.001  0.001
   T6.4 Δ/u      0.78   1.34   5.40  11.52   5.03   2.44   1.12   0.33   0.05   1.88
```

Both peak at `k = 3`, where the injection is a **220 %** perturbation of the
smallest eigenvalue. T6.4 measures a large nonlinear response, and measures the
change in a maximum rather than the norm of a perturbation. It is not a
propagation gain in any regime, and the earlier draft cited it as confirmation of
the scalar law. It also does not simulate FP16 GEMM rounding at all — it adds a
random symmetric matrix to `P`. R1b measures the real thing.

**The extra classical step is dead at the shipped precision.** In exact
arithmetic `CANS-10 + (3/2,−1/2)` drops the floor from `5.89×10⁻⁵` to
`2.6×10⁻⁹`, four orders, because the quadratic step acts as `E ↦ −(3/4)E²`. In
FP16, measured (R1b.3):

```
                exact 10    exact 11     fp16 10     fp16 11    change
 κ = 1          3.39e-05    8.61e-10    2.77e-04    2.09e-04     0.75×
 κ = 1e2        5.89e-05    2.60e-09    9.32e-03    9.37e-03     1.00×
 κ = 1e4        5.89e-05    2.60e-09    3.63e-01    3.65e-01     1.00×
```

The rounding floor sits `~400×` above the algorithmic floor the extra step
removes, so it buys nothing and costs 3 GEMMs. In FP32, where the algorithmic
floor *is* binding, the same step gives `0.11×` at `κ = 10²` and `0.00×` at
`κ = 1`. **E3 as originally posed is answered without training: the algorithmic
bias was never binding at FP16.** If accuracy matters, precision is the lever,
not step count.

**Keep the strict normalizer bound.** `f₀` has a double zero at
`p = −a₀/b₀ = 1.000851`, a hair above the target interval's top of `1/1.01`. An
*under*estimated `L` walks the top eigenvalue into it: at `L/λ_max = 0.999` the
backward error jumps from `5.9×10⁻⁵` to `1.66` (R2.7). Power iteration plus a
Rayleigh quotient returns a *lower* estimate of `λ_max`; multiplying by `1.05`
is a heuristic margin, not an upper bound. The shipped kernel's strict algebraic
bound should stay unless a certified enclosure replaces it.

One correction in the other direction: the loose bound `1.01·min(Wolkowicz–Styan,
Minc–Sainte-Marie)` overestimates `λ_max` by `2.4×`–`6.6×`, and at a 10-step
budget that costs **exactly nothing** for `κ ≤ 10⁴` — the schedule has reach to
burn. At `κ = 10⁶` it stops being free, costing 2–3 orders (R1b.1). The claim
needs the range attached, and within the range it holds.

---

## 2. The operating point is not the benchmark

This section's conclusion survives; its mechanism does not.

`S_a` is an EMA of the *already whitened* gradient, so its condition number is in
the single digits, not the `10⁶` the CANS benchmark sweeps. Measured on the
actual two-sided OKLS recursion at `β₂ = 0.9482`: `κ(S_a) = 1.86` at `128×128`,
`1.92` at `256×256`, `3.46` at `128×32` (R4.4). **The operating `κ` is a
measurement, and the fixed 10-step budget is provisioned for a regime the
optimizer never visits.**

What does *not* hold is the Marchenko–Pastur floor. The claim was that
`ν_eff = n(1+β₂)/(1−β₂)` makes the spectrum MP with
`κ_floor = ((1+√γ)/(1−√γ))²`. Two problems.

*It is not exact.* A geometrically weighted sum of Wisharts is not a Wishart with
fractional degrees of freedom (§4 below quantifies by how much).

*It is not a floor.* All six measured configurations sit **below** it:

```
   m     n    β₂       κ_MP    measured    measured/MP
  128   128  .9482    1.9312     1.8626        0.9645
  128   128  .9      2.5454     2.4830        0.9755
  128    32  .9482    3.8726     3.4592        0.8932
   32   128  .9482    1.3866     1.3570        0.9786
  128   128  .99      1.3285     1.3024        0.9804
  256   256  .9482    1.9312     1.9179        0.9932
```

The earlier draft's own T2.2 table already showed this in three of five rows.
Keep the MP value as a useful approximation in the isotropic case; drop "lower
bound," "equal to the true anisotropy," and "nearly free."

Two cheap fixes, both surviving with their justification changed from theory to
measurement:

1. **Adaptive budget.** Stop when a certified residual proxy clears tolerance —
   `‖I − P̂ₖ‖_F` with the `−log(1−δ)` conversion, not a Gershgorin screen on
   "extreme entries," which needs whole absolute row sums and whose lower bound
   is routinely negative for SPD matrices. Given §0, expect the binding
   constraint to be rounding, not steps.
2. **Two-regime schedule.** Classical `(3/2,−1/2)` at small `κ`, CANS otherwise.
   The `κ ≈ 300` crossover is specific to this schedule, interval, and tolerance
   — not a universal constant.

---

## 3. The sector no Kronecker method can reach

This is the part that comes from my own program, it is exact, and it needed five
corrections of its own.

**What the decomposition is.** Not Peirce, not Iwasawa, not cohomology. It is the
Cauchy formula for the second symmetric power of a tensor product,

```
    S²(V ⊗ W)  ≅  (S²V ⊗ S²W)  ⊕  (Λ²V ⊗ Λ²W),
```

which after choosing Euclidean structures reads

```
    Sym(mn)  =  (Sym_m ⊗ Sym_n)  ⊕  (Skew_m ⊗ Skew_n),
```

the `±1` eigenspaces of partial transpose, Frobenius-orthogonal, with a `ℤ/2`
grading. Dimensions close: `m(m+1)n(n+1)/4 + m(m−1)n(n−1)/4 = mn(mn+1)/2`. The
earlier draft's coboundary/cocycle language defined no chain complex and was
metaphor; the Cauchy statement is the rigorous replacement and needs no apology.
The "same cohomology as Wall vs. 2-simplicial" line is withdrawn — it is a
structural analogy between two coboundary-vs-cocycle situations, not a map
between cohomology theories.

**Symmetric-factor** Kronecker products are `T₁`-fixed — not every Kronecker
product. `Skew ⊗ Skew` *is* a Kronecker product, *is* symmetric, and sits
entirely in the odd sector (R3.1). Since Shampoo, SOAP, K-FAC, KL-Shampoo and
OKLS only ever build symmetric factors, the obstruction stands; the sentence
did not.

**The exact statement.** `Π₊` is the orthogonal projector onto the even subspace
`E`, so

```
    inf_{K ∈ E} ‖Σ − K‖_F  =  ‖Π₋Σ‖_F ,     attained at K = Π₊Σ
```

(R3.2, checked against brute-force least squares). Requiring `K ≻ 0` or bounded
Kronecker rank only shrinks the feasible set, so `‖Π₋Σ‖_F` remains a lower bound.
Under a general strict divergence, a nonzero odd part still rules out exact
equality with any even model — but `‖Π₋Σ‖_F` is a *Frobenius-specific*
quantitative bound, and the earlier draft used it as though it were universal.

**The wedge formula carries a factor `½`:**

```
    Π₋(g gᵀ)  =  ½ Σ_{t<s} (u_t ∧ u_s) ⊗ (v_t ∧ v_s),     u ∧ u' := u u'ᵀ − u' uᵀ
```

verified to `2×10⁻¹⁵` with the `½` and off by exactly a factor 2 without (R3.3).
The script had it; the manuscript display and summary did not.

**"Vanishes in expectation for i.i.d. zero-mean tokens" is the corner case, not
the statement.** Splitting the double sum, the same-token term is symmetric under
`i ↔ k` and contributes nothing, leaving

```
    E[Π₋Σ]  =  B(B−1) · Λ²C ,        C = E[u vᵀ]
```

so **`E[Π₋Σ] = 0` iff `rank C ≤ 1`** (or `B = 1`). Independent centered `u, v`
give `C = 0`, a special case; a *dependent* pair with `rank C = 1` also kills it;
`rank C ≥ 2` turns it on. Measured, the null cases' odd energy falls by `10×`
when the sample count rises `10×` — pure sampling noise, as a vanishing
expectation should be — while `rank C ≥ 2` holds constant (R3.4).

**Evenness does not survive inversion.** For symmetric `A,B,C,D`, the model
`K = I + t(A⊗B + C⊗D)` is even, but

```
    Π₋ K⁻¹  =  (t²/2) [A,C] ⊗ [B,D]  +  O(t³)
```

confirmed with the residual scaling as `O(t)` relative (R3.5). So the blindness
theorem binds the **covariance model**, not automatically every nonlinear
preconditioner built from one. The OKLS ansatz uses a single Kronecker product,
not a sum, so it still binds there — but the general claim needs the qualifier.

**The skew sandwich is not an infinitesimal rotation.** The infinitesimal
`O(m)×O(n)` action on matrices is `N ↦ AN + NBᵀ`, i.e. `A⊗I + I⊗B`. The sandwich
`N ↦ ANBᵀ` is `A⊗B`, bilinear in the two generators — a second-order cross term,
symmetric and indefinite (R3.6). Three further corrections to E8:

- one decomposable term is not a general completion; a general odd tensor needs
  up to `min(C(m,2), C(n,2))` terms, and on the synthetic generator the odd
  sector's rearrangement spectrum is nearly flat (top term = 6.9 % of odd
  energy, top four = 27 %);
- any odd correction `H` must preserve positivity: `K₀ + ηH ≻ 0` iff
  `η·λ_min(K₀^{-1/2} H K₀^{-1/2}) > −1`, with the operator-norm form
  `‖K₀^{-1/2}HK₀^{-1/2}‖_op < 1` as the two-sided sufficient version;
- `Λ²V ≅ so(V)` holds at the level of *representations*, so the odd sector is a
  tensor product of infinitesimal-rotation spaces as a representation — but its
  individual elements are symmetric operators, not derivations.

**The 31 % figure mixed three objectives, and carries no signal.** It computed
flip-flop factors under the KL objective, rescaled their Kronecker product for a
Frobenius fit, and reported a Frobenius residual as a share of "the KL gap."
Solved consistently (R3.7):

```
   regime               Frob rank-1 gap   odd share of it   Π₊Σ SPD?   odd energy frac
   iid B=8                       7.97           0.3225        yes           0.00084
   coupled c=0.9  B=8       99362.32           0.3122         NO           0.28012
   coupled c=0.99 B=8      145431.62           0.3121         NO           0.28442
```

The odd share of the rank-1 Frobenius gap is `≈ 0.31` **in all three regimes,
including i.i.d.**, where the odd sector holds 0.08 % of the covariance energy
and the Kronecker fit is excellent. The ratio is nearly regime-independent and
never carried the coupling signal read into it. What moves — by a factor of 330 —
is the odd **energy** fraction in the last column. That is the number to report,
and it needs no objective at all.

Also worth knowing: `Π₊Σ`, the Frobenius-optimal even approximant, is **not
positive definite** in the coupled regimes. So even the Frobenius optimum over
the even sector is not a usable covariance model, which is a further reason the
exact-equality obstruction is the robust statement and the quantitative share is
not.

**What survives, cleanly.** The blind fraction of dimensions is
`(m−1)(n−1)/(2(mn+1)) → ½`, and exactly `0` for vector-shaped parameters — which
removes *this particular* obstruction for biases and gains, though per-coordinate
methods can still miss ordinary off-diagonal covariance inside the even sector.
And the odd sector is populated exactly to the degree that the incoming direction
and outgoing error are statistically dependent in more than one direction.

---

## 4. What the EMA is, and what "effective sample size" replaces it with

The earlier draft claimed a hard floor `β₂ > (m−1−n)/(m−1+n)` from the Wallach
set. **That is false and the section is rebuilt.** What replaces it is a theorem
about the thing people actually do, and it is sharper than the claim it replaces.

**The floor is false, by rank counting.** `S_T = Σ_t w_t A_tA_tᵀ = ÃÃᵀ` with
`Ã = [√w₁A₁ ⋯ √w_T A_T]`, so `rank S_T = min(m, nT)` almost surely for positive
weights of *any* shape. The ESS does not enter. At `m=4, n=1, β₂=0.1, T=4` —
where `ν_eff = 1.22 ≪ m−1 = 3` and the old claim predicts singularity — the
matrix is full rank in **100 %** of 2000 draws (R4.1). Sweeping `β₂` over three
orders leaves the rank at `4.00`. The `β₂^min` table, the "singular Wishart on a
boundary orbit" reading, the warm-start-as-Wallach-escape story, the `β₁²`
numerological coincidence, and E7 all go.

**What the EMA actually is.** With `A_t ∈ ℝ^{m×n}` i.i.d. Gaussian and
`S = Σ_t w_t A_tA_tᵀ/n`,

```
    E exp(tr(ΘS))  =  ∏_t det(I − 2 w_t Θ/n)^{-n/2},
```

an infinite product of **integer**-dof Wishart factors. For geometric weights
this is a q-Pochhammer determinant with `q = β₂`; in the scalar case
`E e^{θS} = ((2(1−β)θ; β)_∞)^{-1/2}`. Every factor has dof `n`, an integer, so
every factor is on the classical Wallach ladder and **the law is positive at
every `β₂`.** No positivity question arises for the EMA. Verified against Monte
Carlo (R4.2).

**How wrong the ESS surrogate is, exactly.** Satterthwaite replaces that product
by *one* Wishart at `ν_eff = n/Σ_t w_t²`. Matching the first two cumulants is
what fixes `ν_eff`; the rest are missed by an exact factor:

```
    κ_k / κ_k^ESS  =  (Σ_t w_t^k)/(Σ_t w_t²)^{k−1}
                   =  (1−β)(1+β)^{k−1}/(1−β^k)          [geometric]
                   →  2^{k−1}/k                          [β → 1]
```

At the published `β₂ = 0.9482` (R4.3, confirmed against Monte Carlo cumulants to
four decimals):

```
    k        3        4        5        6        7
  ratio   1.333    1.999    3.196    5.321    9.111
```

The third cumulant is 33 % too small, the fourth 100 %, and the gap grows
geometrically.

**And it gets the edge wrong structurally.** The true MGF has a pole at the
*largest weight*, `θ* = 1/(2(1−β))`; the surrogate's is at `ν_eff/2`. Their ratio
is exactly `(1+β)`:

```
   β₂         true pole      ESS pole      ratio
   0.5           1.0000        1.5000     1.5000
   0.9           5.0000        9.5000     1.9000
   0.9482        9.6525       18.8050     1.9482
   0.99         50.0000       99.5000     1.9900
```

So the surrogate's right tail decays `(1+β₂) ≈ 1.95×` too fast, and its far
quantiles fall short monotonically (6.2 % low at the `1−10⁻⁵` level). Since the
upper spectral edge is a tail property, **ESS matches moments; it does not
determine the edge, and a condition number is made of edges.** That is the
mechanism behind §2's finding that every measured `κ` sits below the MP "floor."

**Where the Wallach set genuinely binds: the surrogate, in warm-up.** Gindikin's
theorem says `W_m(ν, Σ)` exists as a probability law exactly for
`ν ∈ {0,1,…,m−1} ∪ (m−1, ∞)`. Off that set there is no such distribution at all.
So ESS-based reasoning is invalid precisely while `ν_eff(T) < m−1`, a computable
and short window (R4.5):

```
   block                    m      n    steps until ν_eff > m−1   steps until rank = m
   square d = 2048       2048   2048              1                        1
   GQA 4:1 projection    2048    512              5                        4
   MLP up 5504×2048      5504   2048              3                        3
   MLP up 8192×2048      8192   2048              5                        4
   untied LM head       64000   2048             45                       32
```

Two different facts about the same handful of steps: **(a)** the matrix is
genuinely rank-deficient until `nT ≥ m`, which is ordinary rank counting and
needs no cone theory; **(b)** the fractional-dof Wishart that ESS language
invokes does not exist until `ν_eff` clears `m−1`, which is Gindikin, and is a
statement about the model's vocabulary rather than about the matrix. The earlier
draft fused these into a claim about `β₂`. Separated, both are true. The Gindikin
gamma `Γ_m(s) = π^{m(m−1)/4} ∏_{j=0}^{m−1} Γ(s − j/2)` is the normalizer whose
poles are the ladder, and its *sign* gives a one-line witness on part of the
forbidden region: `Γ₄(ν/2) < 0` for `ν ∈ (2,3)`, and a negative normalizing
constant cannot normalize a positive measure.

**On fractional rank.** The rank-continuation results in the companion manuscript
concern the *factor count* `r` in the gamma product — a fractional matrix
dimension, not a fractional dof — and are scoped there to
normalization-compatible polynomial determinant carriers. Nothing in Shampoo or
OKLS has a fractional factor count. Where such a thing would appear is a model
indexed by an **effective** rank (stable rank, participation ratio) rather than
the ambient dimension; for that model the operative result is that the Wallach
*ray* is replaced by a *bounded band*, so admissible exponents would be bounded
above as well as below. Stated as the conditional about an unbuilt model that it
is, not as a prediction about any current optimizer.

---

## 5. The scalar gauge is the real free knob

`(S_a, S_b) ↦ (c S_a, c^{-1} S_b)` leaves `S_b ⊗ S_a` invariant and leaves
`U = S_a^{-1/2} N S_b^{-1/2}` invariant. This is not a coincidence of the EMA: it
is the **central kernel of the Kronecker factor map**, so everything downstream of
the Kronecker product must be invariant under it. The OKLS EMA is exactly
equivariant, verified at `3×10⁻¹⁵` for `c ∈ {10⁻², 10⁻¹, 10, 10²}` at `ε = 0`
(R5.2).

**Why the whole construction is scale-free.** The objective OKLS minimizes is the
log-det (Burg) divergence on the SPD cone,

```
    2 D_KL( N(0,Σ) ‖ N(0,K) )  =  tr(K⁻¹Σ) − log det(K⁻¹Σ) − d,
```

which is invariant under simultaneous congruence `(Σ,K) ↦ (GΣGᵀ, GKGᵀ)` because
`K⁻¹Σ` transforms by similarity. Verified to `1.8×10⁻¹⁵` under random invertible,
orthogonal, and `10³`-range diagonal `G` (R5.1). Congruence invariance is the
statement about the cone; the central quotient is the statement about the
factorization; together they are the gauge.

**The ridge breaks it, and the warm start silently fixes it.** `+εI_m` and
`+εI_n` are not gauge-covariant. Pre-ridge the warm start sets
`tr S_a/m = tr S_b/n = ‖G₀‖_F/√(mn)` — verified to 10 digits (R5.4) — which *is*
the gauge-fixing to the symmetric point `c = 1`; post-ridge the two differ. The
gauge dependence of the update as a function of `ε` (R5.2):

```
    ε        max_t ‖U_t(c) − U_t(1)‖/‖U_t(1)‖,  c = 10^±2
    0                    3.1e-15
    1e-9                 5.5e-07
    1e-6                 5.5e-04
    1e-3                 2.6e-01
    1e-1                 7.8e-01
```

At the shipped `ε = 10⁻⁹` the gauge is nearly free, so this is a latent knob, not
a live bug. But it is a real, untuned, shape-dependent degree of freedom the
moment `ε > 0` or the warm-start ridge is active, and the symmetric point is a
choice, not a derivation. For rectangular blocks there is no argument that it is
the right one.

**Changing the exponent is not gauge.** With `S_a = diag(1,16)`,
`S_a^{-1/2} = diag(1, 1/4)` and `S_a^{-1/4} = diag(1, 1/2)`. The two diagonal
entries demand `c = 1` and `c = 2`; no scalar satisfies both, because a scalar
preserves eigenvalue ratios and the exponent changes them (R5.5). Nor is there
any rank obstruction on the exponent: `S^{-α}` is defined for every real `α` by
spectral functional calculus — irrational, transcendental, arbitrary, all SPD —
with no determinant, carrier, or polynomial structure involved. The
rank-continuation obstruction is a statement about polynomial Bernstein–Sato
data and does not bind here. **The "fractional number of Kronecker legs" reading
and the two-sided stability window it predicted are withdrawn.**

The earlier draft also said classical Shampoo and KL-Shampoo "both give total
Kronecker weight `−1/2`." Read as powers of the full preconditioner they are
`(R⊗L)^{-1/4}` and `(S_b⊗S_a)^{-1/2}`, and the factors are different objects
besides — Shampoo's are raw second moments, OKLS's are each whitened by the
other side. The comparison is not well-formed as an exponent comparison.

What survives is the useful part: **at fixed total weight, the split between the
two legs is a genuine untuned degree of freedom, and that split is the gauge
coordinate `c`.** Sweeping one shared exponent moves the total and the split
together, which is why such sweeps are hard to read. Sweeping `c` at fixed total
is the clean experiment — and since it is provably a no-op at `ε = 0`, any effect
it has is an `ε` effect.

---

## 6. Experiments, revised

**E1 — Log the exact backward error.** `‖log(W S W)‖_op` per block per step, from
the **returned** `W`. Two extra GEMMs against 27, about 7 % — not free, and the
internal `P₉` is not the answer. Use `−log(1 − ‖I−R‖_F)` if a spectrum is
unwelcome. *Prediction, now measured offline:* `~5×10⁻²` at the real operating
point, not the `10⁻³` previously guessed. The open question this settles is
whether that much backward error moves the loss.

**E2 — Log `κ(S_a)`, `κ(S_b)`.** Keep as an empirical diagnostic. Drop "MP lower
bound," "equal to the true anisotropy," "nearly free." Expect single digits.

**E3 — One extra classical step.** *Answered offline; do not run as an
accuracy experiment.* It changes the FP16 residual by `1.00×`. Run it only in a
selective-precision configuration where the algorithmic floor has become binding.

**E4 — Adaptive / two-regime budget.** Keep, driven by a certified residual proxy
rather than a Gershgorin screen. Given E3, expect the win to be throughput at
equal accuracy, not accuracy.

**E5 — Selective precision.** Promoted to the primary accuracy experiment, since
§0 shows rounding dominates by 2–3 orders. But choose the steps by real
mixed-precision execution with per-GEMM error logging, not by T6.4's injection
table, which measures a nonlinear response to an order-one perturbation.

**E6 — Split the residual by partial-transpose parity.** The strongest
experiment, unchanged in design. Report `‖Π₋Σ‖²/‖Σ‖²` — the objective-free number
— and the rearrangement spectrum of each sector. Use the `½` in the wedge
formula. Predictions: nonzero and material; rises with dependence between
incoming direction and outgoing error in more than one direction; falls when
tokens are made redundant; exactly zero for vector-shaped parameters.

**E7 — Deleted.** Its premise was false.

**E8 — Rebuilt.** Multiple odd-sector terms, not one; an SPD-preserving
parameterization with the explicit `η·λ_min > −1` constraint; no "infinitesimal
rotation" language. Run only if E6 says the odd sector is both material and
low-rank in the rearrangement — on the synthetic generator it is material and
*not* low-rank, and that negative should be respected.

---

## 7. Summary of what is claimed

**Exact, proved, and checked numerically:**

- For any `S, W ∈ Sym₊₊(d)`: `d_T(S, W⁻²) = ‖log(WSW)‖_op` exactly, and
  `d_T(W, S^{-1/2}) ≤ ½‖log(WSW)‖_op`, with equality when `[W,S] = 0`.
- `δ = ‖I−R‖_op < 1 ⟹ ‖log R‖_op ≤ −log(1−δ)`, and `‖I−R‖_op ≤ ‖I−R‖_F`.
- For the exact coupled iteration: `Yₖ = (S/L)Zₖ`, `Pₖ = WₖSWₖ`, `P_{k+1} = PₖQₖ²`.
- The Fréchet derivative of `P ↦ P(aI+bP)²` acts diagonally on modes with
  multiplier `μ(pᵢ,pⱼ) = a² + 2ab(pᵢ+pⱼ) + b²(pᵢ²+pᵢpⱼ+pⱼ²)`; the scalar law
  `(a+3bp)/(a+bp)` is its diagonal in log coordinates.
- `Sym(mn) = (Sym⊗Sym) ⊕ (Skew⊗Skew)` is the Cauchy decomposition; every
  **symmetric-factor** Kronecker product is `T₁`-fixed; blind dimension fraction
  `(m−1)(n−1)/(2(mn+1)) → ½`, exactly `0` for vectors.
- `inf_{K ∈ even} ‖Σ−K‖_F = ‖Π₋Σ‖_F`, attained at `Π₊Σ`.
- `Π₋(ggᵀ) = ½ Σ_{t<s}(u_t ∧ u_s) ⊗ (v_t ∧ v_s)`.
- `E[Π₋Σ] = B(B−1)·Λ²C` with `C = E[uvᵀ]`; zero iff `rank C ≤ 1`.
- Evenness is not preserved by inversion: `Π₋K⁻¹ = (t²/2)[A,C]⊗[B,D] + O(t³)`.
- The geometric EMA's Laplace transform is `∏_t det(I − 2w_tΘ/n)^{-n/2}`, a
  q-Pochhammer determinant with `q = β₂`; its cumulants exceed the
  moment-matched single Wishart's by `(1−β)(1+β)^{k−1}/(1−β^k) → 2^{k−1}/k`, and
  its MGF pole is `(1+β₂)` times closer.
- `rank S_T = min(m, nT)` a.s., independent of `β₂`.
- The log-det/Burg divergence is congruence-invariant; the gauge
  `(S_a,S_b) ↦ (cS_a, c^{-1}S_b)` is the central kernel of the factor map; the
  warm start gauge-fixes to `tr S_a/m = tr S_b/n` pre-ridge.

**Measured, on synthetic generators and the shipped kernel:**

- The shipped FP16 CANS returns a `W` with backward error `2×10⁻²` to `3×10⁰`,
  100×–50000× the exact-arithmetic floor of `5.89×10⁻⁵`; median `5.3×10⁻²` at the
  real operating point.
- FP32 GEMMs recover the floor; the extra classical step changes the FP16
  residual by `1.00×`.
- The Frobenius residual understates the worst direction by `3.4×` (median).
- CANS-10 equals 21 classical steps at equal tolerance and interval.
- `max_k κ(Pₖ)` ceiling `3.047×10⁴` for input `κ ∈ [3, 10⁴]`; a tie above `10⁵`.
- Steady-state `κ(S_a) ≈ 1.9` at square blocks; every measured value below MP.
- Blind-sector energy fraction `≈ 0.28` at strong input↔error coupling,
  `8×10⁻⁴` i.i.d.; the odd share of the rank-1 Frobenius gap is `≈ 0.31`
  regardless, and therefore uninformative.

**Withdrawn from the earlier draft:** the `β₂` Wallach floor and its table; the
`β₁²` coincidence; E7; the fractional-Kronecker-leg reading of the exponent and
its two-sided stability window; "self-correction switched off for eight steps";
"exact propagation law" as a matrix statement; reach `19.789`; the MP condition
number as a floor; `31.2 %` as a share of the KL gap; the global `½`-contraction;
"backward stability"; the free monitor; and the cohomological identification with
the Wall / 2-simplicial question.
