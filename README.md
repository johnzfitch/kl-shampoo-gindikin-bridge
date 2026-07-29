# kl-shampoo-gindikin-bridge

Two papers and the numerics behind them, connecting the geometry of symmetric
cones to the arithmetic that Kronecker-factored second-order optimizers actually
perform in low precision.

The bridge is narrow and concrete. Shampoo, SOAP, K-FAC, KL-Shampoo and Online KL
Shampoo all end in the same operation — apply $S^{-1/2}$ to something,
approximately, in FP16. That operation lives on the cone of positive definite
matrices, and the cone's natural metric turns out to hand you an exact,
computable receipt for the error your kernel just made.

---

## The claims

**An exact error certificate.** For any $S, W \in \mathrm{Sym}_{++}(d)$, $W$ is
the *exact* inverse square root of $W^{-2}$, so in the Thompson metric
$d(A,B) = \lVert \log(A^{-1/2} B A^{-1/2}) \rVert_{\mathrm{op}}$:

```
backward error   d(S, W^-2)      =   ||log(W S W)||_op       identity, always
forward  error   d(W, S^-1/2)    <=  1/2 ||log(W S W)||_op   always
```

No condition number, no dimension factor, no algorithm. This is a receipt, not a
warranty: an a posteriori certificate, not a backward-stability theorem.

**What the receipt says.** Coupled Newton–Schulz computes the certificate
internally and discards it. Reading it on Tilde Research's shipped FP16 kernel
costs about 7% (2 GEMMs against 27) and reports a returned preconditioner
100–2000× less accurate than the polynomial schedule's own arithmetic floor.
Rounding dominates by two to three orders of magnitude — so a proposed +11%-cost
fix that removes the algorithmic floor entirely changes the shipped kernel's
error by a factor of 1.00.

**A parity ceiling.** The Kronecker ansatz is blind to a linear subspace holding
asymptotically half of the gradient covariance's dimensions. Not approximation
error a better fit could reduce — an orthogonal complement. Exactly zero for
vector-shaped parameters; it fills up when a layer's input and output error are
statistically dependent in more than one direction.

**A correction.** An earlier claim that $\beta_2$ has a hard lower bound from
Wishart positivity is wrong. What replaces it is sharper: the EMA's exact law is
a $q$-Pochhammer determinant with $q = \beta_2$, and the universal "effective
sample size" substitution misses the $k$th cumulant by a factor tending to
$2^{k-1}/k$.

---

## Layout

| Path | What it is |
| --- | --- |
| `paper/` | **Reading the Residual** — the optimizer-facing paper. `reading-the-residual.tex`, the built PDF, `paper_figures.py`, and `build-paper.sh`. |
| `gindikin-rank/` | **The Barnes–Gindikin Symbol: Rank Continuation and Fractional Wallach Loci** — the symmetric-cone paper the results lean on. Self-contained, with its own `BUILD.md`. |
| `experiments/` | The numerics. `t*.py` establish results, `r*.py` are the repair passes that corrected them. Tables in `experiments/tables/`. |
| `notes/` | Working material: the short pitch, the bridge write-up, two model reviews, and the full conversation log the work came out of. |
| `vendor/` | Third-party code, frozen for reproducibility. See `vendor/README.md`. |

### `experiments/`

Each script is standalone and prints its own tables. `t*` came first; `r*` are
the later passes that re-derived, corrected, and in several cases sharpened
them — where the two disagree, `r*` is current.

| Script | Subject |
| --- | --- |
| `t1_cans.py` | The Scaled-CANS `P`-variable is autonomous and is exactly the Thompson backward error |
| `t2_operating_point.py` | What condition number CANS actually sees inside a running OKLS |
| `t3_wedge_sector.py` | The sector every Kronecker optimizer is structurally blind to |
| `t4_completion_wallach_gauge.py` | Minimal completion of the blind sector; Wallach set; the gauge |
| `t5_bound.py`, `t5b.py` | The Wolkowicz–Styan / Minc–Sainte-Marie normaliser `L` and the cost of overestimating it |
| `t6_error_propagation.py` | Forward and backward error of the coupled iteration, in the right coordinate |
| `t7_kappa_traj.py` | Condition-number trajectory through the CANS schedule |
| `r1_thompson_certificate.py` | The universal certificate, measured against the real FP16 kernel |
| `r1b_fp16_decomposition.py` | Decomposing the shipped kernel's error into its three candidate causes |
| `r2_cans_repairs.py` | Seven corrections to the CANS analysis, each with its replacement number |
| `r3_parity_sector.py` | Corrections to the parity/wedge section |
| `r4_ema_law.py` | The exact EMA law, the effective-sample-size surrogate, and where rank continuation binds |
| `r5_gauge_burg.py` | The gauge, and the cone geometry that explains it |

### `notes/`

- `toss.md` — the short version, written to be handed to someone.
- `okls-bridge.md` — the longer bridge between the cone theory and OKLS.
- `gpt-review.md`, `fable-review.md` — independent model reviews of the draft.
- `conversation-log.md` — the full exported session the work developed in.
  Unedited, long, and by far the least polished thing here.

---

## Running things

**Experiments.** Python with `numpy` and `scipy`. `r1`, `r1b` and the figures
additionally need `torch` with CUDA, because they measure the shipped FP16 kernel
on a GPU rather than simulating it.

```bash
python experiments/t1_cans.py
python experiments/r1_thompson_certificate.py     # needs torch + CUDA
```

**Papers.** Both build with Etch & Sketch, a LuaLaTeX typesetting kit that
is a separate project and is **not tracked in this repository** — `.gitignore`
excludes `etch-and-sketch/`. Put a copy (or a symlink) at the repository root and
then:

```bash
./paper/build-paper.sh                # -> paper/reading-the-residual.pdf
```

The script generates `paper/figs/*.pdf` first if they are missing. For
`gindikin-rank/`, see `gindikin-rank/BUILD.md`. Both built PDFs are committed, so
you do not need the kit to read either paper.

---

## Author

John Zachary Fitch.

Third-party contents of `vendor/` remain the property of their authors; see
`vendor/README.md`.
