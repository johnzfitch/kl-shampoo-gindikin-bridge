# Short version

## The thing itself

Every SPD inverse-root output carries an exact certificate of its own error, and
nobody reads it.

For **any** `S, W ∈ Sym₊₊(d)`, `W` is the exact inverse square root of `W⁻²`, and
in the Thompson metric `d(A,B) = ‖log(A^{-1/2} B A^{-1/2})‖_op`:

```
backward error   d(S, W⁻²)      =   ‖log(W S W)‖_op        identity, always
forward  error   d(W, S^{-1/2}) ≤   ½ ‖log(W S W)‖_op      always
```

with equality in the second iff `W` commutes with `S`. The first is congruence
invariance; the second is operator monotonicity of the square root. No
condition number, no dimension factor, no algorithm.

Two scoping notes, because both are easy to get wrong. The `½` belongs to the
inverse-square-root **map**, not to any iteration — classical Newton–Schulz has
per-step log gain `3(1−p)/(3−p)`, which is `≈1` at small `p` and only hits `½` at
`p = 3/5`. And this is a **receipt, not a warranty**: an exact a posteriori
certificate, not a backward-stability theorem.

Coupled Newton–Schulz computes the certificate internally and throws it away.
With `Y₀ = S/L`, `Z₀ = I`, `Pₖ = ZₖYₖ`, `Qₖ = aₖI + bₖPₖ`: `Yₖ = (S/L)Zₖ` exactly,
so with `Wₖ = Zₖ/√L`, `Pₖ = Wₖ S Wₖ` and `Pₖ₊₁ = Pₖ Qₖ²` — the whole iteration
is one autonomous scalar map.

But the shipped kernel never forms `P₁₀`. It forms `P₉`, does a Z-only final
update, rescales and symmetrizes. So the certificate for the returned `W` costs
2 GEMMs against 27 — about 7 %, not free.

## What it says when you spend the 7 %

Measured against Tilde's released FP16 kernel, on GPU:

```
                                  exact float64     shipped FP16     ratio
 κ = 1        (S = I)               3.39e-05          2.31e-02         681
 κ = 1e2                            5.89e-05          2.16e-02         367
 κ = 1e4                            5.89e-05          1.36e-01        2308
 κ = 1e6                            5.89e-05          2.91e+00       49358
 operating point, m=n=256           5.89e-05          1.00e-01        1697
```

Median over eight steady-state runs: `5.3e-2`, range `[7.3e-3, 1.1e-1]`.
**Rounding, not the polynomial schedule, sets the accuracy of the shipped root
— by two to three orders of magnitude.** FP32 GEMMs at the same normalizer
recover the float64 floor; the loose algebraic normalizer costs nothing for
`κ ≤ 1e4`; bf16 is worse than fp16. It is rounding.

The reported Frobenius residual understates this by a median `3.4×`.

One consequence, settled offline:

```
                exact 10    exact 11     fp16 10     fp16 11    change
 κ = 1e2        5.89e-05    2.60e-09    9.32e-03    9.37e-03     1.00×
 κ = 1e4        5.89e-05    2.60e-09    3.63e-01    3.65e-01     1.00×
```

One extra classical `(3/2, −1/2)` step buys **four orders in exact arithmetic and
nothing at all in FP16**, because the rounding floor sits ~400× above the
algorithmic floor it removes. In FP32, where the algorithmic floor is binding, the
same step gives `0.11×`. If accuracy matters, precision is the lever, not steps.

## Corrections to the CANS reading

The schedule is fine; several ways of auditing it are not.

- `P = I` is fixed by step `k` iff `aₖ + bₖ = ±1`, not `= 1`.
- Step 0 has `(a₀+b₀)² = 1.94e-5` — it *crushes* the identity. The often-quoted
  range `[1.16, 3.76]` covers steps 1–7.
- "Self-correction switched off for eight steps" does not describe a nonstationary
  composition. The composite has `max|dlogF/dlogp| ≈ 0.172` over the design
  interval — it contracts by ~6×. Judging one stage by whether it fixes `p=1` is
  like rejecting a Runge–Kutta stage for not solving the ODE.
- `∏aₖ² = 9 317 915.9` is `F'(0)`, a slope at the origin, not a reach. At
  `p₀ = 1/F'(0)` the composite returns `0.6357` — a 20.3 % error. Defined at a
  tolerance and compared at equal interval, **CANS-10 is worth 21 classical
  steps**, which is the post's number.
- `max_k κ(Pₖ) = 3.047e4` is a sampled max, attained for input `κ ∈ [3, 1e4]`.
  Since `k=0` is in the max, above `κ ≈ 1e5` CANS and classical **tie**.
- The propagation law `Λₖ = ∏(aⱼ+3bⱼpⱼ)/(aⱼ+bⱼpⱼ)` is the gain for an
  infinitesimal *relative* perturbation of one commuting eigenvalue. The matrix
  version is the two-index law `μ(pᵢ,pⱼ) = a² + 2ab(pᵢ+pⱼ) + b²(pᵢ²+pᵢpⱼ+pⱼ²)`.
  Injecting an *absolute* `‖E‖_F = u‖Pₖ‖_F` perturbation tests neither — relative
  to the bottom of the spectrum that is `u·κ(Pₖ)`, reaching 2.2 at `k=3`.
- The first CANS polynomial has a zero at `p = −a₀/b₀ = 1.000851`. Keep the strict
  algebraic upper bound on `λ_max`; power iteration returns a *lower* estimate and
  ×1.05 does not fix that.

## The operating point

