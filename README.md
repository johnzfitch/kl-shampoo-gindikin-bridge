# Reading the Residual

*An exact error certificate, a parity ceiling, and a hidden gauge in Kronecker-factored optimizers*

John Zachary Fitch (zack@internetuniverse.org) · ORCID [0009-0007-7953-1531](https://orcid.org/0009-0007-7953-1531)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25745567.svg)](https://doi.org/10.5281/zenodo.25745567)

**DOI:** [10.5281/zenodo.25745567](https://doi.org/10.5281/zenodo.25745567) (all versions; resolves to the latest). Release `v1.0.0` is archived as [10.5281/zenodo.25745568](https://doi.org/10.5281/zenodo.25745568).

The paper is [`paper/reading-the-residual.pdf`](paper/reading-the-residual.pdf), 20 pages. It was first put here in July 2026 and revised in December 2026. This repository also has its LaTeX source, the scripts and their stored output, and the working material that it came from.

## Abstract

Shampoo, SOAP, K-FAC, KL-Shampoo and Online KL Shampoo are second-order optimizers for neural networks. The last step of such a method is often to apply the inverse square root S<sup>−1/2</sup> of a positive definite matrix S to something, approximately and in low precision. This note makes three claims that an ML researcher can act on without any background in symmetric cones (the positive definite matrices form one), and then says where the geometry of these cones enters.

First, every such computation already carries an exact certificate of its own error, and we know of no implementation that reads it. Let W be the matrix that your kernel, the routine that computes the root, returned. Then W is the <em>exact</em> inverse square root of W<sup>−2</sup>, and the distance from S to W<sup>−2</sup>, in the Thompson metric, which measures relative error, is exactly ‖log(WSW)‖<sub>op</sub>. This is an equality, with no condition number and no dimension factor in it. The error of W itself is at most half of this. The factor ½ comes from the square root function, so it holds for every algorithm.

Second, we read this certificate on the FP16 kernel that Tilde Research ships, which costs two extra matrix multiplies. Even in exact arithmetic the kernel’s polynomial schedule leaves a small error, its floor. At condition numbers up to 10<sup>4</sup> the preconditioner that the kernel returns is about 100 to 2000 times less accurate than this floor, and at 10<sup>6</sup> it is worse. So rounding dominates by at least two orders of magnitude. One consequence is immediate. A proposed fix, at +11% cost, removes the floor. In a plain FP16 iteration with the same schedule it changes the error by a factor of 1.00 at condition numbers 10<sup>2</sup> and 10<sup>4</sup>, that is, by less than one percent.

Third, all of these methods model the covariance of the gradient by a Kronecker product. This model is blind to a linear subspace that contains asymptotically half of the covariance’s dimensions. A better fit cannot reduce the error that this causes, because the subspace is orthogonal to everything that the model can represent. The subspace is exactly zero for vector-shaped parameters. For two or more i.i.d. tokens the covariance has a part in it precisely when the cross-moment 𝔼[uv<sup>⊤</sup>] of a layer’s two gradient factors has rank at least two.

We also correct a claim we made earlier: that the forgetting rate β<sub>2</sub> of the exponential moving average has a hard lower bound, which we had derived from the positivity of a Wishart distribution. It has no such bound. For standard Gaussian data the moment generating function of the average is exactly a power of a q-Pochhammer determinant with q = β<sub>2</sub>. The “effective sample size” substitution, which is universally used to reason about the average, misses the kth cumulant by a factor that tends to 2<sup>k−1</sup>/k as β<sub>2</sub> → 1.

## Files

| Path | What it is |
|---|---|
| `paper/` | the paper and its LaTeX source, the figures and the script that draws them, and `float64_checks.py` |
| `experiments/` | the numerics: `t*.py` came first, `r*.py` are the later passes that corrected them. Their output is in `experiments/tables/` |
| `gindikin-rank/` | the symmetric-cone paper that the results lean on, as it was in July 2026. Its current version is in the repository [`gindikin-rank`](https://github.com/johnzfitch/gindikin-rank), DOI [10.5281/zenodo.21713316](https://doi.org/10.5281/zenodo.21713316) |
| `notes/` | working material: the short pitch, the bridge write-up, two reviews of an early draft by language models, and the log of the conversation the work came out of. The notes are kept as they were written; where they and the paper disagree, the paper is right |
| `vendor/` | Online KL Shampoo by Tilde Research, frozen so that the scripts run against the code they were measured on. See [`vendor/README.md`](vendor/README.md) |

The archive on Zenodo has everything except `vendor/`, `notes/` and `gindikin-rank/`. `vendor/` belongs to its authors, and the other two are not part of this paper.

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
you do not need the kit to read either paper. `python paper/float64_checks.py` (numpy and
scipy, about a minute) computes the numbers of the paper that are not in
`experiments/tables/REPAIR_TABLES.txt`.

## Lean proofs

Results of this paper are proved in Lean 4 with Mathlib, in [`lean/ReadingTheResidual`](https://github.com/johnzfitch/lean-proofs/tree/main/lean/ReadingTheResidual) of the repository [`lean-proofs`](https://github.com/johnzfitch/lean-proofs). The `README.md` there says which statements are proved, where the formal statement differs from the paper, and what is not formalized.

## Use of AI

The paper says in its text what language models did in this work.

## License

The paper, its figures and the stored outputs are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); my code is under the MIT License. `vendor/` is third-party code and remains the property of its authors. See [`LICENSE`](LICENSE).