`S_a` is an EMA of the *already whitened* gradient. Measured on the actual
two-sided recursion at `β₂ = 0.9482`: `κ(S_a) = 1.86` at 128×128, `1.92` at
256×256, `3.46` at 128×32. **Single digits, not 1e6.** The fixed 10-step budget
is provisioned for a regime the optimizer never visits, and the switch variable
is measurable for the same 2 GEMMs as the certificate.

The Marchenko–Pastur value is a decent approximation and **not a floor** — all six
configurations measured land below it. See below for why.

## The one structural claim

`Sym(mn) = (Sym ⊗ Sym) ⊕ (Skew ⊗ Skew)`, the `±1` eigenspaces of partial
transpose. This is the Cauchy decomposition `S²(V⊗W) ≅ (S²V⊗S²W) ⊕ (Λ²V⊗Λ²W)`
with its `ℤ/2` grading — not Peirce, not Iwasawa, and not cohomology.

Every Kronecker product **of symmetric factors** is `T₁`-fixed, and so is every
sum of them. So the odd part

```
Π₋Σ = (Σ − T₁Σ)/2 = ½ Σ_{t<s} (u_t ∧ u_s) ⊗ (v_t ∧ v_s)
```

is unreachable by Shampoo, SOAP, K-FAC, KL-Shampoo, OKLS — at any Kronecker rank,
under any divergence. Not approximation error; an orthogonal complement:
`inf_{K even} ‖Σ−K‖_F = ‖Π₋Σ‖_F`, attained at `Π₊Σ`. It is half the dimensions
asymptotically and exactly zero for vector-shaped parameters.

(The `½` in the wedge formula is load-bearing. And skew⊗skew *is* a Kronecker
product — the claim is about symmetric factors.)

What fills it: `E[Π₋Σ] = B(B−1)·Λ²C` with `C = E[uvᵀ]`, so it vanishes **iff
rank C ≤ 1**. Independent centered tokens are the `C = 0` corner of that, not the
statement. On synthetic data the odd sector carries `8e-4` of the covariance
energy when input and error are independent and `0.28` when strongly coupled — it
fills up exactly to the degree the layer does associative work.

In update form the minimal completion is a skew sandwich `A_a N A_bᵀ`, two GEMMs.
Three caveats: it is a bilinear cross-term of two rotations, not itself a
rotation; one term captures only 6.9 % of the odd energy on our generator, and up
to `min(C(m,2), C(n,2))` may be needed; and any correction must satisfy
`η·λ_min(K₀^{-1/2}HK₀^{-1/2}) > −1` to stay SPD.

Also: evenness is *not* preserved by inversion. `Π₋(I + t(A⊗B + C⊗D))⁻¹ =
(t²/2)[A,C]⊗[B,D] + O(t³)`. The obstruction binds the covariance **model**; OKLS
uses a single Kronecker product, so it binds there.

The measurement that settles it: one small layer, one epoch, exact `Σ`, split by
parity, report `‖Π₋Σ‖²/‖Σ‖²`. That number is the ceiling on every Kronecker
method there will ever be, and nobody has measured it on real gradients.

## The gauge, and the statistics underneath

`(S_a, S_b) ↦ (cS_a, c⁻¹S_b)` is the **central kernel of the Kronecker factor
map**, so everything downstream must be invariant under it — and the OKLS update
is, to `3e-15` at `ε = 0`. The reason the whole construction is scale-free is that
the objective is the log-det (Burg) divergence, invariant under simultaneous
congruence. The ridge breaks the gauge; the warm start silently fixes it to the
symmetric point (`tr S_a/m = tr S_b/n` pre-ridge, exact to 10 digits). For
rectangular blocks there is no argument that the symmetric point is right, and
sweeping `c` at fixed total exponent is a clean, cheap experiment.

Changing the **exponent** is not gauge: `diag(1,16)^{-1/2} = diag(1,¼)` and
`diag(1,16)^{-1/4} = diag(1,½)`, and no scalar preserves ratios while changing
them. And `S^{-α}` exists for every real `α` by spectral calculus — no
determinant, no carrier, no obstruction.

The EMA's exact law is a product of **integer**-dof Wishart factors,
`∏_t det(I − 2w_tΘ/n)^{-n/2}`, a q-Pochhammer determinant with `q = β₂`.
Positive at every `β₂`; `rank S_T = min(m, nT)` a.s. regardless. The
"effective sample size" substitution matches two cumulants and misses the `k`-th
by exactly

```
(1−β)(1+β)^{k−1}/(1−β^k)  →  2^{k−1}/k,
```

so at the published `β₂` the third cumulant is 33 % low, the fourth 100 %, the
sixth 5.3×. Its MGF pole sits at `(1+β₂)×` the truth's, so its right tail decays
1.95× too fast — which is why the MP "floor" is not one.

Where positivity does bind is the **surrogate**, in warm-up: a Wishart at
fractional dof `ν_eff < m−1` does not exist (Gindikin), which is a short,
computable window — 1 step for square blocks, 5 for GQA 4:1, 45 for the untied LM
head. Separately and for a different reason, the matrix is rank-deficient until
`nT ≥ m`. Two facts, same steps.

---

**Withdrawn from the earlier version of this note:** the `β₂` Wallach floor and
its table; the `β₁²` coincidence; the fractional-Kronecker-leg reading of the
exponent; "self-correction switched off"; reach `19.789`; the MP condition number
as a floor; `31 %` as a share of the KL gap (it is ~0.31 in the i.i.d. regime too,
so it carries no signal); the free monitor; the global `½`-contraction; and the
claim that the Muon↔Shampoo and Wall↔2-simplicial shifts are the same cohomology
— that is a structural analogy, and no complex was ever specified.
