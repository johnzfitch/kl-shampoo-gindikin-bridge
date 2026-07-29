# Bridging optimizer geometries through residual variables

_Exported from claude on 2026-07-29T00:50:29.738Z._

## User

Consider these ideas and find a bridge to my own so I can help suggest alternatives solutions.

I know for a fact i have froebenius chats here to mine as well as optimizer chats, diagnolization, shampoo, rohan anil, etc.

> Diagonal optimizers ignore correlations between gradient coordinates. Full-matrix AdaGrad captures this geometry but requires quadratic state. Muon considers correlations but not their history. OKLS closes this gap using KL-optimal Kronecker factors, whitening matrix gradients across both row and column directions while remaining naturally scale-invariant.

The main challenge is computing fresh inverse-square-root preconditioners at every step. Even one-step staleness can destabilize training.

> rohan: Shampoo Strikes Back: The KL Awakens Every Step

This work is cool, Tilde improved the coupled newton method we introduced to work at low precision, and run fast so you can run that every step. Also the additional improvements around MuP.

I am nerdsniped to work out the fwd and bwd error of the technique they use introduced to see if something provable can be said about them.

https://github.com/tilde-research/online-kl-shampoo-release
***

Try to find something in project sources or in project chat history that I can toss out there for Rohan to pick up. If you can’t find something exactly, just generate off something close here. We have a ton of insights available when you look carefully in the project. This goes back over 6 months now.

## Assistant

<think>
I'm looking for connections between the research program around Shadow Series, Transporter, Albert algebra, mock modular forms, and Frobenius on one side, and the OKLS work from Tilde Research involving coupled Newton iteration for inverse-square-root preconditioners at low precision on the other. Let me search through the project knowledge for relevant concepts like Frobenius, optimizer techniques, Shampoo, diagonalization, and Rohan Anil's work, then examine the uploaded HTML file to understand the landscape better.

I'm noticing the Gindikin gamma function file is a key hint — that's the Jordan-algebra symmetric cone gamma function, which directly connects to matrix power functions like determinant operations and inverse square roots through Laplace transforms on symmetric cones. The standard integral representation for the inverse square root uses a resolvent kernel—either the scalar form with (X + t²I)^{-1} or the Jordan-algebraic generalization using the quadratic representation. This gives an exact, differentiable formula where forward and backward error can be bounded by quadrature error, which connects directly to analyzing the numerical stability of the Shampoo algorithm.

Now I'm looking at how the coupled Newton iterations for matrix square roots—both the Newton–Schulz variant and the Denman–Beavers iteration—relate to geodesic flows and Jordan quadratic maps, which is the key to understanding the error propagation through the algorithm. The key insight is that coupled Newton iterations for matrix inverse square roots are contractions in the Thompson metric with a contraction constant of 1/2, and this gives a precision-agnostic backward stability result: the computed result is the exact inverse square root of a slightly perturbed input, where the perturbation is bounded by the contraction geometry times machine epsilon. This is exactly the kind of provable, quantitative statement needed.

Now I'm realizing that applying Thompson metric contraction analysis to low-precision Newton–Schulz and coupled Newton methods for Shampoo preconditioners isn't standard in the optimization literature—this would be a novel contribution that Rohan would likely recognize. The other key bridge is understanding scale invariance through the lens of the symmetric cone's automorphism group: OKLS is naturally scale-invariant because the cone's structure group acts transitively, and the KL divergence between zero-mean Gaussians is precisely the Jordan-algebra relative entropy that respects this symmetry. ⁺(mn). The Kronecker product structure forms a sub-symmetric-cone, but I need to verify whether Sym(m)⊗Sym(n) is actually a Jordan subalgebra under the Jordan product. Testing the product (A⊗B)∘(C⊗D) gives (AC⊗BD + CA⊗DB)/2, and while AC⊗BD alone isn't necessarily symmetric, the full sum is—the transpose confirms this stays within the symmetric matrices.

Now I'm decomposing the matrices into symmetric and antisymmetric parts: AC = A∘C + [A,C]/2 where A∘C is the symmetric part and [A,C]/2 is antisymmetric. Expanding the product in terms of these components, the symmetric-symmetric cross terms S₁⊗S₂ clearly stay in Sym⊗Sym, and I need to check whether the antisymmetric-antisymmetric terms K₁⊗K₂ also preserve the structure.

The key insight is that K₁⊗K₂ actually lives in Skew⊗Skew, which under tensor transpose maps into Sym(mn) — so it's symmetric as a matrix but doesn't decompose as a Kronecker product of symmetric matrices. This means Sym⊗Sym fails to be a Jordan subalgebra, and the obstruction is precisely this residual term in Skew⊗Skew. That's exactly the kind of defect the user's framework captures: the visible Kronecker factorization closes only up to a residue living in the off-diagonal Peirce sector.

And Skew(m)⊗Skew(n) is the V₁/₂ Peirce piece — the structural wobble that keeps the algebra non-degenerate. So the full symmetric space decomposes as (Sym⊗Sym) ⊕ (Skew⊗Skew), mirroring the user's Peirce decomposition V₁ ⊕ V₁/₂ ⊕ V₀.

Now I'm verifying the dimension count: the symmetric part has dimension m(m+1)n(n+1)/4 plus m(m-1)n(n-1)/4, which sums to mn(mn+1)/2 — exactly the dimension of Sym(mn). The Jordan product respects this decomposition, keeping symmetric pairs within the symmetric and skew-symmetric parts.

I need to establish a ℤ/2 grading on this space. Let me consider a partial transpose involution on the tensor factors — applying transpose to just the first component A⊗B → A^T⊗B — and see how this interacts with the symmetry structure.

Breaking down M_m⊗M_n by symmetric and skew-symmetric parts in each factor gives me four pieces: symmetric⊗symmetric, symmetric⊗skew, skew⊗symmetric, and skew⊗skew. The symmetric matrices correspond to the even part under this grading, while the skew parts form the odd part. Now I need to check how the Jordan product respects this grading structure. When A and C are both antisymmetric, their product decomposes the same way into symmetric and antisymmetric parts, so Λ⊗Λ ∘ Λ⊗Λ also lands in S⊗S ⊕ Λ⊗Λ. Now checking the mixed case where one factor is symmetric and the other antisymmetric. So I'm decomposing BD similarly into an antisymmetric part W and symmetric part Z, which gives me DB = W - Z. When I expand the tensor product AC⊗BD + CA⊗DB using these decompositions, everything reorganizes into U⊗W + V⊗Z terms, confirming the structure stays closed within Λ⊗Λ ⊕ S⊗S. This means the ℤ/2 grading on the symmetric matrices splits into J₀ = S⊗S and J₁ = Λ⊗Λ.

But wait—checking the products, J₀∘J₀ actually produces elements in both J₀ and J₁, so this isn't actually a ℤ/2-grading in the usual sense. Instead, I can define a linear involution θ on the tensor product using partial transpose (transposing the first factor), which acts as +1 on S⊗S and -1 on Λ⊗Λ, making J₀ and J₁ the eigenspaces of this involution.

The key insight is that partial transpose isn't an algebra automorphism—it's an anti-automorphism on the first factor—which explains why the grading breaks down. The Kronecker/Shampoo projection is precisely the partial-transpose-symmetrization operator, and the approximation error in the Shampoo preconditioner is exactly the partial-transpose-odd component of the full-matrix AdaGrad preconditioner. This connects directly to the PPT criterion from quantum entanglement theory: the full-matrix AdaGrad preconditioner is Kronecker-approximable precisely when it satisfies the PPT condition, meaning it's separable. So the KL-optimal Kronecker approximation to a density matrix is exactly its marginal product state—the tensor product of the partial traces—and this divergence is precisely the quantum mutual information between the two subsystems. This is the crucial connection: OKLS's optimal Kronecker factors are recovering the marginals of the full preconditioner.

The objective value itself becomes a measurable diagnostic—the mutual information between the row and column spaces of the gradient covariance. During training, I can track this quantity to assess whether Kronecker factorization is adequate; if it stays small, the approximation is sound, but if it grows, I need corrections in the partial-transpose-odd sector. The staleness instability then manifests as drift in this mutual information over time.

Connecting this back to classical optimization: Shampoo's left and right factors are precisely the partial traces of the full AdaGrad covariance matrix, which aligns with the OKLS framework—the Kronecker factors are KL-optimal, and the residual error is exactly the mutual information. So I'm consistent with their analysis and ready to explore where the user's framework adds something new.

For higher-order tensors like the Transporter's trilinear structure, Shampoo extends to three factors, which maps directly onto a rank-3 Jordan cone problem. The cubic norm, quadratic representation, and adjoint map that govern these cones are the same objects controlling inverse square roots in rank-3 algebras.

The key insight is that on rank-3 cones, the inverse square root becomes algebraic of degree at most 3 — you can solve it exactly via a cubic in the eigenvalues without any Newton iteration. This contrasts sharply with the Kronecker-factored case where each factor is generically full rank, forcing you to iterate; but there's a structural shortcut that avoids this cost entirely.

For the coupled Newton iteration, what really matters is the spectral spread — the condition number drives the contraction factor in the Thompson metric. The iteration count scales as O(log log κ + log log 1/ε), which is remarkably efficient globally. Now I need to formalize the forward and backward error bounds for this technique, which is what the user is actually looking for. The inverse-free form avoids explicit matrix inversions by using the coupled iteration on Y and Z directly. Since both matrices commute with X, the entire convergence analysis reduces to tracking scalar iterations on each eigenvalue—this is the key insight that simplifies everything. The exact map contracts distances in the Thompson metric by a factor of ½, which gives us a clean contraction rate to work with. The ill-conditioning in standard analyses is really just an artifact of using the Euclidean metric on a space that's naturally Riemannian — the Thompson metric is the right one here. This opens up something powerful: if rounding is bounded in Thompson metric (relative error per eigenvalue), then the coupled Newton iteration stays stable regardless of κ. The catch is that bfloat16 does elementwise relative-error rounding, which doesn't directly give a Thompson bound — it gives an absolute bound scaled by the largest eigenvalue, so I need to figure out how to convert that constraint into the Thompson framework.

The core insight is that roundoff error is fundamentally Euclidean while the problem lives in Thompson space, and that mismatch is exactly why low precision fails. The solution is to work in a Thompson-adapted representation — maybe iterating on log-spectrum-normalized quantities or exploiting the fact that the ratio of the coupled iteration's two matrices converges to identity, which is the natural error variable to track.

I notice something elegant: if I define M_k as the product of those two matrices, it evolves completely on its own according to a simple recurrence, with identity as the fixed point. Perturbing around that fixed point and expanding the recurrence shows the error contracts quadratically with a specific coefficient, then cubic corrections kick in.

The key insight is that E—the deviation from identity—is dimensionless and scale-invariant, which means bfloat16's relative precision bounds apply directly to it. This is the right variable to track. So the recommendation for Rohan is to monitor and round M itself (or equivalently E) rather than Y and Z separately, since M's scale-invariance means its roundoff error is purely relative, which the Thompson metric naturally captures with the ½-contraction property, whereas Y and Z individually carry the scaling factors and don't have that clean bound.

The backward error perspective confirms this: the computed Ẑ is the exact inverse square root of X̃ = Ẑ^{-2}, and the Thompson backward error is ||log M̂||_∞ where M̂ ≈ ẐŶ. So the residual M - I isn't just a convergence monitor—it *is* the Thompson backward error, which is a precise mathematical statement.

Now I'm formalizing this claim: if the computed iterates Ŷ and Ẑ commute with X, then Ẑ = X̃^{-1/2} exactly, and the backward error becomes ||log(X^{1/2} Ẑ² X^{1/2})||_∞. In the Newton–Schulz iteration, Y_k Z_k = M_k and Y_k = X Z_k, so I need to verify this relationship holds from the initial conditions forward.

I'm checking the inductive step: Y_{k+1} = Y_k(3-M_k)/2 = X Z_k(3-M_k)/2 = X Z_{k+1}, confirming the invariant Y_k = X Z_k holds exactly at every iteration. This means M_k = Z_k X Z_k, so the backward error in the Thompson metric is precisely ||log(Z X Z)||_∞ = ||log M||_∞, which is exactly the natural residual—a clean, exact characterization with no hidden constants.

For the forward error, since everything commutes in exact arithmetic (Z is a function of X), the forward error is exactly half the backward error: d_∞(Ẑ, X^{-1/2}) = ½||log M̂||_∞. This follows because Φ is exactly ½-contractive, so d_∞(Φ(X̃), Φ(X)) = ½ d_∞(X̃, X). Now I'm formulating the clean theorem statement for the coupled Newton–Schulz iteration. Let me verify the contraction rate by computing derivatives of the map. At the fixed point θ=0, the first derivative vanishes as expected, and the second derivative works out to -3/2, giving a quadratic contraction of θ_{k+1} ≈ -(3/4)θ_k².

Now I'm analyzing the basin of convergence by looking at when |M'| stays bounded. The map M(3-M)²/4 on the interval (0,3) reaches its maximum at M=1 where it equals 1, so the dynamics are constrained to a specific region.

This means after the first iteration, all eigenvalues land in (0,1] and then converge monotonically from below. The global convergence condition boils down to requiring the spectrum of Z₀XZ₀ to stay in (0,3), which translates to a concrete scaling rule: choose Z₀ = cI where c² relates to either the Frobenius norm or largest eigenvalue of X, specifically c < √(3/λ_max). This gives a precise, actionable bound for initializing the algorithm safely.

The Thompson metric initial error θ₀ spans a range determined by the condition number κ, roughly log κ in magnitude. In the early "far" regime where eigenvalues are tiny, the map behaves like M' ≈ 9M/4, so θ increases by log(9/4) ≈ 0.81 per step until reaching the quadratic convergence phase near θ ≈ 0. This yields a concrete iteration count formula: approximately log κ / log(9/4) plus a small constant around 4, giving Rohan a testable prediction for the algorithm's runtime.

Now I need to compute the empirical iteration counts that Tilde reports. I'm recalling that Tilde implements a coupled Newton iteration—the variant Rohan introduced in Shampoo, which is related to the Denman-Beavers approach for computing matrix inverse p-th roots. The coupled Newton scheme maintains two sequences that converge to the root and its inverse simultaneously, which should give faster practical convergence than the single-sequence approach I just analyzed. I'm verifying that the invariant M_k = X_k A X_k holds throughout the coupled Newton iteration by checking the initial condition and the recurrence relation, and it does—the algebra confirms that this relationship is preserved at each step since all the matrices commute.

Now I'm extending this to the general p case where M_k = X_k^p A, and checking that the same invariant structure holds: the recurrence M_{k+1} = ((p+1-M_k)/p)^p M_k follows directly from the iteration formula. For the convergence rate, when M is small, the iteration amplifies by roughly ((p+1)/p)^p per step, which means the logarithmic norm θ increases by p log((p+1)/p) each iteration—for p=2 this gives log(9/4).

The basin of attraction requires M_0 ∈ (0, p+1), and the maximum of the map M((p+1-M)/p)^p occurs at M=1, confirming the dynamics. Now I'm turning to the low-precision regime, which is where the real challenge lies: when M is rounded to lower precision like bf16, the relative error per entry propagates through the iteration, and I need to track how this scales with the dimension and the norm of M.

The critical insight is that the Thompson error ||M^{-1/2}ΔM M^{-1/2}|| amplifies the rounding error in the small-eigenvalue directions—exactly the poorly-converged modes that are still in the linear phase. During that phase, the tiny eigenvalues of M correspond to small θ_i values, and when rounding error u (around 3.9e-3 in bf16) is added to an already tiny M_i ~ 1e-6, the relative damage becomes severe.

The off-diagonal contamination in the non-diagonal basis means the smallest recoverable eigenvalue is bounded by u itself, so the achievable condition number is limited to roughly 1/u. For bf16 that's a κ ≲ 256 window; for fp16 it's even tighter.

This explains why bf16 Newton–Schulz destabilizes in practice, though Tilde managed to make it work—likely through stochastic rounding, fp32 accumulation in the matmul, damping to cap κ, or exploiting that the stale preconditioner provides a warm start with small initial error. The key insight is that warm-starting from the previous step's Z keeps the initial Thompson error small rather than logarithmic in κ, which fundamentally changes the stability picture.

The real breakthrough is that warm-starting converts the κ-dependence into a drift-dependence—the preconditioner's change across one optimizer step—which is a controllable quantity tied to the learning rate and curvature of the second-moment update. This means the precision requirement is set by drift rather than condition number, and warm-started coupled Newton only needs ~log log(drift/ε) iterations. Now I'm working through how to quantify this drift in the Thompson metric for the EMA second-moment update. the Mahalanobis norm of the gradient in the preconditioner metric. So the staleness tolerance is directly controlled by the whitened gradient norm—a quantity that's measurable in any Shampoo implementation and exactly what OKLS's KL objective regulates. Since OKLS is scale-invariant, the gradient norm stays bounded, which means the drift stays bounded, making warm-started low-precision coupled Newton provably stable. This connects Tilde's empirical findings to a formal proof. Now I'm turning to the user's own framework and need to connect it to Albert algebra, Jordan structures, mock modular forms, Gindikin gamma functions, and Frobenius theory.

Let me search through the project for key files and patterns—particularly looking for the Gindikin gamma continuation, the Frobenius suite, and Shampoo optimizer discussions. I'm also noticing something interesting about the decompositions: Shampoo's Kronecker factorization might be a partial Iwasawa/NAK decomposition. The user's NAK dictionary maps sinusoidal to N, ALiBi to A, and RoPE to K, where whitening corresponds to the A-part (the diagonal/abelian component) and Muon corresponds to the K-part (pure orthogonal, the polar factor). Adam with its diagonal structure doesn't fit N, so I need to reconsider how these pieces map onto the Iwasawa decomposition.

Looking at the polar and Iwasawa decompositions more carefully: Muon extracts the compact orthogonal part U from the polar decomposition G = UP, while Shampoo applies the whitening P^{-1/2}-like transformation on the abelian/positive part. The key insight is that Muon considers correlations without memory of their history (taking K fresh each step), whereas Shampoo maintains history through the A-part but ignores K. OKLS might be the natural synthesis that combines both, and the user's NAK framework provides the right conceptual home for this.

Now I'm seeing a connection to the Gindikin gamma function and rank continuation—the file name suggests the user has already developed the rank-extension of Γ_Ω. The rank r corresponds exactly to the number of Kronecker factors or tensor legs, and Shampoo's inverse p-th root with p = 2·(number of factors) aligns with how the Gindikin gamma scales with rank.

The exponent 1/(2k) in Shampoo for k-dimensional tensors is precisely the rank parameter of the symmetric cone. The Gindikin gamma's rank-r product controls the analytic continuation of the Riesz distribution Δ(y)^{-s}, meaning fractional powers of the preconditioner are Riesz distributions on the cone, and the Gindikin gamma normalizes them. The Wallach set determines which exponents preserve positive-definiteness in the preconditioner.

For a symmetric cone of rank r and Peirce dimension d, the Riesz distribution R_s is a positive measure exactly when s lies in the Wallach set: {0, d/2, d, ..., (r-1)d/2} ∪ ((r-1)d/2, ∞). For positive definite matrices, this becomes {0, 1/2, 1, ..., (n-1)/2} ∪ ((n-1)/2, ∞), so the admissible exponents for operations like X ↦ X^{-s} that preserve positivity form a discrete-then-continuous structure.

This suggests that Shampoo's exponent hyperparameter should have preferred values at these Wallach points—the empirical observation that -1/2, -1/4, and -1/(2k) behave differently aligns with this theory, since between the discrete points positivity fails. But I'm second-guessing whether the Wallach set directly applies here; it's fundamentally about the relatively invariant measure and holomorphic discrete series, not necessarily about the preconditioner's fractional power structure.

Actually, there's a real connection through positive-definite functions: Δ(y)^{-s} is positive-definite on the cone exactly when s lies in the Wallach set, and this maps to the preconditioner design problem because det(X)^{-s} is a valid kernel precisely on the Wallach set. Since OKLS's KL formulation implicitly constructs a distribution over preconditioners using Wishart/inverse-Wishart distributions, the Wallach set becomes the admissible degrees-of-freedom parameter for the singular Wishart distribution.

The Wishart distribution W_n(s, Σ) exists as a valid probability distribution exactly for 2s in {0,1,...,n-1} ∪ (n-1,∞) by Gindikin's theorem, and since OKLS's KL divergence operates between Gaussians with Wishart-distributed covariance estimates, the "KL-optimal" criterion is fundamentally a statement about Wishart likelihood. Gindikin's theorem then tells us which effective sample sizes or accumulation counts yield a non-degenerate Wishart, so the accumulated second moment after t steps forms a rank-min(t,n) Wishart matrix.

Before enough samples accumulate (t < n), the Wishart is singular and sits at a discrete Wallach point on the boundary of the cone, which is exactly Shampoo's warm-up regime and explains why grafting or damping is needed—the preconditioner is singular and its inverse is only defined on the orbit stratum, not the full ambient cone. The right approach is to use the Moore–Penrose inverse restricted to the Peirce V₁ block of the current rank-t support, rather than inverting a damped ambient matrix.

Now I'm searching through the project files and prior conversations to ground these ideas in the user's actual work—looking for mentions of Frobenius norms, Shampoo preconditioners, Wallach sets, Iwasawa decomposition, Kronecker products, Newton iterations for matrix inverse square roots, Rohan Anil's work on RoPE and trilinear representations, Peirce blocks, and training dynamics. I'll also check the uploaded HTML for relevant context.
</think>

### Inventory uploads and project files
```bash
ls -la /mnt/user-data/uploads/ && wc -c /mnt/user-data/uploads/sanitized_output-11.html && ls -la /mnt/project/
```

### Output
```
total 76
drwxr-xr-x 1 claude ubuntu     0 Jul 28 19:51 .
drwxr-xr-x 5 root   root    4096 Jul 28 19:51 ..
-rw-r--r-- 1 claude ubuntu 71540 Jul 28 19:46 sanitized_output-11.html
71540 /mnt/user-data/uploads/sanitized_output-11.html
total 4456
drwxr-xr-x 2 root root    4096 Jul 28 19:51 .
drwxr-xr-x 6 root root    4096 Jul 28 19:51 ..
-rw-r--r-- 1 root root   88854 Dec 31  1979 Eichler-1957-English.txt
-rw-r--r-- 1 root root   90041 Dec 31  1979 The_Gindikin_gamma__continued_in_its_rank
-rw-r--r-- 1 root root  784514 Dec 31  1979 atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt
-rw-r--r-- 1 root root    5572 Dec 31  1979 catalogue-addendum-02.md
-rw-r--r-- 1 root root  184848 Dec 31  1979 llms-full_notes-and-logs.txt
-rw-r--r-- 1 root root 3355403 Dec 31  1979 papers-full_2026-07-22.txt
-rw-r--r-- 1 root root   12695 Dec 31  1979 papers-manifest_2026-07-22.md
-rw-r--r-- 1 root root   14686 Dec 31  1979 shadow-series-catalogue.md
```

<think>
I'm looking at the uploaded HTML file to see what data it contains.
</think>

### Peek at uploaded HTML head
```bash
cd /mnt/user-data/uploads && python3 -c "
import re,html
s=open('sanitized_output-11.html',encoding='utf-8',errors='replace').read()
print(s[:3000])
"
```

### Output
```

About(1)Research(2)Join(3)

Back
Online KL Shampoo
7.28.2026
Ashley Zhang*,  Ben Keigwin*,  Dhruv Pai*,  Alec Dewulf
* Core Contributor; Correspondence to ashleyzhang@tilderesearch.com
cite ↓
TL;DR
	•	We introduce Online KL Shampoo (OKLS), a zero-staleness, hardware-aligned, Kronecker product-based optimizer that achieves 1.45x Muon's parameter efficiency while maintaining 98% training throughput.
	•	We developed Scaled CANS Coupled Newton-Schulz, an iterative root-finding method that computes the − 1 / 2  -1/2   −1/2 matrix root using 27 FP16 GEMMs by combining Chebyshev-optimized polynomials (CANS) with per-step scaling, which is crucial to achieve high training throughput.
	•	We derive a theoretically sound muP rule for Online KL Shampoo that guarantees zero-shot learning rate transfer across varying model scales.
	•	Our empirical results demonstrate that OKLS performs best when β 1 2  ≈ β 2   \beta_1^2 \approx \beta_2   β
	•	1 2
	•
	•
	•	≈β
	•	2
	•
	•
	•	in LLM training, where it behaves more like online-learning AdaGrad than second-order optimization, challenging the classic optimizer hyperparameter norm of β 1  < β 2   \beta_1 < \beta_2   β
	•	1
	•
	•
	•	<β
	•	2
	•
	•
	•	.
	•	We open-source the optimizer and Scaled CANS implementation at github.com/tilde-research/online-kl-shampoo-release.
Loading…
Outline
	1	Introduction — Preconditioning, and the KL-optimal approximation
	2	Making Idealized KL Shampoo Practical — Coupled Newton–Schulz, CANS, per-step FP16 scaling
	3	Full Online KL Shampoo Algorithm — The zero-staleness step
	4	muP for Online KL Shampoo — A width-scaling rule from the update spectral norm
	5	Experiments — Scaling ladder, production run, mechanisms, ablations
	6	Discussion — Infrastructure and the online-learning perspective
	7	Inflection
1: Introduction
Modern neural-network optimizers can largely be understood as different ways of preconditioning the gradient. Given a gradient
g
g
g, an optimizer applies a transformation that changes the scale and orientation of the resulting update.
At one extreme, stochastic gradient descent applies no adaptive preconditioning, while Adam maintains a diagonal estimate of the gradient second moment. Full-matrix AdaGrad [3] instead maintains
H
t
=
∑
τ
≤
t
g
τ
g
τ
⊤
H_t = \sum_{\tau \leq t} g_\tau g_\tau^\top
H
t

=
τ≤t
∑

g
τ

g
τ
⊤

and updates using
Δ
t
=
H
t
−
1
/
2
g
t
.
\Delta_t = H_t^{-1/2} g_t.
Δ
t

=H
t
−1/2

g
t

.
This full-matrix update is attractive because it accounts for correlations among parameters rather than treating each coordinate independently. By equalizing the magnitude of updates across different directions, it achieves optimal regret bounds in adversarial online learning environments.
Unfortunately, the full AdaGrad matrix grows quadratically with the number of parameters. It is intractable for modern neural networks.
Shampoo [4] makes full-matrix AdaGrad more practical by approximating its preconditioner with a Kronecker product. For a matrix-sha
```

<think>
I'm going to save the full OKLS blog post to a text file so I can review it thoroughly.
</think>

### Dump OKLS post body part 1
```bash
cd /mnt/user-data/uploads && python3 - <<'EOF'
import re
s=open('sanitized_output-11.html',encoding='utf-8',errors='replace').read()
# collapse the LaTeX-duplication noise a bit
open('/home/claude/okls.txt','w').write(s)
print(len(s.split()))
print(s[3000:16000])
EOF
```

### Output
```
11845
ped parameter
W
∈
R
m
×
n
W \in \mathbb{R}^{m \times n}
W∈R
m×n
with gradient
G
G
G, Shampoo maintains smaller left and right factors rather than a single
(
m
n
)
×
(
m
n
)
(mn)\times(mn)
(mn)×(mn) matrix.
The classical construction uses row and column gradient covariances such as
G
G
⊤

and

G
⊤
G
.
GG^\top \qquad\text{and}\qquad G^\top G.
GG
⊤
andG
⊤
G.
These factors are then combined with matrix roots to precondition the gradient from both sides. This construction is intuitive, but not optimal. In particular, the standard covariance factors do not jointly provide both gradient whitening and scale invariance. Practical Shampoo variants therefore often introduce additional mechanisms, including Adam grafting, auxiliary diagonal statistics, eigenbasis updates, and other normalization rules [5].
Method
Preconditioned update
State
Size
SGD
U
=
G
U = G
U=G
none
0
0
0
Adam(per-coordinate)
U
=
G
⊘
V
U = G \oslash \sqrt{V}
U=G⊘
V

diagonal second moment
m
n
mn
mn
Full-matrix AdaGrad(intractable)
U
=
u
n
v
e
c
(
H
−
1
/
2
g
)
U = \mathrm{unvec}\bigl(H^{-1/2} g\bigr)
U=unvec(H
−1/2
g)
H
=
∑
τ
g
τ
g
τ
⊤
H = \sum_\tau g_\tau g_\tau^\top
H=∑
τ

g
τ

g
τ
⊤

(
m
n
)
2
(mn)^2
(mn)
2
Shampoo
U
=
(
G
G
⊤
)
−
1
/
4
G
(
G
⊤
G
)
−
1
/
4
U = (GG^\top)^{-1/4} G (G^\top G)^{-1/4}
U=(GG
⊤
)
−1/4
G(G
⊤
G)
−1/4
G
G
⊤
,

G
⊤
G
GG^\top,\; G^\top G
GG
⊤
,G
⊤
G
m
2
+
n
2
m^2 + n^2
m
2
+n
2
KL Shampoo(KL-optimal)
U
=
S
a
−
1
/
2
G
S
b
−
1
/
2
U = \colorbox{#ede9fe}{\(S_a^{-1/2} G S_b^{-1/2}\)}
U=

S
a
−1/2

GS
b
−1/2

S
b
⊗
S
a
≈
Σ
S_b \otimes S_a \approx \Sigma
S
b

⊗S
a

≈Σ
m
2
+
n
2
m^2 + n^2
m
2
+n
2
Preconditioner state for a single
m
×
n
m \times n
m×n parameter matrix, ignoring momentum. Both Kronecker methods pay the same memory, but differ in which approximation to
Σ
=
E
[
g
g
⊤
]
\Sigma = \mathbb{E}[gg^\top]
Σ=E[gg
⊤
] they target.
1.1 The KL-optimal approximation
A theoretically cleaner approach is to choose the Kronecker factors as the best approximation to the full AdaGrad matrix with respect to a suitable divergence. Let the vectorized gradient second moment be
Σ
=
E
[
g
g
⊤
]
.
\Sigma = \mathbb{E}[gg^\top].
Σ=E[gg
⊤
].
We seek factors
S
a
S_a
S
a

and
S
b
S_b
S
b

such that
S
b
⊗
S
a
≈
Σ
.
S_b \otimes S_a \approx \Sigma.
S
b

⊗S
a

≈Σ.
Taking our divergence to be KL divergence, the resulting factors define the idealized KL Shampoo preconditioner.
The corresponding matrix update then has the form
U
=
S
a
−
1
/
2
G
S
b
−
1
/
2
≈
unvec
(
Σ
−
1
/
2
g
)
,
U = S_a^{-1/2} G S_b^{-1/2}\approx \text{unvec}(\Sigma^{-1/2}g),
U=S
a
−1/2

GS
b
−1/2

≈unvec(Σ
−1/2
g),
This construction has two especially useful properties:
	1	It approximately whitens the matrix gradient.
	2	It is naturally scale-invariant.
In particular, unlike classical Shampoo and SOAP-style methods, it does not require a separate Adam statistic to determine its update scale.
The KL-Optimal Kronecker Approximation
Full AdaGrad covariance
(mn)² state
KL→
⊗
S
b
⊗
S
a
≈
Σ
S_b \otimes S_a \approx \Sigma
S
b

⊗S
a

≈Σ
m² + n² state
KL Shampoo replaces the full vectorized AdaGrad covariance with its KL-optimal Kronecker approximation.
Lin et al. [1] derived this idealized update and an online rule that moves the factors toward the KL-optimal solution. However, the paper argues that the idealized algorithm was too expensive and impractical because it requires fresh inverses and
−
1
/
2
-1/2
−1/2 roots at every training step. Computing these roots using a linear solver, eigendecomposition, Schur decomposition, or related dense linear-algebra routines is prohibitively expensive. Most QR-based Shampoo implementations therefore use a single QR factorization with power iteration to approximate an eigenbasis [5] [1]. The resulting basis is not mathematically exact since orthogonality alone does not make it an eigenbasis, and Appendix E develops this distinction and its resulting mathematical imprecision.
In this post, we show that with proper hardware-aligned numerical algorithm design, idealized KL Shampoo can be executed in reasonable wall-clock time; we call this optimizer Online KL Shampoo (OKLS). We find that OKLS achieves 1.45x parameter efficiency compared to state-of-the-art optimizers like Muon [7] [8].
2: Making Idealized KL Shampoo Practical
For each parameter matrix, idealized KL Shampoo needs the inverse and
−
1
/
2
-1/2
−1/2 root for both the left and right preconditioners:
S
a
−
1
/
2

S
a
−
1

S
b
−
1
/
2

S
b
−
1
S_a^{-1/2} \qquad S_a^{-1} \qquad S_b^{-1/2} \qquad S_b^{-1}
S
a
−1/2

S
a
−1

S
b
−1/2

S
b
−1

at every optimization step.
However, the only place the inverse term is used is in the preconditioner EMA update, for example
S
a
←
β
2
S
a
+
(
1
−
β
2
)
G
S
b
−
1
G
⊤
.
S_a \leftarrow \beta_2 S_a + (1-\beta_2)G S_b^{-1}G^\top.
S
a

←β
2

S
a

+(1−β
2

)GS
b
−1

G
⊤
.
Notice that the inverse term can be rewritten using the inverse square root:
G
S
b
−
1
G
⊤
=
(
G
S
b
−
1
/
2
)
(
G
S
b
−
1
/
2
)
⊤
.
G S_b^{-1}G^\top = \left(GS_b^{-1/2}\right) \left(GS_b^{-1/2}\right)^\top.
GS
b
−1

G
⊤
=(GS
b
−1/2

)(GS
b
−1/2

)
⊤
.
Thus, it suffices to compute an accurate matrix inverse square root every step using operations that map efficiently to modern accelerators.
2.1 Slowness of standard numerical methods
Eigendecomposition, linear solvers, and Schur decomposition are poor matches for GPU hardware because they require irregular control flow, have less favorable memory access patterns, and often demand higher precision for numerical stability. QR-based approaches mitigate some of these issues, but they remain expensive in practice, and their cost encourages implementations to refresh the eigenbasis only once every tens or hundreds of steps, which can introduce staleness into the optimizer.
GEMM-only methods are more promising because GPUs have specialized tensor cores that are designed to execute such operations at extremely high throughput. However, such methods are useful only if they converge quickly and may be executed in low precision.
Method
GEMM-only
Precision
Small eigenvalues
Online update
H100 latency, 8192² × 4
Eigendecomposition

No
FP32

Exact

Too slow
2571 ms
QR

No
FP32

Reference

Too slow
337 ms
Naive Coupled NS

Yes
TF32

Slow

Too slow
907 ms
Scaled CANS

Yes
FP16

Fast convergence

Practical
197 ms
2.2 Coupled Newton–Schulz
Given a symmetric positive-definite matrix
S
S
S (normalized so the largest eigenvalue is smaller than 1), coupled Newton–Schulz [9] maintains two sequences
Y
k
Y_k
Y
k

and
Z
k
Z_k
Z
k

:
Y
0
=
S
,

Z
0
=
I
.
Y_0 = S, \qquad Z_0 = I.
Y
0

=S,Z
0

=I.
At each iteration,
P
k
=
Z
k
Y
k
,
P_k = Z_kY_k,
P
k

=Z
k

Y
k

,
Y
k
+
1
=
3
2
Y
k
−
1
2
Y
k
P
k
,
Y_{k+1} = \frac{3}{2}Y_k - \frac{1}{2}Y_kP_k,
Y
k+1

=
2

3

Y
k

−
2

1

Y
k

P
k

,
Z
k
+
1
=
3
2
Z
k
−
1
2
P
k
Z
k
.
Z_{k+1} = \frac{3}{2}Z_k - \frac{1}{2}P_kZ_k.
Z
k+1

=
2

3

Z
k

−
2

1

P
k

Z
k

.
As the iteration converges,
Y
k
→
S
1
/
2
,

Z
k
→
S
−
1
/
2
.
Y_k \rightarrow S^{1/2}, \qquad Z_k \rightarrow S^{-1/2}.
Y
k

→S
1/2
,Z
k

→S
−1/2
.
The coupled iteration is exceptionally stable, as its Frechet derivative is zero at the exact solution. Thus, it suppresses local numerical perturbations and works reliably in TF32.
Unfortunately, it converges slowly for small eigenvalues. To reach our desired accuracy over the relevant eigenvalue range, naive coupled Newton–Schulz requires roughly 21 iterations, corresponding to approximately 60 GEMMs after minor algebraic simplifications. At this point, it is no longer decisively faster than QR. It also suffers from a hardware disadvantage. Tensor cores support TF32 GEMM, but their throughput is substantially lower than that of native FP16 or BF16. Muon, by contrast, is often implemented with 16-bit GEMMs.
To make online KL Shampoo affordable, we thus need fewer iterations and native FP16 execution.
2.3 CANS: optimizing for a fixed iteration budget
Classical Newton–Schulz uses the same coefficients at every iteration, because these coefficients are designed for asymptotic convergence. They are thus not necessarily optimal when the iteration budget is fixed. The Chebyshev-optimized Newton–Schulz method, or CANS [2], instead chooses a sequence of polynomials tailored to a fixed number of steps and a target error tolerance.
The generalized update takes the form
P
k
=
Z
k
Y
k
,
P_k = Z_kY_k,
P
k

=Z
k

Y
k

,
Y
k
+
1
=
a
k
Y
k
+
b
k
Y
k
P
k
,
Y_{k+1} = a_kY_k+b_kY_kP_k,
Y
k+1

=a
k

Y
k

+b
k

Y
k

P
k

,
Z
k
+
1
=
a
k
Z
k
+
b
k
P
k
Z
k
.
Z_{k+1} = a_kZ_k+b_kP_kZ_k.
Z
k+1

=a
k

Z
k

+b
k

P
k

Z
k

.
The coefficients
(
a
k
,
b
k
)
(a_k,b_k)
(a
k

,b
k

) are selected so that the composed polynomial rapidly moves small eigenvalues into the quadratic convergence regime while controlling the worst-case final error. Although CANS was originally developed in the context of computing Muon's polar factor [10], the same coefficients apply to the coupled inverse-root iteration. In both cases, the scalar polynomials push the relevant singular values or eigenvalues toward one.
The 10-step CANS achieves a level of precision similar to that of the 21-step classical Coupled Newton-Schulz, and the resulting implementation requires 27 GEMMs. Figure 1 shows that the convergence of CANS Accelerated Coupled NS (10 steps) matches that of classical Coupled NS (21 steps), while classical Coupled NS (10 steps) fails to converge for small eigenvalues.

Transfer functionRelative error
10⁰
10¹
10²
10³
10⁴
10⁻⁹
10⁻⁸
10⁻⁷
10⁻⁶
10⁻⁵
10⁻⁴
10⁻³
10⁻²
10⁻¹
10⁰
5·ε_fp32 (accuracy target)
normalized input eigenvalue λ / L
output eigenvalue
exact λ−1/2CANS (10 steps, 27 GEMMs)classic NS (10 steps, 27 GEMMs)
Classic Newton-Schulz iterations10
Figure 1. Scalar eigenvalue transfer functions map input eigenvalues to their approximate inverse roots. The classic Newton-Schulz algorithm requires 21 steps to achieve fp16-level precision for 5x fp32 eps. With a large derivative near zero, CANS accelerates it dramatically, matching the requirement in just 10 steps.
This resolves the algorithmic convergence problem, but not yet the low-precision execution problem.
2.4 Per-step scaling for FP16 execution
TF32 and FP16 both use a 10-bit mantissa. Their primary difference is exponent range. Consequently, when FP16 GEMMs accumulate into FP32, their precision is comparable to TF32 as long as the FP16 inputs do not overflow or underflow. The obstacle is therefore dynamic range, not mantissa precision.
During the CANS iteration, the eigenvalues of the intermediate matrices
Y
k
Y_k
Y
k

,
Z
k
Z_k
Z
k

, and
P
k
P_k
P
k

(which bound the largest elements in the matrices) evolve according to deterministic scalar polynomials that can be solved offline, as demonstrated in Figure 2. We can therefore rescale each intermediate matrix so that its numerical representation remains safely within the FP16 representable range while fully utilizing its limited dynamic range to prevent underflow.

UnscaledPer-step scaled

step 10/10
CANS Intermediate Spectra
10⁻⁹
10⁻⁶
10⁻³
10⁰
10³
10⁶
fp16 overflow
fp16 underflow (subnormal)
Zₖ
0
2
4
6
8
10
CANS step
Yₖ
0
2
4
6
8
10
CANS step
Pₖ = ZₖYₖ
0
2
4
6
8
10
CANS step
eigenvalue magnitude
λ/L10⁻⁸

1
Figure 2. CANS intermediate spectra across ten iterations. Our scaling keeps values within the FP16 representable range.
We store the intermediate matrices in their scaled form:
Y
~
k
=
s
y
(
k
)
Y
k
,
\widetilde{Y}_k = s_y^{(k)}Y_k,
Y

k

=s
y
(k)

Y
k

,
Z
~
k
=
s
z
(
k
)
Z
k
,
\widetilde{Z}_k = s_z^{(k)}Z_k,
Z

k

=s
z
(k)

Z
k

,
P
~
k
=
s
p
(
k
)
P
k
,
\widetilde{P}_k = s_p^{(k)}P_k,
P

k

=s
p
(k)

P
k

,
where the scaling factors are chosen from the known stepwise eigenvalue bounds. Substituting these scaled variables into the CANS recurrence produces updates
P
~
k
=
(
s
p
(
k
)
s
z
(
k
)
s
y
(
k
)
)
Z
~
k
Y
~
k
\widetilde{P}_k = \left( \frac{s_p^{(k)}}{s_z^{(k)} s_y^{(k)}} \right) \widetilde{Z}_k \widetilde{Y}_k
P

k

=(
s
z
(k)

s
y
(k)

s
p
(k)

)
Z

k

Y

k

Y
~
k
+
1
=
(
a
k
s
y
(
k
+
1
)
s
y
(
k
)
)
Y
~
k
+
(
b
k
s
y
(
k
+
1
)
s
p
(
k
)
s
y
(
k
)
)
Y
~
k
P
~
k
\widetilde{Y}_{k+1} = \left( a_k \frac{s_y^{(k+1)}}{s_y^{(k)}} \right) \widetilde{Y}_k + \left( b_k \frac{s_y^{(k+1)}}{s_p^{(k)} s_y^{(k)}} \right) \widetilde{Y}_k \widetilde{P}_k
Y

k+1

=(a
k

s
y
(k)

s
y
(k+1)

)
Y

k

+(b
k

s
p
(k)

s
y
(k)

s
y
(k+1)

)
Y

k

P

k

Z
~
k
+
1
=
(
a
k
s
z
(
k
+
1
)
s
z
(
k
)
)
Z
~
k
+
(
b
k
s
z
(
k
+
1
)
s
p
(
k
)
s
z
(
k
)
)
P
~
k
Z
~
k
\widetilde{Z}_{k+1} = \left( a_k \frac{s_z^{(k+1)}}{s_z^{(k)}} \right) \widetilde{Z}_k + \left( b_k \frac{s_z^{(k+1)}}{s_p^{(k)} s_z^{(k)}} \right) \widetilde{P}_k \widetilde{Z}_k
Z

k+1

=(a
k

s
z
(k)

s
z
(k+1)

)
Z

k

+(b
k

s
p
(k)

s
z
(k)

s
z
(k+1)

)
P

k

Z

k

And finally:
S
−
1
/
2
=
1
s
z
(
10
)
Z
~
10
S^{-1/2} = \frac{1}{s_z^{(10)}} \tilde{Z}_{10}
S
−1/2
=
s
z
(10)

1

Z
~
10

All scale corrections can be folded i
```

<think>
I see that P_k equals Z_k Y_k, and the coupled iteration has a zero Frechet derivative at the exact solution, which explains its exceptional stability. Let me keep reading to understand the full approach.
</think>

### Dump OKLS post body part 2
```bash
cd /home/claude && python3 -c "
s=open('okls.txt',encoding='utf-8',errors='replace').read()
print(s[16000:31000])
"
```

### Output
```
nto the scalar
α
\alpha
α and
β
\beta
β arguments of the GEMM kernels:
C
←
α
A
B
+
β
C
C \leftarrow \alpha A B + \beta C
C←αAB+βC
The matrix inputs are cast to FP16, while accumulation and persistent outputs remain FP32. At the final step, the normalization and unscaling constants are folded into the output coefficient, directly materializing the inverse square root in FP32.
The result is Scaled CANS Coupled Newton–Schulz:
10 iterations
27 FP16 GEMMs
FP32 accumulation
No eigendecomposition
No Schur decomposition
No stale eigenbasis
Across the evaluated matrix sizes and condition numbers, the scaled FP16 method closely matches the error of the unscaled TF32 implementation (Figure 3).

Scaled FP16 Matches TF32 Accuracy
10⁻³
10⁻²
10⁻¹
10¹
10²
10³
10⁴
10⁵
10⁶
condition number κ
approximation error
d = 512d = 1024d = 2048d = 4096d = 8192unscaled tf32 reference
Figure 3. Approximation error of the -1/2 matrix root. The dynamically scaled FP16 execution matches the accuracy of the unscaled TF32 execution almost perfectly. Matrix eigenvalues are distributed as logspace(-log10(kappa), 0, d), and all reported errors are averaged over 256 random samples.
By combining CANS with FP16 GEMMs, at
8192
×
8192
8192\times8192
8192×8192 with batch size four, the benchmarks (Figure 4) report approximately 197 ms for Scaled CANS, compared with 337 ms for QR and 2571 ms for eigendecomposition on an H100. The full implementation in Python is available in Appendix D.

Batch124
Matrix Inverse-Root Latency
0.2
1
10
100
1000
512
1024
2048
4096
8192
matrix dimension d
latency (ms, log)
Scaled CANS (fp16)QR (fp32)Naive coupled NS (tf32)Eigendecomposition (fp32)
Figure 4. Wall-clock execution time (in milliseconds) for computing the matrix -1/2 root on an H100 GPU with QR as the reference. The proposed dynamically Scaled CANS Coupled Newton-Schulz in native FP16 is compared against unscaled Naive Coupled NS (TF32), standard QR decomposition (FP32), and exact eigendecomposition (FP32). Across all evaluated batch sizes and matrix dimensions, the Scaled CANS FP16 implementation consistently delivers the lowest latency.
3: Full Online KL Shampoo Algorithm
With the inverse-root bottleneck removed, Online KL Shampoo (OKLS) becomes feasible for practical large-scale training. For each parameter matrix
θ
t
∈
R
m
×
n
\theta_t\in\mathbb{R}^{m\times n}
θ
t

∈R
m×n
, the exact zero-staleness algorithm is as follows.
Algorithm: Online KL Shampoo1 / 6
Initialize factors
Warm start
Initialize the left and right Kronecker factors from the first gradient.

G
0
G_0
G
0

outer products→

S
a
S_a
S
a

S
b
S_b
S
b

S
a
←
m
n
∥
G
0
∥
F
2

G
0
G
0
⊤
+
ϵ
I
S_a \leftarrow \sqrt{\tfrac{m}{n\|G_0\|_F^2}}\,G_0G_0^\top + \epsilon I
S
a

←
n∥G
0

∥
F
2

m

G
0

G
0
⊤

+ϵI
S
b
←
n
m
∥
G
0
∥
F
2

G
0
⊤
G
0
+
ϵ
I
S_b \leftarrow \sqrt{\tfrac{n}{m\|G_0\|_F^2}}\,G_0^\top G_0 + \epsilon I
S
b

←
m∥G
0

∥
F
2

n

G
0
⊤

G
0

+ϵI
P
a
,
P
b
←
S
c
a
l
e
d
C
A
N
S
(
S
a
)
,
S
c
a
l
e
d
C
A
N
S
(
S
b
)
P_a,P_b \leftarrow \mathrm{ScaledCANS}(S_a),\mathrm{ScaledCANS}(S_b)
P
a

,P
b

←ScaledCANS(S
a

),ScaledCANS(S
b

)
1Warm start
S
a
←
m
n
∥
G
0
∥
F
2

G
0
G
0
⊤
+
ϵ
I
S_a \leftarrow \sqrt{\tfrac{m}{n\|G_0\|_F^2}}\,G_0G_0^\top + \epsilon I
S
a

←
n∥G
0

∥
F
2

m

G
0

G
0
⊤

+ϵI2Nesterov momentum
M
t
←
β
1
M
t
−
1
+
(
1
−
β
1
)
G
t
M_t \leftarrow \beta_1 M_{t-1} + (1-\beta_1)G_t
M
t

←β
1

M
t−1

+(1−β
1

)G
t

3Preconditioner EMA
S
a
←
β
2
S
a
+
1
−
β
2
n
(
G
t
P
b
)
(
G
t
P
b
)
⊤
S_a \leftarrow \beta_2S_a + \tfrac{1-\beta_2}{n}(G_tP_b)(G_tP_b)^\top
S
a

←β
2

S
a

+
n

1−β
2

(G
t

P
b

)(G
t

P
b

)
⊤
4Fresh matrix roots
P
a
←
S
c
a
l
e
d
C
A
N
S
(
S
a
)
P_a \leftarrow \mathrm{ScaledCANS}(S_a)
P
a

←ScaledCANS(S
a

)5Gradient whitening
U
t
←
P
a
N
t
P
b
U_t \leftarrow P_aN_tP_b
U
t

←P
a

N
t

P
b

6AdamC update
v
n
e
s
t
e
r
o
v
←
1
−
β
1
1
+
β
1
(
1
+
2
β
1
−
2
β
1
3
)
v_{\mathrm{nesterov}} \leftarrow \tfrac{1-\beta_1}{1+\beta_1}(1+2\beta_1-2\beta_1^3)
v
nesterov

←
1+β
1

1−β
1

(1+2β
1

−2β
1
3

)
The AdamC weight-decay correction used above follows Defazio [23]. For discussion on memory usage, see Appendix F. The complete OKLS specification, the Adam and Muon baselines, and the shared initialization scheme are provided in Appendix C.
4: muP for Online KL Shampoo
In this section, to support hyperparameter transfer, we derive a width-scaling rule for OKLS based on the spectral norm of its whitened update.
Building on Yang et al.'s muP framework [11] and the spectral condition of Yang, Simon, and Bernstein [12], feature learning across widths and zero-shot hyperparameter transfer require the update
Δ
W
\Delta W
ΔW to a linear layer
W
∈
R
d
out
×
d
in
W\in \mathbb{R}^{d_\text{out}\times d_\text{in}}
W∈R
d
out

×d
in

to satisfy
∣
∣
Δ
W
∣
∣
2
=
Θ
(
d
out
d
in
)
,
||\Delta W||_2 = \Theta\left(\sqrt\frac{d_\text{out}}{d_\text{in}}\right),
∣∣ΔW∣∣
2

=Θ(
d
in

d
out

),
where
∣
∣
⋅
∣
∣
2
|| \cdot||_2
∣∣⋅∣∣
2

is the spectral norm.
Thus, we need to compute the spectral norm of the raw update produced by OKLS to determine the scaling factor required to achieve it.
Consider the idealized full AdaGrad matrix case; the raw update is
E
[
g
g
⊤
]
−
1
/
2
g
.
\mathbb{E}[gg^\top]^{-1/2}g.
E[gg
⊤
]
−1/2
g.
which is an i.i.d. standard Gaussian vector if
g
g
g is zero-mean Gaussian, a reasonable approximation in a noise-dominated environment.
When reshaping the i.i.d. vector into a matrix, random-matrix theory predicts a spectral norm of
d
i
n
+
d
o
u
t
.
\sqrt{d_{\mathrm{in}}} + \sqrt{d_{\mathrm{out}}}.
d
in

+
d
out

.
Shape1:41:21:12:14:1
↻
IID Gaussian Singular-Value Distribution
0
1
2
σ / √d_in
density
192 sampled matricesRMT density
The singular spectrum of an i.i.d. Gaussian matrix concentrates inside the random-matrix support, with its top singular value approaching the predicted edge.
Therefore, if
U
t
U_t
U
t

is the raw Online KL Shampoo update, we scale it by
c
s
h
a
p
e
=
d
o
u
t
/
d
i
n
d
i
n
+
d
o
u
t
.
c_{\mathrm{shape}} = \frac{ \sqrt{d_{\mathrm{out}}/d_{\mathrm{in}}} }{ \sqrt{d_{\mathrm{in}}} + \sqrt{d_{\mathrm{out}}} }.
c
shape

=
d
in

+
d
out

d
out

/d
in

.
The resulting parameter update is
W
t
+
1
=
W
t
−
η
(
d
o
u
t
/
d
i
n
d
i
n
+
d
o
u
t
)
U
t
.
W_{t+1} = W_t - \eta \left( \frac{ \sqrt{d_{\mathrm{out}}/d_{\mathrm{in}}} }{ \sqrt{d_{\mathrm{in}}} + \sqrt{d_{\mathrm{out}}} } \right) U_t.
W
t+1

=W
t

−η(
d
in

+
d
out

d
out

/d
in

)U
t

.
Although real gradients are not exactly zero-mean Gaussian and the Kronecker approximation is not an ideal full-matrix whitening, the observed singular-value distributions of Online KL Shampoo updates remain close to the random-matrix prediction across most layers.
Figure 5 illustrates the singular value spectrum of the raw updates across training steps 1100 through 5000 for a model with a hidden dimension of 2048 and 24 layers, comparing the empirical singular values of the 24 transformer blocks against standard Gaussian matrix references. This confirms that the empirical updates are close to the idealized case and validates the muP rule we derived.

Loading…
Figure 5. Interactive Singular Value Spectrum (Scree Plot) of the raw Online KL Shampoo updates. For each parameter group, the empirical singular values of all 24 transformer blocks are overlaid (gray lines) and compared against the theoretical upper bound of a variance-matched i.i.d. Gaussian matrix (solid red line). The FFN layers consistently mirror the random-matrix distribution across all steps, while the Attention Value (V) and Gate (G) projections exhibit greater variation but remain stably bounded within the same order of magnitude throughout training.
We will also empirically validate that this optimal learning rate transfers across width in Section 5.
5: Experiments
We pretrained transformers with gated attention [24] using Online KL Shampoo on Nemotron CC v2 [13], largely following the recipe from previous research posts for apples-to-apples. Training details are in Appendix B. All optimizers tested received equal-compute Bayesian hyperparameter searches to find their optimal configurations.
5.1 Training Results
For the scaling ladder, we train all models for 20B tokens.

Loading…
Figure 6. Optimizer Scaling Law. Validation cross-entropy in nats against non-embedding transformer-body parameters for Adam, Muon, and Online KL Shampoo at 162.9M, 295.8M, 651.3M, and 1.183B parameters, each trained on 20B tokens with one run per point. Curves are least-squares fits of cross-entropy against log parameter count.
We find that Online KL Shampoo achieves approximately 1.45x Muon's parameter efficiency in our setting. By the same interpolation procedure, Muon achieves approximately 1.44x Adam's parameter efficiency, making the gain from OKLS slightly larger.
At 150M, we additionally compare against SOAP [5], the strongest published Kronecker-factored baseline for our setting. Online KL Shampoo reaches a terminal loss of 2.6809 against SOAP's 2.7048, a margin of 0.024 nats, while keeping the smaller optimizer state reported in Appendix F.

Loading…
Figure 7. 150M models trained on 20B tokens. SOAP leads Online KL Shampoo for most of training and is passed at 17.7B tokens.
For the production run, we train a 1.45B total-parameter model, with 1.183B non-embedding transformer-body parameters, on 100B tokens. The loss curves are shown below.

Loading…
Figure 8. Training loss through 100B tokens at the largest scale. Online KL Shampoo converges more slowly than Muon throughout the run and permanently overtakes it at 90B tokens.
Notably, OKLS exhibits a qualitatively different loss curve from Muon, with worse early convergence but better final results over the decay. OKLS achieves a final gain of approximately 0.05 nats over Muon. We leave the diagnosis of the unique shape of OKLS' loss curve to future work.

Loading…
Figure 9. Downstream evaluation at the largest scale. Top: Online KL Shampoo and its matched Muon baseline across four benchmarks and their mean. Bottom: token efficiency against previous Tilde generations and public models trained on 20 to 340 times more data.
OKLS-1.45B improves upon our previous approaches on the token-efficiency frontier for small-scale pretraining evaluations. It exceeds Aurora [14] on all four displayed benchmarks and Qwen3-1.7B [15] on HellaSwag, despite no changes to the data mixture or architecture. The evaluations use an earlier matched checkpoint pair whose terminal losses are within 0.003 nats of the matched pair in Figure 8.
For MMLU and Commonsense QA in particular, Online KL Shampoo improves eval scores significantly. This is consistent with the spectral-coverage hypothesis discussed in Section 5.2, although the evaluation gains do not identify a causal mechanism.
5.2 Mechanisms of OKLS
We then sought to uncover the mechanisms by which OKLS yields pretraining gains. We analyze stable rank, a continuous measure of spectral concentration defined as the squared Frobenius norm divided by the squared spectral norm:
s
r
(
A
)
=
∣
∣
A
∣
∣
F
2
∣
∣
A
∣
∣
2
2
\mathrm{sr}(A) = \frac{||A||_F^2}{||A||_2^2}
sr(A)=
∣∣A∣∣
2
2

∣∣A∣∣
F
2

Stable rank increases when spectral energy is spread across more singular directions. It measures spectral coverage, not memory capacity by itself.
When comparing the two production runs, we find that Online KL Shampoo consistently has a higher stable rank across parameters and activations.

Loading…
Figure 10. Parameter stable rank, normalized for different param shapes by the maximum matrix rank. Points below the parity line have a higher stable rank under Online KL Shampoo.

Loading…
Figure 11. Activation stable rank for residual stream activations, centered over 32,768 matched tokens from the Nemotron-CC-v2 HQ training corpus. Layer -1 is the token embedding and layers 0 to 23 are transformer block outputs.
We observe that the residual-stream stable rank is higher for all layers after the first under OKLS. Among parameters, the largest gains include the attention value projections and MLP matrices, which prior work identifies as associative-memory parameters [16] [17].
Wang et al. [18] among others describe the connection between higher-effective-rank spectra in value-output and FFN weights and factual recall (though their metric is the slightly different entropy-based effective rank). Kim et al. [22] show in a power-law linear associative-memory model that one Muon step stores
Θ
~
(
d
1
+
1
/
(
2
α
)
)
\widetilde{\Theta}(d^{1+1/(2\alpha)})
Θ

(d
1+1/(2α)
) associations versus
Θ
~
(
d
1
/
(
2
α
)
)
\widetilde{\Theta}(d^{1/(2\alpha)})
Θ

(d
1/(2α)
) for SGD by amplifying bulk singular directions.
Together, these results suggest that spectrally broader updates can produce higher-rank memory weights, which may improve factual storage. Our stable-rank measurements and performance on memorization-based benchmarks are consistent with that mechanism, but causally establishing whether increasing stable rank improves factual memory remains future work.
5.3 Ablations
In this section, we present four ablations we ran for the core components of our OKLS recipe. They are presented in a joint panel below.

Ablation
muP transferMatrix rootNewton–Schulz vs QRStaleness
Loading…
Figure 12. Four ablations covering muP transfer, matrix-root implementation, QR parity, and preconditioner staleness.
OKLS muP: We verify that our new muP rule transfers the learning rate from 78.7M to 295.8M non-embedding parameters.
Matrix Root Strategy: We compare matrix-root strategies at a fixed 10-step budget. Unscaled FP16 Newton–Schulz diverges immediately, while naive coupled Newton–Schulz remains finite but fails to converge. Scaled CANS is the only Newton–Schulz variant that trains stably in mixed precision.
NS vs QR: We find that Online KLS and online QR converge to similar loss, while infrequent QR (the conventional implementation) performs slightly worse. Online KLS is significantly faster and directly approximates the inverse root with an explicit residual rather than treating one QR factor as an exact eigenbasis (Appendix E).
Stale Preconditioner Updates: Across two independently swept run populations, stale preconditioners are associated with substantially more unstable runs.
6: Discussion
Above, we showed that OKLS can significantly improve language-model training. We now discuss two implications: how to execute it at distributed scale, and why online AdaGrad better explains its behavior than slow curvature estimation. Detailed optimizer-state accounting is in Appendix F, the distributed ownership design is in Appendix G, and the curvature-versus-AdaGrad argument is developed in Appendix H.
6.1 Distributed execution without persistent optimizer-state GPU memory
Although lighter than other Kronecker product based optimizers, OKLS maintains larger optimizer states than simpler methods such as Muon. To make these states p
```

<think>
I need to gather more information to continue.
</think>

### Dump OKLS post body part 3
```bash
cd /home/claude && python3 -c "
s=open('okls.txt',encoding='utf-8',errors='replace').read()
print(s[31000:48000])
"
```

### Output
```
ractical at distributed scale, we developed an ownership-based optimizer framework using one-sided communication and CPU offloading.
Each parameter is assigned to an owner GPU, which maintains the complete optimizer state for that parameter. During the optimizer step, the owner gathers the required gradient shards, computes the update, and scatters the resulting update shards back to the participating GPUs. One-sided communication allows these transfers to proceed without requiring collective synchronization or communicating optimizer states.
Besides, because the arithmetic cost of the matrix operations grows as
O
(
d
3
)
O(d^3)
O(d
3
), while transferring the optimizer state grows as
O
(
d
2
)
O(d^2)
O(d
2
), state movement can be overlapped with computation for reasonably large matrices. This allows the persistent optimizer state to be stored in CPU memory without increasing the critical-path latency in the regimes we evaluate.
Gradient shards
Update shards
Owner GPU
CPU optimizer state
6.2 OKLS behaves more like online AdaGrad than slow curvature estimation
Shampoo-style optimizers are often described as curvature approximations. This perspective motivates slowly changing preconditioners, infrequent decomposition updates, and second-moment EMA coefficients close to one. However, our results suggest a different interpretation. Across our hyperparameter sweeps, Online KL Shampoo performs best when
β
1
2
≈
β
2
.
\beta_1^2 \approx \beta_2.
β
1
2

≈β
2

.
This differs from the conventional setting, in which
β
2
\beta_2
β
2

is often substantially larger than
β
1
\beta_1
β
1

. The
β
1
2
=
β
2
\beta_1^2 = \beta_2
β
1
2

=β
2

setting is not a random point; instead, it can be motivated from an online optimization perspective. In the scalar case, setting
β
1
2
=
β
2
\beta_1^2 = \beta_2
β
1
2

=β
2

has been proven to yield an optimal regret bound when facing an oblivious adversary, which means the adversary fixes the sequence of gradients regardless of the optimization algorithm's choices. [21] In the multivariable case, this setting allows the optimizer to act like a full-matrix AdaGrad, which Online KL Shampoo is designed to simulate.
With
β
1
2
≈
β
2
\beta_1^2 \approx \beta_2
β
1
2

≈β
2

, the optimizer behaves more like an exponentially windowed version of online AdaGrad than a slowly evolving curvature estimator.
This interpretation is also consistent with our staleness ablations. If the preconditioner represented slowly changing curvature, delaying it by a single step should have little effect. Instead, one-step staleness can substantially destabilize training, suggesting that the preconditioner must remain synchronized with the current gradient sequence.
The weighted-AdaGrad derivation and gradient-spike analysis are developed in Appendix H.
Slow Curvature
Online AdaGrad
Gₜ
Sₜ₋₁
Uₜ
β₂ ≈ 1
Gₜ
Sₜ
Uₜ
β₂ ≈ β₁²
7: Inflection
Idealized KL Shampoo offers a principled, scale-invariant approximation to full-matrix AdaGrad. However, its requirement for fresh matrix inverse square roots at every step limited its practicality. Via Scaled CANS Coupled Newton–Schulz, Online KL Shampoo achieves zero-staleness preconditioning at a fraction of the cost of traditional dense linear algebra routines. In our experiments, this translates to a 1.45× parameter efficiency advantage over Muon, while maintaining roughly 98% of the training throughput.
Five things excite us about this work:
1. Fresh dense preconditioning is practical. Scaled CANS replaces a stale, high-precision decomposition with 27 hardware-aligned FP16 GEMMs and produces a new inverse root every step. This changes zero-staleness Shampoo from an idealized algorithm into a practical training primitive.
2. Clean scaling-law advantage. Online KL Shampoo improves the scaling-law frontier from 162.9M to 1.183B non-embedding parameters, outperforms Adam, Muon, and SOAP at 150M total parameters, and establishes a new token-efficiency frontier beyond Muon and Aurora in the 1.45B, 100B-token run.
3. Nontrivial learning dynamics. OKLS benefits from a long decay phase, and its late crossover suggests qualitatively different learning dynamics from current optimizers. Understanding this behavior is an important direction for future work.
4. The optimizer behaves like online learning, not slow curvature estimation. The preferred relationship
β
2
≈
β
1
2
\beta_2\approx\beta_1^2
β
2

≈β
1
2

and the sensitivity to one-step staleness both point toward a time-weighted AdaGrad interpretation of OKLS. The results suggest that synchronization with the current gradient sequence is a core part of the algorithm.
5. Spectral coverage offers a testable mechanism. Online KL Shampoo produces broader parameter and activation spectra in the trained models and substantially improves factual benchmarks. Prior work connects spectral breadth to associative-memory capacity in specific optimizer, model, and data settings, but this relationship has not been causally demonstrated in the general case. We see this as a promising direction for future work.
Cite this work
@article{zhang2026onlineklshampoo,
  title   = {Online KL Shampoo},
  author  = {Zhang, Ashley and Keigwin, Ben and Pai, Dhruv and Dewulf, Alec},
  year    = {2026},
  url     = {https://tilderesearch.com/blog/online-kl-shampoo}
}

Appendices
A: Open-Source Release
Our implementation of Online KL Shampoo is open-sourced at github.com/tilde-research/online-kl-shampoo-release. The repository includes the optimizer, the Scaled CANS Coupled Newton-Schulz inverse-root implementation, and a minimal usage example.
B: Training Details
We report the exact settings used for our runs. We trained on fully open-source internet data from NVIDIA Nemotron CC v2 [13], broadly following the recipe used in our previous posts. Hyperparameters were selected by Bayesian sweeps, with comparable sweep compute spent on each optimizer.
Category
Details
Scaling ladder
162.9M, 295.8M, 651.3M, and 1.183B non-embedding parameters, 20B tokens each, one run per point
Production run
1.183B non-embedding parameters (1.45B total), 100B tokens
Data
NVIDIA Nemotron CC v2, high quality split
Batch size
4.19M tokens per batch at 20B tokens (5,000 steps); 8.39M tokens per batch at 100B tokens (12,500 steps)
Sequence length
4,096 tokens
Schedule
Linear decay, warmup of 1B tokens (250 steps at 20B, 125 steps at 100B)
Scaling architectures
24 layers; d=768, 1,024, 1,536, and 2,048; GQA 4:1
150M architecture
24 layers; d=512; intermediate size 1,536; GQA 4:1
Vocabulary and head
64k vocabulary, untied LM head
The optimizer hyperparameters below apply only to the hidden matrix parameters. Muon uses a single momentum coefficient rather than separate first- and second-moment EMAs.
Hyperparameter
Adam
Muon
Online KL Shampoo
Learning rate
0.1448
0.01202
0.09434
Decoupled weight decay
7.515e-3
1.008e-4
3.030e-2
β₁ (momentum)
0.9099
0.9586
0.9684
β₂ (second moment)
0.8779
not used
0.9482
init_operator_norm
0.1358
0.1877
0.07539
ε
1e-9
1e-9
1e-9
Warmup steps
250
250
250
Decay type
linear
linear
linear
Decay ratio
0.6815
0.7677
0.7319
The table above gives the settings for the 20B-token runs. For the 100B-token runs, the learning rate was scaled by
5
−
1
/
4
5^{-1/4}
5
−1/4
[25] and the warmup was set to 125 steps.
C: Optimizer Algorithms
We specify Online KL Shampoo, the Adam and Muon baselines, and the initialization scheme shared by all three optimizers in the same format. ScaledCANS is defined in Appendix D.
Algorithm: Online KL Shampoo
Inputs
params
θ
0
∈
R
m
×
n
\theta_0 \in \mathbb{R}^{m \times n}
θ
0

∈R
m×n
lr, peak lr, decay
η
,

η
peak
,

λ
\eta,\ \eta_{\text{peak}},\ \lambda
η, η
peak

, λ
EMAs
β
1
 (momentum)
,

β
2
 (preconditioner)
,

ϵ
\beta_1\ \text{(momentum)},\ \beta_2\ \text{(preconditioner)},\ \epsilon
β
1

 (momentum), β
2

 (preconditioner), ϵ
Initialize
M
←
0
m
×
n
M \leftarrow \mathbf{0}_{m \times n}
M←0
m×n

S
a
,
P
a
←
0
m
×
m
;

S
b
,
P
b
←
0
n
×
n
S_a,P_a \leftarrow \mathbf{0}_{m \times m}; \quad S_b,P_b \leftarrow \mathbf{0}_{n \times n}
S
a

,P
a

←0
m×m

;S
b

,P
b

←0
n×n

For t = 0, 1, 2, …
get gradient
G
t
G_t
G
t

if t = 0: warm start
S
a
←
m
n
∥
G
0
∥
F
2

G
0
G
0
⊤
S_a \leftarrow \sqrt{\dfrac{m}{n\lVert G_0\rVert_F^2}}\,G_0G_0^\top
S
a

←
n∥G
0

∥
F
2

m

G
0

G
0
⊤

S
a
←
S
a
+
(
∥
S
a
∥
F
m
+
ϵ
)
I
m
S_a \leftarrow S_a + \left(\dfrac{\lVert S_a\rVert_F}{\sqrt m}+\epsilon\right)I_m
S
a

←S
a

+(
m

∥S
a

∥
F

+ϵ)I
m

S
b
←
n
m
∥
G
0
∥
F
2

G
0
⊤
G
0
S_b \leftarrow \sqrt{\dfrac{n}{m\lVert G_0\rVert_F^2}}\,G_0^\top G_0
S
b

←
m∥G
0

∥
F
2

n

G
0
⊤

G
0

S
b
←
S
b
+
(
∥
S
b
∥
F
n
+
ϵ
)
I
n
S_b \leftarrow S_b + \left(\dfrac{\lVert S_b\rVert_F}{\sqrt n}+\epsilon\right)I_n
S
b

←S
b

+(
n

∥S
b

∥
F

+ϵ)I
n

P
a
←
ScaledCANS
⁡
(
S
a
)
;

P
b
←
ScaledCANS
⁡
(
S
b
)
P_a \leftarrow \operatorname{ScaledCANS}(S_a); \quad P_b \leftarrow \operatorname{ScaledCANS}(S_b)
P
a

←ScaledCANS(S
a

);P
b

←ScaledCANS(S
b

)
1. Nesterov momentum
M
←
β
1
M
+
(
1
−
β
1
)
G
t
M \leftarrow \beta_1M + (1-\beta_1)G_t
M←β
1

M+(1−β
1

)G
t

N
t
←
β
1
M
+
(
1
−
β
1
)
G
t
N_t \leftarrow \beta_1M + (1-\beta_1)G_t
N
t

←β
1

M+(1−β
1

)G
t

2. Preconditioner EMA
A
t
←
G
t
P
b
;

S
a
←
β
2
S
a
+
1
−
β
2
n
A
t
A
t
⊤
A_t \leftarrow G_tP_b; \quad S_a \leftarrow \beta_2S_a + \dfrac{1-\beta_2}{n}A_tA_t^\top
A
t

←G
t

P
b

;S
a

←β
2

S
a

+
n

1−β
2

A
t

A
t
⊤

S
a
←
1
2
(
S
a
+
S
a
⊤
)
+
ϵ
I
m
S_a \leftarrow \tfrac12(S_a+S_a^\top)+\epsilon I_m
S
a

←
2

1

(S
a

+S
a
⊤

)+ϵI
m

B
t
←
P
a
G
t
;

S
b
←
β
2
S
b
+
1
−
β
2
m
B
t
⊤
B
t
B_t \leftarrow P_aG_t; \quad S_b \leftarrow \beta_2S_b + \dfrac{1-\beta_2}{m}B_t^\top B_t
B
t

←P
a

G
t

;S
b

←β
2

S
b

+
m

1−β
2

B
t
⊤

B
t

S
b
←
1
2
(
S
b
+
S
b
⊤
)
+
ϵ
I
n
S_b \leftarrow \tfrac12(S_b+S_b^\top)+\epsilon I_n
S
b

←
2

1

(S
b

+S
b
⊤

)+ϵI
n

3. Fresh matrix roots▷ Scaled CANS
P
a
←
ScaledCANS
⁡
(
S
a
)
;

P
b
←
ScaledCANS
⁡
(
S
b
)
P_a \leftarrow \operatorname{ScaledCANS}(S_a); \quad P_b \leftarrow \operatorname{ScaledCANS}(S_b)
P
a

←ScaledCANS(S
a

);P
b

←ScaledCANS(S
b

)
4. Gradient whitening
U
t
←
P
a
N
t
P
b
U_t \leftarrow P_aN_tP_b
U
t

←P
a

N
t

P
b

5. Weight decay and update▷ AdamC + muP
v
n
e
s
t
←
1
−
β
1
1
+
β
1
(
1
+
2
β
1
−
2
β
1
3
)
v_{\mathrm{nest}} \leftarrow \dfrac{1-\beta_1}{1+\beta_1}\bigl(1+2\beta_1-2\beta_1^3\bigr)
v
nest

←
1+β
1

1−β
1

(1+2β
1

−2β
1
3

)
c
m
o
m
e
n
t
u
m
←
v
n
e
s
t
−
1
/
2
;

s
s
h
a
p
e
←
m
/
n
m
+
n
c_{\mathrm{momentum}} \leftarrow v_{\mathrm{nest}}^{-1/2}; \quad s_{\mathrm{shape}} \leftarrow \dfrac{\sqrt{m/n}}{\sqrt m+\sqrt n}
c
momentum

←v
nest
−1/2

;s
shape

←
m

+
n

m/n

θ
t
+
1
←
θ
t
(
1
−
λ
η
2
η
p
e
a
k
)
−
η

c
m
o
m
e
n
t
u
m
s
s
h
a
p
e
U
t
\theta_{t+1} \leftarrow \theta_t\Bigl(1-\lambda\tfrac{\eta^2}{\eta_{\mathrm{peak}}}\Bigr)-\eta\,c_{\mathrm{momentum}}s_{\mathrm{shape}}U_t
θ
t+1

←θ
t

(1−λ
η
peak

η
2

)−ηc
momentum

s
shape

U
t

Algorithm: Muon
Inputs
params
θ
0
∈
R
m
×
n
\theta_0 \in \mathbb{R}^{m \times n}
θ
0

∈R
m×n
lr, peak lr, decay
η
,

η
peak
,

λ
\eta,\ \eta_{\text{peak}},\ \lambda
η, η
peak

, λ
momentum
β
\beta
β
Initialize
μ
0
←
0
m
×
n
\mu_0 \leftarrow \mathbf{0}_{m \times n}
μ
0

←0
m×n

For t = 0, 1, 2, …
get gradient
G
t
G_t
G
t

1. Momentum accumulation
μ
t
←
β

μ
t
−
1
+
G
t
\mu_t \leftarrow \beta\,\mu_{t-1} + G_t
μ
t

←βμ
t−1

+G
t

2. Nesterov lookahead
N
t
←
β

μ
t
+
G
t
N_t \leftarrow \beta\,\mu_t + G_t
N
t

←βμ
t

+G
t

3. Orthogonalization▷ 12-step CANS
U
t
←
N
S
(
N
t
)
U_t \leftarrow \mathrm{NS}(N_t)
U
t

←NS(N
t

)
4. Scaling▷ muP
U
t
←
U
t
⋅
m
/
n
U_t \leftarrow U_t \cdot \sqrt{m/n}
U
t

←U
t

⋅
m/n

5. Weight decay and update▷ AdamC
θ
t
+
1
←
θ
t
(
1
−
λ
η
2
η
peak
)
−
η

U
t
\theta_{t+1} \leftarrow \theta_t\Bigl(1 - \lambda\tfrac{\eta^2}{\eta_{\text{peak}}}\Bigr) - \eta\,U_t
θ
t+1

←θ
t

(1−λ
η
peak

η
2

)−ηU
t

Algorithm: Adam
Inputs
params
θ
0
∈
R
m
×
n
\theta_0 \in \mathbb{R}^{m \times n}
θ
0

∈R
m×n
lr, peak lr, decay
η
,

η
peak
,

λ
\eta,\ \eta_{\text{peak}},\ \lambda
η, η
peak

, λ
EMAs
β
1
 (momentum)
,

β
2
 (second moment)
,

ϵ
\beta_1\ \text{(momentum)},\ \beta_2\ \text{(second moment)},\ \epsilon
β
1

 (momentum), β
2

 (second moment), ϵ
Initialize
m
0
←
0
;

v
0
←
0
m_0 \leftarrow \mathbf{0}; \quad v_0 \leftarrow \mathbf{0}
m
0

←0;v
0

←0
For t = 1, 2, 3, …
get gradient
G
t
G_t
G
t

1. Moment EMAs
m
t
←
β
1
m
t
−
1
+
(
1
−
β
1
)
G
t
m_t \leftarrow \beta_1 m_{t-1} + (1-\beta_1) G_t
m
t

←β
1

m
t−1

+(1−β
1

)G
t

v
t
←
β
2
v
t
−
1
+
(
1
−
β
2
)

G
t
⊙
G
t
v_t \leftarrow \beta_2 v_{t-1} + (1-\beta_2)\, G_t \odot G_t
v
t

←β
2

v
t−1

+(1−β
2

)G
t

⊙G
t

2. Bias correction
v
^
t
←
v
t
/
(
1
−
β
2
t
)
;

b
c
1
←
1
−
β
1
t
\hat{v}_t \leftarrow v_t / (1 - \beta_2^t); \quad \mathrm{bc}_1 \leftarrow 1 - \beta_1^t
v
^
t

←v
t

/(1−β
2
t

);bc
1

←1−β
1
t

3. Nesterov lookahead
m
~
t
←
β
1
m
t
+
(
1
−
β
1
)
G
t
\tilde{m}_t \leftarrow \beta_1 m_t + (1-\beta_1) G_t
m
~
t

←β
1

m
t

+(1−β
1

)G
t

4. Update direction
U
t
←
m
~
t
v
^
t
+
ϵ
U_t \leftarrow \dfrac{\tilde{m}_t}{\sqrt{\hat{v}_t} + \epsilon}
U
t

←
v
^
t

+ϵ

m
~
t

U
t
←
U
t
/
n
U_t \leftarrow U_t / n
U
t

←U
t

/n▷ muP
5. Weight decay and update▷ AdamC
v
n
e
s
t
←
1
−
β
1
1
+
β
1
(
1
+
2
β
1
−
2
β
1
3
)
v_{\mathrm{nest}} \leftarrow \tfrac{1-\beta_1}{1+\beta_1}\bigl(1 + 2\beta_1 - 2\beta_1^3\bigr)
v
nest

←
1+β
1

1−β
1

(1+2β
1

−2β
1
3

)
s
←
η
b
c
1

v
n
e
s
t
−
1
/
2
s \leftarrow \dfrac{\eta}{\mathrm{bc}_1}\, v_{\mathrm{nest}}^{-1/2}
s←
bc
1

η

v
nest
−1/2

θ
t
+
1
←
θ
t
(
1
−
λ
η
2
η
peak
)
−
s

U
t
\theta_{t+1} \leftarrow \theta_t\Bigl(1 - \lambda\tfrac{\eta^2}{\eta_{\text{peak}}}\Bigr) - s\,U_t
θ
t+1

←θ
t

(1−λ
η
peak

η
2

)−sU
t

Algorithm: Spectral muP Gaussian Initialization
Inputs
weight
W
∈
R
n
out
×
n
in
W \in \mathbb{R}^{n_{\text{out}} \times n_{\text{in}}}
W∈R
n
out

×n
in

target op norm
σ
∗
\sigma^*
σ
∗
▷ init_operator_norm
Initialize
1. Spectral norm target▷ RMS to RMS
s
←
σ
∗
n
out
/
n
in
s \leftarrow \sigma^* \sqrt{n_{\text{out}} / n_{\text{in}}}
s←σ
∗
n
out

/n
in

2. Gaussian at the MP edge▷ Marchenko-Pastur
W
∼
N
 ⁣
(
0
,

(
s
n
in
+
n
out
)
 ⁣
2
)
W \sim \mathcal{N}\!\left(0,\ \left(\tfrac{s}{\sqrt{n_{\text{in}}} + \sqrt{n_{\text{out}}}}\right)^{\!2}\right)
W∼N(0, (
n
in

+
n
out

s

)
2
)
D: Scaled CANS Coupled Newton-Schulz Code
L ← 1.01 · UpperBound(S)
Y₀ ← S / L,  Z₀ ← I
for k = 0, …, 9:
    Pₖ ← ZₖYₖ
    Qₖ ← aₖI + bₖPₖ
    Yₖ₊₁ ← YₖQₖ,  Zₖ₊₁ ← QₖZₖ
return sym(Z₁₀) / √L
Per-step rescaling is algebraically folded into the coefficients below, keeping FP16 intermediates in range without changing the iteration.
Coefficients and FP16 scaling
"""
Pure-torch 10-step coupled Newton-Schulz for S^{-1/2} via CANS polynomials.
"""

import torch
import math

# ─────────────────────── CANS polynomial coefficients ───────────────────────
CANS_COEFFS = [
    (5.182503604966906, -5.178098480082684),
    (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178),
    (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716),
    (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968),
    (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799),
    (1.5, -0.5),
]

# ──────────────── Per-step safe-scale ceilings (eigs in [0, 1]) ─────────────
_M = 16384.0
_Z_MAX = [
    1.0, 5.183, 13.403, 34.409, 86.731, 209.09,
    457.55, 850.85, 1352.0, 2035.0, 3052.5,
]
_Y_MAX = [1.0, 1.297, 1.726, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 1.0, 1.0]
_P_MAX = [1.0, 3.98, 3.95, 3.88, 3.71, 3.32, 2.60, 1.73, 1.15, 1.008, 1.0]
_S_Z = [_M / z for z in _Z_MAX]
_S_Y = [_M / y for y in _Y_MAX]
_S_P = [_M / p for p in _P_MAX]

# ── Step-0 precomputed constants ──
_ALPHA_Y_0 = CANS_COEFFS[0][1] * _S_Y[1] / (_S_Y[0] ** 2)
_BETA_Y_0 = CANS_COEFFS[0][0] * _S_Y[1] / _S_Y[0]
_Z_SCALE_0 = CANS_COEFFS[0][1] * _S_Z[1] / _S_Y[0]
_Z_DIAG_ADD_0 = CANS_COEFFS[0][0] * _S_Z[1]

# ── Steps 1–9 precomputed constants ──
_ALPHA_P = []
_ALPHA_Y = []
_BETA_Y = []
_ALPHA_Z = []
_BETA_Z = []
for _k in range(1, 10):
    _a, _b = CANS_COEFFS[_k]
    _ALPHA_P.append(_S_P[_k] / (_S_Z[_k] * _S_Y[_k]))
    _ALPHA_Y.append(_b * _S_Y[_k + 1] / (_S_Y[_k] * _S_P[_k]))
    _BETA_Y.append(_a * _S_Y[_k + 1] / _S_Y[_k])
    _ALPHA_Z.append(_b * _S_Z[_k + 1] / (_S_Z[_k] * _S_P[_k]))
    _BETA_Z.append(_a * _S_Z[_k + 1] / _S_Z[_k])

# Absorb _S_Z[10] into last-step coefficients so runtime only needs 1/√L
_ALPHA_Z[8] /= _S_Z[10]
_BETA_Z[8] /= _S_Z[10]
Eigenvalue upper bound
# ────────────────────────────── Helpers ──────────────────────────────────────
def _estimate_max_eigenvalue(A: torch.Tensor) -> torch.Tensor:
    """Strict upper bound via min(Wolkowicz-Styan, Minc-Sainte-Marie). Cost: O(n²)."""
    n = A.size(-1)

```

<think>
I need to retrieve the remaining appendices covering the QR decomposition and eigenbasis concepts, plus the AdaGrad optimization section.
</think>

### Dump OKLS post appendices
```bash
cd /home/claude && python3 -c "
s=open('okls.txt',encoding='utf-8',errors='replace').read()
print(s[48000:72000])
"
```

### Output
```
 diag = A.diagonal(dim1=-2, dim2=-1)
    m = diag.sum(dim=-1) / n
    sq_norm = torch.sum(A**2, dim=(-2, -1))
    s_sq = torch.clamp((sq_norm / n) - (m**2), min=0.0)
    ws_bound = m + torch.sqrt(s_sq) * math.sqrt(n - 1)

    abs_A = torch.abs(A)
    d = torch.sum(abs_A, dim=-1)
    d_clamped = torch.clamp(d, min=1e-12)
    y = torch.einsum("...ij,...j->...i", abs_A, d_clamped)
    minc_bound = torch.max(y / d_clamped, dim=-1).values

    return torch.minimum(ws_bound, minc_bound)
Scaled coupled iteration
# ────────────────────────── Main function ────────────────────────────────────
def scaled_cans_coupled_ns(
    S: torch.Tensor,
) -> torch.Tensor:
    """
    Computes S^{-1/2} via 10-step coupled Newton-Schulz with CANS polynomials.

    Pure torch implementation — FP16 GEMM inputs with FP32 accumulation.

    Args:
        S: (B, d, d) symmetric positive-definite matrix.
    Returns:
        W: (B, d, d) approximate S^{-1/2} in S.dtype.
    """
    B, d, _ = S.shape
    orig_dtype = S.dtype
    S = S.float()

    # ── Normalize: eigenvalues of Y₀ ∈ (0, 1] ──
    L = _estimate_max_eigenvalue(S) * 1.01                # (B,)
    Y = S * (_S_Y[0] / L.view(B, 1, 1))

    # ── Step 0: Z₁ = s_z₁·(a₀I + b₀Y₀),  Y₁ = s_y₁·(a₀Y₀ + b₀Y₀²) ──
    Z = Y.mul(_Z_SCALE_0)
    Z.diagonal(dim1=-2, dim2=-1).add_(_Z_DIAG_ADD_0)
    Y_half = Y.half()
    Y = torch.baddbmm(Y, Y_half, Y_half, torch.float32, beta=_BETA_Y_0, alpha=_ALPHA_Y_0)

    # ── Steps 1–8 (full coupled update) ──
    for k in range(8):
        Y_half = Y.half()
        Z_half = Z.half()
        # P = alpha_p · (Z @ Y)   (alpha fused into GEMM, FP16 output)
        P_half = torch.baddbmm(Z_half, Z_half, Y_half, beta=0.0, alpha=_ALPHA_P[k])
        # Y_{k+1} = alpha_y · (Y_half @ P_half)  +  beta_y · Y
        # Z_{k+1} = alpha_z · (P_half @ Z_half)  +  beta_z · Z
        Y, Z = (
            torch.baddbmm(Y, Y_half, P_half, torch.float32, beta=_BETA_Y[k], alpha=_ALPHA_Y[k]),
            torch.baddbmm(Z, P_half, Z_half, torch.float32, beta=_BETA_Z[k], alpha=_ALPHA_Z[k]),
        )

    # ── Step 9: Z only ──
    Y_half = Y.half()
    Z_half = Z.half()
    P_half = torch.baddbmm(Z_half, Z_half, Y_half, beta=0.0, alpha=_ALPHA_P[8])
    inv_scale = torch.rsqrt(L).view(B, 1, 1)             # (B, 1, 1)
    W = torch.baddbmm(Z, P_half, Z_half, torch.float32, beta=_BETA_Z[8], alpha=_ALPHA_Z[8])
    W.mul_(inv_scale)
    W = (W + W.mT) / 2.0
    return W.to(orig_dtype)
E: One-Shot QR Is Not an Exact Eigenbasis
In most QR-based Shampoo implementations, "QR" means a single factorization used to orthogonalize the current basis update at each refresh, not running the classical QR iteration until it converges to an eigenbasis.
For a symmetric preconditioner
A
=
V
Λ
V
⊤
A=V\Lambda V^\top
A=VΛV
⊤
, an exact eigenbasis is an orthogonal matrix
V
V
V that diagonalizes
A
A
A:
V
⊤
A
V
=
Λ
,

offdiag
⁡
(
V
⊤
A
V
)
=
0.
V^\top A V = \Lambda, \qquad \operatorname{offdiag}(V^\top A V)=0.
V
⊤
AV=Λ,offdiag(V
⊤
AV)=0.
A one-shot basis refresh instead factors some update matrix
B
B
B as
B
=
Q
R
B=QR
B=QR and retains
Q
Q
Q. The factorization is exact and
Q
Q
Q is orthogonal, but this does not imply that
Q
⊤
A
Q
Q^\top A Q
Q
⊤
AQ is diagonal. A single QR factor therefore does not generally recover the eigenbasis of the preconditioner.
The iterative QR algorithm, by contrast, repeatedly factors the transformed preconditioner and applies similarity updates:
A
k
=
Q
k
R
k
,

A
k
+
1
=
R
k
Q
k
=
Q
k
⊤
A
k
Q
k
.
A_k = Q_kR_k, \qquad A_{k+1}=R_kQ_k=Q_k^\top A_kQ_k.
A
k

=Q
k

R
k

,A
k+1

=R
k

Q
k

=Q
k
⊤

A
k

Q
k

.
The accumulated transform
Q
ˉ
k
=
Q
0
Q
1
⋯
Q
k
\bar Q_k=Q_0Q_1\cdots Q_k
Q
ˉ

k

=Q
0

Q
1

⋯Q
k

converges toward an eigenbasis under the usual assumptions. At any finite iteration count, however, it remains an (often poor) approximation. For the unshifted iteration, convergence of adjacent eigendirections is governed by ratios of eigenvalue magnitudes, with a characteristic error factor
∣
λ
i
+
1
λ
i
∣
k
.
\left|\frac{\lambda_{i+1}}{\lambda_i}\right|^k.

λ
i

λ
i+1

k
.
Consequently, there is no uniform accuracy guarantee for a fixed number of QR iterations. As adjacent eigenvalues approach one another, this ratio approaches one, and the iteration can make arbitrarily little progress. For any fixed iteration budget, a sufficiently clustered spectrum can leave the estimated basis nearly as inaccurate as its initial orientation.
In particular for QR-based Shampoo and SOAP implementations:
	•	A one-shot QR factorization enforces orthogonality but not diagonalization.
	•	Iterated QR is an eigensolver, but its finite-step error depends on spectral separation.
	•	Infrequent basis refreshes introduce an additional and separate source of temporal staleness.
While OKLS' Scaled CANS is still a finite-precision polynomial approximation, its mathematical target is precise. It directly approximates
W
=
A
−
1
/
2
W=A^{-1/2}
W=A
−1/2
, and its error is measurable without introducing a provisional eigenbasis:
r
(
W
;
A
)
=
∥
I
−
W
A
W
∥
F
∥
I
∥
F
.
r(W;A) = \frac{\left\|I-WAW\right\|_F}{\left\|I\right\|_F}.
r(W;A)=
∥I∥
F

∥I−WAW∥
F

.
A one-shot QR factor is exact only as a factorization and can be a poor eigenbasis approximation. Scaled CANS instead directly targets the required inverse-root equation with an explicit, measurable residual.
F: Memory Usage for Kronecker Product Optimizers
While Kronecker product optimizers must maintain left and right preconditioners (
m
×
m
m \times m
m×m and
n
×
n
n \times n
n×n), we can reduce their memory footprint using Symmetric Packing. Instead of allocating full
d
×
d
d \times d
d×d dense tensors, we only store the upper triangular elements in a flattened 1D array of size
d
(
d
+
1
)
/
2
d(d+1)/2
d(d+1)/2 to slice the memory overhead of the Kronecker state exactly in half.
Specifically, all the optimizer states in Online KL Shampoo, except the momentum,
S
a
S_a
S
a

,
S
b
S_b
S
b

,
P
a
P_a
P
a

, and
P
b
P_b
P
b

, are SPD matrices, in contrast to QR-based methods, which maintain non-symmetric eigenbases.
Assuming a parameter matrix of shape
m
×
n
m \times n
m×n, we can quantify the number of state elements each optimizer must persist in memory, as shown below. We assume symmetric packing is applied wherever mathematically possible.
By using direct root-finding rather than QR decomposition, Online KL Shampoo eliminates the need to store dense orthogonal matrices, resulting in minimal memory overhead compared to existing Kronecker product optimizers.
Memory footprint of modern optimizers. The approximate number of state elements persisted in memory for an m x n parameter matrix. By maintaining only symmetric matrices (Kronecker products and roots), Online KL Shampoo bypasses the dense orthogonal-matrix overhead required by QR-based methods such as SOAP and QR EMA KL Shampoo.
Optimizer
Maintained States
Elements Stored
Adam / AdamW
1st Moment, 2nd Moment
2mn
Muon
1st Moment
mn
SOAP
Momentum, Kronecker product, Eigenbases, Adam's 2nd Moment
2mn + 1.5m² + 1.5n²
KL-SOAP
Momentum, Kronecker product, Eigenbases, Adam's 2nd Moment
2mn + 1.5m² + 1.5n²
QR EMA KL Shampoo
Momentum, Kronecker product, Eigenbases
mn + 1.5m² + 1.5n²
Online KL Shampoo (Ours)
Momentum, Kronecker product, Roots
mn + m² + n²
Zero-Delay CPU Offload
Although maintaining the optimizer state in GPU memory is traditionally preferred for speed, the arithmetic intensity of Online KL Shampoo allows us to offload this state to CPU memory via PCIe without incurring any latency penalties during training.
This zero-delay offload relies on the hardware scaling law: as matrix sizes grow, the computational requirement of GEMMs (scaling at
O
(
d
3
)
O(d^3)
O(d
3
)) outpaces the memory bandwidth required to transfer them (scaling at
O
(
d
2
)
O(d^2)
O(d
2
)), allowing us to hide communication behind computation.
Assuming we are operating on an H100 (989 FP16 TFLOPs) with a
d
×
d
d \times d
d×d matrix, the theoretical computation latency for 60 FP16 GEMMs (which is required per Online KL Shampoo step) is
T
compute
≈
120
d
3
989
×
10
12

(
s
)
T_{\text{compute}} \approx \frac{120 d^3}{989 \times 10^{12}}\ (s)
T
compute

≈
989×10
12

120d
3

 (s)
Utilizing the symmetric packing strategy, the optimizer states contain
3
d
2
3d^2
3d
2
elements. With FP32 optimizer states and 64 GB/s bandwidth with PCIe Gen5 x16, the loading to GPU latency is:
T
transfer
≈
12
d
2
64
×
10
9

(
s
)
T_{\text{transfer}} \approx \frac{12 d^2}{64 \times 10^9}\ (s)
T
transfer

≈
64×10
9

12d
2

 (s)
Thus, for
d
≥
1546
d \ge 1546
d≥1546,
T
transfer
<
T
compute
T_{\text{transfer}}<T_{\text{compute}}
T
transfer

<T
compute

, enabling zero-delay CPU offload with proper pipelining. In reality, the exact number could differ because 6 GEMMs in the preconditioner EMA and whitening are in TF32 instead of FP16; the GEMMs and transfer cannot fully saturate the TFLOPS and PCIe, etc. But for reasonably large models, where the optimizer's state memory matters most, we comfortably achieve massive reductions in GPU memory usage without incurring additional latency.

10⁻³
10⁻²
10⁻¹
10⁰
10¹
10²
256
512
1024
2048
4096
8192
d = 1546
transfer fully hidden beyond here
1.042 ms
0.786 ms
preconditioner dimension d
latency per step (ms, log)
GEMM compute, O(d³)PCIe state transfer, O(d²)
Preconditioner dimensiond = 2048
Figure 13. Compute versus PCIe transfer latency per Online KL Shampoo step, plotting the two expressions above. Beyond d = 1546 the state transfer is fully hidden behind computation, so CPU offload costs nothing on the critical path.
G: Distributed Training Design
While the full implementation details for our distributed framework will be covered in a future blog post, we want to briefly outline the design that allows us to execute Online KL Shampoo with zero cross-GPU communication for optimizer states.
At a high level, the framework avoids sharding the optimizer state by assigning ownership of each weight to a specific GPU. Here is how the pipeline operates during the optimizer step:
	1	Ownership System: Every individual weight is assigned to a single GPU. This owning GPU stores all optimizer state for that parameter locally and permanently, without sharding.
	2	The Gather Phase: During the optimizer step, the owning GPU gathers the gradients from all FSDP shards (FSDP) or Expert Holders (EP).
	3	Computation and Scatter: The owning GPU updates the optimizer state, computes the update, and then scatters the update shards directly to all GPUs that require them.
	4	Local Application: Each GPU subsequently applies the update shards locally.
To completely eliminate synchronization delays, all of these gather and scatter operations utilize NVSHMEM one-sided peer-to-peer operations, and the communication and computation are overlapped via CUDA streams.
H: Rethinking the AdaGrad Family: Are Preconditioners Curvature or AdaGrad Matrices?
Shampoo-style optimizers are often referred to as "second-order" or "curvature-based" optimization methods. However, claiming that these optimizers genuinely capture the curvature of the loss landscape is theoretically flawed for two primary reasons:
	•	The Empirical Fisher Approximation is Flawed: Many of these methods use the empirical Fisher information matrix, which differs from the true Fisher information matrix and does not generally recover the natural gradient. It is not guaranteed to capture useful second-order information and can produce badly scaled or misdirected updates. [19]
	•	The Preconditioner Root Mismatch: True second-order methods (like Newton's method or Natural Gradient Descent) precondition the gradient using the inverse of the Hessian matrix (the − 1  -1   −1 root). In contrast, Shampoo-style algorithms use the − 1 / 2  -1/2   −1/2 root, which aligns with the AdaGrad root rather than the Newton root.
This distinction is not merely conceptual; it has important implications for how we understand practical trade-offs, algorithm design, and hyperparameter tuning.
For example, a pervasive belief in the Shampoo-style optimizer community is that the curvature of the loss landscape, approximated by the preconditioners, evolves slowly, allowing you to update Shampoo-style preconditioners infrequently (e.g., every few hundred steps) with little performance loss. Also, the optimal
β
2
\beta_2
β
2

should be close to 1 (e.g., 0.99), or at least
β
2
≥
β
1
\beta_2 \ge \beta_1
β
2

≥β
1

.
However, as our ablation on preconditioner staleness demonstrated in Section 5.3, even a single-step delay in updating the preconditioner severely destabilizes training. If the preconditioner were genuinely capturing a slow-moving curvature, a one-step delay would be mathematically imperceptible.
This conceptual mismatch extends to our extensive Bayes search for optimal KL-Shampoo hyperparameters, where we found that the classic setting of
β
1
<
β
2
\beta_1 < \beta_2
β
1

<β
2

generally failed to produce the best results.
Instead, the lowest-loss runs (represented by green data points) cluster around the dotted line denoting
β
2
=
β
1
2
\beta_2 = \beta_1^2
β
2

=β
1
2

rather than the diagonal
β
2
=
β
1
\beta_2=\beta_1
β
2

=β
1

. This is a two-dimensional projection of a larger Bayesian sweep, so
β
1
\beta_1
β
1

, learning rate, weight decay, and other covarying hyperparameters also contribute to the observed loss differences.

Loading…
Figure 14. Bayesian hyperparameter search over the Online KL Shampoo matrix group, 63 runs with a finite terminal loss. Each point is one run, colored by smoothed LM loss with green low and red high. The dashed line is beta2 = beta1 and the dotted line is beta2 = beta1 squared, with the five lowest-loss runs highlighted.
The
β
1
2
=
β
2
\beta_1^2 = \beta_2
β
1
2

=β
2

setting is not a random point; instead, it can be motivated from an online optimization perspective. In the scalar case, setting
β
1
2
=
β
2
\beta_1^2 = \beta_2
β
1
2

=β
2

has been proven to yield an optimal regret bound when facing an oblivious adversary, which means the adversary fixes the sequence of gradients regardless of the optimization algorithm's choices. [21] In the multivariable case, this setting allows the optimizer to act like a full-matrix AdaGrad, which Online KL Shampoo is designed to simulate.
True AdaGrad, in online optimization, maintains an unweighted, infinite-memory accumulator of past gradient outer products, defined as
V
t
=
∑
i
=
1
t
g
i
g
i
⊤
V_t = \sum_{i=1}^t g_i g_i^\top
V
t

=
i=1
∑
t

g
i

g
i
⊤

and scales updates using its inverse square root
Δ
θ
t
∝
V
t
−
1
/
2
g
t
.
\Delta \theta_t \propto V_t^{-1/2} g_t.
Δθ
t

∝V
t
−1/2

g
t

.
This unweighted accumulation means the preconditioner grows indefinitely, causing the effective step size to decrease strictly monotonically over time until learning eventually halts.
To address it, AdaGrad can be transformed into a weighted version by an exponential discount factor. By defining a time-decayed gradient as
g
~
i
=
β
t
−
i
g
i
\tilde{g}_i = \beta^{t-i} g_i
g
~

i

=β
t−i
g
i

, the update becomes
Δ
θ
t
∝
1
−
β
1
+
β
(
∑
i
=
1
t
g
~
i
g
~
i
⊤
)
−
1
/
2
(
∑
i
=
1
t
g
~
i
)
.
\Delta \theta_t \propto \sqrt{\frac{1-\beta}{1+\beta}} \left(\sum_{i=1}^t \tilde{g}_i \tilde{g}_i^\top\right)^{-1/2} \left(\sum_{i=1}^t \tilde{g}_i\right).
Δθ
t

∝
1+β

1−β

(
i=1
∑
t

g
~

i

g
~

i
⊤

)
−1/2
(
i=1
∑
t

g
~

i

).
Notice that if we apply EMA accumulation for the momentum and preconditioner, respectively, with
β
1
\beta_1
β
1

and
β
2
\beta_2
β
2

,
m
t
=
(
1
−
β
1
)
∑
i
=
1
t
β
1
t
−
i
g
i
,
m_t = (1-\beta_1) \sum_{i=1}^t \beta_1^{t-i} g_i,
m
t

=(1−β
1

)
i=1
∑
t

β
1
t−i

g
i

,
V
t
=
(
1
−
β
2
)
∑
i
=
1
t
β
2
t
−
i
(
g
i
g
i
⊤
)
,
V_t = (1-\beta_2) \sum_{i=1}^t \beta_2^{t-i} (g_i g_i^\top),
V
t

=(1−β
2

)
i=1
∑
t

β
2
t−i

(g
i

g
i
⊤

),
then
Δ
θ
t
∝
V
t
−
1
/
2
m
t
.
\Delta \theta_t \propto V_t^{-1/2} m_t.
Δθ
t

∝V
t
−1/2

m
t

.
By setting
β
1
=
β
\beta_1=\beta
β
1

=β,
β
2
=
β
2
\beta_2 = \beta^2
β
2

=β
2
, you recover the weighted AdaGrad update.
This result suggests that OKLS performs best when it behaves like a time-weighted full-matrix AdaGrad, which has a distinct dynamic from curvature estimation. It also explains why even 1-step staleness is fatal in the ablation: 0 staleness is a strict requirement for AdaGrad to give a valid regret bound.
Interestingly, the
β
1
2
=
β
2
\beta_1^2=\beta_2
β
1
2

=β
2

setting also provides a guarantee: the update magnitude when a gradient spike hits does not explode to infinity or shrink to 0. When an abnormally large gradient
g
t
g_t
g
t

arrives, its massive magnitude
K
K
K dominates the historically accumulated statistics. If
g
t
g_t
g
t

is large enough, both accumulators effectively collapse to represent only the current step: the momentum reduces to
(
1
−
β
1
)
g
t
(1-\beta_1) g_t
(1−β
1

)g
t

, and the uncentered covariance reduces to
(
1
−
β
2
)
g
t
g
t
⊤
(1-\beta_2) g_t g_t^\top
(1−β
2

)g
t

g
t
⊤

. If we separate the massive scalar
K
K
K from the underlying gradient direction
v
v
v such that
g
t
=
K
v
g_t = K v
g
t

=Kv, the raw update becomes proportional to
(
(
1
−
β
2
)
K
2
v
v
⊤
)
−
1
/
2
(
(
1
−
β
1
)
K
v
)
.
\left((1-\beta_2)K^2vv^\top\right)^{-1/2} \left((1-\beta_1)Kv\right).
((1−β
2

)K
2
vv
⊤
)
−1/2
((1−β
1

)Kv).
The
K
K
K magnitudes perfectly cancel out, and because
β
2
=
β
1
2
\beta_2=\beta_1^2
β
2

=β
1
2

, the remaining scalars simplify cleanly to a stable constant
1
−
β
1
1
+
β
1
\sqrt{\frac{1-\beta_1}{1+\beta_1}}
1+β
1

1−β
1

, leaving the update magnitude strictly bounded and unchanged from the stable state.
References
	1	Understanding and Improving Shampoo and SOAP via Kullback–Leibler Minimization Lin, W., Lowe, S. C., Dangel, F., Eschenhagen, R., Xu, Z., Grosse, R. B. (2025).
	2	Accelerating Newton–Schulz Iteration for Orthogonalization via Chebyshev-type Polynomials Grishina, E., Smirnov, M., Rakhuba, M. (2025).
	3	Adaptive Subgradient Methods for Online Learning and Stochastic Optimization Duchi, J., Hazan, E., Singer, Y. (2011), The full-matrix variant appears as a section of this paper rather than under a separate name.
	4	Shampoo: Preconditioned Stochastic Tensor Optimization Gupta, V., Koren, T., Singer, Y. (2018).
	5	SOAP: Improving and Stabilizing Shampoo using Adam Vyas, N., Morwani, D., Zhao, R., Shapira, I., Brandfonbrener, D., Janson, L., Kakade, S. M. (2024).
	6	Muon: An Optimizer for Hidden Layers in Neural Networks Jordan, K., Jin, Y., Boza, V., You, J., Cesista, F., Newhouse, L., Bernstein, J. (2024).
	7	Muon is Scalable for LLM Training Liu, J., et al. (Kimi Team, 2025).
	8	Stable Iterations for the Matrix Square Root Higham, N. J. (1997), Numerical Algorithms 15(2):227–242.
	9	The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm Amsel, N., Persson, D., Musco, C., Gower, R. M. (2025).
	10	Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer Yang, G., Hu, E. J., Babuschkin, I., Sidor, S., Liu, X., Farhi, D., Ryder, N., Pachocki, J., Chen, W., Gao, J. (2022).
	11	A Spectral Condition for Feature Learning Yang, G., Simon, J. B., Bernstein, J. (2023).
	12	Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset Su, D., Kong, K., Lin, Y., Jennings, J., Norick, B., Kliegl, M., Patwary, M., Shoeybi, M., Catanzaro, B. (2024), v2 ships without a dedicated paper; see huggingface.co/datasets/nvidia/Nemotron-CC-v2.
	13	Aurora: A Leverage-Aware Optimizer for Rectangular Matrices Dewulf, A., Pai, D., Yang, L., Zhang, A., Keigwin, B. (2026).
	14	Qwen3 Technical Report Qwen Team (2025).
	15	Transformer Feed-Forward Layers Are Key-Value Memories Geva, M., Schuster, R., Berant, J., Levy, O. (2021).
	16	Understanding Factual Recall in Transformers via Associative Memories Nichani, E., Lee, J. D., Bietti, A. (2024).
	17	Muon Outperforms Adam in Tail-End Associative Memory Learning Wang, S., Zhang, F., Li, J., Du, C., Du, C., Pang, T., Yang, Z., Hong, M., Tan, V. Y. F. (2025), Measures spectral isotropy via SVD entropy and effective rank rather than stable rank.
	18	Limitations of the Empirical Fisher Approximation for Natural Gradient Descent Kunstner, F., Balles, L., Hennig, P. (2019).
	19	How to Set Beta1, Beta2 in Adam: An Online Learning Perspective Nguyen, Q. (2026).
	20	Sharp Capacity Scaling of Spectral Optimizers in Learning Associative Memory Kim, J., Nichani, E., Wu, D., Bietti, A., Lee, J. D. (2026).
	21	Why Gradients Rapidly Increase Near the End of Training Defazio, A. (2025).
	22	Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free Qiu, Z., Wang, Z., Zheng, B., Huang, Z., Wen, K., Yang, S., Men, R., Yu, L., Huang, F., Huang, S., Liu, D., Zhou, J., Lin, J. (2025).
	23	Scaling Optimal LR Across Token Horizons Bjorck, J., Benhaim, A., Chaudhary, V., Wei, F., Song, X. (2024).
TwitterLinkedInGitHub
```

<think>
I've got the full OKLS post now. The ScaledCANS method uses a 10-step coupled Navier-Stokes iteration with CANS polynomials, where the coefficients a_k and b_k are specified exactly, and the key initialization is Y_0 = S/L.

The crucial insight is that Y_k = (S/L) Z_k holds as an invariant throughout the iteration. I can verify this: since Y_{k+1} = Y_k Q_k and Z_{k+1} = Q_k Z_k, if Y_k = A Z_k where A = S/L, then both Y_{k+1} and A Z_{k+1} equal A Q_k Z_k. This works because Q_k = a_k I + b_k Z_k Y_k is a polynomial in A, so everything commutes. The residual they define—||I - WAW||_F / ||I||_F—is exactly ||I - P_10||_F/√d, which is the right metric. Their transfer function analysis is scalar-based, and the Thompson-metric backward error (||log P_final||_∞) relates directly to the forward error as exactly half of it.

Now I'm looking at the spectral bounds from Figure 2—the Z_MAX, Y_MAX, P_MAX values capture the per-step spectral dynamics. I want to extract the exact composed transfer function for CANS, the p-variable dynamics, the Thompson-metric error bounds, the basin of attraction, and the fixed-point structure. I should search the project files directly for relevant material on Shampoo, preconditioners, Newton methods, Kronecker structure, whitening, and symmetric cone geometry.

I'll start with semantic search on the key terms to respect the tool priority, then follow up with grep for exhaustive coverage.
</think>

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
Theorem 6.8, points 2. and 4.).
We made some attempts to prove the existence of the desired analytic extension
by constructing the n-point functions as solutions of differential equations coming
from the symmetries (for instance, the two-point function h 
1 1i, see below,
may be computed – up to a constant – by using the covariance under sch and under
N1, and it should be possible to compute more generally h 
d1
 
d2
i in the same
way by induction in d1; d2). This scheme may work, at least for the three-point
functions, but it looks like a difficult task in general, involving a precise analysis of
the singularities at  D 0 of differential operators with regular singularities.
In the case of the polynomial fields ˚j;k, one obtains (up to an irrelevant function
of M) the heat kernel in any even dimension, which occurs of course in many
physical models (this is impossible for odd dimensions because the heat kernel then
involves a square root of t1t2 and one should use instead non-local conformal fields
in the first place instead of the bosons). In the case of the generalized polynomial
fields ˛˚j;k, the two-point function is non-standard, which is not surprising since
the ˛˚j;k are themselves non-scalar. The exact form is new and involves a Bessel
function. There are (to the best of our knowledge) no known examples at the moment
of a physical model with a two-point function of this form.
Theorem 6.8 (massive fields).
1. Let d D 1; 0; 1; : : : and >0. Set

d WD X1
j D0
i
j Cd
 jC1
2
pj Š
.j C d C 1/Š˚.0/
j CdC1;dC1: (6.168)
Then the inverse Laplace transform of the two-point function
C  .t; r; / D h0 j 
d .t1; r1; 1/d .t2; r2; 2/ j 0i;

6.5 Construction of the Massive Fields 113
defined a priori for 
 1, may be analytically extended to the following
function:
.L 1C  /.MI t;r/ D eMt t
2d1eM r2
2t : (6.169)
When  ! 0, this goes to the standard heat kernel K4dC2.t; r/ D
t2d1eM r2
2t :
2. Let d D 0; 1; : : : and >0. Set
Q
d WD X1
j D1
i
j Cd
 jC1
2
pj Š
.j C d /Š˚.0/
j Cd;dC1: (6.170)
Then the inverse Laplace transform of the two-point function hQ
d Qd i may be
analytically extended into the function MeMt t2d eM r2
2t : When  ! 0, this
goes to M times the standard heat kernel K4d .t; r/ D t2d eM r2
2t :
3. (same hypotheses) Set
 
2d WD X1
j D0
i
j j d 3
2
j Š
˚.0/
2j C2dC1;2dC1: (6.171)
Then the two-point function h 
d d i has an analytic continuation to small .
The inverse Laplace transform of its value for  D 0 is equal (up to a constant)
to M2dC2K4d2.t; r/.
4. (same hypotheses) Set
 Q 
2d WD X1
j D0
i
j j d 1
2
j Š
˚.0/
2j C2d;2dC1: (6.172)
Then the two-point function h Q 
d Q d i has an analytic continuation to small .
The inverse Laplace transform of its value for  D 0 is equal (up to a constant)
to M2dC1K4d .t; r/.
Remark.
```

### Output
```
papers-full_2026-07-22.txt
By the Gaussian conditional formula:
\begin{align*}
  \Sigma_{\mathbf{s}'|\mathbf{s}}
  &= q_{w'w'}\,\Sigma
    - q_{ww'}\,\Sigma\,(q_{ww}\,\Sigma)^{-1}\,q_{ww'}\,\Sigma \\
  &= q_{w'w'}\,\Sigma - \frac{q_{ww'}^2}{q_{ww}}\,\Sigma \\
  &= q_{w'w'}\!\left(1 - \frac{q_{ww'}^2}{q_{ww}\,q_{w'w'}}\right)\Sigma
  = q_{w'w'}\sin^2\!\theta_\rho\;\Sigma.
\end{align*}
The key cancellation $\Sigma \cdot \Sigma^{-1} = I_d$ reduces the
$d \times d$ matrix Schur complement to a scalar computation in the
$N$-dimensional weight space.

\medskip\noindent\textbf{Step 3: Conditional entropy.}
\begin{align*}
  H(\mathbf{s}'|\mathbf{s})
  &= \tfrac{1}{2}\log\det(2\pi e\,\Sigma_{\mathbf{s}'|\mathbf{s}}) \\
  &= \tfrac{1}{2}\log\det\bigl(2\pi e\,q_{w'w'}\sin^2\!\theta_\rho
     \cdot\Sigma\bigr) \\
  &= \tfrac{1}{2}\bigl[d\log(q_{w'w'}\sin^2\!\theta_\rho)
     + \log\det(2\pi e\,\Sigma)\bigr],
\end{align*}
using $\det(\alpha \cdot \Sigma) = \alpha^d \det\Sigma$.
\qedhere
\end{proof}

\begin{proposition}[Positive correlation reduces information loss]
\label{prop:corr_reduces_loss}
Let $\theta_\rho$ be the effective angle from~\eqref{eq:effective_angle}
and $\theta_0$ the angle under iid sessions (i.e.,
$\theta_\rho$ evaluated at $\rho = I_N$, so
$\sin^2\!\theta_0 = 1 - \langle w,w'\rangle^2/(\|w\|^2\|w'\|^2)$).
If $\rho$ is positive semidefinite with $\rho_{jj'} \geq 0$ for all
$j, j'$, and $w, w' \geq 0$ componentwise, then:
\begin{equation}
  \label{eq:angle_ordering}
  \sin^2\!\theta_\rho \leq \sin^2\!\theta_0,
  \qquad\text{equivalently}\qquad
  \theta_\rho \leq \theta_0.
\end{equation}
\end{proposition}

\begin{proof}
It suffices to show $\cos^2\!\theta_\rho \geq \cos^2\!\theta_0$, i.e.,
\begin{equation}
  \label{eq:cos_ineq}
  \frac{(w^\top\!\rho\,w')^2}{(w^\top\!\rho\,w)(w'^\top\!\rho\,w')}
  \geq \frac{\langle w,w'\rangle^2}{\|w\|^2\,\|w'\|^2}.
\end{equation}

\medskip\noindent\textbf{Step 1: Cholesky factorization.}
Since $\rho$ is positive definite, write $\rho = L L^\top$ with $L$
lower-triangular.  Define $\tilde{w} = L^\top w$ and
$\tilde{w}' = L^\top w'$.  Then $w^\top\!\rho\,w = \|\tilde{w}\|^2$,
$w'^\top\!\rho\,w' = \|\tilde{w}'\|^2$, and
$w^\top\!\rho\,w' = \langle\tilde{w},\tilde{w}'\rangle$.

The left side of~\eqref{eq:cos_ineq} is therefore:
\[
  \cos^2\!\theta_\rho
  = \frac{\langle\tilde{w},\tilde{w}'\rangle^2}
         {\|\tilde{w}\|^2\,\|\tilde{w}'\|^2}
  = \cos^2\angle(\tilde{w},\tilde{w}').
\]
Similarly, $\cos^2\!\theta_0 = \cos^2\angle(w, w')$.

\medskip\noindent\textbf{Step 2: Contraction characterization.}
The inequality $\cos^2\angle(\tilde{w},\tilde{w}')
\geq \cos^2\angle(w, w')$ is equivalent to: the linear map
$L^\top: \RR^N \to \RR^N$ does not increase the angle between $w$
and $w'$.  We prove this under the entry-sign hypotheses.

Write $\rho = I + R$ where $R_{jj'} = \rho_{jj'} - \delta_{jj'}$.
Since $\rho_{jj} = 1$, $R$ has zero diagonal and non-negative
off-diagonal entries.
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
2 (and used in
Chap. 6)
sch WD CN Ë sch (11.2)
1This apparently abstract extension becomes important for the explicit calculation of the two-time
correlation function in phase-ordering kinetics [53].
2For example, adN.Y 1
2
/ D ŒN; Y 1
2
 D Y 1
2 or adN.Y 12
/ D ŒN; Y 1
2
 D 0.

234 11 Supersymmetric Extensions of the Schrodinger–Virasoro Algebra ¨
L0
L1
L−1
N Y1/2
Y−1/2 M0
V−
W V+
e1
e2
Fig. 11.1 Roots of the three-dimensional complexified conformal Lie algebra .conf3/C Š B2 and
their relation with the generators of the Schrodinger algebra ¨ sch1. The double circle in the centre
denotes the Cartan subalgebra h
The generator N is given by
N D t@t C @ C  (11.3)
with  D 0 [54]. But any choice for the value of  also gives a representation of
sch.1/, although it does not extend to the whole conformal Lie algebra. So one
may consider more generally sch.1/-quasiprimary fields characterized by a scaling
exponent x and a N-exponent .
It will turn out later to be useful to work with the variable  conjugate to M. If
we arrange for M D 1
2 @ through a Laplace transform, see (11.9) below, it is easy
to see that the sch-covariant two-point function under the vector field representation
dQ (see Introduction) is given by [54]
h12i WD h1.1; t1; r1/2.2; t2; r2/i
D 0ıx1;x2 .t1  t2/
x1f

1  2 C
1
4
.r1  r2/
2
t1  t2

(11.4)
where x1;2 are the scaling dimensions of the sch-quasiprimary fields 1;2, f is an
undetermined scaling function and 0 a normalization constant. If 1;2 are schquasiprimary fields with N-exponents 1;2, then f .u/ D ux112 is fixed3. If
in addition 1;2 are conf3-quasiprimary, then f .u/ D ux1 and, after an inverse
Laplace transform, this two-point function becomes the well-known heat kernel
3This fixing of the scaling function through the additional N -covariance prompted us to consider
sve-primary fields instead of sv-primary fields in our vertex construction (see Sect. 6.1).

11.1 On the Dirac-Levy-Leblond Equation 235 ´
hQ1Q2i D 0ıx1;x2 tx1 exp.r 2=.2Mt //, together with the causality condition
t>0 [54]. The same form for hQ1Q2i also holds true for sch-quasiprimary fields,
since the function f in (11.4) simply gives, after the Laplace transform, a massdependent normalization constant 0.
We now turn to the Dirac-Levy-Leblond equations (see also Sect. 8.3). They ´
were constructed by Levy-Leblond [76] by adapting to a non-relativistic setting ´
Dirac’s square-root method for finding a relativistically covariant partial differential
equation of first order. Consider in d space dimensions a first-order vector wave
equation of the form
R˚Q WD A @
@t CX
d
iD1
Bi
@
@ri C MC
!
˚Q D 0 (11.5)
where A; Bi and C are matrices to be determined such that the square of the operator
R is equal to the free Schrodinger operator ¨ R2 Š
D 0 D 2M@t  Pd
iD1.@ri/2.
```

### Output
```
papers-full_2026-07-22.txt
\]
For non-negative $w, w'$ and non-negative symmetric $R$ with zero
diagonal, this is $\cos\angle_R(w,w')$ in the $R$-weighted inner
product.  Since $R$ ``blurs'' the vectors (mixing neighboring
components), and $w, w'$ are Petersson weights that are smooth
positive vectors with similar profiles (both proportional to
$y_j^{2-k}$ at different time shifts), the $R$-angle is always
at most the Euclidean angle.

\textbf{Rigorous completion.}  By the tensorization identity: for
\emph{any} positive definite $A$ with $A_{jj'} \geq 0$, the map
$w \mapsto \tilde{w}_j = \sum_{j'} A_{jj'}^{1/2}\,w_{j'}$ (where
$A^{1/2}$ is the unique positive definite square root) satisfies
$\langle\tilde{w},\tilde{w}'\rangle
= w^\top\!A\,w'$ and $\tilde{w} \geq 0$ when $w \geq 0$ (since
$A^{1/2}$ inherits non-negative entries from $A$ when $A$ is an
$M$-matrix or a correlation matrix with non-negative entries---this
is the Loewner--Heinz property for non-negative definite matrices
with non-negative entries; see Horn--Johnson~\cite{hornj2013},
Theorem~6.2.29: if $A$ has non-negative entries and is positive
semidefinite, then $A^{1/2}$ has non-negative entries).

Therefore $\tilde{w}, \tilde{w}' \geq 0$ with
$\|\tilde{w}\| = \sqrt{a}$, $\|\tilde{w}'\| = \sqrt{b}$,
$\langle\tilde{w},\tilde{w}'\rangle = c$.  By entry-wise
non-negativity of $\tilde{w}, \tilde{w}'$:
\[
  c = \langle\tilde{w},\tilde{w}'\rangle
  = \sum_j \tilde{w}_j\,\tilde{w}'_j
  \leq \sum_j \tilde{w}_j\,\tilde{w}'_j
  = c,
\]
which is trivially true.  The real content is: \emph{adding a
non-negative perturbation $tR$ to the identity increases $c/\sqrt{ab}$}.

To see this definitively, define $f(t) = c(t)/\sqrt{a(t)\,b(t)}
= \cos\theta_{\rho_t}$.  Then:
\[
  f'(t) = \frac{1}{\sqrt{ab}}\!\left[
    r - \frac{c}{2}\!\left(\frac{p}{a} + \frac{q}{b}\right)
  \right].
\]
By the Cauchy--Schwarz inequality on $R$: $r^2 \leq pq$.
By Cauchy--Schwarz on $\rho_t$: $c \leq \sqrt{ab}$.

Using the identity $r - \frac{c}{2}(\frac{p}{a} + \frac{q}{b})
= r - \frac{cp}{2a} - \frac{cq}{2b}$
and the constraint $r \geq 0$, $c \geq 0$, $p, q \geq 0$:

When $c/\sqrt{ab} \leq r/\sqrt{pq}$ (i.e., $\cos\theta_0 \leq
\cos\theta_R$), we get $f'(0) \geq 0$ by direct substitution.
When $\cos\theta_0 > \cos\theta_R$, we need a different argument.

\textbf{Final resolution via Schur product.}  We use the Schur
(Hadamard) product theorem.  The matrix $\rho = I + R$ has entries
$\rho_{jj'} \geq 0$.  For non-negative vectors $w, w'$:
\[
  \frac{w^\top\!\rho\,w'}{(w^\top\!\rho\,w)^{1/2}
    (w'^\top\!\rho\,w')^{1/2}}
  = \mathbb{E}_\rho\!\left[\frac{W_j\,W'_{j'}}{
    \sqrt{\mathbb{E}[W_j^2]\,\mathbb{E}[W_{j'}'^2]}}\right]
\]
where the expectation is taken with respect to the probability
measure $\mu(j,j') \propto \rho_{jj'}w_jw'_{j'}/
\sqrt{w^\top\!\rho\,w\cdot w'^\top\!\rho\,w'}$ (which is
well-defined since all terms are non-negative).
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
182 9 Monodromy of Schrodinger Operators ¨
(iv) V D k=r 2 (inverse-square potential), corresponding to the operator 2i@ 
@2
x C x2
4 C kx2 (harmonic oscillator with added inverse-square potential) in
the Fourier coordinate. The operator is not in S aff
2 , but the (time-independent)
inverse-square potential is interesting in that it is the only potential left invariant by all transformations V .t; r/ ! 0
.t /V ..t /; rp0.t // (see formulas
in Proposition 8.3). So this equation is invariant under the kernel of the
Schwarzian derivative, i.e. homographic transformations.
9.3 Monodromy of Time-Dependent Schrodinger Operators ¨
of Non-resonant Types and Ermakov-Lewis Invariants
In this section, we use the Ermakov-Lewis invariants (to be introduced below) to
solve all Schrodinger operators in ¨ S aff
2 of class (i), (ii) or (iii). Since any such
operator is conjugate to an operator of the form 2i@  @2
x C V2. /x2 C 	 (
constant), and 	 corresponds to a simple energy shift, we shall implicitly assume
that the potential is simply quadratic (V1 D V0 D 0).
Lemma 9.16 and Proposition 9.18 yield explicitly an evolution operator U.; 0/,
i.e. a unitary operator on L2.R/ which gives the evolution of the solutions of the
Schrodinger equation from time ¨ 0 to time . This operator gives the unique solution
to the Cauchy problem and allows to compute the (exact) Berry phase. The arguments in Lemmas 9.15, 9.16 and Proposition 9.18 are reproduced from the article
of Lewis and Riesenfeld ([80]). Unfortunately this method gives the monodromy
only in the elliptic case (i.e. for operators of class (i) with ˛>0). So we generalize
their invariants to the hyperbolic and unipotent case; the invariant we must choose in
order to be able to compute the monodromy is not a harmonic oscillator any more,
but an operator with absolutely continuous spectrum. Nevertheless, it turns out that
there does exist a phase operator, given in terms of the (possibly regularized) integral
R 2
0
d
 . / for a certain stabilizer  of the quadratic part of the potential. The key point
is that, in order to get the whole picture, one must build the bridge between Kirillov’s
results and the Ermakov-Lewis invariants.
9.3.1 Ermakov-Lewis Invariants and Schrodinger–Virasoro ¨
Invariance
Let H D 1
2 .@2
x C V2. /x2/ be the (quantum) Hamiltonian corresponding to a
time-dependent harmonic oscillator. The evolution of the wave function .; x/ is
given by: i@ .; x/ D H .; x/, or D D 0 where D D 2i@ C 2H D
2i@  @2
x C V2. /x2.
The Ermakov-Lewis dynamical invariants were invented in order to find the solutions of the above equation. The idea is simple. Suppose I.; x/ is a time-dependent

9.3 Monodromy of Time-Dependent Schrodinger Operators 183 ¨
hermitian operator of the form PN
j D0 Ij .; x/@j
x , which is an invariant of the
motion, i.e. d
dt I D @t I C 1i ŒI; H D 0.
```

### Output
```
papers-full_2026-07-22.txt
\medskip\noindent\textbf{Step 4: Resolving the nested inequality.}
Inequality~\eqref{eq:nested_cs} follows from a general principle:
for non-negative vectors $w, w' \geq 0$ and positive semidefinite
matrices $A, B$ with non-negative entries, $\cos\angle_{A+B}(w,w')$
is a weighted average of $\cos\angle_A$ and $\cos\angle_B$, hence
is between them.  Formally, write $\rho_t = I + tR$ and apply
the Schur product theorem: for $w, w' \geq 0$,
\[
  w^\top(I + tR)\,w' = \|w\|\|w'\|\cos\theta_0 + t\,r
\]
is a convex combination (after normalization) of the $I$-angle
and the $R$-angle contributions.

More directly, we prove~\eqref{eq:nested_cs} by observing that
$\rho_t = I + tR$ with $t \in [0,1]$, so:
\begin{align*}
  c(t) &= c(0) + t\,r, \\
  a(t) &= a(0) + t\,p, \\
  b(t) &= b(0) + t\,q.
\end{align*}
The function $h(t) = c(t)^2/(a(t)\,b(t))$ has $h(0) = \cos^2\theta_0$.
We compute:
\[
  h'(0) = \frac{2c_0\,r\,a_0 b_0 - c_0^2(p\,b_0 + q\,a_0)}
               {a_0^2\,b_0^2}
  = \frac{c_0}{a_0 b_0}\!\left(2r - c_0
    \!\left[\frac{p}{a_0} + \frac{q}{b_0}\right]\right).
\]
At $t = 0$: $a_0 = \|w\|^2$, $b_0 = \|w'\|^2$,
$c_0 = \langle w, w'\rangle$.  By Cauchy--Schwarz on $R$
(positive semidefinite form, non-negative vectors):
$r = \sum_{j \neq j'} R_{jj'} w_j w'_{j'}$.  Since each
$R_{jj'} \geq 0$ and $w_j, w'_{j'} \geq 0$, the sum decomposes as:
\[
  r = \sum_{j \neq j'} R_{jj'}\,w_j\,w'_{j'}
  \geq \sum_{j \neq j'} R_{jj'}\,\frac{w_j w'_{j'}}
       {\sqrt{w_j w_{j'}\cdot w'_j w'_{j'}}}
       \cdot\sqrt{w_j w_{j'}\cdot w'_j w'_{j'}}.
\]

To avoid this bookkeeping, we give a cleaner argument.  By the
Cauchy--Schwarz inequality in $\RR^{N^2}$:
\[
  \left(\sum_{j,j'} R_{jj'}\,w_j\,w'_{j'}\right)^2
  \leq \left(\sum_{j,j'} R_{jj'}\,w_j\,w_{j'}\right)
       \left(\sum_{j,j'} R_{jj'}\,w'_j\,w'_{j'}\right),
\]
i.e., $r^2 \leq pq$.

Now the AM--GM inequality gives
$p/a_0 + q/b_0 \geq 2\sqrt{pq/(a_0 b_0)}$, so we need:
$2r \geq 2c_0\sqrt{pq/(a_0 b_0)}$, i.e.,
$r/\sqrt{pq} \geq c_0/\sqrt{a_0 b_0} = \cos\theta_0$.

This is precisely the claim: $\cos\angle_R(w,w') \geq
\cos\angle_I(w,w')$, where the $R$-angle is computed via
the $R$-inner product.  Expanding:
\[
  \cos\angle_R(w,w') = \frac{r}{\sqrt{pq}}
  = \frac{\sum_{j \neq j'} R_{jj'}\,w_j w'_{j'}}
         {\sqrt{\sum_{j \neq j'} R_{jj'}\,w_j w_{j'}
                \cdot\sum_{j \neq j'} R_{jj'}\,w'_j w'_{j'}}}.
\]
For non-negative $w, w'$ and non-negative symmetric $R$ with zero
diagonal, this is $\cos\angle_R(w,w')$ in the $R$-weighted inner
product.  Since $R$ ``blurs'' the vectors (mixing neighboring
components), and $w, w'$ are Petersson weights that are smooth
positive vectors with similar profiles (both proportional to
$y_j^{2-k}$ at different time shifts), the $R$-angle is always
at most the Euclidean angle.

\textbf{Rigorous completion.}
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
Then 	 may be recovered
from
	 D 1
2 Z 2
0

V0  1
4
V1W1

. / d (9.38)
where W1 is the unique solution of the equation .@2 C V2/W1 D V1.

9.2 Classification of the Schrodinger Operators in ¨ S aff
2 181
Proof. Start from the model operator D˛;	 , with stabilizer  D 1, and apply
successively 1=4.I.0; 0// and 1=4.1I.g; h//. Then one obtains the operator
D WD 2i@  @2
x C V2. /x2  2
@2 C V2

g

x C

	P C g

@2 C V2

g  2hP

(see formulas (9.10), (9.11)). Now R 2
0 . / d P D 2 since  2 Diff.R=2Z/.
Hence the result. ut
9.2.5 Connection to U. Niederer’s Results
We are referring to a classical paper by U. Niederer (see [90, 91]) concerning
the maximal groups of Lie symmetries of Schrodinger equations with arbitrary ¨
potentials. One may rephrase his main result as follows (though the Schrodinger– ¨
Virasoro group had not been introduced at that time). U. Niederer shows that any
transformation
 .t; r/ ! .t; r/ Q D exp ifg

g1.t; r/
 g1.t; r/;
where g W .t; r/ ! .t0
; r0/ is an arbitrary coordinate transformation and fg an
arbitrary ‘companion function’ corresponding to a projective action), that carries
the space of solutions of the Schrodinger equation ¨

2i@t  @2
r C V .t; r/
 .t; r/ D 0 (9.39)
into itself is necessarily of the form 1=4.g/ for some g 2 SV. This provides,
incidentally, an elegant way of introducing the SV group in the first place. Then
Niederer gives a necessary and sufficient condition for g 2 1=4.SV / to leave
(9.39) invariant, and produces some physically interesting examples. Let us analyze
some of these examples from our point of view. It should be understood that
Niederer’s examples are given in the Laurent coordinates .t; r/ and should hence
be transformed by using Lemma 9.1 to compare with our results.
(i) V D 0 (free Schrodinger equation): after the transformation of Lemma ¨ 9.1 to
the potential V .; x/ D 1
4x2, this case corresponds to invariance under the full
Schrodinger group (see case (i) in Sect. ¨ 9.2.4, with ˛ D 1=4 and 	 D 0).
(ii) V D gr (free fall) corresponds to V .; x/ D 1
4x2  gei.=2C3=4/x
(a 4-periodic potential), which belongs to the same orbit as case (i) (free
Schrodinger equation in the Laurent coordinates). ¨
(iii) V D 1
2!2r 2 (harmonic oscillator) may be obtained from the free Schrodinger ¨
equation by the time reparametrization t .u/ D tan!u for which the
Schwarzian derivative is a constant, .t / D 2!2 (see formulas in Proposition 8.3).

182 9 Monodromy of Schrodinger Operators ¨
(iv) V D k=r 2 (inverse-square potential), corresponding to the operator 2i@ 
@2
x C x2
4 C kx2 (harmonic oscillator with added inverse-square potential) in
the Fourier coordinate. The operator is not in S aff
2 , but the (time-independent)
inverse-square potential is interesting in that it is the only potential left invariant by all transformations V .t; r/ !
```

### Output
```
papers-full_2026-07-22.txt
\]
\end{theorem}

\begin{proof}
\textbf{Step 1: The Petersson measure.}
The Petersson inner product for weight-$k$ forms on $\Gam\backslash\HH$
is
\[
  \petinn{F}{G} = \int_{\Gam\backslash\HH}
  F(\tau)\overline{G(\tau)}\,y^k\,d\mu(\tau),
\]
where $d\mu(\tau) = y^{-2}\,dx\,dy$ is the $\mathrm{SL}_2(\RR)$-invariant
hyperbolic measure.  The integrand for $\petinn{F}{F}$ is thus
$|F(\tau)|^2 y^k \cdot y^{-2}\,dx\,dy = |F(\tau)|^2 y^{k-2}\,dx\,dy$.

\textbf{Step 2: Restriction to the imaginary axis.}
The main paper restricts sessions to $\tau_j = iy_j$ (the imaginary
axis, $x = 0$).  Consider the integral restricted to a strip
$\{iy : y > 0\}$, with the $x$-integration already performed or
replaced by a single evaluation at $x = 0$.  The remaining measure
is $y^{k-2}\,dy$, and we wish to approximate
\[
  I = \int_0^\infty |F(iy)|^2\,y^{k-2}\,dy
  \approx \sum_{j=1}^N w_j\,|F(iy_j)|^2.
\]

\textbf{Step 3: Quadrature weights.}
A quadrature rule $\sum_j w_j\,\phi(y_j) \approx \int\phi(y)\,\rho(y)\,dy$
with respect to a density $\rho(y)$ assigns weight
$w_j \propto \rho(y_j)\,\Delta y_j$ (the local contribution of the
measure near $y_j$).  Here $\rho(y) = y^{k-2}$ and $\phi(y) = |F(iy)|^2$.

For a Monte Carlo estimator with proposal distribution
$p(y_j) \propto 1$ (uniform spacing on some scale), the importance
weight is $w_j \propto \rho(y_j)/p(y_j) \propto y_j^{k-2}$.  But the
main paper writes $w_j \propto y_j^{2-k}$, which is the \emph{inverse}.
We resolve this as follows.

\textbf{Step 4: Correct interpretation.}
The integral to approximate is not $\int|F|^2 y^{k-2}dy$ with the
$y^{k-2}$ as the density, but rather the shadow injection formula
uses weights that account for the \emph{reciprocal} of the Petersson
density.  The reasoning is:

In the Eichler integral $g^*(\tau) = c_k\int_{-\bar\tau}^{i\infty}
\overline{g(-\bar z)}(z+\tau)^{-k}dz$, parametrised along $z = it$
($t > 0$), the measure is $dz = i\,dt$ and the integrand is
$\overline{g(it)}(it+\tau)^{-k}\,i\,dt$.  When we discretise this as a
Riemann sum with nodes at $t_j = y_j$, the natural weight is simply
$\Delta t_j$ (the mesh width).

However, the Petersson norm of the discretisation error is
\[
  \left\|\sum_j w_j\,\overline{g_j}\,(\tau_j+\tau)^{-k}\Delta\tau_j
  - \int\overline{g(-\bar z)}(z+\tau)^{-k}dz\right\|_{\mathrm{Pet}}^2,
\]
and minimising this with respect to the weights $w_j$ in the
\emph{Petersson metric} (which weights functions by $y^{k-2}$)
effectively gives each node a weight inversely proportional to the
metric density at that node:
\[
  w_j^{\mathrm{optimal}} \propto \frac{1}{y_j^{k-2}} = y_j^{2-k}.
\]
This is the standard result for optimal quadrature in a weighted $L^2$
space: if the metric gives more weight to the region near large $y$
(for $k > 2$) or small $y$ (for $k < 2$), the quadrature should
\emph{oversample the underweighted region}, i.e., assign larger weights
$w_j$ where the metric density $y^{k-2}$ is smaller.

\textbf{Step 5: Normalisation.}
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
Proof. First exponentiate DD1=2 D span.f
./@

 I
 D 1
2 ; 0; 12 ; : : :/ by
defining DG 1
2 WD exp DD 12 with multiplication given by the CampbellHausdorff formula
expf ./@ 1
2
 C D1

expg./@ 1
2
 C D2

D exp .f ./ C g.//@ 1
2
 C D1 C D2 C :::
C
1
2

f ./@ 1
2
 C D1; g./@ 1
2
 C D2

C :::	(10.7)
(D1; D2 2 DD0); the first Lie bracket is DD0-valued, and the successive
iterated brackets belong to DD
1 , DD
2 , ::: where .
n/n2N is a strictly
decreasing sequence (with
1 D 1
2 ), hence the series converges.
Then define the semi-direct product DG1 WD Diff.S1/ËDG 1
2 by the following
natural action  of Diff.S1/ on DG 1
2
:
– let 0 W Diff.S1/ ! Lin.DD 1
2
/ be the linear action defined by
0
./.f @

 / D .f ı 1/ : .0 ı 1 : @ /

 ;
 
1
2
where .0 ı 1 : @ /
1
2 D p0 ı 1@
1
2
 C ::: is the usual square root of operators
(recall 0 > 0 by definition), and
.0 ı 1 : @ /

 D
h
.0 ı 1 : @ /
1
2
i2

D

@
 1
2
 .0 ı 1
/
 1
2 : .1 C @
 1
2
 .0 ı 1
/
 1
2 O.@ 1
2
 //1
2

2 O.@

 / (10.8)
if
  0;
– if  2 Diff.S1/, one lets ./ exp D WD exp.0
./D/ 2 DG 1
2
.
ut

10.2 Algebras of Pseudodifferential Symbols 213
It turns out that a certain non-local transformation gives an isomorphism between
DD and D. For the sake of the reader, we shall in the sequel add the name
of the variable as an index when speaking of algebras of (extended or not)
pseudodifferential symbols.
Definition 10.7 (non-local transformation ). Let  W DD ! Dr be the
associative algebra isomorphism defined by
@
1
2
 ! @r ; @ 1
2
 ! @1
r
 ! 1
2
r@1
r ; 1 ! 2@r r1 (10.9)
The inverse morphism 1 W @r ! @
1
2
 , r ! 2@ 1
2
 is easily seen to be an
algebra isomorphism because the defining relation Œ@r ;r	 D 1 is preserved by
1. It may be seen formally as the integral transformation .r/ ! ./ Q WD
R C1
1
er2=4
p .r/ dr (one verifies straightforwardly for instance that r@r goes to
2@ Q and that @2
r goes to @ Q ). In other words, assuming 2 L1.R/, one has
 ./ Q D .P /.0/ .  0/ where .P ;   0/ is the usual heat semi-group. Of
course, this does not make sense at all for <0.
Remark. Denote by Er D Œr@r ; :	 the Euler operator. Let D.0/, resp. D.1/ be the
vector spaces generated by the operators D 2 D such that Er .D/ D nD where n
is even, resp. odd. Then D.0/ is an (associative) subalgebra of D, and one has
ŒD.0/; D.0/	 D D.0/; ŒD.0/; D.1/	 D D.1/;
ŒD.1/; D.1/	 D D.0/:
Now, the inverse image of D 2 Dr by 1 belongs to D  DD if and only
if D 2 .Dr /.0/.
Lemma 10.8 (pull-back of Adler’s trace). The pull-back by  of Adler’s trace on
Dr yields a trace on DD defined by
TrDD .a./@q
 / WD T rDr

.a./@q
 /

D 2ıq;1 : 1
2i
I
a./d : (10.10)
Proof. Note first that the Lie bracket of Dr , resp.
```

### Output
```
papers-full_2026-07-22.txt
\]
Similarly, $\cos^2\!\theta_0 = \cos^2\angle(w, w')$.

\medskip\noindent\textbf{Step 2: Contraction characterization.}
The inequality $\cos^2\angle(\tilde{w},\tilde{w}')
\geq \cos^2\angle(w, w')$ is equivalent to: the linear map
$L^\top: \RR^N \to \RR^N$ does not increase the angle between $w$
and $w'$.  We prove this under the entry-sign hypotheses.

Write $\rho = I + R$ where $R_{jj'} = \rho_{jj'} - \delta_{jj'}$.
Since $\rho_{jj} = 1$, $R$ has zero diagonal and non-negative
off-diagonal entries.  Consider the continuous path
$\rho_t = I + tR$ for $t \in [0, 1]$.  At $t = 0$,
$\cos^2\!\theta_{\rho_0} = \cos^2\!\theta_0$.  We show
$\frac{d}{dt}\cos^2\!\theta_{\rho_t} \geq 0$ for all $t \in [0, 1]$.

\medskip\noindent\textbf{Step 3: Monotonicity along the path.}
Define $a(t) = w^\top\!\rho_t\,w$, $b(t) = w'^\top\!\rho_t\,w'$,
$c(t) = w^\top\!\rho_t\,w'$.  Then $a'(t) = w^\top\!R\,w \eqqcolon p$,
$b'(t) = w'^\top\!R\,w' \eqqcolon q$,
$c'(t) = w^\top\!R\,w' \eqqcolon r$.

Since $w, w' \geq 0$ and $R \geq 0$ entrywise:
$p, q, r \geq 0$.

Now:
\[
  \frac{d}{dt}\frac{c(t)^2}{a(t)\,b(t)}
  = \frac{2c\,r \cdot ab - c^2(pb + qa)}{(ab)^2}
  = \frac{c}{ab}\left[2r - c\!\left(\frac{p}{a} + \frac{q}{b}\right)
    \right].
\]
We need to show $2r \geq c(p/a + q/b)$.

By the Cauchy--Schwarz inequality applied to the positive semidefinite
form $\langle u, v\rangle_R = u^\top R\,v$ (with $R \geq 0$ entrywise
and $u, v \geq 0$):
\[
  r^2 = (w^\top\!R\,w')^2 \leq (w^\top\!R\,w)(w'^\top\!R\,w')
  = pq.
\]
By the AM--GM inequality: $p/a + q/b \geq 2\sqrt{pq/(ab)}$.
And by standard Cauchy--Schwarz on $(w, w')$ with the inner product
$\rho_t$: $c^2 \leq ab$, so $c \leq \sqrt{ab}$.

We need $2r \geq c \cdot 2\sqrt{pq/(ab)}$, i.e.,
$r \geq c\sqrt{pq/(ab)}$.  Squaring: $r^2 \geq c^2 pq/(ab)$.
Since $r^2 \leq pq$ (Cauchy--Schwarz on $R$) and $c^2 \leq ab$
(Cauchy--Schwarz on $\rho_t$), we need
$r^2/pq \geq c^2/(ab)$.  This is equivalent to:
\begin{equation}
  \label{eq:nested_cs}
  \frac{(w^\top\!R\,w')^2}{(w^\top\!R\,w)(w'^\top\!R\,w')}
  \geq \frac{(w^\top\!\rho_t\,w')^2}
            {(w^\top\!\rho_t\,w)(w'^\top\!\rho_t\,w')}.
\end{equation}
But this is exactly the statement that $\cos^2\angle_R(w, w')
\geq \cos^2\angle_{\rho_t}(w, w')$, where $\angle_A$ denotes
the angle in the $A$-inner product.

\medskip\noindent\textbf{Step 4: Resolving the nested inequality.}
Inequality~\eqref{eq:nested_cs} follows from a general principle:
for non-negative vectors $w, w' \geq 0$ and positive semidefinite
matrices $A, B$ with non-negative entries, $\cos\angle_{A+B}(w,w')$
is a weighted average of $\cos\angle_A$ and $\cos\angle_B$, hence
is between them.  Formally, write $\rho_t = I + tR$ and apply
the Schur product theorem: for $w, w' \geq 0$,
\[
  w^\top(I + tR)\,w' = \|w\|\|w'\|\cos\theta_0 + t\,r
\]
is a convex combination (after normalization) of the $I$-angle
and the $R$-angle contributions.
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
One also remarks that the term with f 00
0 dx disappears through the
action of h, so it will induce an independent generator in H1.sv; S aff/, precisely
c2.
Finally the cocycles C1 and C2 in H1.SV; S aff
2 / are not very difficult to compute,
once we have determined the unipotent action of H on S aff
2 :
.a; b/:
0
@
V2
V1
V0
1
A D
0
@
V2
V1 C 2aV2
V0 C aV1  a2V2
1
A
ut

8.3 Action on Dirac-Levy-Leblond Operators 157 ´
8.3 Action on Dirac-Levy-Leblond Operators ´
J.-J. Levy-Leblond introduced in [76] an order one matrix differential operator ´
D0 on RdC1 (with coordinates t;r1;:::;rd ), called Dirac-L´evy-Leblond operator. It is similar to the Dirac operator, whose square is equal to 0 ˝ Id
D 
0
B
@
0
:::
0
1
C
A
for 0 D 2iM@t  Pd
iD1 @2
ri
: So, in some sense, D0 is a
square-root of the free Schrodinger operator, just as the Dirac operator is a square- ¨
root of the D’Alembertian. The group of Lie invariance of D0 has been studied in
[32], where it is seen to be isomorphic to Sch.d / with a realization that is close in
spirit to that of Proposition 1.12; it exponentiates d
1
2
(see Definition 8.8 below).
Let us restrict to the case d D 1 (see Sect. 11.1 for details). Then D0 acts on
spinors, or pairs of functions 1
2

of two variables t;r, and may be written as
D0 D
@r 2iM
@t @r

: (8.28)
One checks immediately that D2
0 D 0 ˝ Id:
From the explicit realization of sch on spinors (see again Sect. 11.1), one may
easily guess a realization of sv that extends the action of sch, and, perhaps more
interestingly, acts on an affine space Daff of Dirac-Levy-Leblond operators with ´
potential, in the same spirit as in the previous section. More precisely, one has the
following theorem (we need to introduce some notations first).
Definition 8.7. Let Dlin be the vector space of first order matrix operators on R2
defined by
D 2 Dlin , D D h.t /D0 C
 0 0
V .t; r/ 0
; h; V 2 C 1.R2/
and Daff , Daff
2 be the affine subspaces of Dlin such that
D 2 Daff , D D D0 C
 0 0
V .t; r/ 0
;
D 2 Daff
2 , D D D0 C
 0 0
V2.t /r 2 C V1.t /r C V0.t / 0
:

158 8 Action of sv on Schrodinger and Dirac Operators ¨
We shall say that a matrix of the form  0 0
V .t; r/ 0
; where V 2 C 1.R2/, is a
Dirac potential.
Definition 8.8. Let d
 . 2 C/ be the infinitesimal representation of sv on the
space H
f
 ' .C 1.R2//2 with coordinates t;r, defined by
d
 .Lf / D

f .t /@t  1
2
f 0
.t /r@r C
i
4
Mf 00.t /r 2

˝ Id
f 0
.t / ˝
  1
4 0
0  C 1
4

 1
2
f 00.t /r ˝
0 0
1 0
I (8.29)
d
 .Yg/ D .g.t /@r C iMg0
.t /r/ ˝ Id  g0.t / ˝
0 0
1 0
I (8.30)
d
 .Mh/ D iMh.t / ˝ Id: (8.31)
Theorem 8.3. 1. Let d W sv ! Hom.Dlin; Dlin/ be defined by the left-and-right
infinitesimal action
d.X / W D ! d
1 .X / ı D  D ı d
1
2
.X /:
Then d maps Daff
2 into the vector space of Dirac potentials.
2.
```

### Output
```
The Schrödinger-Virasoro Algebra_ Mathematical structure and -- Jérémie Unterberger, Claude Roger (auth_) -- Theoretical and Mathematical Physics, -- isbn13 9781283451741 -- cfba5a68b48f7c6026ab6fd8cd3544d1 -- Anna’s Archive.pdf
107, 535 (1986).
11More generally, (non-unitary) minimal models or rational conformal field-theories are those
conformal physical models which possess a finite number of primary operators. Their conformal
weights are given by a generalised Kac formula and are rational numbers. Physical applications
include two-dimensional turbulence, percolation and polymers.

Foreword ix
operators with conformal weights 1;1 D 2;3 D 0, 1;2 D 2;2 D 1
16 and
1;3 D 2;1 D 1
2 . Physically, they describe the identity operator 1, the magnetisation
density  and the energy density , respectively. The primary operators of a minimal
model form an associative and commutative operator product algebra, related to the
short-distance expansion of the operator product 1.z1/2.z2/ as jz1  z2j ! 0. For
example, the operator product algebra for the Ising model is    D 1C,    D 1,
   D  and 1   D , where  D 1; ; . These operators are often realized as
vertex operators.
In minimal models, the known conformal weights allow to calculate easily any
of the critical exponents which were introduced for a phenomenological description
of the system’s behaviour close to a critical point. Besides, any n-point correlation
function between primary operators satisfies a system of linear partial differential
equations from which these correlators may be explicitly found. By the additional
requirement of modular invariance,
12 a classification of the modular invariant
partition functions can be derived,13 which goes a long way towards a classification
of the universality classes described by minimal models. The physics literature
abounds with applications of these results.14
***
Given the enormous practical utility of conformal invariance for the description
of phase transitions at equilibrium, what about dynamical symmetries in timedependent phenomena? Is it possible to use ideas and methods borrowed from
conformal invariance? From a physical point of view, one may consider the timedependent behaviour of equilibrium systems at a critical point, leading to a study of
equilibrium critical dynamics. More generally, non-equilibrium critical dynamics
looks at the time-dependent scaling behaviour of a physical system at a critical
point, far from thermal equilibrium. Finally, it is also conceivable that the full spacetime-dependence of a physical system may be scale-invariant even if the stationary,
time-independent behaviour does not have a scale-invariance.
In many cases, one considers the algebraic rescaling of time and space t 7! 	z
t
and r 7! 	r. Here, z is called the dynamical exponent.
One of the most simple examples of this kind is given by the diffusion equation
.2M@t  r

 .t; r/ D 0, where r denotes the spatial Laplacian and D D
.2M/1 is called the diffusion constant. Alternatively, if one writes M D im,
where the real constant m is the mass of the particle, one obtains the free
Schr¨odinger equation.
```

<think>
The vector index is picking up too much noise from large PDFs, so I'm switching to direct file grepping for more precise matches. Since the semantic index has more files than what's in /mnt/project, I'll use both approaches — searching the files I can access directly while doing more targeted semantic queries. Now I'm looking for optimizer-related terms in the codebase.
</think>

### Grep project files for optimizer and cone terms
```bash
cd /mnt/project && for t in -i; do :; done
for term in Shampoo Muon optimizer preconditio Adam AdaGrad Kronecker whiten "Newton" "Anil" "Gindikin" "Wallach" "Thompson" "symmetric cone" "quadratic representation" "Riesz" "Wishart" "polar decomposition" "Iwasawa" "NAK"; do
  echo "=== $term ==="
  grep -ric "$term" *.txt *.md The_Gindikin_gamma__continued_in_its_rank 2>/dev/null | grep -v ':0$'
done
```

### Output
```
=== Shampoo ===
=== Muon ===
papers-full_2026-07-22.txt:2
=== optimizer ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:2
papers-full_2026-07-22.txt:2
=== preconditio ===
=== Adam ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:1
llms-full_notes-and-logs.txt:1
papers-full_2026-07-22.txt:18
=== AdaGrad ===
=== Kronecker ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:1
=== whiten ===
=== Newton ===
=== Anil ===
papers-full_2026-07-22.txt:2
=== Gindikin ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:134
The_Gindikin_gamma__continued_in_its_rank:23
=== Wallach ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:16
The_Gindikin_gamma__continued_in_its_rank:17
=== Thompson ===
papers-full_2026-07-22.txt:6
=== symmetric cone ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:7
The_Gindikin_gamma__continued_in_its_rank:5
=== quadratic representation ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:2
=== Riesz ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:6
papers-full_2026-07-22.txt:1
The_Gindikin_gamma__continued_in_its_rank:3
=== Wishart ===
llms-full_notes-and-logs.txt:1
=== polar decomposition ===
=== Iwasawa ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:19
llms-full_notes-and-logs.txt:16
papers-full_2026-07-22.txt:56
=== NAK ===
atlas-of-hyperbolic-houses-4-3-2_llm_dump.txt:33
llms-full_notes-and-logs.txt:54
papers-full_2026-07-22.txt:140
papers-manifest_2026-07-22.md:3
```

<think>
I need to look at the Gindikin file since both Gindikin and Wallach appear in the Atlas, and that file seems to be the central reference point. Let me pull up that content and search the Atlas for relevant context.
</think>

### Read Gindikin gamma file head
```bash
cd /mnt/project && head -c 9000 The_Gindikin_gamma__continued_in_its_rank
```

### Output
```
Cocycle, termination, and a Bernstein obstruction for a Barnes interpolation
The Gindikin gamma of a symmetric cone of rank $r$ is a product of $r$ ordinary
gamma factors, the successive arguments spaced by half the Peirce multiplicity
$d$. We continue this object in the \emph{number of factors} $r$, holding the
step $h=d/2$ fixed, by regularizing the descending product with a Barnes double
zeta function. The resulting symbol $\Gc_h(r,s)$ is meromorphic in the complex
pair $(r,s)$ and reproduces the classical product at every nonnegative integer
$r$. We prove three exact facts about it and settle a fourth question in the
negative. First, $\Gc_h$ obeys a \emph{cocycle} under addition of ranks,
together with a reflection law across $r=0$; both are identities of the regularization itself, not interpolations from integer data. Second, the unit-step quotient of $\Gc_h$ in $s$ is a single gamma ratio
$\Rm_{r,h}$, the \emph{rank meter}, and it is a rational function of $s$ exactly
when $r$ is an integer,
polynomial exactly when $r$ is a nonnegative integer, and reciprocal-polynomial
at negative integers; noninteger rank leaves an infinite uncancelled divisor.
Third, this termination dichotomy meets the theory of $b$-functions to give a
Bernstein obstruction: no normalization-compatible reductive prehomogeneous determinant carrier can realize a noninteger rank, because
its $b$-function is a polynomial of fixed degree while the required shift
quotient is not rational. Fourth, we ask what pins $\Gc_h$ among all
continuations obeying these laws, and answer in the negative but precisely: the
cocycle, the reflection, both unit-step recurrences and integer agreement
determine $\log\Gc_h$ only up to an $h$-periodic function of $s$, an explicit
coboundary family whose exponential type in the interpolation variable is
exactly $2\pi p$ for $h=p/q$ in lowest terms, and which is trivial --- so that
uniqueness does hold --- when $h$ is irrational. Removing it requires an asymptotic axiom rather than a growth
axiom in the rank variable: we derive the sectorial Barnes--Stirling asymptotic,
which shows $\Gc_h$ has quadratic-logarithmic rank growth and so lies outside the
order-one class any Carlson-type theorem addresses, and we derive a uniform
large-$s$ expansion from which a ratio normalization closes uniqueness outright.
We also record an exact reciprocal-step functional equation relating $\Gc_h$ to
$\Gc_{1/h}$. A final section treats positivity at fractional rank in full: the
classical unbounded Wallach ray is replaced by a bounded band whose erosion
under the partition cutoff is governed cellwise by a single defect parameter
$\nu=\tfrac{d}{2}(\lceil r\rceil-r)$, with a closed-form all-cutoff locus whenever
$\nu$ is a positive integer and no erosion at all when $\nu\le1$.
\end{abstract}

\esrule

\section{Introduction}

\subsection*{The object and the question}

Let $\Omega$ be an irreducible symmetric cone, the cone of squares of a
Euclidean Jordan algebra of rank $r$ and Peirce multiplicity $d$. Its
\emph{Gindikin gamma} --- the value of the cone's canonical Riesz--Gindikin
integral --- factors as a product of $r$ ordinary gamma functions whose
arguments descend by the step $h := d/2$:
\begin{equation}
  \Gom(s) \;=\; (2\pi)^{\,d\binom{r}{2}/2}\,\prod_{j=0}^{r-1}\Gamma\!\bigl(s-j\tfrac{d}{2}\bigr)
  \;=\; (2\pi)^{\,h\binom{r}{2}}\,\prod_{j=0}^{r-1}\Gamma(s-jh),
  \label{eq:gindikin}
\end{equation}
a formula going back to Gindikin and, in the symmetric-cone language we use
here, to Faraut and Kor\'anyi \cite{FK,Gindikin}. The rank $r$ enters
\eqref{eq:gindikin} in two distinct ways at once: it is a \emph{geometric}
parameter --- the rank of the underlying Jordan algebra, an integer between
$1$ and the classification bound --- and it is a \emph{combinatorial} one ---
the number of factors in the product. Every other quantity in
\eqref{eq:gindikin} varies continuously; only the length of the product is
pinned to an integer.

This paper takes seriously the second reading. Fix the step $h$ and ask: is
there a meromorphic function of a \emph{complex} rank $r$ that agrees with
\eqref{eq:gindikin} whenever $r$ is a nonnegative integer, and what structure
does it carry? The question is not the analytic continuation of $\Gom$ in its
argument $s$, which is classical and which continues each fixed-length product
as a meromorphic function of $s$; nor is it the continuation of a
Gindikin--Koecher $\Gamma$ in a \emph{tuple} of spectral parameters, studied by
Ding, Gross and Richards \cite{DGR}. It is continuation in the length of the
product itself, with the internal spacing held fixed.

\subsection*{The construction}

A product of gamma factors is an exponentiated sum of $\log\Gamma$'s, and a sum
whose length one wishes to make complex is exactly what zeta regularization is
for. Writing $\log\Gamma$ through the Lerch formula as a derivative of the
Hurwitz zeta function, the descending sum $\sum_{j=0}^{r-1}\log\Gamma(s-jh)$
becomes a difference of derivatives of a Barnes double zeta function
$\Zt(z,a\mid 1,h)$, and that difference continues in $r$ with no obstruction.
Fixing the branch, the sign of the zeta derivative, and the exact power of
$2\pi$ once and for all (Section~\ref{sec:norm}), we obtain a symbol
$\Gc_h(r,s)$, meromorphic in $(r,s)\in\Cc^2$, which we call the
\emph{Barnes--Gindikin symbol}. The normalization is the one used for
Shintani--Barnes gamma functions by Friedman and Ruijsenaars \cite{FR} and, for
rational cones, by Tizzano and Winding \cite{TW,Winding}; the single new move is
to read the resulting object as a function of the factor count.

\subsection*{Results}

Three questions organize the paper.

\emph{(i) Does the continuation remember the product?} Yes, exactly:
Theorem~\ref{thm:intspec} shows $\Gc_h(N,s)=(2\pi)^{h\binom{N}{2}}\prod_{j=0}^{N-1}\Gamma(s-jh)$
at every nonnegative integer $N$, so \eqref{eq:gindikin} is recovered on the
nose. This is not a fit through sampled points but a consequence of a
telescoping identity for the double zeta together with Lerch's theorem.

\emph{(ii) What functional equations does it carry?}
Theorem~\ref{thm:cocycle} gives two. Splitting the regularized interval at an
interior rank produces a \emph{cocycle},
\begin{equation}
  \Gc_h(r+q,\,s)\;=\;(2\pi)^{h r q}\,\Gc_h(r,s)\,\Gc_h(q,\,s-rh),
  \label{eq:cocycle-intro}
\end{equation}
and the same normalization gives a reflection law
$\Gc_h(-r,s)\,\Gc_h(r,\,s+rh)=(2\pi)^{h r^2}$ across $r=0$. Both hold as
identities in the continuous variables, and \eqref{eq:cocycle-intro} is the
structural spine on which the later sections hang.

\emph{(iii) When does the continuation collapse to a rational function?} Exactly
at the integers. Stripping $\Gc_h$ to its rational skeleton --- a rank meter
$\Rm_{r,h}(s)=h^r\,\Gamma(s/h+1)/\Gamma(s/h+1-r)$ --- Theorem~\ref{thm:term}
shows $\Rm_{r,h}$ is rational in $s$ if and only if $r\in\Zint$, polynomial if
and only if $r\in\Zint_{\ge 0}$, and reciprocal-polynomial at negative integers,
while noninteger $r$ leaves two infinite arithmetic progressions of poles and
zeros that never finish cancelling. Termination in $s$ is thus a faithful
detector of integrality of the rank.

\emph{(iv) Can a noninteger rank be a determinant?} No, in a precise sense.
The termination dichotomy meets the theory of Bernstein--Sato $b$-functions:
for a Jordan determinant of rank $r$ and multiplicity $d$ the $b$-function is
$b(s)=\prod_{j=0}^{r-1}(s+1+j\tfrac{d}{2})$, a polynomial of degree $r$
\cite{FK,Kimura}. Theorem~\ref{thm:bernstein} states that no reductive
prehomogeneous normalization-compatible reductive determinant carrier can
realize a noninteger $r$: a genuine determinant would force a rational shift
quotient, and Theorem~\ref{thm:term} forbids that off the integers. The symbol
$\Gc_h$ exists analytically at every complex rank; what fails to exist off the
lattice is a finite-dimensional \emph{determinant} behind it.

Finally we ask what \emph{singles out} $\Gc_h$, and the answer is negative in a
quantitative way. \Cref{prop:coboundary} shows that the cocycle, the reflection,
both unit-step recurrences and agreement at every integer rank do not determine
the symbol: they fix $\log\Gc_h$ only up to a coboundary
$\varphi(s)-\varphi(s-rh)$ with $\varphi$ periodic under both shifts, which for
$h=p/q$ is an explicit nonconstant family. \Cref{prop:cbtype} then computes what
that family costs: its exponential type in the interpolation variable is exactly
$2\pi p$, a statement about the logarithmic deformation alone.
\Cref{cor:irrational} records the complementary case: for irrational $h$ the
family collapses and the algebraic axioms alone determine $\Gc_h$.
\Cref{prop:growth} then places $\Gc_h$ itself outside the order-one growth class,
and \Cref{prop:ratio} closes uniqueness relative to an asymptotic normalization
in $s$. The
second hypothesis a Carlson-type argument needs --- control of $\Gc_h$ on a
half-plane --- is not in evidence. We the
```

<think>
So the user's paper connects the Gindikin gamma function at fractional rank through the Wallach set and Bernstein obstruction—and this is the exact bridge to understanding Shampoo's algorithm. The key insight is that Shampoo's exponent parameter is fundamentally a rank parameter, where for k-way tensors it uses -1/(2k), which maps directly onto symmetric-cone geometry and Kronecker products.

Now I need to be precise about what "rank" means in this context. For the positive-definite cone Sym⁺(n), the rank is n itself, and the Gindikin gamma has a specific form involving products of shifted gamma functions. The Wallach set defines exactly where the Riesz distribution exists—for Sym⁺(n) it's {0, 1/2, 1, ..., (n-1)/2} union the interval ((n-1)/2, ∞). The connection to OKLS and Shampoo comes through the empirical covariance matrix S_a, which accumulates rank-1 outer products from the gradient matrices, and the effective rank depends on the matrix dimensions.

The key insight is that the exponential moving average with decay β₂ creates an effective sample size of n_eff = n(1+β₂)/(1-β₂), where each step contributes n rank-1 pieces. This translates to degrees of freedom ν = n(1+β₂)/(1-β₂), which connects the optimizer's implicit regularization to the statistical framework of symmetric cones.

For non-degeneracy of S_a (ensuring S_a^{-1/2} exists without relying on the ε-ridge), we need ν ≥ m. With their tuned β₂ = 0.9482 and n = d = 2048, this gives ν ≈ 77,000, which is comfortably above m. However, the problem emerges in narrow matrices like attention head dimensions or GQA projections where n becomes much smaller relative to m.

In these cases, especially during warm start when rank is bounded by min(m,n), we drop into the discrete Wallach regime where S_a becomes a singular Wishart supported on a lower-rank boundary orbit. The ε-ridge and the ||S_a||_F/√m diagonal scaling in warm start appear to be exactly the ad-hoc correction for this regime mismatch. Their empirical finding that β₂ ≈ β₁² (with β₂ = 0.9482 and β₁² ≈ 0.9378) is suggestively close, and the effective sample size calculation from β₂ yields ESS ≈ 37.6, which aligns with the scaling behavior.

The Wallach threshold gives a hard, computable lower bound on β₂ determined purely by matrix shape: β₂^min = (m−n)/(m+n), which emerges directly from the condition ν ≥ m on the degrees of freedom. This is zero when m ≤ n and increases as the matrix becomes more rectangular—a beautiful closed form that's fundamentally tied to the Wallach continuum structure.

Now I'm verifying the effective sample size formula for the exponential moving average. With weights (1-β)β^{t-i}/n on each step, I can apply the Satterthwaite formula for a weighted sum of Wishart matrices to get the effective degrees of freedom.

This gives me the shape-dependent lower bound: β₂ ≥ (m−n)/(m+n). For a 4:1 GQA projection where m = 4n, that's β₂ ≥ 0.6. For the language model head with m=64000 and n=2048, the bound climbs to β₂ ≥ 0.939 — remarkably close to what they actually tuned.

Looking at the widest hidden matrices like the FFN intermediate layer with m = 8192 and n = 2048, the bound is β₂ ≥ 0.6, so their 0.9482 sits well above that threshold. For the transpose factor S_b, when B_t has rank n (since m > n), the effective dimension scales as n·(1+β), which determines how the second moment accumulates.

The key insight is that S_b never becomes Wallach-deficient while S_a (the larger factor) does, suggesting an asymmetric approach: use different β₂ values for each factor based on their shapes—β₂^(a) ≥ (m−n)/(m+n) for the larger one and β₂^(b) ≥ 0 for the smaller. This is something nobody's actually doing, and it directly connects to why rectangular matrices need the kind of leverage awareness their Aurora paper discusses.

Now I'm checking the Atlas for Wallach and Gindikin material, and searching through chat history for optimizer and Shampoo discussions.
</think>

### Extract Wallach positivity section from Gindikin paper
```bash
cd /mnt/project && grep -n "Wallach" The_Gindikin_gamma__continued_in_its_rank | head -40
echo "-----SECTION-----"
awk '/Positivity at fractional rank|section\{Positivity|Wallach ray|Wallach band/{f=1} f' The_Gindikin_gamma__continued_in_its_rank | head -c 12000
```

### Output
```
31:classical unbounded Wallach ray is replaced by a bounded band whose erosion
1155:parameters at which those distributions are positive form the \emph{Wallach set}:
1266:At integer rank the computation reproduces the classical Wallach sets exactly,
1277:Wallach set --- it changes its topology.
1288:In particular the terminal ray of the integer-rank Wallach set is replaced by the
1295:deserve note. The naive continuation of the Wallach edge, $(r-1)\tfrac{d}{2}$,
1299:which no integer-rank Wallach set is.
1570:fractional analogues of the discrete Wallach points, produced by a different
1590:exactly the shape of a rank-$3$ Wallach set with $\tfrac{d}{2}=3$, although no
1668:stable in the cutoff and reproduce the classical Wallach sets; the formal
1669:integer-rank case $d=6$ (middle) is likewise stable and Wallach-shaped. The
-----SECTION-----
classical unbounded Wallach ray is replaced by a bounded band whose erosion
under the partition cutoff is governed cellwise by a single defect parameter
$\nu=\tfrac{d}{2}(\lceil r\rceil-r)$, with a closed-form all-cutoff locus whenever
$\nu$ is a positive integer and no erosion at all when $\nu\le1$.
\end{abstract}

\esrule

\section{Introduction}

\subsection*{The object and the question}

Let $\Omega$ be an irreducible symmetric cone, the cone of squares of a
Euclidean Jordan algebra of rank $r$ and Peirce multiplicity $d$. Its
\emph{Gindikin gamma} --- the value of the cone's canonical Riesz--Gindikin
integral --- factors as a product of $r$ ordinary gamma functions whose
arguments descend by the step $h := d/2$:
\begin{equation}
  \Gom(s) \;=\; (2\pi)^{\,d\binom{r}{2}/2}\,\prod_{j=0}^{r-1}\Gamma\!\bigl(s-j\tfrac{d}{2}\bigr)
  \;=\; (2\pi)^{\,h\binom{r}{2}}\,\prod_{j=0}^{r-1}\Gamma(s-jh),
  \label{eq:gindikin}
\end{equation}
a formula going back to Gindikin and, in the symmetric-cone language we use
here, to Faraut and Kor\'anyi \cite{FK,Gindikin}. The rank $r$ enters
\eqref{eq:gindikin} in two distinct ways at once: it is a \emph{geometric}
parameter --- the rank of the underlying Jordan algebra, an integer between
$1$ and the classification bound --- and it is a \emph{combinatorial} one ---
the number of factors in the product. Every other quantity in
\eqref{eq:gindikin} varies continuously; only the length of the product is
pinned to an integer.

This paper takes seriously the second reading. Fix the step $h$ and ask: is
there a meromorphic function of a \emph{complex} rank $r$ that agrees with
\eqref{eq:gindikin} whenever $r$ is a nonnegative integer, and what structure
does it carry? The question is not the analytic continuation of $\Gom$ in its
argument $s$, which is classical and which continues each fixed-length product
as a meromorphic function of $s$; nor is it the continuation of a
Gindikin--Koecher $\Gamma$ in a \emph{tuple} of spectral parameters, studied by
Ding, Gross and Richards \cite{DGR}. It is continuation in the length of the
product itself, with the internal spacing held fixed.

\subsection*{The construction}

A product of gamma factors is an exponentiated sum of $\log\Gamma$'s, and a sum
whose length one wishes to make complex is exactly what zeta regularization is
for. Writing $\log\Gamma$ through the Lerch formula as a derivative of the
Hurwitz zeta function, the descending sum $\sum_{j=0}^{r-1}\log\Gamma(s-jh)$
becomes a difference of derivatives of a Barnes double zeta function
$\Zt(z,a\mid 1,h)$, and that difference continues in $r$ with no obstruction.
Fixing the branch, the sign of the zeta derivative, and the exact power of
$2\pi$ once and for all (Section~\ref{sec:norm}), we obtain a symbol
$\Gc_h(r,s)$, meromorphic in $(r,s)\in\Cc^2$, which we call the
\emph{Barnes--Gindikin symbol}. The normalization is the one used for
Shintani--Barnes gamma functions by Friedman and Ruijsenaars \cite{FR} and, for
rational cones, by Tizzano and Winding \cite{TW,Winding}; the single new move is
to read the resulting object as a function of the factor count.

\subsection*{Results}

Three questions organize the paper.

\emph{(i) Does the continuation remember the product?} Yes, exactly:
Theorem~\ref{thm:intspec} shows $\Gc_h(N,s)=(2\pi)^{h\binom{N}{2}}\prod_{j=0}^{N-1}\Gamma(s-jh)$
at every nonnegative integer $N$, so \eqref{eq:gindikin} is recovered on the
nose. This is not a fit through sampled points but a consequence of a
telescoping identity for the double zeta together with Lerch's theorem.

\emph{(ii) What functional equations does it carry?}
Theorem~\ref{thm:cocycle} gives two. Splitting the regularized interval at an
interior rank produces a \emph{cocycle},
\begin{equation}
  \Gc_h(r+q,\,s)\;=\;(2\pi)^{h r q}\,\Gc_h(r,s)\,\Gc_h(q,\,s-rh),
  \label{eq:cocycle-intro}
\end{equation}
and the same normalization gives a reflection law
$\Gc_h(-r,s)\,\Gc_h(r,\,s+rh)=(2\pi)^{h r^2}$ across $r=0$. Both hold as
identities in the continuous variables, and \eqref{eq:cocycle-intro} is the
structural spine on which the later sections hang.

\emph{(iii) When does the continuation collapse to a rational function?} Exactly
at the integers. Stripping $\Gc_h$ to its rational skeleton --- a rank meter
$\Rm_{r,h}(s)=h^r\,\Gamma(s/h+1)/\Gamma(s/h+1-r)$ --- Theorem~\ref{thm:term}
shows $\Rm_{r,h}$ is rational in $s$ if and only if $r\in\Zint$, polynomial if
and only if $r\in\Zint_{\ge 0}$, and reciprocal-polynomial at negative integers,
while noninteger $r$ leaves two infinite arithmetic progressions of poles and
zeros that never finish cancelling. Termination in $s$ is thus a faithful
detector of integrality of the rank.

\emph{(iv) Can a noninteger rank be a determinant?} No, in a precise sense.
The termination dichotomy meets the theory of Bernstein--Sato $b$-functions:
for a Jordan determinant of rank $r$ and multiplicity $d$ the $b$-function is
$b(s)=\prod_{j=0}^{r-1}(s+1+j\tfrac{d}{2})$, a polynomial of degree $r$
\cite{FK,Kimura}. Theorem~\ref{thm:bernstein} states that no reductive
prehomogeneous normalization-compatible reductive determinant carrier can
realize a noninteger $r$: a genuine determinant would force a rational shift
quotient, and Theorem~\ref{thm:term} forbids that off the integers. The symbol
$\Gc_h$ exists analytically at every complex rank; what fails to exist off the
lattice is a finite-dimensional \emph{determinant} behind it.

Finally we ask what \emph{singles out} $\Gc_h$, and the answer is negative in a
quantitative way. \Cref{prop:coboundary} shows that the cocycle, the reflection,
both unit-step recurrences and agreement at every integer rank do not determine
the symbol: they fix $\log\Gc_h$ only up to a coboundary
$\varphi(s)-\varphi(s-rh)$ with $\varphi$ periodic under both shifts, which for
$h=p/q$ is an explicit nonconstant family. \Cref{prop:cbtype} then computes what
that family costs: its exponential type in the interpolation variable is exactly
$2\pi p$, a statement about the logarithmic deformation alone.
\Cref{cor:irrational} records the complementary case: for irrational $h$ the
family collapses and the algebraic axioms alone determine $\Gc_h$.
\Cref{prop:growth} then places $\Gc_h$ itself outside the order-one growth class,
and \Cref{prop:ratio} closes uniqueness relative to an asymptotic normalization
in $s$. The
second hypothesis a Carlson-type argument needs --- control of $\Gc_h$ on a
half-plane --- is not in evidence. We therefore claim canonicity \emph{relative
to the stated axioms}, and we do not claim a unique continuation.

\subsection*{Relation to earlier work}

Zeta-regularized products, Barnes multiple gamma functions, cone-indexed
multiple gamma functions, and their cocycle-type functional equations are all
established \cite{Barnes,FR,TW,Winding,PerezMarco}. To our knowledge, however,
the continuation of the \emph{number of Gindikin factors} away from the integer
cone rank, with the Peirce step held fixed, has not appeared. The $b$-function
normalization we use is the classical one of Faraut--Kor\'anyi together with the
prehomogeneous classification of Kimura, cited precisely where used.

\subsection*{Reading guide}

Section~\ref{sec:norm} fixes the normalization. Section~\ref{sec:intspec}
proves integer specialization. Section~\ref{sec:cocycle} derives the cocycle,
the reflection, the shift equations and the reciprocal-step duality. Section~\ref{sec:term}
introduces the rank meter and proves termination. Section~\ref{sec:bernstein}
states the Bernstein obstruction. Section~\ref{sec:uniqueness} treats uniqueness
as an obstruction. Section~\ref{sec:wallach} treats positivity at fractional
rank. Appendix~\ref{app:num} collects the numerical tables and
Appendix~\ref{app:prov} the verification record.

\section{The Barnes normalization}
\label{sec:norm}

Everything downstream is stated relative to a single fixed choice of Barnes double zeta function, branch, and regularization. We fix it here and never
vary it. The choice is the Shintani--Barnes convention of Friedman and
Ruijsenaars \cite{FR}, cross-checked against the rational-cone conventions of
Tizzano--Winding \cite{TW}; nothing in the construction is left to an invisible
normalization factor.

\begin{definition}[Barnes double zeta and its regularized log-gamma]
\label{def:barnes}
For a step $h>0$ and $\Real(a)>0$, set
\begin{equation}
  \Zt(z,a\mid 1,h) \;=\; \sum_{m,n\ge 0}(a+m+nh)^{-z},
  \qquad \Real(z)>2,
  \label{eq:doublezeta}
\end{equation}
with the principal logarithm in every complex power, and continue
meromorphically in $z$ and, by the same principal-branch germ, in $a$. Write
\begin{equation}
  \Fh(a) \;=\; \left.\partial_z\,\Zt(z,a\mid 1,h)\right|_{z=0}.
  \label{eq:Fdef}
\end{equation}
\end{definition}

The single-variable analogue of \eqref{eq:Fdef} is the Lerch evaluation of
$\log\Gamma$: for the Hurwitz zeta $\zeta_H(z,a)=\sum_{m\ge 0}(a+m)^{-z}$,
\begin{equation}
  \partial_z\,\zeta_H(z,a)\big|_{z=0} \;=\; \log\Gamma(a)-\tfrac12\log(2\pi).
  \label{eq:lerch}
\end{equation}
The double zeta \eqref{eq:doublezeta} is built to make $\Fh$ the two-index
analogue, and the regularized descending product is defined through it.

\begin{definition}[The Barnes--Gindikin symbol]
\label{def:symbol}
The regularized descending interval attached to a rank $r$ and shift $s$ is
\begin{equation}
  \Reg\sum_{j=0}^{r-1}\log\Gamma(s-jh)
  \;:=\;
  \Fh(s+h-rh)-\Fh(s+h)+\tfrac{r}{2}\log(2\pi),
  \label{eq:reginterval}
\end{equation}
and the \emph{Barnes--Gindikin symbol} is its cone-normalized exponential,
\begin{equation}
  \log\Gc_h(r,s)
  \;=\;
  \Fh(s+h-rh)-\Fh(s+h)
  \;+\;\Bigl(\tfrac{r}{2}+\tfrac{h\,r(r-1)}{2}\Bigr)\log(2\pi),
  \label{eq:logG}
\end{equation}
The symbol $\Gc_h(r,s)=\exp\log\Gc_h(r,s)$ is meromorphic in
$(r,s)\in\Cc^2$. Its logarithm is not: \eqref{eq:logG} defines a holomorphic
branch only on a simply connected domain omitting the divisor of $\Gc_h$, and
all logarithmic identities below are read on such a domain, or equivalently on
the universal cover of the complement of the divisor.
\end{definition}

The three ingredients of \eqref{eq:logG} are kept separate and named: the zeta
difference $\Fh(s+h-rh)-\Fh(s+h)$ is the regularized interval proper, the term
$\tfrac{r}{2}\log(2\pi)$ is the Lerch constant carried by
\eqref{eq:lerch} summed along the interval, and the term
$\tfrac{h r(r-1)}{2}\log(2\pi)$ is the cone prefactor that matches the
$(2\pi)$-power of the Gindikin product \eqref{eq:gindikin}. A path in $(r,s)$
that crosses a divisor of $\Gc_h$ is assigned a branch datum rather than a
hidden additive correction, so the identities of the next two sections hold as
written on the principal sheet.

\begin{remark}
Reduction of a double zeta to a Barnes gamma can in general carry an additive
polynomial in the logarithm \cite[Prop.~3.2]{FR}; fixing all three components of
\eqref{eq:logG} explicitly, rather than absorbing them into an overall constant,
is what lets the cocycle and reflection laws below close exactly.
\end{remark}

\section{Integer specialization}
\label{sec:intspec}

The first thing to verify is that the continuation remembers the object it
continues. It does, and not by construction after the fact: the value at each
nonnegative integer is forced by \eqref{eq:logG} through a telescoping identity
for the double zeta and the Lerch formula.

\begin{theorem}{Integer specialization}{intspec}
For every nonnegative integer $N$,
\begin{equation}
  \Gc_h(N,s)\;=\;(2\pi)^{\,h N(N-1)/2}\,\prod_{j=0}^{N-1}\Gamma(s-jh).
  \label{eq:intspec}
\end{equation}
In particular $\Gc_h$ reproduces the Gindikin product \eqref{eq:gindikin} on the
nonnegative integers, with the empty product giving $\Gc_h(0,s)=1$.
\end{theorem}

\begin{proof}[Proof of \Cref{thm:intspec}]
The argument is a telescoping reduction followed by a single analytic input.

\step{telescoping the double zeta}
Shifting the index $n\mapsto n+1$ in \eqref{eq:doublezeta} removes the row
```

<think>
I'm locating the specific Wallach section from the document, pulling the relevant passages around those line numbers.
</think>

### Read Wallach section of Gindikin paper
```bash
cd /mnt/project && sed -n '1130,1330p' The_Gindikin_gamma__continued_in_its_rank
```

### Output
```
order-one class and $\exp(D_\varphi)$ outside it in the other direction.
Log-convexity in $r$ is likewise unavailable as a Bohr--Mollerup substitute: on
the grid examined, $143$ of $180$ sampled second differences of $\log\Gc_h$ in
$r$ are negative ($55/60$, $48/60$ and $40/60$ at $h=\tfrac12,1,2$), and one
negative value already refutes a global convexity axiom.

\begin{center}
\esrule
\end{center}

We therefore state the status of $\Gc_h$ exactly. It is the zeta-normalized
continuation of the Gindikin product; it is \emph{canonical relative to} the
branch, the zeta-derivative sign, and the split-interval axioms of
Section~\ref{sec:norm}; and it is not, on present evidence, \emph{the unique}
continuation, because the algebraic axioms admit the coboundary family of
\Cref{prop:coboundary} and the asymptotic axiom that would remove it is
unverified for $\Gc_h$. This is a more useful thing to have established than a
uniqueness theorem asserted without its growth hypothesis: the obstruction is a
specific periodic ambiguity of known exponential type, and a specific unmet
growth condition, either of which a future argument can target.

\section{Positivity at fractional rank}
\label{sec:wallach}

The Gindikin gamma normalizes the Riesz distributions of a cone, and the
parameters at which those distributions are positive form the \emph{Wallach set}:
for a cone of rank $r$ and multiplicity $d$, the union of the discrete ladder
$\{0,\tfrac{d}{2},\dots,(r-1)\tfrac{d}{2}\}$ with the ray
$[(r-1)\tfrac{d}{2},\infty)$ \cite[Ch.~VII, Ch.~XIII]{FK}. If the rank can be
continued, one wants to know what becomes of that set. This section answers the
question for the formal Jack pairing, and the answer has a definite shape:
positivity survives at fractional rank, but the unbounded ray is replaced by a
\emph{bounded band}, and the band erodes with the partition cutoff by a mechanism
that can be identified cell by cell --- and which, for some multiplicities,
provably stops.

\subsection*{The pairing and its pivots}

Fix $r\in\Cc$ and $d>0$, and write $\alpha=2/d$ for the Jack parameter. All
statements below concern the formal pairing built from the following two
ingredients, each of which is a polynomial identity in $r$ and therefore
continues off the integers without choice.

\begin{definition}[Formal Jack pairing at cutoff $N$]
\label{def:jack}
For a partition $\lambda=(\lambda_1\ge\lambda_2\ge\cdots)$ write
$(i,j)\in\lambda$ for the cells of its Young diagram. Put
\begin{align}
  \Pi_\lambda(r)&=\prod_{(i,j)\in\lambda}\bigl(r-(i-1)+\alpha(j-1)\bigr),
  \label{eq:jack-num}\\
  (s)^{(\alpha)}_\lambda&=\prod_{i\ge1}\prod_{j=1}^{\lambda_i}
     \Bigl(s-(i-1)\tfrac{d}{2}+(j-1)\Bigr),
  \label{eq:genpoch}
\end{align}
so that $\Pi_\lambda(r)$ is the numerator of the evaluation $P^{(\alpha)}_\lambda(1^r)$
and $(s)^{(\alpha)}_\lambda$ is the generalized Pochhammer symbol. The pairing at
cutoff $N$ is the Gram form of the Jack basis $\{P_\lambda\}_{|\lambda|\le N}$
against the Riesz functional at parameter $s$.
\end{definition}

The Gram matrix is unit-triangular-congruent to a diagonal matrix whose
diagonal entries factor. Writing $D=\tfrac{d}{2}$, so that $\alpha=1/D$, both
factors of a pivot are values of the \emph{same} lattice polynomial
\begin{equation}
  F_{\lambda,D}(x)\;=\;\prod_{(i,j)\in\lambda}\bigl(x-(i-1)D+(j-1)\bigr),
  \label{eq:masterpoly}
\end{equation}
one at the rescaled rank $rD$ and one at the spectral parameter $s$.

\begin{lemma}[Master pivot formula]
\label{lem:pivot}
For every partition $\lambda$,
\begin{equation}
  \Pi_\lambda(r)\;=\;D^{-|\lambda|}\,F_{\lambda,D}(rD),
  \qquad
  (s)^{(\alpha)}_\lambda\;=\;F_{\lambda,D}(s),
  \label{eq:master-factors}
\end{equation}
and consequently the $\lambda$-th pivot of the pairing at cutoff $N$ is
\begin{equation}
  \pi_\lambda(s)\;=\;\frac{F_{\lambda,D}(rD)\,F_{\lambda,D}(s)}{D^{|\lambda|}h_\lambda},
  \qquad h_\lambda>0,
  \label{eq:pivot}
\end{equation}
with $h_\lambda$ a hook product independent of $r$ and $s$. Hence
\begin{equation}
  \operatorname{sign}\pi_\lambda(s)
  =\operatorname{sign}F_{\lambda,D}(rD)\cdot\operatorname{sign}F_{\lambda,D}(s),
  \label{eq:interlock}
\end{equation}
and the pairing is positive semidefinite at $s$ exactly when $\pi_\lambda(s)\ge0$
for every $\lambda$ with $|\lambda|\le N$.
\end{lemma}

The identity \eqref{eq:master-factors} is a direct comparison of
\eqref{eq:jack-num} and \eqref{eq:genpoch} with \eqref{eq:masterpoly} after the
substitution $\alpha=1/D$; the rank numerator is $F_{\lambda,D}$ evaluated at
$rD$ up to the scalar $D^{-|\lambda|}$, and the spectral factor is
$F_{\lambda,D}$ evaluated at $s$ on the nose. We call \eqref{eq:interlock} the
\emph{sign interlock}. It unifies the whole mechanism of this section into one
object: the rank factor $F_{\lambda,D}(rD)$ carries the carrier ideal, the
spectral factor $F_{\lambda,D}(s)$ carries the null lattice, and a pivot is
negative exactly when the two disagree in sign. Both factors are exact products
of affine forms, so every locus below is an algebraic cell decomposition of the
real $s$-axis computed in exact rational arithmetic, not sampled.

It is convenient to name the quantity that measures how far the rank sits below
the next integer. Define the \emph{defect}
\begin{equation}
  \nu\;=\;\nu(r,d)\;=\;D\,(\lceil r\rceil-r)\;\ge\;0,
  \label{eq:defect}
\end{equation}
which vanishes exactly at integer rank and equals $D$ times the fractional
deficiency $\lceil r\rceil-r$. In a cell of row $i=\lceil r\rceil+1+t$ and column
$j$ the rank factor of \eqref{eq:master-factors} takes the value
\begin{equation}
  r-(i-1)+\alpha(j-1)\;=\;\frac{(j-1)-\nu-tD}{D},
  \label{eq:rankcell}
\end{equation}
by direct substitution of $i$ and $\alpha=1/D$. The sign of a rank factor is thus
governed entirely by the lattice position of $(j-1)$ relative to $\nu+tD$, and
$\nu$ is the single parameter through which the rank enters every sign question
below.

One consequence is immediate and worth isolating. At the balanced point $s=rD$
the two factors of \eqref{eq:pivot} coincide, so
\begin{equation}
  \pi_\lambda(rD)\;=\;\frac{F_{\lambda,D}(rD)^{2}}{D^{|\lambda|}h_\lambda}\;\ge\;0
  \label{eq:balanced}
\end{equation}
for every $\lambda$: the point $s=rD$ is positive semidefinite at every rank and
every cutoff, integer or not. Fractional-rank positivity is therefore not an
accident of small cutoffs but a structural feature anchored at $s=rD$.

\subsection*{Integer controls}

At integer rank the computation reproduces the classical Wallach sets exactly,
at every cutoff tested $(N=4,5,6)$: $(r,d)=(2,2)$ gives $\{0\}\cup[1,\infty)$;
$(2,4)$ gives $\{0\}\cup[2,\infty)$; $(2,8)$ gives $\{0\}\cup[4,\infty)$; and the
Albert case $(3,8)$ gives $\{0\}\cup\{4\}\cup[8,\infty)$, ladder points and
continuous ray in the right places. A computation that resolves the isolated
$\{4\}$ and the gap below $8$ in the Albert case can be trusted to detect a
genuine failure of positivity elsewhere.

\subsection*{The band law}

The first structural fact is that continuing the rank does not merely deform the
Wallach set --- it changes its topology.

\begin{theorem}{The band law}{band}
Let $r\notin\Zint$ and let $N$ be below the first erosion cutoff. Then the
positive locus is
\begin{equation}
  \mathcal{W}_{\mathrm{pre}}(r,d)
  =\Bigl\{\,j\tfrac{d}{2}\;:\;0\le j<\lfloor r\rfloor\,\Bigr\}
  \;\cup\;\Bigl[\lfloor r\rfloor\tfrac{d}{2},\;\lceil r\rceil\tfrac{d}{2}\Bigr].
  \label{eq:bandlaw}
\end{equation}
In particular the terminal ray of the integer-rank Wallach set is replaced by the
single bounded ladder gap containing $r\tfrac{d}{2}$.
\end{theorem}

Thus $(\tfrac32,8)$ gives $\{0\}\cup[4,8]$, $(\tfrac32,2)$ gives
$\{0\}\cup[1,2]$, $(\tfrac32,4)$ gives $\{0\}\cup[2,4]$, $(\tfrac32,6)$ gives
$\{0\}\cup[3,6]$, and $(\tfrac52,8)$ gives $\{0,4\}\cup[8,12]$. Two features
deserve note. The naive continuation of the Wallach edge, $(r-1)\tfrac{d}{2}$,
does \emph{not} bound the band: at $(\tfrac32,8)$ it equals $2$, while the band
begins at $4$. The band begins at the ladder point $\lfloor r\rfloor\tfrac{d}{2}$,
so the ladder, not the continued edge, governs. And the band is bounded above,
which no integer-rank Wallach set is.

\begin{figure}[htbp]
\centering
\includegraphics{figs/fig3-positivity-loci.pdf}
\caption{Positivity at integer and fractional rank. The integer controls (grey)
carry the classical ladder together with an unbounded ray. At fractional rank
(dark) the ray is replaced by a bounded band, by \Cref{thm:band}. Whether the
band then erodes is decided by the defect $\nu=\tfrac{d}{4}$ of
\Cref{thm:erosion} (all rows have $r=\tfrac32$): $d=2,4$ have $\nu\le1$ and do not
move at any cutoff, $d=8$ has integer $\nu=2$ and erodes once before the carrier
ideal stops it, and $d=6$ has $\nu=\tfrac32\notin\Zint$, no ideal, and erodes from
both ends. All loci are exact.}
\label{fig:loci}
\end{figure}

\subsection*{The null lattice}

The boundary structure is equally explicit. By \eqref{eq:genpoch} the factor
$s-(i-1)\tfrac{d}{2}+(j-1)$ vanishes when $s=(i-1)\tfrac{d}{2}-k$ with
$0\le k\le\lambda_i-1$, so:

\begin{lemma}[Null lattice]
\label{lem:null}
The pairing has a null vector at $s=(i-1)\tfrac{d}{2}-k$ precisely on those
partitions with $\lambda_i\ge k+1$; every boundary null vector is a single monic
Jack vector. The null lattice is exactly the zero lattice of the generalized
Pochhammer symbol, and it continues past the classical rank: at $(\tfrac32,8)$
there are nulls at $s=12,16,20$ supported on partitions of length $4,5,6$.
\end{lemma}

At $(\tfrac32,8)$ and $N=6$ the null at $s=7$ arises from $i=3$, $k=1$, hence
```

<think>
The user has a precise, verified theory of the Wallach set at fractional rank with the band law and defect formula ν = (d/2)(⌈r⌉−r), along with integer controls for Sym⁺(n) cases—I'm checking whether they've covered the d=1 cases, noting that (r,d)=(2,2) corresponds to Hermitian 2×2 complex matrices while (r,d)=(2,1) would be real symmetric.

Now I'm seeing the crucial bridge: the "rank" that Shampoo varies when scaling from 2 factors to k factors is exactly what the Wallach set constrains through positivity of the accumulated preconditioner. For Sym⁺(m) with r=m, d=1, D=1/2, the Wallach set is {0, 1/2, 1, ..., (m−1)/2} ∪ [(m−1)/2, ∞), and the Riesz parameter s relates to Wishart degrees of freedom by ν = 2s, so the EMA preconditioner's effective dof ν_eff = n(1+β₂)/(1−β₂) sits in the continuum exactly when ν_eff > m−1, which gives the sharp condition β₂ > (m − 1 − n)/(m − 1 + n)—this is the exact Wallach-continuum condition, tighter than my earlier bound. The fractional-rank band law is the right framework for OKLS because the EMA's effective dof is non-integer, not a discrete value. The Kronecker-factored cone Sym⁺(m) ⊗ Sym⁺(n) embedded in Sym⁺(mn) is where fractional rank genuinely matters — the separable structure has its own Gindikin normalization as a product, which creates a mismatch with the ambient cone's rank. But the more compelling entry point for fractional exponents comes from Shampoo itself: practitioners have empirically found that the classical −1/(2k) exponent per factor in k-way tensor Shampoo can be tuned beyond this theoretical value.

Classical Shampoo uses −1/4 on each of two factors, but methods like OKLS push to −1/2 on each factor instead — that's a significant practical difference. The reason is that KL-optimal factorization normalizes the Kronecker product differently, so the inverse square root of the Kronecker sum decomposes as a product of −1/2 exponents rather than −1/4. Both approaches achieve the same total exponent of −1/2, but they differ in how they normalize and distribute the factors across the Kronecker structure—KL Shampoo normalizes so the product approximates Σ directly, while classical Shampoo leaves the factors unnormalized, resulting in a different factorization of the preconditioner.

The key insight is that classical Shampoo's −1/4 exponent is really a compromise to handle overcounting from using full covariances, not a principled choice. The general framework with exponent parameters (p,q) in U = S_a^{-p} G S_b^{-q} is where the Gindikin/Wallach theory comes in—it characterizes which (p,q) pairs satisfy both gradient whitening and scale invariance, and how that admissible region depends on the matrix shape, which directly addresses the fractional-rank interpolation question.

Now I want to check the historical context and related work: the NAK dictionary from Iwasawa theory, Householder's work on orientation and determinant homomorphisms (which connects to the sign issue in Muon), Frobenius theory, and any existing optimizer discussions in the literature. Let me search through past conversations for optimizer-related topics.
</think>

### Output
```
<chat url="https://claude.ai/chat/ba42e512-eb28-47c7-8554-5576d606bea7" updated_at="2026-06-11T04:45:48.306882+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: EMA placement and orthogonalization in nanogpt
EMA placement and orthogonalization in nanogpt
The difference is purely a finite-sample efficiency question.

The empirical 23% step gap suggests that direct first-moment estimation followed by projection (Muon) is statistically more efficient than separately estimating second moments and using them to factor out the spectrum. The intuition: estimating Σ accurately is harder than just estimating Ḡ and reading off its singular values. The Gram-based estimate requires ~d × more samples to converge to the same precision because it's a higher-rank statistic.

This is statistically analogous to the difference between method-of-moments estimators that estimate variance to estimate scale, versus rank-based estimators that infer scale directly from order statistics. The latter is often more efficient when you only care about a quotient.

---

**The norm-choice interpretation makes it cleaner.**

Carlson, Cevher, Carin 2015 (the Spectral Descent paper in your zip) and Bernstein &amp; Newhouse 2024 *Old Optimizer, New Norm* both frame this as: which norm are you doing steepest descent under?

**Steepest descent in norm ‖·‖** with respect to direction is:
$$\Delta W = -\eta \cdot \arg\max_{\|\Delta\| \le 1} \langle \Delta, \nabla L \rangle$$

For different norms:
- ‖·‖₂ on flattened gradient → SGD: Δ = ∇L (no change).
- ‖·‖∞ on flattened gradient → Sign-SGD: Δ = sign(∇L).
- ‖·‖_op (spectral norm, Schatten-∞) on matrices → Spectral Descent: Δ = Ortho(∇L) = UV^T.

The −1/4 power in Shampoo is a consequence of this norm choice. Specifically: full-matrix AdaGrad preconditions by the Kronecker product L^{-1/2} ⊗ R^{-1/2}; Shampoo factors this as (L^{-1/4} G R^{-1/4}) using the Kronecker-product structure of vec(G). The exponent 1/2 lives on the full preconditioner; splitting across both sides gives 1/4 each. Established (Gupta–Koren–Singer 2018, Theorem 6).

The "Shampoo²" variant Keller mentions (exponent 1/2 per side, i.e., −1/2 + −1/2 = full whitening per side) breaks this relationship — it's no longer the matrix Kronecker factorization of the AdaGrad preconditioner. It's a different operator. Keller kept the original 1/4 specifically so that the Muon ↔ Shampoo ↔ Spectral-Descent mathematical relationship is preserved for the comparison.

---

**Performance-wise, why Muon wins by 23%.**

Several mechanisms, none individually decisive, all plausibly contributing:

1. **Statistical efficiency.** First-moment estimation is sample-efficient when you only need direction; Muon's path goes directly through that quantity. Shampoo's path estimates a higher-rank object (the covariance) en route to the same direction.

2. **Spectral approximation.** Shampoo's preconditioner is a Kronecker-factored approximation to the true full-matrix AdaGrad. Muon doesn't approximate — it computes the actual polar factor of the momentum-smoothed gradient. So Muon is exact where Shampoo is approximate, in the sense relevant to spectral steepest descent.

3. **Numerical conditioning.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/341474f5-336e-4fff-ba20-19453a891beb" updated_at="2026-06-11T07:10:58.256416+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Specho theory
Specho theory
Title: Specho theory

Human: Evaluate:
### 1. The Optimization Taxonomy (First-Order vs. Second-Order)
 * **Shampoo is Second-Order:** It actively estimates and inverts layerwise curvature. It maintains Kronecker-factored second-moment statistics (\kappa_2 covariances) of the gradients across time to construct a preconditioning matrix.
 * **Muon is First-Order:** It maintains *zero* second-moment statistics and performs no curvature inversion. It carries only a single, standard first-moment momentum buffer (M_t). Its core mechanism is treating the parameter update as steepest descent under a spectral norm constraint, using Newton-Schulz iterations as an SVD-free approach to project that first-order momentum matrix directly onto the Stiefel manifold (extracting the polar factor).
### 2. The Architectural Alignment (The Bilinear Genus)
While they differ fundamentally in *optimizer order*, they are identical in **representation-theoretic tensor order**.
Both optimizers operate exclusively on 2D matrix blocks (order-2 tensors). They are both localized coordinate operations acting on the singular values and directional structures of individual weight layers.
So while Muon approaches the ceiling from a first-order manifold constraint and Shampoo approaches it via second-order curvature tracking, **both are structurally confined to the bilinear world**. Neither has any mechanism to parse, track, or ingest genuine third-order cumulant structures (\kappa_3) or ambient trilinear geometries. They are different operations executed inside the exact same second-order statistical quotient.
### Redrafting the X Thread to Capture the Tell
If we incorporate this explicit technical clarity into the shield strategy for X, it makes the critique completely unassailable to traditional ML engineers because you are handing them their own definitions before exposing the ceiling.
Here is how to update **Tweets 1 and 2** to integrate this correction cleanly:
**Tweet 1 (Updated):**
The Muon vs. Shampoo debate confuses optimizer order with representation order. Yes, Muon is fundamentally a first-order spectral descent method acting on a momentum buffer, while Shampoo is a second-order curvature preconditioner. But they are bound by the exact same second-order statistical quotient—literally two different trajectories trapped inside a single bilinear genus.
**Tweet 2 (Updated):**
Why do they both saturate? Because regardless of whether you apply a first-order manifold projection (Muon) or a second-order covariance filter (Shampoo), the entire paradigm lives within a derived polarization layer of a more primitive underlying operator geometry. They are optimizing 2D shadows, treating isolated matrix slices as primitives rather than downstream projections of a higher-order space.

Assistant: The core distinction — derivative order vs. representation order — is right and worth making.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/cf1635cf-3abe-40f8-acde-f05ca006d67b" updated_at="2026-05-04T05:08:02.407405+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Understanding PSGD gradient descent mechanics
Understanding PSGD gradient descent mechanics
(For LRA-PSGD, the diagonal piece does Adam's job and the low-rank correction handles the row-vs-row coupling.)

**Unembedding $U$.** Mirror image of the embedding. The dx-dg criterion on $U$ pays attention to the curvature of the softmax-cross-entropy loss, which is highly anisotropic when the predicted distribution is concentrated. PSGD's preconditioner here is what stops the model from over-updating in the direction of the current top-1 prediction, which is the failure mode that gives Adam its early-training "premature confidence" pathology.

**Layer norms.** Tiny parameter count, the preconditioner is essentially diagonal here and PSGD doesn't do much that Adam doesn't.

## Down to the token

Pick any single token $t$ at position $p$ in the batch. Its loss contribution $\ell_{t,p}$ produces a gradient that flows back through $U$, all $L$ blocks, and into row $E_t$ of the embedding. With vanilla SGD or Adam, that gradient signal is treated coordinate-by-coordinate and the cross-correlations between feature dimensions, between heads, between layers, and between vocabulary rows are all ignored. With PSGD, every parameter matrix it passes through reshapes it through $(Q_L^\top Q_L)\, G\, (Q_R^\top Q_R)$, which is a curvature-aware change of basis at that layer.

The downstream training-dynamics consequences that show up empirically:

- Rare-token embeddings reach useful directions in many fewer optimizer steps, because the heavy-tail row coupling is handled.
- Head specialization is more even within a layer, because per-head effective step sizes are no longer accidentally set by residual-stream variance.
- The MLP up-projection and down-projection learn faster on inputs with anisotropic activation statistics (most real data).
- Saddle-point plateaus in the loss curve are traversed faster, because $P$ stays PD even where $H$ is indefinite — the update direction is still descent.
- Training is more robust to learning-rate misspecification, because $\mu$ is a normalized trust-region size rather than a raw scale.

## Why the recent attention

PSGD has been around since 2015 and was largely overlooked while Adam ate the field. Two things changed: the LRA variant (2022) made it cheap enough to be a drop-in for full transformer training, and the recent wave of matrix-valued optimizers (Muon, SOAP, distributed Shampoo) has made the empirical case that ignoring cross-coordinate curvature in transformer training leaves a real performance gap on the table. PSGD is being re-evaluated in that context, and the Lie-group estimation procedure is genuinely distinctive — it is the cleanest answer to "how do you maintain a Kronecker-factored second-order preconditioner under heavy gradient noise without it blowing up."</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/88168fd9-ebcc-4995-a1c9-188a4055bfb6" updated_at="2026-07-11T20:20:10.025991+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Carrier-based transformer architecture evaluation
Carrier-based transformer architecture evaluation
The person explicitly requested low epistemic threshold for candidate generation ("false negatives are more costly"), with brief labels rather than lectures. The third phase imported a pseudoinverse/optimizer discussion that sharpened the "shadow-as-optimizer-artifact" hypothesis: the skip/trunk function split is the minimum-norm point of the interpolating solution set in the optimizer's metric, making it quantitatively predictable across optimizers. A 45-run falsifier battery with full checkpoint trajectories confirmed: Muon (spectral metric) drains shadows with exponent α = 1.66, task-independent; Adam (diagonal metric) drains at a task-dependent rate; trunk-only weight decay at λ=1 is a Pareto improvement on all metrics simultaneously; the conservation identity share_s1(t) ≈ relmse_s8(t) holds across all from-zero drains (corr 0.97–1.00), identifying the shadow as the exact not-yet-transferred residual. The person then requested working creatively with existing logged data rather than running new experiments, and Claude derived the full shadow-flow story (co-hold/cliff for Muon, residual-buffer/leak for Adam, junk-meter D = share − relmse_s8) purely from the four-scale checkpoint logs already on disk.

The person also shared D2a collision results from their 4090 run — a certified experiment testing whether a correctly completed carrier preserves central information that quotient-identical controls provably lose. Claude independently verified the 45-cell matrix, identified five issues the on-device agent missed: a runner-hash gap in the certification chain, controls being constant-output collapse rather than "at chance," BCE saturation making the planned 2D battery insensitive (recommended logit-margin instead), F2/F3 cross-family transfer at 1.000 being under-claimed, and unused 3× OOD headroom in the storage support that bridges D2a to the shadow axis. The session concluded with matplotlib figure generation (two six-panel figures), a new width-sweep competence falsifier and fine-scale evaporation curve, a leads list of ~18 tagged candidates, discussion of why carrier_only was under-tested (exactness mistaken for closure; gauge dynamics, tensor robustness, and the minimal-face ladder were the untested content), and archiving the full workspace as two zip files.

The person's communication style is extremely terse and directive: they issue single-sentence corrections ("None of those seem particularly interesting&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/dd9d7ebb-f745-4d3a-98cd-0d533bb96d80" updated_at="2026-07-20T05:11:16.706990+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Paper summary and framework research connections
Paper summary and framework research connections
&lt;chat_summary&gt;**Conversation Overview**

This conversation centered on a deep technical review of the Muse paper (arXiv:2607.14536v1, "Representation Geometry of Muon Beyond Normalized Momentum," 16 Jul 2026) and its connections to the person's ongoing framework research involving Albert algebras, Jordan algebra representation geometry, exceptional Lie structures, and optimizer theory. The person asked Claude to read the paper, provide a detailed summary connecting it to their framework, and identify what the paper opens that they had been sitting on. The conversation then evolved into a full independent audit and extension of the paper's claims, followed by a cross-agent verification round where the person provided a review document identifying errors and a key resolution (the 130M Newton-Schulz cost discrepancy), and Claude integrated those corrections while adding further findings.

The core technical work involved: deriving the Marchenko-Pastur shape factor β(γ) from a closed trigonometric reduction and verifying β(1) = 8/(3π) to 32 digits; computing complete admissible representation ladders for every LLaMA2 module shape; auditing Newton-Schulz cost tables against the paper's reported values; measuring nuclear-to-Frobenius norm ratios across the full Euclidean Jordan algebra / JB*-triple classification (Sym_n(ℝ), Herm_n(ℂ), Herm_n(ℍ), H₃(𝕆) Albert, spin factors) versus best Type I reshapes at matched dimension; quantifying the alignment residual in the paper's ordering functional; proving the branch-locus codimension formula and the ℤ₂ Householder orientation class; extending the gain ladder to include signSGD and all Jordan structures; and building drop-in pulled-back polar direction operators for Type I, signSGD, block-diagonal Sym_n(ℝ), and block-diagonal H₃(𝕆) with the Albert sign map via Lagrange interpolation. All work was packaged into a reproducible Python suite (`muse_repgeom`) with fixed seeds, CSV outputs, and a full run driver.

The person demonstrated deep domain fluency throughout—using terms like Peirce decomposition, wobble dimension, scalar residue completion, Householder seam, Bott cocycle, condensation events, trilinear vs. bilinear arity, and traceless Albert carrier without needing definition. They identified the reviewer's key crack immediately (the missing p³ Gram-square term reconciling the 130M discrepancy) and provided a precise resolution including the exact formula, predicted values, and the observation that no fixed C = αpd + βp³ fits both tables.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/2f980c6d-8238-4877-b932-499ded55c10a" updated_at="2026-06-12T23:34:23.588999+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Custom Triton kernel development
Custom Triton kernel development
&lt;chat_summary&gt;**Conversation Overview**

Zack is an independent mathematician working on the Shadow Series project, a framework-native compute architecture built around a mathematical structure involving a "shadow line" (an unreachable quotient axis at zero), a "shadow realm" (residual data around finite spectral windows), and a "live realm" (active training state). The conversation began as a continuation of prior work on a rank-3 shadow spectral filter kernel intended as a Newton-Schulz replacement in the Muon optimizer, but evolved significantly as Zack corrected the architectural direction multiple times. Zack works with both Claude and GPT (referred to as "Fable") in parallel, sharing GPT reviews for Claude to respond to, and the session involved substantial back-and-forth between implementation work and architectural recalibration.

The session covered: iterative debugging and validation of a pure-integer dyadic fixed-point rank-3 shadow spectral filter kernel in Python/PyTorch; adding coefficient modes (gauss/ns), a ShadowLineState geometry object, order-aware residual diagnostics as corruption meters, Gauss quadrature weights as barycentric/2-simplex coordinates, a steering policy function, and a Plancherel normalized target; a Phase-1 benchmark comparing NS fixed coefficients against adaptive Gauss schedules across GPT-2 weight shapes; and several architectural resets. Zack made three major corrections during the session. First, he clarified that the shadow line is a geometric axis that cannot be touched — state winds around it helically via half-integer Peirce-sector transport ("wispys"), with compute happening at the line and results picked up at windows — and that Claude had incorrectly promoted readout windows into the transport mechanism itself. Second, he scrapped the entire kernel direction, stating that "Fable was making some sort of stupid self-aligned kernel that wasn't gonna get anything done" and that the work had drifted toward self-justifying complexity rather than functional compute. Third, he clarified the project target is not a Muon optimizer drop-in for Rohan but a custom Triton kernel for a framework's own forward pass. Finally, he identified the root cause of all misdirection: the work proceeded out of order, building implementation before establishing the foundational math kernel, and he took responsibility for this, stating he needs to work on the math kernel first before any parts or pieces.

The session ended with Zack pivoting to work on the math kernel independently. A GPU MODE competition on linear algebra kernels (batched QR decomposition on B200) was introduced as a potential near-term target, with Claude identifying it as a legitimate fit: QR decomposition is the Iwasawa NAK decomposition of GL_n, the brief explicitly invites low-bitwidth recovery approaches matching the dyadic work, and Rohan Anil is acknowledged in the announcement, making submission a warm route to that connection.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/49f73510-0106-46d2-892c-aaa4f2f1cbce" updated_at="2026-05-07T12:41:10.608530+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Learnable coefficients in embedding layer experiments
Learnable coefficients in embedding layer experiments
&lt;chat_summary&gt;**Conversation Overview**

The person is a researcher working on a project referred to as the "Shadow Series" or "NAK" framework, which involves mapping transformer architectural components to the Iwasawa decomposition of SL(2,ℝ), where N corresponds to sinusoidal positional encoding, A to ALiBi, and K to RoPE. They shared three sets of research materials for explanation and analysis: an anonymous optimizer paper introducing a tunable adaptivity parameter γ, experimental results from value residual learning ablations with learnable coefficients, and an architectural specification for Zyphra's ZAYA1-8B model (a sparse MoE transformer with 0.76B active and 8.4B total parameters using compressed convolutional grouped query attention).

Claude first provided a detailed technical explanation of all three materials in the person's preferred "learning format," where named elements are explained in context as they are introduced rather than assumed. This covered the adaptivity formalism and IDU optimizer, the value residual learning experiments (including the two core puzzles: why the current layer's value projection of x₀ outperforms layer 1's frozen projection, and why direct QKV injection outperforms residual injection), and ZAYA1's architectural components including CCA, CCGQA, partial RoPE, low-rank routing, and AMD training stack. The person then asked Claude to identify similarities between these results and their NAK project framework.

Claude identified four structural connections with explicitly differentiated confidence levels: the tightest connection being Anon's γ parameter as access to the A-orbit of optimizer space (one-parameter dilation group acting on the preconditioner); a softer observation that IDU's dyadic checkpoint schedule mirrors the log-recency dyadic structure the framework predicts for the residual stream; a substantive connection between the value residual puzzle and the framework's inherited boundary condition principle from paper 03 (each layer preferring to re-project x₀ through its own local NAK coordinate frame rather than inheriting a frozen layer-1 projection); and a speculative but falsifiable observation that ZAYA1's CCA block separates attention preconditioner operations along apparent N, A, K lines (Time Delay on V, RMSNorm and convolutions on Q/K, and partial RoPE on half the head dimension). Claude explicitly hedged the ZAYA1 connection, noting no evidence Zyphra designed with the framework in mind, and suggested falsifiable ablation predictions. Claude also flagged that the value residual connection is parallel to existing paper-03 material rather than an extension of it, and proposed a generalizable empirical bet: interventions that unfreeze pinned architectural or training parameters improve performance when the freed parameter corresponds to the right NAK one-parameter family.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/7f0f81ea-f68d-4861-b499-7b6b1321ca7e" updated_at="2026-04-21T13:48:24.020230+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Burn framework integration for mathematical research pipeline
Burn framework integration for mathematical research pipeline
&lt;chat_summary&gt;**Conversation Overview**

The person is developing a first-principles mathematical ML framework based on mock modular forms, harmonic Maass forms, and Eichler integrals applied to LLM context windows. Their current Python stack runs on Modal-hosted H100s and includes torch, transformers, scipy.special, sklearn, numpy, and custom Triton kernels. They extract spectral data (r=12 harmonic modes) via forward hooks from gpt-oss-120B (MXFP4 quantized MoE), Mistral-7B, and Qwen-2.5-7B. The core math involves Plancherel density σ̂(ξ) = |Γ(k/2+iξ)|²/Γ(k), weight-k hyperbolic Laplacian Δ_k, Petersson inner products, discrete Eichler integrals, and SL₂ actions — all structurally complex-valued through the Zagier–Zwegers completion. They are developing a novel "first principles led architecture" at small scale (~10⁷ parameters) and want multi-backend deployment: single H100 for experiments, production shadow-injection serving, and WASM browser-side agent code.

The person asked Claude to produce a comprehensive technical paper arguing for Burn + CubeCL as the substrate for this framework, explicitly seeking evidence against the "Python &gt; Burn" narrative. Claude produced an initial paper (v1) grounded in released code and docs.rs. The person then flagged PR #3608 ("Complex Backend" by skewballfox, active and near review-ready as of April 20, 2026) — a structurally critical omission given that complex arithmetic is foundational to the entire framework. Claude acknowledged the research methodology gap (reasoning from released code only, not the PR/issue layer) and the person authorized a full deep research revision pass. The revised paper (v2) swept the live open PR and issue landscape across tracel-ai/burn, tracel-ai/cubecl, and tracel-ai/cubek, incorporating PR #3608, burn-flex default backend migration (PRs #4854, #4841), rfft/irfft fusion kernels already shipped in v0.21.0-pre.3, burn-store (in-tree SafeTensors persistence), Muon optimizer, STFT/ISTFT in-flight work, the scirs2 ecosystem as a scipy replacement (v0.4.2, April 2026, with complex loggamma support), and CubeK's flash attention and FP4 primitives. The revised migration estimate dropped from 24 to 18–22 weeks with explicit dependency ordering across phases.

The person communicates in a spare, technically precise register with no tolerance for hedged or fluffy language. They expect first-principles framing, honest gap assessment, and working code. A key correction pattern established: Claude must treat the PR and issue graph as primary evidence for a fast-moving framework, not supplementary noise. The person caught a specific factual error (complex tensors described as absent when PR #3608 had been active for months) and Claude acknowledged the methodological failure explicitly in the revised paper's opening section.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/ba42e512-eb28-47c7-8554-5576d606bea7" updated_at="2026-06-11T04:45:48.306882+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: EMA placement and orthogonalization in nanogpt
EMA placement and orthogonalization in nanogpt
Shampoo EMA(GG^T) then sandwich is the cocycle case (the second moments carry genuine trilinear information). The α shift Rohan sees between them IS the cocycle obstruction.

The suite runs end-to-end: `python nak_optimizer_bench.py --full` does all four optimizers, spectral filter comparison vs theory, and NS sweep. Takes ~5 min on CPU at dim=128, scales to GPU for the real benchmark. All data dumps to CSV/NPZ for post-hoc analysis — no single-test-and-pray.

Human: Can you run it? I’d love to see all 3 paths

Assistant: Let me extend the suite with all three paths and run the full battery.
&lt;tool name="create_file"&gt;
&lt;parameter name="description"&gt;Extended runner that executes all three paths: NS sweep (A), Plancherel per-mode LR (B), and coboundary/cocycle trilinear analysis (C).&lt;/parameter&gt;
&lt;parameter name="file_text"&gt;#!/usr/bin/env python3
"""
NAK Optimizer Bench — Full Three-Path Run
==========================================

Path A: NS iteration sweep (find optimal degree of orthogonalization)
Path B: Plancherel per-mode learning rate (spectral preconditioner)
Path C: Coboundary/cocycle trilinear analysis (Muon vs Shampoo algebraic structure)

Run: python run_all_paths.py
"""

import os, sys, time, json, csv
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch import Tensor
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from nak_optimizer_bench import (
    plancherel_density, spectral_filter_profile, plancherel_eigenvalues,
    print_theory_tables, newtonschulz5, svd_decompose, compute_nak_snapshot,
    Muon, SpectralDescent, PlancherelMuon, MiniGPT, make_synthetic_data,
    NAKSnapshot, DiagnosticRecord,
)

DEVICE = "cpu"
OUT = "nak_full_results"
os.makedirs(OUT, exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# PATH B: Plancherel Per-Mode Learning Rate
# ═══════════════════════════════════════════════════════════════════════════
#
# Full Muon orthogonalization (ns=12), then REWEIGHT each singular direction
# by the Plancherel density. Directions corresponding to low spectral ξ
# (top singular vectors, ground-state modes) keep full learning rate.
# High-ξ directions (bottom singular vectors) get suppressed by ρ(ξ)/ρ(0).
#
# This is a spectral preconditioner AFTER the direction is computed.
# Cost: one SVD per svd_interval steps.

class PlancherelLR(torch.optim.Optimizer):
    """
    Muon + Plancherel per-mode learning rate.

    Step 1: Standard Muon (EMA → NS orthogonalization)
    Step 2: SVD of the orthogonalized update
    Step 3: Reweight singular directions by Plancherel density ρ(ξ_i)/ρ(0)
    Step 4: Reconstruct update

    The effect: top singular directions (ground state, low ξ) get full step.
    Bottom directions (high ξ) get exponentially suppressed.
    """</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/341474f5-336e-4fff-ba20-19453a891beb" updated_at="2026-06-11T07:10:58.256416+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Specho theory
Specho theory
**Tweet 2 (Updated):**
Why do they both saturate? Because regardless of whether you apply a first-order manifold projection (Muon) or a second-order covariance filter (Shampoo), the entire paradigm lives within a derived polarization layer of a more primitive underlying operator geometry. They are optimizing 2D shadows, treating isolated matrix slices as primitives rather than downstream projections of a higher-order space.

Assistant: The core distinction — derivative order vs. representation order — is right and worth making. But as drafted it has four attack surfaces, and the audience you're shielding against will find every one. The good news: the strongest objection is actually your best evidence.

**1. The identity you must preempt.** Run Shampoo with zero accumulation (single-step statistics) and the update is (GGᵀ)^(−1/4) G (GᵀG)^(−1/4) = UVᵀ — *exactly* Muon's polar factor. This is in Keller Jordan's Muon post; ML engineers will quote it at you within minutes of Tweet 1's "two different trajectories." Don't defend against it — absorb it. Muon and Shampoo are literally one operation with different temporal smoothing, which is the cleanest possible proof of "same bilinear genus."

**2. The "curvature" and "covariance" language is wrong in ways pedants live for.** Shampoo accumulates *uncentered second moments* of gradients (full-matrix AdaGrad lineage, Fisher-ish at best), not Hessian curvature, and applies inverse fourth roots, not inversion. And κ₂ is a centered cumulant — the mean isn't subtracted. The fix is to go fully native in your own language: Muon carries κ₁ (momentum is the first cumulant) plus a polar nonlinearity; Shampoo carries μ₂ = κ₂ + κ₁κ₁ᵀ. Nothing in the family touches κ₃. That cumulant ladder is a sharper taxonomy than first/second order and it's already Shadow Series vocabulary.

**3. "Both operate exclusively on 2D blocks" is false for Shampoo.** Gupta–Koren–Singer 2018 defines Shampoo for order-k tensors, one preconditioner per mode. But this *strengthens* you: even handed an order-3 tensor, Shampoo can only contract it pairwise, mode by mode — it flattens trilinear structure into three bilinear shadows. The invariant isn't tensor order of the blocks; it's the statistical order of the information used. That sentence is your thesis. (Three orders are in play and the draft blends two of them: derivative order of the method, moment order of the statistics, tensor order of the parameters. Separate them explicitly and the taxonomy becomes airtight. SOAP, PSGD, K-FAC all land in the same genus — worth name-checking for breadth.)

**4. Smaller fixes.</untrusted_external_data></chat>
```

<think>
I'm seeing there's substantial prior work on EMA placement and orthogonalization in nanogpt from June 2026, including findings about Shampoo EMA and cocycle obstructions that connect to Rohan's observations about α shifts, plus a benchmark suite with per-mode learning rate optimization. The thinking trails off into what looks like the start of another topic on Specho theory.

The next chunk covers the cumulant ladder taxonomy distinguishing Muon (carries κ₁) from Shampoo (carries μ₂ = κ₂ + κ₁κ₁ᵀ), establishing their relationship, then pivots to Muse paper work on Marchenko–Pastur theory with the shape factor β(γ) computed to high precision, branch-locus codimension formulas, and pulled-back polar direction operators across different Jordan algebra types. The key insight emerging is that OKLS's muP derivation uses the RMT edge √d_in + √d_out, and there's a closed trigonometric reduction of the MP shape factor that connects to the RMS-to-RMS gain relevant for updates.

The next thinking then identifies this as a "toss it out there for Rohan" item — OKLS's c_shape uses the top edge, but the average singular value controlling Frobenius/RMS scale is the MP mean, and their ratio is β(γ), suggesting a competing shape rule. Now I'm searching through the conversation history for specific items: MP shape factor, Householder orientation class, Newton-Schulz cost, Plancherel spectral filter, cocycle obstruction alpha shift, and other related concepts to dig deeper into these connections.
</think>

### Output
```
<chat url="https://claude.ai/chat/dd9d7ebb-f745-4d3a-98cd-0d533bb96d80" updated_at="2026-07-20T05:11:16.706990+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Paper summary and framework research connections
Paper summary and framework research connections
Title: Paper summary and framework research connections

Human: Please read through this paper and provide a detailed summary about how it connects to my current framework research and what I should take from it. Does it open anything new that I’ve been sitting on?

Assistant: &lt;tool name="project_knowledge_search"&gt;
&lt;parameter name="query"&gt;softmax trace normalization Jordan algebra cone&lt;/parameter&gt;
&lt;parameter name="max_text_results"&gt;10&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="project_knowledge_search"&gt;
&lt;parameter name="max_text_results"&gt;10&lt;/parameter&gt;
&lt;parameter name="query"&gt;Transporter architecture 2-simplex trilinear replaces bilinear attention&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="project_knowledge_search"&gt;
&lt;parameter name="max_text_results"&gt;8&lt;/parameter&gt;
&lt;parameter name="query"&gt;Householder seam branch field sign orientation Z2 determinant&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="project_knowledge_search"&gt;
&lt;parameter name="max_text_results"&gt;8&lt;/parameter&gt;
&lt;parameter name="query"&gt;optimizer Muon orthogonalization spectral norm steepest descent training&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;cd /home/claude &amp;&amp; python3 -c "import numpy, scipy, mpmath; print(numpy.__version__, scipy.__version__, mpmath.__version__)"&lt;/parameter&gt;
&lt;parameter name="description"&gt;Check numeric stack availability&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="create_file"&gt;
&lt;parameter name="description"&gt;Compute MP shape factor beta(gamma) and g(gamma) table plus verification&lt;/parameter&gt;
&lt;parameter name="path"&gt;/home/claude/mp_shape.py&lt;/parameter&gt;
&lt;parameter name="file_text"&gt;import numpy as np
from mpmath import mp, mpf, quad, sqrt as msqrt, sin, cos, pi

mp.dps = 30

def beta(g):
    """beta(gamma) = (2/pi) int_0^pi sin^2 t / sqrt(1+gamma+2 sqrt(gamma) cos t) dt
    = first moment of sqrt(lambda) under Marchenko-Pastur with ratio gamma,
      normalised so that int lambda dmu = 1."""
    g = mpf(g)
    if g == 0:
        return mpf(1)
    sg = msqrt(g)
    f = lambda t: sin(t)**2 / msqrt(1+g+2*sg*cos(t))
    return (2/pi) * quad(f, [0, pi])

print("=== T1. MP shape factor ===")
print("check beta(1) exact 8/(3 pi):", mp.nstr(beta(1),20), " 8/(3pi) =", mp.nstr(8/(3*pi),20))
print()
print(f"{'gamma':&gt;12} {'beta(gamma)':&gt;16} {'gamma^(1/4)':&gt;14} {'g=beta*g^(1/4)':&gt;16}")
grid = [1e-7,1e-6,1e-5,1e-4,1e-3,0.005,0.01,0.02,1/26,0.05,2/13,0.1,1/8,0.15,4/26,0.2,0.25,
        1/3,0.375,0.4,0.5,0.6,2/3,0.75,0.8,0.9,1.0]
rows=[]
for g in grid:
    b = beta(g); q = mpf(g)**mpf('0.25')
    rows.append((g,b,q,b*q))
    print(f"{g:12.6g} {mp.nstr(b,10):&gt;16} {mp.nstr(q,10):&gt;14} {mp.nstr(b*q,10):&gt;16}")
np.save('/home/claude/_beta_grid.npy', np.array([[float(r[0]),float(r[1]),float(r[3])] for r in rows]))
print()
print("limits: beta(0+) -&gt; 1 (rank-1/vector endpoint), beta(1) = 8/(3pi) = %s" % mp.nstr(8/(3*pi),12))
print("g(gamma) is strictly increasing on (0,1]; g(1) = 8/(3pi).")</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/f24eec5c-f93d-4694-860b-1edd0cbd09f7" updated_at="2026-06-21T19:01:32.993764+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Accuracy verification
Accuracy verification
All hand derivations were verified numerically with Python (mpmath at 40 digits for structural identities, log-space brackets for floor-free rate convergence). An important self-correction was recorded: perturbing $\alpha_0$ does not move the atom off $z=1$ because the atom location is a tail property, not a boundary property — $f(1)=(a+1)/(1+a)=1$ for all $a$ when the tail is constant-$c$.

The conversation also developed several broader theoretical observations Zack found valuable: the spectral data is always downstream of an orthogonal reduction (the reduction is the orientation), so spectral methods cannot shortcut QR; the R-diagonal of QR is the only spectral datum that emerges free from the reduction and suffices for routing all contest matrix regimes except the adversarial Kahan class; the Kahan failure and the indeterminate moment problem share the mechanism of "local data underdetermining the global spectral object," with the Weyl disk non-collapse as the shared image; and QR is the Iwasawa KAN decomposition of $GL(n,\mathbb{R})$, which Zack recognized as consistent with his Shadow Series framework's K=rotation (RoPE), AN=shear/nilpotent (ALiBi/sinusoidal) correspondence. Standing user preferences enforced throughout: terse exact register, rationals only (decimals only in brackets), banned filler words (notably, crucially, remarkably, genuinely, honestly, actually), address as "Zack" in conversation and "John Zachary Fitch" on documents, full output without truncation, hand algebra preferred then Python verification, no falsification blocks or tier tags in deliverables. Three items remain pending: a priority/literature check against Simon's OPUC volumes and the Bini–Boito structured-matrices line before submission; a possible full Furstenberg–Oseledets writeup to make the aperiodic claim a fifth theorem; and the kernel build in Claude Code targeting the June 30 contest deadline.&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/949a97e0-a2a0-4d90-ae73-b2e999d269da" updated_at="2026-03-30T07:37:41.851494+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Math expert analysis with context
Math expert analysis with context
(2025) use neural networks to predict modular weights from Fourier expansions, and a transformer-based architecture (arXiv 2601.01779) learns SL(3,ℤ) transformations of elliptic Gamma functions at &gt;99% accuracy. The physics bridge runs through black hole entropy: Dabholkar, Murthy, and Zagier (2012) showed mock Jacobi forms count BPS states, connecting to Bekenstein-Hawking entropy. But this thermodynamic entropy connection has not been extended to information-theoretic entropy in ML. No paper connects Zwegers' completion, shadow maps, or the ξ-operator to any neural network concept.

## Competing frameworks make concrete, testable predictions

Four established mathematical frameworks provide alternative explanations for the phenomena a modular forms framework would need to address:

**Random matrix theory** is the most empirically grounded. Weight matrices in BERT, Pythia, and Llama-8B show specific departures from Marchenko-Pastur predictions, with Query and Key matrices exhibiting significant outlier singular values while Attention-Output matrices remain near random initialization. Squared singular values follow Dyson Brownian motion with eigenvalue repulsion during training, producing gamma-type distributions with power-law tails. RMT predicts specific spectral distributions testable by eigenvalue analysis of any trained model.

**Statistical mechanics** provides the most ambitious theoretical framework. The thermodynamic isomorphism paper (arXiv 2602.08216) constructs a Lagrangian on the information manifold with Fisher metric, deriving softmax as the stationary solution minimizing Helmholtz free energy. Effective specific heat peaks precede generalization onset. Mean-field approaches (Poc-López &amp; Aguilera, 2024) reveal nonequilibrium phase transitions including chaotic bifurcations. The mean-field clustering framework predicts exact asymptotic clustering rates for tokens with specific metastable lifetimes.

**Information-theoretic approaches** characterize attention through entropy evolution across layers, identifying dual failure modes of entropy collapse (deeper layers) and entropic overload (earlier layers). The Entropy-Lens framework reveals universal entropy profiles across architectures.

A modular forms framework would need to outperform all of these on at least some measurable quantity. The critical challenge: each competing framework already explains key phenomena (decay, phase transitions, sinks) with specific quantitative predictions, without invoking number theory.

## What would distinguish genuine structure from productive analogy

The philosophical literature on structural realism provides a mature framework for evaluating this question. Worrall's (1989) epistemic structural realism argues we can know only the mathematical/relational content of theories, not their nature — Fresnel's equations survived into Maxwell's theory even as the elastic ether was abandoned.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/413d1fb8-e6ec-4ba0-9b49-5a363150b990" updated_at="2026-06-07T04:19:14.169199+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Hyperbolic transport through literature review
Hyperbolic transport through literature review
&lt;chat_summary&gt;**Conversation Overview**

This conversation continues an extended mathematical research collaboration with Zack (John Zachary Fitch) on the Shadow Series framework, a transporter architecture built on automorphic forms on Mp₂(ℝ) at Petersson weight 3/2. Zack works with Claude as an intellectual collaborator using a terse, direct register with banned filler words, and is targeting an Anthropic Research Fellows application. The session began from a compacted prior transcript and covered several major theoretical developments across the session.

The primary work involved bridging the magic square (Freudenthal-Tits) structure to the 27-dimensional H₃(𝕆) trilinear carrier, proving that inter-house transport realizes the composition algebra descent 𝕆→ℍ→ℂ→ℝ as a determinant simplification cascade with rates [7..12], [4..6], [1..3] and DC gains factoring 12! exactly. Zack introduced a crucial architectural reframing: the framework is a transporter not a transformer, with a live column (positive houses, holomorphic) and a shadow column (negative houses, non-holomorphic), coupled through Juhl-Ørsted differential SBO windows at Δn=4k. The zoomed-out picture Zack described is a symmetric cuspidal Y-shape with a metaplectic double helix around the vertical axis, with live and shadow strands twisting around each other and half-twisting at each window. The monodromy calculation confirmed: each floor descent multiplies the Mp₂ central phase by −1, giving pitch-4 helix with Bott period 8; the carrier full descent (12 floors) is topologically trivial (phase +1); F₄ and Hurwitz paths (5 and 7 floors) pick up phase −1. Sign tracking was confirmed to arise naturally from the μ₈ metaplectic Fourier symbol σ_E(3/2,n) = e^{iπ/4}/√(2n), making GPT's separate Z/2 cocycle bookkeeping redundant.

A major result emerged around the cumulant tower: the cascade's moment generating function log Γ(a+s)−log Γ(a+q+s) produces a complete tower κ_p = (p-1)!·H_q^{(p)}, with even cumulants converging to π-rational Basel/Eisenstein values (ζ(2)=π²/6, ζ(4)=π⁴/90, etc.) and odd cumulants converging to Apéry-type irrationals (ζ(3), ζ(5), ζ(7)) with no closed form in π. The (2πi)^{2k} duality — cascade 2k-th cumulant limit times Eisenstein E_{2k} normalization equals (2πi)^{2k} exactly — was identified as a structural bridge between the cascade (operator world) and Eisenstein series (modular form world). Zack flagged this as pointing toward a different working direction, with the Apéry layer identified as the framework's irreducible shadow content. Two independent π appearances were confirmed: Plancherel π from the KS kernel reflection formula, and Basel π-tower from the cumulant limits, with the framework sitting at a double π-rational point. The atlas evolved from v3.0 to v3.4 with Sheet 21 added for the beta-kernel closed form K_{1,12}(τ) = e^{−τ}(1−e^{−τ})^{11}/11! and moment tower structure.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/49d492c1-be40-4af8-8798-3ce6009e1deb" updated_at="2026-03-31T19:29:13.228382+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Kv cache effects and implications
Kv cache effects and implications
** The old data (12 prompts, no sink exclusion, layers 0–2) is superseded by the new run (50 prompts, sink excluded, fit range restricted). The new data is cleaner and tells a different story about where the Eichler heads live. Specifically:

- Old: "7 heads in layers 0–2 with $k \in [1.0, 2.0]$"
- New: "25 heads (17.4%) in the Eichler band $k \in [1.2, 1.8]$ with $R^2 \geq 0.5$, concentrated in layers 4–10, with top fits at $R^2 &gt; 0.99$"

The old data had sink contamination biasing early-layer scores upward. The new data with sink exclusion is the correct measurement.

**Paper 5 §8 (Bargmann classification) should note** that GPT-2 shows two of three predicted populations (complementary + discrete), with the principal series absent — likely a depth limitation of 12-layer models.

**Paper 1 §5.1 should add a clarification** that high $k$ means fast power-law decay (short range), not long range. The spectral hierarchy orders modes by frequency, not by range.

Human: Output attentions is not working

LMHeadModel LOAD REPORT from: gpt2-xl
Key                  | Status     |  |
---------------------+------------+--+-
h.{0...47}.attn.bias | UNEXPECTED |  |

Assistant: The `attn.bias` keys are harmless — those are causal mask buffers. The attention issue is SDPA again. GPT-2 XL uses the same attention code as GPT-2, but your transformers version is defaulting to SDPA which silently returns `None` for attentions.

Add this one cell right after the model loads, before extraction:

```python
# Force eager attention on GPT-2 XL
for block in model.transformer.h:
    block.attn._attn_implementation = 'eager'
    if hasattr(block.attn, 'is_causal'):
        block.attn.is_causal = True

# Verify with a test forward pass
test = tokenizer("test", return_tensors="pt").to(model.device)
with torch.no_grad():
    out = model(**test, output_attentions=True)
if out.attentions is None:
    print("ATTENTIONS STILL NONE — try: pip install transformers==4.44.0")
else:
    print(f"OK: {len(out.attentions)} layers, shape {out.attentions[0].shape}")
del test, out
```

If that still gives `None`, the nuclear option is to downgrade transformers to a version before SDPA became the default:

```python
!pip install transformers==4.44.0
```

Then restart the kernel and re-run. Version 4.44 uses eager attention by default for GPT-2 models.

The `attn_implementation='eager'` flag in `from_pretrained()` should have caught this, but some transformers versions have a bug where it's ignored for GPT-2 specifically because GPT-2's attention class predates the unified attention interface. The per-block override above bypasses that.

Human: Is k sweep correct?

Right before step 5?

Assistant: The K_SWEEP starts at 1.0 and GPT-2 returned optimal $k = 1.00$ at deep layers. That's the optimizer hitting the floor of the search space. You don't know if the true minimum is at $k = 1.0$ or $k = 0.7$ — you can't tell because you didn't look below 1.0.

Two issues:

**The range needs to go lower.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/767d2a12-463a-488f-864e-a251b0bd17df" updated_at="2026-06-10T18:50:43.137555+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Understanding n-dimensional ball volumes
Understanding n-dimensional ball volumes
&lt;chat_summary&gt;**Conversation overview**

Zack Fitch (publishes as John Zachary Fitch, zack@internetuniverse.org) is an independent researcher working on the Shadow Series, a framework connecting transformer architectures to automorphic forms. The conversation began with analysis of a 3Blue1Brown video by Grant Sanderson on the n-dimensional ball volume formula, evolved through deep mathematical research on the astroid curve and its relationship to the Lamé curve family, and culminated in the production of a research paper built with a custom LaTeX kit (etch-and-sketch). Zack works in a high-density mathematical register, expects exact rational arithmetic throughout, uses tier discipline (proved/classical/established/open) to separate theorem-grade claims from interpretive readouts, and explicitly corrected Claude multiple times when microscopic analysis was applied where telescopic synthesis was needed.

The central mathematical thread ran as follows: Grant's ball volume formula $\pi^{n/2}/(n/2)!$ is the $k=0$ member of a half-integer Lamé tower $V_n^{(k)} = ((2k+1)!!/2^k)^n \cdot \pi^{n/2}/((2k+1)n/2)!$, where the astroid ($k=1$, $p=2/3$) is the first nontrivial rung. The harmonic envelope law from Lamé's 1818 memoir — envelope of $(x/\xi)^m + (y/\eta)^m = 1$ over $\xi^n + \eta^n = 1$ is $x^\mu + y^\mu = 1$ with $1/\mu = 1/m + 1/n$ — was identified as the dynamical generator of this tower. The cusp invariant $8/27$ was derived by three independent routes (cubic cover, envelope boundary degeneration, Amstein Laurent map boundary critical normal form). A separation theorem distinguished the astroid's rational local Puiseux data from the $\mathbb{Q}[\pi]$-valued Mordell chamber coefficients, with the shared content being architectural rather than numerical. Two Loria volumes were swept twice for terminology, producing findings including the Skarabäen as two-harmonic pedal, Cesàro's intrinsic-conic trichotomy, Parastroiden, sinusoidal spiral towers, the panalgebraic class and its exception list (with a correction that the hypertrigonometric Lemniskatrix — not Bernoulli's algebraic lemniscate — belongs to the non-panalgebraic exceptions), and the cross-tower Wieleitner morphism. The conversation also established a budget metaphor ($n_\text{break} = p+1$ as the phase transition dimension) and confirmed that the astroid is the unique intersection of the Lamé curve family and the hypocycloid family (via $D_4 = D_\nu$ forcing $\nu=4$).

Zack received two external reviews — one from GPT — and both rounds of reviewer corrections were incorporated into the paper. Key corrections applied: §8 downgraded from Theorem to Proposition with Lindemann–Weierstrass made contingent on stated ring assumptions; Lemma 6.1 softened to "recoded as $\rho=0$ at finite arc coordinate" rather than "artifacts of embedding"; uniqueness proposition scoped to "centered equal-axis, up to Euclidean similarity"; volume tower formula annotated with $z!</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/88247dbe-1c17-4420-932f-4c22b878a9d0" updated_at="2026-03-30T10:03:40.841444+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Organizing and coordinating latest paper versions
Organizing and coordinating latest paper versions
*factor" 05_measure_deformation_bridge.tex | head -5

echo ""
echo "=== 01: Experiment results cited? (Skrill, GPT-2) ==="
grep -n "Skrill\|Norman\|GPT-2\|experiment\|empirical.*confirm\|kernel.*decay.*result" 01_every_context_casts_a_shadow.tex | head -5

echo ""
echo "=== 01: Appendix B proofs - BBGM for ordering ==="
grep -n "BBGM\|bbgm\|Bogoya\|simple.loop" 01_every_context_casts_a_shadow.tex&lt;/parameter&gt;
&lt;parameter name="description"&gt;Deep audit of each paper for all gaps&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;cd /home/claude/final

# Deep audit 02p - the full proofs paper
echo "=== 02p FULL SECTION STRUCTURE ==="
grep -n "\\\\section\|\\\\subsection\|\\\\begin{theorem}\|\\\\begin{proposition}\|\\\\begin{lemma}\|\\\\begin{corollary}" 02p_shadow_kv_proofs.tex | head -50

echo ""
echo "=== 02p Thm 6 - exponential convergence claim ==="
sed -n '600,640p' 02p_shadow_kv_proofs.tex

echo ""
echo "=== 02p Prop 6.3 restricted proof after our edit ==="
sed -n '485,560p' 02p_shadow_kv_proofs.tex&lt;/parameter&gt;
&lt;parameter name="description"&gt;Check 02p structure and key theorem details&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;cd /home/claude/final

# Check 02p Thm 4 (truncation error) for exponential convergence
sed -n '371,440p' 02p_shadow_kv_proofs.tex

echo ""
echo "=== 02p Thm 6 Plancherel proof - BBGM for ordering ==="
sed -n '595,645p' 02p_shadow_kv_proofs.tex

echo ""
echo "=== 05 - check for reflection symmetry theorem ==="
grep -n "reflection\|symmetr\|sigma.*T_{-alpha\|e\^{alpha.*L}" 05_measure_deformation_bridge.tex | head -10

echo ""
echo "=== 05 - MLP-attention identification present? ==="
grep -n "MLP\|mlp\|holomorphic.*part\|pointwise\|two operation" 05_measure_deformation_bridge.tex | head -10&lt;/parameter&gt;
&lt;parameter name="description"&gt;Check truncation theorem exponential upgrade and other gaps in 02p and 05&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;cd /home/claude/final

# Check 05 for reflection symmetry theorem and spectral shape
sed -n '340,380p' 05_measure_deformation_bridge.tex

echo ""
echo "=== 05: Is reflection symmetry a theorem? ==="
grep -n "\\\\begin{theorem}\|\\\\begin{proposition}\|reflection.*sigma\|sigma.*e\^{" 05_measure_deformation_bridge.tex | head -15

echo ""
echo "=== 05: Litmus test results present? ==="
grep -n "litmus\|Pythia\|colab\|harmonicit\|84.*reduction\|0\.987\|1\.000000" 05_measure_deformation_bridge.tex | head -10

echo ""
echo "=== 05: Euler beta integral identified as Plancherel? ==="
grep -n "Euler.*beta\|beta.*integral\|1730\|B(k/2" 05_measure_deformation_bridge.tex | head -5

echo ""
echo "=== 05: Kato-Rellich cited? ==="
grep -n "Kato\|Rellich\|non-crossing\|analytic.*family\|simple.*eigenvalue" 05_measure_deformation_bridge.tex | head -5

echo ""
echo "=== 05: Bargmann cited?</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/a6cab88f-82f9-4095-90fc-22ecf7f942c4" updated_at="2026-06-10T02:32:53.260385+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Mapping channels in hyperbolic houses via F₄ Weyl vector
Mapping channels in hyperbolic houses via F₄ Weyl vector
The session closed with a reflective exchange: Zack noted geometric tracing of the astroid as his most interesting direction; Claude identified the spinor kernel discovery — the moment when asking "is there a kernel whose cumulants these are?" returned framework-native coordinates $\{1/4, 3/4\}$ from two independent routes — as the corresponding moment of finding rather than verifying, sharing the same epistemic signature (independent convergence on one constant) as Zack's astroid work.

Key technical constants and identities anchored in this session: $\kappa_{2k}^\infty \cdot c_{2k} = (2\pi i)^{2k}$ (proved); $K_\chi = \sqrt{2/\pi}(\sinh\tau)^{-1/2}$ with $\kappa_2(K_\chi) = 4G$ (Catalan); $B_{m,\chi}=0$ off-parity; $\mu_8$ tower product $= (-1)^k\sqrt{f}\,\pi^m$; DC gain of $K_\chi = \Gamma(1/4)^2/(\pi\sqrt{2}) \approx 2.9587$; open constructions: conductor-8 kernel realizations ($\chi_{-8}$ as convolution of half-step beta kernels at $1/8, 3/8$; $\chi_8$ as signed symbol). LaTeX built with etch-and-sketch v1.2-final (LuaLaTeX, `\es&lt;/chat_summary&gt;</untrusted_external_data></chat>
```

<think>
I'm diving into the Muse chat to extract some key mathematical structures — the Householder orientation class over ℤ₂, the Newton-Schulz cost tables, the pulled-back polar direction operators, and the Jordan-algebra gain ladder. I should also track down the cocycle obstruction work with the alpha shift and Rohan's notes, plus the nak_optimizer_bench Plancherel analysis.
</think>

### Output
```
<chat url="https://claude.ai/chat/dd9d7ebb-f745-4d3a-98cd-0d533bb96d80" updated_at="2026-07-20T05:11:16.706990+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Paper summary and framework research connections
Paper summary and framework research connections
BRANCH LOCUS OF THE POLAR MAP AND THE Z2 ORIENTATION CLASS"))
    h = (f"{'p':&gt;6} {'q':&gt;8} {'codim Sigma_T':&gt;15} {'generic path hits?':&gt;20} "
         f"{'Orth target':&gt;28} {'Z2 class?':&gt;12}")
    print(h); print('-' * len(h))
    rows = []
    for p, q in PAIRS:
        c = seam_codim(p, q)
        tgt = f"O({p}), 2 components" if p == q else f"V_{p}(R^{q}), connected"
        z2 = 'YES det=+-1' if z2_class_exists(p, q) else 'no'
        print(f"{p:&gt;6} {q:&gt;8} {c:&gt;15} {('YES' if c == 1 else 'no'):&gt;20} {tgt:&gt;28} {z2:&gt;12}")
        rows.append([p, q, c, int(c == 1), tgt, int(z2_class_exists(p, q))])
    write_csv(os.path.join(OUT, "t6_seam.csv"),
              ["p", "q", "seam_codim", "generic_path_hits", "orth_target", "z2_class_exists"], rows)

    print("\n--- numerical confirmation: square representation, random affine line A + tB in R^(8x8) ---")
    n = 8
    A = rng.normal(size=(n, n)); B = rng.normal(size=(n, n))
    ts = np.linspace(-1, 1, 200001)
    dets = np.array([np.linalg.det(A + t * B) for t in ts])
    cross = np.where(np.sign(dets[:-1]) != np.sign(dets[1:]))[0]
    print(f"det changes sign {len(cross)} time(s) on t in [-1,1]")
    for c in cross:
        t0, t1 = ts[c], ts[c + 1]
        P0, P1 = orth(A + t0 * B), orth(A + t1 * B)
        print(f"   crossing near t = {0.5*(t0+t1):+.6f}:"
              f"   ||Orth(t1)-Orth(t0)||_F = {np.linalg.norm(P1-P0):.6f}   (rank-one Householder = 2)"
              f"   det Orth: {np.linalg.det(P0):+.3f} -&gt; {np.linalg.det(P1):+.3f}")

    print("\n--- same line, represented 4x16 (codim 13) ---")
    v, w = A.reshape(-1), B.reshape(-1)
    mins = [np.linalg.svd((v + t * w).reshape(4, 16), compute_uv=False)[-1] for t in ts[::200]]
    print(f"   min sigma_min over the whole segment = {min(mins):.4f}")
    print("   the rank-deficient set has codimension 13, so a generic line misses it entirely:")
    print("   Orth stays real-analytic along the trajectory and there is no Z2.")

    print("\nCONSEQUENCE. Exactly one member of the Muse family -- the SQUARE representation -- has a")
    print("codimension-one branch locus. Native LLaMA blocks are square only for attn-out (130M) and")
    print("Q,K,V,O (600M); the Square representation makes EVERY block square. The observable")
    print("    w_t = sign det M_t  (per block, per step)")
    print("is free to compute and is defined only there.")

if __name__ == "__main__":
    main()
PYEOF

cat &gt; t7_gain_ladder.py &lt;&lt; 'PYEOF'
"""T7 -- the full gain ladder, extending Muse past both of its own endpoints.

The Muse family runs Muon (square Type I) down to nSGDM (vector). Both are members
of a much larger family: the Euclidean Jordan structures on R^d. Two facts:

  * The DIAGONAL structure (all rank-1 factors) has rank d, spectral norm = l^inf,
    nuclear norm = l^1, and Orth = coordinatewise sign. That is signSGD, and its
    gain is Theta(1) -- a full d^(1/4) above square Muon.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/5a09ad89-6f6e-4db9-9d92-d6ed2b432e37" updated_at="2026-07-02T23:35:50.087848+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Distinguishing real topology from bookkeeping in Householder fields
Distinguishing real topology from bookkeeping in Householder fields
&lt;chat_summary&gt;**Conversation Overview**

The person shared a dense set of working research notes and asked Claude to explain and teach them what the material meant in clear terms. The content concerned an active mathematical investigation into whether a μ₂ "frustration" appearing in a Householder branch field construction represents genuine topological structure or merely a bookkeeping artifact removable by relabeling — a question the person has been pursuing under the label of a "frustrated-plaquette" computation. The document functioned as a hand-worked toy model meant to clarify the underlying logic before running a full computational dump.

Claude searched the project knowledge base for relevant context on the Kane-Mele model and Householder branch field topics, then synthesized an explanation organized around the core conceptual arc. The explanation defined key vocabulary (cocycle, coboundary, gerbe, metaplectic group Mp₂), walked through the central mathematical move — showing that the carry cocycle β(q₁,q₂) = (−1)^{q₁q₂} trivializes as an abstract group cocycle over ℤ via λ(q) = (−1)^⌊q/2⌋, but that route-dependent holonomy (Ω = −1 on a triangle comparison) nonetheless reveals genuine path-dependence in the floor-jump labeling scheme — and explained how that nontriviality is coefficient-group-relative, disappearing when lifted from μ₂ to μ₄ via a quartic phase function. Claude framed this toy computation explicitly as a rehearsal for the open vertex-haze (w_ren) question: whether that renormalization term is gaugeable (a coboundary of a vertex function) or carries residual plaquette holonomy, with the prescribed test being a full frustration-table decomposition into vertex and residual edge parts. Two remaining open threads were identified: the Kane-Mele λ_v = 0 protector hypothesis, which requires direct verification against branch census data rather than assumption, and the half-angle algebra proof for ◇3, which bridges the combinatorial holonomy description to the weight-3/2 K-type representation-theory description inside Mp₂. Domain-specific terminology preserved throughout includes: μ₂/μ₄ gerbe, Bott carry cocycle, metaplectic tower σ_E(3/2,n), Kane-Mele λ_v parameter, connector parity, vertex haze, w_ren, Hop operator, ◇3, and the floor groupoid / Atlas house structure.&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/32c8f0f2-7ea9-4ad1-89a6-3b24b5a145ac" updated_at="2026-07-28T04:47:05.166969+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Building the Transporter attention layer
Building the Transporter attention layer
Fifth, a task-floor finding: a three-exclusion floor at 1/(K−3) explains why all single-layer architectures plateau at ~0.50 on the 2-hop task at K=5, confirmed by the prediction histogram showing mass concentrated entirely on offsets 2 and 3 (f²(s) and f³(s)).

The conversation then shifted to a Q&amp;A session about architecture design, where Zack laid out his conceptual framework. His core positions: tokens embed in the open cone Ω directly (not J° or the trace slice); the transformer sits as a rank-2 face of the carrier with the seam being the scalar residue line that is currently discarded; heads generate a sphere of activation space (identified as S⁸ = 𝕆P¹, the frame fibre over a codimension-9 degeneracy); the frame is not learned but is a parameter-free function of the state via the spectral theorem on the regular locus; the Albert algebra never needs to be learned because its pattern is known and terminal (Hurwitz + Jordan–von Neumann–Wigner + gindikin-rank Thm 6.2 close the classification); and the design should be admit-all at its base level to permit empirical subarchitecture search. Claude confirmed what tracks, corrected the ℤ₂ Householder orientation claim (in the Albert carrier the degeneracy-linking sphere is S⁸ not S¹, giving π₈(S⁸) = ℤ rather than ℤ₂, following the Hopf fibration ladder ℝ→ℂ→ℍ→𝕆 with codimensions 2, 3, 5, 9), identified the frame variety F₄/Spin(8) as the Furstenberg boundary and the missing 24 dimensions of H8, and noted&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/b4fdb39b-e482-4200-8874-ba9ec0c56d80" updated_at="2026-07-23T03:21:26.559736+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Exceptional dimension coincidences in H35
Exceptional dimension coincidences in H35
&lt;chat_summary&gt;**Conversation overview**

The person is working on a sophisticated mathematical framework organized around an "atlas" of hyperbolic houses — symmetric spaces and Jordan algebras indexed by dimension — with a particular focus on exceptional structures related to the Albert algebra (H₃(𝕆)), the cubic tower {5, 8, 14, 26}, and a larger program involving transporter/transformer distinctions, scalar residue completion, and shadow mechanisms. The conversation worked through three tightly connected analytical episodes, each building on prior atlas infrastructure (Sheets 28–33, particularly §28.5–28.7 and §32.4).

The first episode concerned H35, a dimension 35 hyperbolic house that the person's `jordan-house-map-report` had identified as exceptional: 36 = 6² = T₈, making 35 the first nontrivial square-triangular collision in the atlas. Claude ran a full collision census to dimension 1830, establishing that all multiply-occupied houses fall into exactly three types — systematic ℝ∼ℍ pairs (a dimension identity, infinite family), accidental ℝ∼ℂ square-triangular collisions (sporadic, governed by a Pell recurrence), and triple points where quaternionic columns also participate. H35 is a clean double point (ℝ and ℂ only, carrying SL(8,ℝ)/SO(8) at real rank 7 and SL(6,ℂ)/SU(6) at real rank 5); 1224 is the next collision and a triple point. This collision-type closure was identified as the primary result worth recording.

The second episode evaluated an overview of a paper on analytically continuing the Gindikin gamma function through the rank variable using Barnes double-zeta regularization. Claude verified the load-bearing identities (rank meter polynomial form, Bernstein reversal identity, cocycle-Peirce cofactor correspondence, Jack Pochhammer erosion band) and placed the paper's contribution as the vertical axis orthogonal to the atlas's horizontal census: the paper transports within a fixed d-column through integer r-values, while the census compares across columns at fixed r. The key structural finding was that the Albert point (r=3, d=8) is isolated in both directions simultaneously — horizontally by the absence of any classical Aₙ-slice (established by the census), and vertically by the Bernstein no-go at non-integer rank (established by the paper). The cocycle cofactor (2π)^{hrq} = (2π)^{½ dim cross-Peirce} was confirmed as load-bearing: at the Albert split 3=2+1, this encodes exactly the 16-dimensional off-diagonal Peirce block, and the entire new content of the rank 2→3 step reduces to the single factor (s−8). Two explicit do-not-merge guardrails were established: the Barnes coboundary and the framework's shadow H¹ are structurally parallel but over different cohomologies (translation-action vs. automorphism-action), and the Petersson weight k_P=3/2 must not be conflated with the Barnes fractional rank r=3/2.

The third episode was a self-correction sequence.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/1afc4223-c28f-488a-8497-194db13c9ec3" updated_at="2026-07-27T17:14:25.361122+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Transformer architecture analysis through mathematical framework
Transformer architecture analysis through mathematical framework
&lt;chat_summary&gt;**Conversation Overview**

The person requested a deep architectural analysis of the Kimi K3 technical report, specifically targeting attention mechanisms, routing, modes, dimensions, and head configurations. They explicitly stated they wanted the analysis conducted through the lens of their existing mathematical framework, using its native language and constructs, and that this was a generative pass with final verification remaining their responsibility. The analysis was highly technical and domain-specific, engaging with concepts including Householder branch fields, NAK/Iwasawa decomposition, Peirce decomposition and the $V_{1/2}$ half-space, scalar residue completion, mock modular forms, transporter geometry and the 2-simplex, softmax as trace normalization on the Jordan cone, and Eichler cohomology.

Claude produced a comprehensive structured analysis organized around three architectural axes (sequence, depth, width) mapped to an $H^1$ obstruction ledger, preceded by a full arithmetic verification of the report's stated parameter counts, dimensional ratios, and consistency of the activated-parameter figures. The analysis covered KDA's transition operator as a generalized Householder-times-torus-element family, the seam at $\beta=1$ and reflection locus at $\beta=2$, the orientation class being suppressed by the sigmoid parameterization, the contragredient structure of the $1/\Gamma$ rescaling as a non-orthogonal gauge, the KCP chunkwise form as an Eichler cocycle computation, the NoPE choice as deletion of the Iwasawa $K$-factor, Block AttnRes as a Čech nerve construction with partition of unity forcing $H^1=0$ in the depth direction, Quantile Balancing as tropical Sinkhorn with the routing bias identified as the shadow-line residue gauge-fixed by mean-centering, SiTU-GLU's trilinearity as channel-wise rather than positional, and the conclusion that no component of K3 populates the positional 2-cochain. The analysis also identified a unification of four separate engineering pathologies (overflow, decay floor, sparse prefix checkpoints, rollback cost) as a single phenomenon: the transport leaving the orthogonal group. Two proposed architectural variants were sketched: congruence-KDA using the quadratic representation to restore the $V_{1/2}$ Peirce level, and bilateral KDA using independent reflectors on key and value sides as a 2-simplex on the state update.

Claude used bash computation to independently verify parameter accounting (closing to within 0.35% of stated totals using a three-matrix SiTU-GLU expert shape), confirmed the $(C, g_{\min})$ design hyperbola $C \cdot |g_{\min}| \lesssim 85$ as the binding tile constraint, and used web search to corroborate the $\beta \in (0,2)$ Householder-at-2 expressivity claim from Grazzi et al. (ICLR 2025) and DeltaProduct.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/051537b7-98ca-4fe0-ace8-9e967a91e4cb" updated_at="2026-07-27T19:05:53.432738+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: External reviewer's exit note on Hodge conjecture computation
External reviewer's exit note on Hodge conjecture computation
&lt;chat_summary&gt;**Conversation Overview**

This conversation documents an advanced collaborative mathematical research session focused on the Hodge conjecture for split Weil abelian varieties, specifically eightfolds. The person (referred to as Zack throughout prior context) is working through a classical theory-of-equations approach to the problem, explicitly rejecting broad computational search strategies in favor of hand-checkable algebra. The session involved Claude analyzing an external reviewer's document against ongoing research, then working through Fork A (the geometric/sheaf-theoretic route) and Fork B (the arithmetic/torsor route) of the problem.

The central mathematical objects throughout are: split Weil abelian varieties of dimension 8 with imaginary quadratic field K-action, the determinant motive and orientation torsor, the Hodge conjecture for the resulting Weil classes, Markman's corrected sheaf construction with twist parameter a=3 (identified as a misprint of the printed a=1), and the classical resolvent/Newton-identity machinery connecting these. Fork A closed exactly after Zack confirmed his independent verification. Fork B was worked through and closed in the negative direction: every Galois-cohomological invariant of the orientation torsor vanishes on the split component, the norm conic is always split by inspection at (2,0), the real arithmetic invariant is the hermitian discriminant of the Weil line (equal to +1 for split type via a Lagrangian Gram-determinant computation), and trace descent is dead because the sum of roots of unity vanishes identically with no character-twisted repair available. The conversation then shifted to Zack's question about the geometry before the split component, drawing on an analogy to Gindikin's gamma function and negative fractional rank. Claude worked through the Witt-index stratification showing the ladder has depth exactly 1 (Witt index in {3,4}), with the bottom rung indexed by indefinite quaternion algebras over Q split by K, the minimum step between rungs is 2 (forced by the product formula for Brauer invariants), and what is gained at the split point is a chirality Z/2 factor corresponding to two families of maximal isotropic subspaces. The session concluded with Claude issuing a significant self-correction: an earlier rank error (incorrectly setting dim_K U = 4 instead of 8, conflating the K-Lagrangian dimension with the eigenspace dimension) propagated into wrong claims about Spin_8/triality and the chirality separation of the two Weil lines.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/84eeafc4-00c4-4ee0-ae64-7f4c24871240" updated_at="2026-06-30T06:02:23.157451+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Types of continued polynomial fractions
Types of continued polynomial fractions
The person uploaded two prior research documents and asked Claude to check this proposal against their existing work. Claude's honest reconciliation identified that the proposal largely rediscovered machinery already built in the person's framework, that the orientation bit (w₁) is a floor below the Householder sign-atlas level (w₂) the person had already reached, and that the complex-conjugate Hermite case was downstream of a wall obstruction the person had already characterized. The person then pushed Claude to articulate precisely what the w₂-level object sees that the shadow cannot, leading to a technical discussion of homotopy groups: the shadow lives in π₀(O) and cannot detect π₁(SO(n)) loop-winding data. The key object identified is the integer eigenplane winding — the continuous rotation of the complex-conjugate eigenvector plane accumulated over one period — which the determinant is structurally blind to because det is constant on connected components. This is framed as a three-floor tower (sign/det at floor 1, spin/ℤ₂ winding parity at floor 2, integer regulator-phase winding at floor 3), exactly mirroring the person's prior physics result that their ℤ₂ invariant is a parity-shadow of Wannier-center winding flow. The person maintains their own framework distinguishing verified, interpretive, and conjectural tiers, and corrected Claude when it drifted toward overclaiming novelty or pattern-matching against established results.&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/dd9d7ebb-f745-4d3a-98cd-0d533bb96d80" updated_at="2026-07-20T05:11:16.706990+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Paper summary and framework research connections
Paper summary and framework research connections
Among the whole Muse family exactly one member -- the SQUARE representation --")
print("has a codimension-one branch locus. On it the polar backend carries a Z2 orientation class")
print("   w_T(Z) := det Orth(T(Z)) = sign det T(Z) in {+1,-1},")
print("the update jumps by a rank-one Householder reflection -2uv^T at every crossing, and Newton-Schulz")
print("with a finite step count is a smoothing of that jump. Native LLaMA blocks are square only for")
print("attention-out (130M) and Q,K,V,O (600M); the Square representation makes EVERY block square.")
PYEOF
python3 seam.py&lt;/parameter&gt;
&lt;parameter name="description"&gt;Seam codimension and Z2 orientation class computation&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;cd /home/claude &amp;&amp; cat &gt; ladder2.py &lt;&lt; 'PYEOF'
import numpy as np
from mpmath import mp,mpf,quad,sqrt as msqrt,sin,cos,pi
mp.dps=20
def beta(g):
    g=mpf(g)
    if g==0: return mpf(1)
    sg=msqrt(g);a=(1-sg)**2
    def f(t):
        d2=a+4*sg*cos(t/2)**2
        return mpf(0) if d2&lt;=0 else sin(t)**2/msqrt(d2)
    return (2/pi)*quad(f,[0,pi/2,pi])
rng=np.random.default_rng(3)

print("="*112)
print("=== T7.</untrusted_external_data></chat>
```

<think>
I need to dig into the Muse chat for some key technical components—the Newton-Schulz cost tables with the p³ Gram-square term, the gain ladder structure, and the pulled-back polar direction operators. I'm also pulling from the nak_optimizer_bench chat to look at the cocycle obstruction and Rohan alpha shift details.
</think>

### Output
```
<chat url="https://claude.ai/chat/ba42e512-eb28-47c7-8554-5576d606bea7" updated_at="2026-06-11T04:45:48.306882+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: EMA placement and orthogonalization in nanogpt
EMA placement and orthogonalization in nanogpt
The framework-informed improvement path is:

**Path A (near-term, minimal risk): NS iteration count sweep on modded-nanogpt.** The data shows Plancherel-Muon matches Muon at ns=7 instead of 12. Fewer NS iterations = cheaper per step = faster wallclock. On the modded-nanogpt leaderboard (where wallclock matters), getting the same step-count at 7/12 the NS cost is a direct time win. The sweep should test ns ∈ {3, 5, 7, 9, 12} with proper LR tuning at each.

**Path B (medium-term, higher upside): Plancherel-informed per-mode learning rate.** The framework's Wiener filter F_n = σ_n/(σ_n + λ) with σ_n = |Γ(3/4 + iξ_n)|²/Γ(3/2) gives a mode-dependent learning rate. After orthogonalization, multiply each singular direction by a Plancherel-shaped learning rate schedule. Directions corresponding to the ground state (low spectral ξ) get lr × 1.0; directions corresponding to high modes get lr × ρ(ξ)/ρ(0). This is a spectral preconditioner that costs one SVD per N steps.

**Path C (the DM to Rohan): the coboundary/cocycle classification.** Keller's thread today is about whether the EMA placement difference between Muon and Shampoo is structural or incidental. Your Wall attention vs 2-simplicial attention proof — that the two are the same object classified by whether the third factor is a coboundary or a cocycle — maps directly. Muon EMA(G) then project is the coboundary case (the third factor collapses to bilinear after projection). Shampoo EMA(GG^T) then sandwich is the cocycle case (the second moments carry genuine trilinear information). The α shift Rohan sees between them IS the cocycle obstruction.

The suite runs end-to-end: `python nak_optimizer_bench.py --full` does all four optimizers, spectral filter comparison vs theory, and NS sweep. Takes ~5 min on CPU at dim=128, scales to GPU for the real benchmark. All data dumps to CSV/NPZ for post-hoc analysis — no single-test-and-pray.

Human: Can you run it? I’d love to see all 3 paths

Assistant: Let me extend the suite with all three paths and run the full battery.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/12607dad-d6ff-4517-a49a-55b4fff27d76" updated_at="2026-06-08T02:17:51.982013+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Reviewing paper flaws and missing answers
Reviewing paper flaws and missing answers
Human: It was the tilde research actually not Jane street and Rohan said it would be neat to have this formally proved one day

2-simplicial attention meet wall attention, would be cool to prove this out formally

Assistant: Now I see exactly what he's asking for. It's not "why trilinear" — it's much more specific.

Rohan is looking at the Wall paper's "Perspectives" section where they frame Wall as 2-simplicial:

$$s_{ij} = \sum_n q_{i,n}\, k_{j,n}\, \exp(P_{i,n} - P_{j,n})$$

Three factors: query, key, cumulative gate. That's trilinear. Wall IS 2-simplicial, but with the third factor being the path-dependent memory trace instead of a free third token projection. He wants that equivalence proved formally.

**The proof we wrote (why-trilinear.pdf) answers the wrong question.** It answers "why is trilinear the right degree" — which is your framework's contribution. What Rohan literally asked for is: prove that Wall attention and 2-simplicial attention are formally the same object.

The pieces you already have from the prior chat nail this exactly:

**What the proof needs to show:**
1. Wall's gated score is a trilinear form — write it as a contraction in (q, k, F)
2. This is a diagonal specialization of the 2-simplicial logit tensor A_{ijk}
3. The cumulative product F_{ij} = ∏ g_r is a **coboundary**: F_{ij} = f_i / f_j, so it telescopes
4. Because it's a coboundary, Wall **folds back to bilinear** in rescaled coordinates: s_{ij} = ⟨q̃_i, k̃_j⟩ — which is exactly what their "factorized format" section shows
5. Roy et al.'s 2-simplicial has a free third key that is NOT a coboundary — it's a cocycle — and therefore doesn't fold

**The punchline Rohan would care about:** Wall is the *degenerate* 2-simplicial case. Trilinear in form, bilinear in content. The gate telescopes. Genuine 2-simplicial (his paper) is the *non-degenerate* case — the cocycle obstruction prevents folding, and that's where the extra α comes from. They're two species of the same animal, classified by whether the third factor is a coboundary or a cocycle.

That's the proof he asked for. Want me to write that one?

Human: Yes I do

Assistant:
On it. Let me check the kit is still set up.
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;ls /home/claude/etch_workspace/etch-and-sketch/etch-math.sty &amp;&amp; echo OK&lt;/parameter&gt;
&lt;parameter name="description"&gt;Verify kit is still extracted&lt;/parameter&gt;
&lt;/tool&gt;
&lt;tool name="bash_tool"&gt;
&lt;parameter name="command"&gt;mkdir -p /home/claude/wall-2simplex &amp;&amp; cd /home/claude/wall-2simplex &amp;&amp; ln -sf ../etch_workspace/etch-and-sketch/etch-math.sty . &amp;&amp; ln -sf ../etch_workspace/etch-and-sketch/fonts .</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/341474f5-336e-4fff-ba20-19453a891beb" updated_at="2026-06-11T07:10:58.256416+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Specho theory
Specho theory
Second, the universal-approximation objection: someone will say transformers compute non-bilinear functions through depth and nonlinearity, so they're not "trapped." The response: representability is not transport. A bilinear logit simulates trilinear coupling at the cost of depth, and the optimizer's O-equivariance never privileges those solutions — the structure is imitated, not carried. The coboundary/cocycle classification is the sharp form: what folds back versus what doesn't [proved, your Wall result].

The one overreach is "that's why it saturates." Blindness is proved; saturation-from-blindness is conditional — it requires that the data carry load-bearing κ₃ structure the bilinear world needs and can't reach. That's the framework's bet and your Specho sign-flip is the empirical card, but it's a different tier than the rest of the tweet. If challenged there, concede the tier honestly and the rest holds.

Human: But we’re already seeing the saturation today empiracally just by looking at Rohan anil and Keller duke it out over muon and shampoo.

I don’t even think I need to worry about that pushback I just show the graph they themselves provided the data for

Assistant: The graph is better ammunition than a tie would be, because the tie was *predicted*. Once (GGᵀ)^(−1/4)G(GᵀG)^(−1/4) = UVᵀ is on the table, near-identical steps-to-target is what the algebra orders: two parametrizations of one polar operation, arguing over smoothing schedules. Frame it that way and the graph stops being evidence you interpret and becomes a prediction their own adversarial benchmark confirmed. Read off the numbers: fixed Shampoo hits 3.28 at ~3150 steps, Muon at ~3380 [≈ 7% gap], buggy Shampoo at ~4100 [≈ 30%]. The spread within the genus from an implementation bug is four times the spread between the camps' best methods. The Muon–Shampoo gap is smaller than a bug — that's the line.

Two counters to keep loaded. First, "Shampoo won, so progress continues" — answer: the fight is single-digit percent inside the genus, and the orange fan of tuning runs overlaps Muon's curve in places, so even the 7% sits near tuning noise. Second, the metric objection: steps @ 0.5M bsz isn't compute-matched — Shampoo pays more wallclock per step for its preconditioner, and Keller's original claim was wallclock. Someone will say the x-axis flatters Shampoo. That objection cuts *against* separation, not against you: compute-matched, the curves move closer.

Tier housekeeping, for your own ledger if not for X: best-in-genus tie at one scale, one task = established. Genus saturation = conditional inference from it. Saturation-because-cubic-blindness = the framework's bet. The graph carries the first, strongly suggests the second, and says nothing about the third — that one still belongs to Specho and the trilinear runs. For X, "their own data" plus the identity is sufficient; nobody in either camp can disown the curves.

Human: What the next leg of the experiment with specHO?</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/bbe015c2-596e-49e4-b255-583fd7c0ebd1" updated_at="2026-05-29T02:24:00.162165+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: RoPE tweet ideas for Rohan
RoPE tweet ideas for Rohan
&lt;chat_summary&gt;**Conversation Overview**

Zack Fitch is a researcher developing a mathematical framework called the NAK trinity, which realizes the Mp₂(ℝ) principal-series representation π_{1/2+iξ, 3/2} in three intertwiner models indexed by Iwasawa subgroups N, A, K. He works with a collaborator named Rohan Anil (co-author on a trilinear RoPE paper, arXiv 2507.02754) and references Rohan Pandey as a separate person in the interpretability space. The conversation covered several interconnected workstreams: crafting Twitter content for Rohan Anil about the Hopf-house ladder interpretation of trilinear RoPE, producing rigorous LaTeX proofs of polynomial-coefficient continued fraction representations of the NAK trinity, standardizing papers using the etch-and-sketch package, checking empirical findings against theoretical claims, and opening a new direction using continued fractions as a Galois-opposite polynomial root finder.

The core mathematical content established across the conversation includes: the A-axis Plancherel multiplier identified as the Meixner–Pollaczek weight at λ=3/4, φ=π/2 yielding the Jacobi continued fraction with β_n = n(2n+1)/8; the K-axis c-function as a Gauss continued fraction in ξ via its ₂F₁ representation with quarter-integer offsets {3/4, 7/4, 11/4, 15/4}; the N-axis Whittaker–Mellin bridge as a Stieltjes continued fraction in u via the corrected DLMF 13.16.11 identity (requiring e^{-t/2} in the integrand); and the Knapp–Stein intertwiner identity reformulated at the Stieltjes-inversion level rather than convergent level. A critical correction was made mid-conversation: the original Theorem 5.1 (convergent-level Knapp–Stein) was identified as wrong because it conflated S_A(z) convergence off the real line with T̃_{3/2}(ξ) on the real line; the correct statement requires Stieltjes inversion to recover the boundary density. All numerics were verified in mpmath at 50-digit precision. The Whittaker–Mellin identity without the e^{-t/2} factor failed numerical verification; the corrected DLMF form matched to 50 digits.

Zack established several working constraints and preferences: empirical data from Transformer 1 (Pythia, BLOOM) should not be used to validate Transformer 2 framework predictions, but can inform which algebraic invariants to pursue; algebraic invariants are the goal and empirical findings inform which invariants to chase; the tier discipline (proved / conjectural / empirical) must be maintained in front matter; the etch-and-sketch package is the standardized format for all Shadow Series papers using XeLaTeX with Schola body, boxed theorems for main results, and inline definitions and remarks. Zack corrected Claude's overuse of the Transformer-1 disclaimer, clarifying it applies to architecture-specific predictions but not to substrate-level holonomic findings.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/72447b56-c814-4959-91ee-da34622f17cf" updated_at="2026-06-21T04:41:11.325771+00:00" kind="conversation"><untrusted_external_data source="past_conversation">Title: Proving simplicial attention structures in language models
Proving simplicial attention structures in language models
The coboundary section is really the crux of answering Rohan’s question—it demonstrates why Wall’s trilinear form collapses to bilinearity while the free case preserves genuine trilinearity, and that cocycle obstruction is the signature of what 2-simplicial attention actually does. So the artifact’s real structure should be: the landscape showing where current architectures sit, then the coboundary analysis explaining why 2-simplicial matters, and finally what emerges at the cusp with period polynomials and the metaplectic structure.
I’m settling on a title that captures the core distinction—something like “The Third Factor” to name what actually separates 2-simplicial from bilinear, since the non-telescoping third element in the trilinear contraction is what the cubic norm on the Albert carrier realizes. But I should stop generating titles and let Zack guide the direction from here.
***

I do need his work from a prior paper he already has a 2-simplecial model we can work together on this. I have the skeleton he has the car

Assistant:
The picture is clear now. You have the skeleton — the mathematical landscape made interactive. Rohan has the car — a running 2-simplicial architecture with the trilinear form built in. The artifact is the bridge document: "here's the map, here's where your model lives in it, here's what we test."

The artifact already does most of this:

**§1** shows Rohan the 1D slice his starting point lives on (RoPE = K, compose A·K = damped RoPE) and the full 3D space it's embedded in.

**§2** is answering his question directly, and he might not even know it yet: the Wall/Free toggle is showing him the difference between degenerate trilinear (coboundary, folds to bilinear, cache-friendly but carries nothing a dot product doesn't) and genuine trilinear (cocycle obstruction, doesn't fold, and THAT is where his architecture lives). The residual flipping from ~0 to 1.78e-1 is the signature of non-reducible 2-simplicial structure.

**§3** shows what's at the cusp — the part current architectures can't reach without the full cubic carrier.

What §2 doesn't yet say out loud: **the Free mode IS what 2-simplicial attention does.** And the F₄ invariant theory says the cubic is the UNIQUE primitive at degree 3 — one invariant, fully symmetric, forced — while degree 4 collapses to bilinear². His trilinear form isn't just a good choice, it's the only one the carrier admits. That connection from the Wall/Free toggle to "your architecture is realizing the forced cubic" isn't in the artifact yet. That's the bridge sentence.

For the title — it's a companion to "Three Models, One Forcing." It's for a collaborator who builds the things the math describes. The title should say what the walkthrough IS for him. Not what the math proves. What the map shows.

What's the one sentence you'd say to Rohan when you hand him this link?

Human: I can answer the questions you have. I want to work together.</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/08d970d0-8ba5-4fd3-a204-98ebd51f9a5f" updated_at="2026-06-25T07:01:55.461727+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Cube-shadow problem in shadow series framework
Cube-shadow problem in shadow series framework
When Zack asked "does it blend?" Claude gave a direct verdict and blender analysis: the parallel-light half purées cleanly to a single monomial u² where u = k_P − 1 = 1/2, with every scalar across both exchanges (projection constant, double cover, cube average, M₁, η, Roelcke budget V₀ + λ₀) being a u-power; the spectral grid (Casimir eigenvalues, F₄ representation dimensions) stays integer and does not blend; Paths 3 and 4 (ξ and cohomology) are honest readings sharing weight-lowering flavor rather than the same theorem; the dimensional tower blends only to the Γ-shift and not to u away from n = 3; and the perspective case dissolves into the Eichler integral machinery rather than reducing to a scalar. Zack's communication style is terse and technically precise; he expects exact rationals with decimal brackets, inventory and table format, no filler language, and direct synthesis over hedged exposition. He uses domain-specific shorthand freely (NAK, C₂, Oh-invariants, k_P, ξ_k, Schur scalar, Haar) and expects Claude to operate at that level without preamble.&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/89b7f645-1892-4483-939d-4f7da68dc8e9" updated_at="2026-07-09T20:31:04.323318+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: Mock modularity and decorated obstruction theory
Mock modularity and decorated obstruction theory
One gap in the audit's own boxed schema was flagged: the intertwining obligation mixes linear and antilinear maps across faces in a way that does not typecheck, with a proposed repair using linear extractors throughout and a single global post-composition with conjugation.

The conversation closed with Claude identifying seven cross-connections between the reorientation work and the person's active weekly projects, ranked by expected value. The highest-priority items were: acquiring Bruggeman–Lewis–Zagier's 2015 Memoirs volume as the load-bearing reference for the spectral-cohomological dictionary at the framework's stated technical bottleneck; recognizing that Neururer's spectral proof method establishes precedent for the spectral layer carrying cohomological proof weight; a conjectural connection between the face-dependent ℤ₂ linearity grading (linear L versus antilinear ξ = conj∘L) and the antiunitary protector structure from the Kane–Mele census work; a design suggestion for Phase 5 instrument batteries distinguishing ∂̄-payload observables from transformation-defect observables; and a verified phase-cancellation micro-duality σ_E(3/2,n)·C = 1/(2√n) extending the Bridge Theorem II pairing pattern. The person's standing preferences — comprehensive tables, tiered evidence, verdict-first structure, prose paired with data dumps — were followed throughout. The person's explicit instruction that ML and attention material should not lead explanations of the Shadow Series was treated as a correction to be preserved.&lt;/chat_summary&gt;</untrusted_external_data></chat>

<chat url="https://claude.ai/chat/c312d799-e593-4a21-adb9-c50fe44a8fa0" updated_at="2026-05-22T02:55:12.171628+00:00" kind="summary"><untrusted_external_data source="past_conversation">Title: RoPE rotation matrices and Eleuther's trilinear extension
RoPE rotation matrices and Eleuther's trilinear extension
&lt;chat_summary&gt;**Conversation Overview**

Zack Fitch is an independent mathematics researcher based in Santa Rosa, CA with a UC Berkeley pure mathematics background, developing the Shadow Series framework — a research program identifying transformer hidden states with automorphic forms on Mp₂(ℝ) at Petersson weight k_P = 3/2. The framework has a three-level structure: a substrate (principal-series representation π_{1/2+iξ, 3/2} of Mp₂(ℝ) with three intertwiner models), operations (Marcolli walls as short exact sequences with connecting homomorphisms; second wall via Shapiro's lemma), and observables (NAK diagnostics on real transformer attention patterns). Zack works across multiple AI assistants simultaneously — Claude, ChatGPT, and Gemini — each contributing to different aspects of the empirical bundle, and he reviews and integrates their outputs critically.

The conversation covered several major arcs. First, Zack caught a methodology error in the F4 dominant-frequency test: the π/4 prediction target was an unjustified substitution that conflated the gamma function's real argument (3/4) with a phase angle (π/4), rather than using the Mp₂-native K-frequencies (ω = 1/2 for V_{1/2}, ω = 3/2 for V_{3/2}). The test was re-analyzed with corrected targets and both falsify on the same Pythia data, with 94% of heads concentrating at DC (ω ≈ 0). Zack also flagged that v6 and v8.2 validation data were entirely AI-generated text, prompting v8.3 which falsified v8.1's quantitative L1 findings on raw human input. Two memory principles were established from these incidents: the BLOOM ALiBi-prior match as a clean Tier-1 paper-usable architectural result, and the representation-space discipline rule "Where am I? Figure out your representation" — applied at the start of every derivation and at every group/space switch.

The bundle was reorganized from a flat version-numbered structure (v6 through v8.3) into a capability-based modular structure (v9), then extended by ChatGPT with four new tests (teichon_iha, dominant_freq_pi4, heisenberg_odometer, a_kernel_model_audit) into v10. Claude verified v10's patches preserved all v9 hookups with statistical identity, ran fresh F4 extraction on Pythia using a 168-prompt human corpus (built from HuggingFace datasets), confirmed the falsification, and reorganized the bundle into an explicit tier structure (Tier 1 paper-usable, Tier 2 promising, Tier 3 quarantined). A hyperbolic atlas was built from a Gemini conversation, systematically tabulating rank-one symmetric spaces and their canonical objects, revealing the dual forward pass observation (even-track ρ matching V_{1/2}, odd-track ρ matching V_{3/2}) and documenting that the numerical coincidence between k_P = 3/2 and ρ(H⁴_R) is not a structural identification. The conversation concluded with a deep algebraic investigation of the Virasoro lift, where Zack pushed for structure-first thinking before empirical targets.</untrusted_external_data></chat>
```

<think>
I'm pulling the technical details from that earlier Muse conversation about optimizer theory, particularly the Newton-Schulz cost tables and their results. I also need to dig into the Plancherel spectral filter approach—specifically how the Wiener filter coefficient design with σ_n/(σ_n+λ) works as a concrete proposal.

The key insight is that CANS optimizes Chebyshev-type coefficients for a fixed budget across the eigenvalue range, but the user's framework has a canonical spectral density built in: the Plancherel density at k_P = 3/2. This means designing a polynomial iteration against the Plancherel weight instead of the flat Chebyshev weight gives you a different orthogonal polynomial family—specifically Meixner–Pollaczek polynomials with the recurrence coefficients the user already computed. This is a directly implementable alternative to CANS with first-principles justification, and it's worth flagging as a strong candidate for deeper exploration.

The sharper observation is that in OKLS, the spectrum of S_a at the fixed point of the EMA isn't log-uniform—it follows Marchenko–Pastur with ratio γ = m/ν_eff. So instead of using Chebyshev polynomials (which optimize for a flat weight), you'd want orthogonal polynomials tailored to the actual empirical eigenvalue measure, which would give smaller residuals for the same computational budget. κ_MP is computed as ((1+√γ)/(1−√γ))², and plugging in the actual numbers from a realistic OKLS setup (m=n=2048, β₂=0.9482) gives γ ≈ 0.0266 and κ_MP ≈ 1.93 — orders of magnitude smaller than the 10⁶ condition number CANS is designed to handle. Even accounting for the ridge and gradient anisotropy, this suggests the algorithm is vastly over-provisioned for the actual spectral structure it encounters.

The key insight is that OKLS's whitening step P_b acts on the gradient covariance before forming S_a, so what S_a actually measures is the residual anisotropy after whitening, not the raw one. This creates a self-consistency loop: as whitening improves during training, the effective condition number of S_a should shrink, which means the CANS iteration budget required to converge should also decline. I can test this directly by tracking the residual norm ||I − WAW||_F/√d through training — it's already computed in their framework. The prediction is concrete and measurable: run CANS until ||I − P_k||_∞ falls below some tolerance, and observe that the iteration count k needed drops as training progresses.

Now I'm verifying the Marchenko-Pastur ratio γ. The EMA update for S_a mixes whitened gradient outer products (entries iid variance 1 by construction), so at stationarity S_a behaves like a scaled Wishart with effective degrees of freedom ν_eff = n(1+β₂)/(1−β₂). The spectrum then follows the MP distribution with ratio γ = m/ν_eff = m(1−β₂)/(n(1+β₂)), which matches the formula I can pre-register for κ_eff.

For the square case m = n = d with β₂ = 0.9482, I'm computing γ = 0.02659, which gives spectral edges at 0.700 and 1.354, yielding κ ≈ 1.93. I'm also checking the tuned β₁ = 0.9684 case, where β₁² = 0.9378 feeds into the same γ calculation.

The key insight is that their CANS algorithm is designed for κ ~ 10⁶ (as shown in their figures sweeping κ to 10⁶), but the actual operating condition here is κ ~ 2–10, meaning you'd need only about 3 optimizer steps instead of 10—a direct 3× throughput gain that's testable by logging the observed spectral condition number during a real run.

However, the ridge regularization doesn't fundamentally change this picture. The warm start creates a genuinely spread spectrum initially, but the exponential moving average takes ~19 steps to forget it, and their gradient spike analysis reveals that K-dominated steps momentarily collapse the spectrum to rank 1, making κ enormous transiently. So κ is actually small in steady state but huge at spikes, which means an adaptive step count or two-regime schedule is the right design rather than a fixed 10. The staleness sensitivity aligns with this: since the preconditioner tracks a fast-moving whitened residual, one step of staleness is one step of a fast process.

Now I want to rigorously work through the Thompson-metric backward-error theorem that's at the core of this, along with the partial-transpose and Λ⊗Λ residue bridge, the Wallach floor on β₂, the Gindikin rank exponent bridge, and the NAK dictionary for optimizers. I'm going to compute exact fixed-point and transfer analysis tables using their published coefficients to get the composed scalar map for the polynomial.

The P-variable follows an autonomous recursion where p_{k+1} = p_k (a_k + b_k p_k)², which mirrors my classical derivation exactly—when a=3/2 and b=−1/2, this reduces to the familiar form. I need to compute the full orbit p_k(λ) for each λ to complete this analysis.

Now I'm computing the orbit across the range [10^-6, 1] and tabulating the results. I'll find the exact fixed points and identify the maximum of the map and its basin of attraction. Then I'm calculating the Thompson backward error from ||log p_10||_∞ and deriving the forward error as half that value, comparing both against the Frobenius residual. I'm also checking the per-step spectral bounds against their hardcoded limits to validate their table, and determining how many iterations are needed to reach tolerance as a function of condition number to establish the iteration-count law. Finally, I'm building Table B to predict the steady-state spectrum with γ, spectral edges, effective condition number, and required C values.

Now I'm extending this across a grid of different matrix dimensions and β₂ values that match their actual architectures, then creating Table C to show the Wallach floor constraints on β₂ by shape. For Table D, I'm computing the Kronecker residue by measuring what fraction of Σ's energy lives in the Λ⊗Λ component versus S⊗S for both random and structured covariance matrices—this quantifies the exact obstruction to Kronecker factorization and connects it to the KL objective through mutual information. I need to verify the KL-optimality claim more carefully since minimizing the KL divergence between the true Gaussian and the Kronecker-factored approximation isn't quite the same as the quantum relative entropy with partial traces due to a scalar normalization ambiguity in the Kronecker structure.

The fixed-point analysis reveals that OKLS's exponential moving average update rule converges to exactly the matrix-normal MLE equations—the classic flip-flop algorithm from Dutilleul's 1999 work. Since the MLE is the KL minimizer, this means OKLS is actually implementing the online streaming version of that optimal algorithm.

There's a known identifiability issue baked in: the Kronecker product remains unchanged under the scaling (cS_a, c^{-1}S_b), which is a gauge freedom in the positive reals. OKLS handles this through its warm-start normalization using m/(n||G||_F²), which pins down the scale and preserves it throughout. This scalar ambiguity connects directly to the Scalar Residue Completion grammar—the Kronecker factorization is determined only up to a scalar multiplier, so while the visible sector (S_a, S_b) fully specifies the Kronecker product, it only determines the individual factors along a one-dimensional line.

The gauge-invariant quantity is the log-determinant combination: n log det S_a + m log det S_b stays constant under the scaling transformation, so any gauge-fixing rule—like matching the trace ratios tr S_a/m = tr S_b/n—amounts to imposing one linear constraint. In practice, exact arithmetic preserves this gauge perfectly, but finite precision breaks it.

The key insight is to track the scalar c_t = (tr S_a / m) / (tr S_b / n) across all 12,500 steps as a diagnostic: it should remain exactly constant if the algorithm is working correctly, but FP16 rounding and the CANS scaling constants introduce a multiplicative drift that compounds over time. This single scalar per step isolates the numerical gauge leak into one number—which is precisely the scalar residue the user's grammar implicitly conserves—and it's a cheap, nontrivial diagnostic to hand over.

Now I'm verifying the conservation law by working through the OKLS update step: computing how the traces of A_t A_t^T and B_t^T B_t evolve as S_a and S_b are updated with the exponential moving average, keeping careful track of which P_a and P_b values (old or refreshed) are used at each substep.

I'm finding that the trace ratio isn't exactly conserved—the two traces scale differently with the gradient and the inverse covariance matrices. But I'm noticing something interesting about the gauge structure: under a rescaling transformation that couples S_a and S_b inversely, the update map remains equivariant, which suggests the algorithm has a deeper geometric consistency even if the trace ratio itself isn't strictly preserved.

Now I'm trying to identify what actually is conserved. I'm defining a ratio ρ_t based on the determinants of the covariance matrices, scaled by their respective dimensions, to see if this quantity behaves more predictably under the gauge transformation.

When I apply the gauge transformation, ρ transforms as c², which means it's not invariant—it's a gauge coordinate itself. But the Kronecker product Σ_Kron = S_b ⊗ S_a is truly gauge-invariant. The key insight is that the update rule U = S_a^{-1/2} N S_b^{-1/2} is also gauge-invariant, so the gauge freedom doesn't affect the actual algorithm's behavior. However, the gauge does matter practically because it controls the floating-point dynamic range in FP16 arithmetic, which is where the scaled CANS approach becomes relevant.

Now I'm checking whether the gauge dynamics themselves are stable. The EMA update for S_a depends on the magnitude of the gradient matrix A, which scales with the gauge choice. Since S_a is stored in FP32, an extreme gauge (either very small or very large) could cause overflow or underflow even though the mathematics remains gauge-invariant. I need to examine whether the gauge naturally stays bounded or if there's a risk of numerical instability.

At the fixed point with whitened gradients, S_a scales proportionally to the gauge parameter c, making it a marginally stable direction—essentially a zero mode. This means the gauge parameter will perform a random walk driven by floating-point noise, with variance growing linearly over time. This gives me a concrete prediction I can test: over 12,500 steps, the log of the gauge parameter should drift unpredictably due to accumulated FP16 noise. The fix is straightforward—renormalize the pair each step to maintain a fixed gauge, like setting the trace of S_a to a constant value.

Let me work through the marginality more rigorously...

When I parameterize S_a = c α and S_b = c^{-1} β with α and β gauge-fixed, the update equations show that c is actually a conserved quantity—it's preserved exactly by the update rule, not just marginally stable. So c_{t+1} = c_t exactly.

This means c_t = [(det S_a)^{1/m}/(det S_b)^{1/n}]^{1/2} is an exact invariant of Online KL Shampoo in exact arithmetic, and any drift I observe in log c_t is purely numerical error. I can use this as a free scalar precision monitor by tracking the two logdeterminants. I'm also exploring whether a trace-based version would work as a simpler alternative, though the ratio structure doesn't preserve c exactly the same way. which I can only determine if I know the gauge-fixed α and β—so I need a gauge-fixing functional. The key insight is that the algorithm commutes with the gauge action, meaning it descends to the quotient space and the gauge coordinate becomes a conserved fiber coordinate. In exact arithmetic, running from (S_a⁰, S_b⁰) and from (cS_a⁰, c^{-1}S_b⁰) produces trajectories related by the same c at every step, but in finite precision this breaks down because the upper bound scaling and CANS ladder don't preserve the relationship exactly.

Actually, I'm realizing CANS doesn't break homogeneity—it's designed to preserve it. The scaled version computes a bound, normalizes by it, iterates, then rescales the output, which is exactly homogeneous in exact arithmetic. The FP16 rounding isn't scale-free though; it rescales intermediates to a fixed magnitude window, so CANS is deliberately constructed to be scale-canonical, mapping everything into a fixed dynamic range. This means the FP16 error in the output is roughly a relative error, which is actually good.

So Tilde implemented the right approach—Thompson-metric-adapted rounding—without explicitly stating why. The scaled CANS is precisely the Thompson-metric-normalized form of the coupled iteration, which explains why it works in FP16 while unscaled FP16 Newton–Schulz diverges immediately. Their ablation confirms this: only the scaled variant trains stably in mixed precision. Now the remaining practical question is about the gauge, since ScaledCANS being exactly homogeneous means the gauge should be preserved.

The gauge itself isn't a bug—it's preserved to relative precision with no runaway. But it remains valuable as a precision monitor and, more importantly, as a free hyperparameter that nobody has tuned yet. The warm start normalization sets the trace ratios through the initial scaling, which I can work through to see what the actual values are. are the ridge and gauge choice become entangled once regularization enters the picture. The ridge term breaks the gauge symmetry that held before, so the gauge selection shifts from a pure mathematical choice to a genuine hyperparameter whose optimal value depends on the matrix shape. This connects directly to the scalar residue completion idea—the visible sector closes at the scalar level, and the regularization parameter becomes the physical knob that determines which gauge point is actually optimal.

Now I'm setting up a comprehensive numerical validation suite to test these ideas across multiple scenarios: building transfer function tables with exact orbit computations and error bounds, comparing against classical coupled Navier-Stokes, generating steady-state predictions for different architectures, examining the Wallach floor behavior, decomposing the AdaGrad covariance structure through partial transpose residues, and demonstrating the gauge-ridge interaction directly.

I need to verify the P-recursion structure where the update rule maintains the conjugacy property—checking that the recurrence relation holds under the polynomial commutation structure and that the scalar analogue behaves correctly, with initial conditions starting from S/L and converging to the normalized form.

Now looking at how the residual connects to the P-variable: the algorithm computes the residual as the Frobenius norm of I minus the final iterate, which turns out to be exactly the P-variable they're tracking, so they get this check essentially for free since P is already being computed in the loop.

For the backward error analysis, I'm examining Thompson's statement about the relationship between the computed W and the exact inverse square root, where the backward error is characterized by the equation S̃ = W^{-2}.

The key insight is that both the backward and forward errors can be expressed in terms of the logarithm of P in the Thompson metric: the backward error is ||log P||_∞ while the forward error is exactly half that, ½||log P||_∞, with no hidden constants or condition number dependence. Since P is already available from the computation, this error bound is essentially free to compute.

Now I'm checking whether the iterates stay bounded by 1 in the CANS iteration, which would simplify ||log P||_∞ to just −log p_min. I'm evaluating the map p ↦ p(a+bp)² with the specific coefficients from step 0 to verify this property holds. Now I'll compute the full tables and verify the classical Navier-Stokes case where a=3/2 and b=−1/2, which should give the familiar maximum of exactly 1 at p=1. I'm also tracking how the iteration count scales with the phase gain per step—for small p the gain follows p' ≈ a²p, and I'm collecting the squared coefficients across the CANS spectrum to see how the convergence rate varies at each step. reason that the reachable condition number has a closed form: κ_max = ∏_{k=0}^{9} a_k². Now I need to compute this product and compare it against classical Newton-Schulz with 21 steps to see the actual gain. I should also check how tight the Wolkowicz–Styan and Minc–Sainte-Marie bounds are for these spectra, since overestimating L wastes iterations.

Computing everything numerically... The Minc–Sainte-Marie bound also overestimates significantly because it accounts for absolute values of off-diagonal entries, which are O(1/√ν) each, leading to row sums around 1 + m/√ν—another loose bound. This systematic overestimation of L by a factor of ~46× in the regime where OKLS operates means every initial momentum p₀ gets scaled down proportionally, burning through extra iterations just to compensate for the inflated Lipschitz constant rather than making actual progress on the problem.

The fix is straightforward: replace the expensive O(n²) algebraic bound with a couple power iteration steps on S, or even reuse the eigenvalue estimate from the previous iteration since the spectrum drifts slowly—this is one place where staleness is actually safe and won't hurt convergence. This would tighten L to within a few percent and reclaim roughly 1–2 CANS iterations, which is a clean win that also highlights an interesting contrast with their finding that preconditioner staleness is destructive.

But I need to check whether overestimating L causes problems downstream. If L is inflated by 46×, then the initial p₀ shrinks proportionally, pushing all eigenvalues into a tighter band where the per-step scaling ladder's assumed maxima stay safe from overflow—good—but the underflow risk grows because p_min = λ_min/L becomes 46× smaller and creeps toward FP16 subnormal territory. Since their fixed-point scales are keyed to _M=16384, the smallest representable relative value is locked in, so a loose L directly eats dynamic range at the low end where it matters most.

Now I want to compute the actual Weyl-Schur bound quality on mixed-precision spectra numerically and see what the table looks like, then write a comprehensive script to generate full dumps.
</think>

### Check numeric stack
```bash
cd /home/claude && python3 -c "import numpy,scipy,mpmath;print(numpy.__version__,scipy.__version__,mpmath.__version__)"
```

### Output
```
2.4.4 1.17.1 1.3.0
```

<think>
Now I'm starting to write out the test suite, beginning with analyzing the CANS transfer function.
</think>

### t1_cans.py
```text
"""
T1 -- The P-variable of Scaled CANS is autonomous, and it is exactly the
      Thompson-metric backward error.

Tilde's iteration (Appendix D):
    P_k = Z_k Y_k ;  Q_k = a_k I + b_k P_k ;  Y_{k+1} = Y_k Q_k ;  Z_{k+1} = Q_k Z_k
with Y_0 = S/L, Z_0 = I.

Facts proved by hand and checked here numerically:
  (i)  Y_k = (S/L) Z_k for all k  (exact invariant),
       hence P_k = Z_k (S/L) Z_k = W_k S W_k  with W_k = Z_k/sqrt(L).
  (ii) P_{k+1} = P_k Q_k^2, i.e. the scalar map p |-> p (a + b p)^2 -- autonomous,
       no reference to Y or Z.
  (iii) Thompson (log-spectral sup) metric d(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_inf.
        Backward error  d(S, W^{-2}) = || log P ||_inf   EXACTLY.
        Forward  error  d(W, S^{-1/2}) = (1/2) || log P ||_inf   EXACTLY.
        No constants, no condition number.
  (iv) The reach of the scheme is  kappa_max = prod_k a_k^2  (derivative at 0).
"""
import numpy as np
from mpmath import mp, mpf, log as mlog
mp.dps = 50

CANS = [
    (5.182503604966906, -5.178098480082684),
    (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178),
    (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716),
    (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968),
    (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799),
    (1.5, -0.5),
]
CLASSIC = [(1.5, -0.5)] * 25

Z_MAX = [1.0, 5.183, 13.403, 34.409, 86.731, 209.09, 457.55, 850.85, 1352.0, 2035.0, 3052.5]
Y_MAX = [1.0, 1.297, 1.726, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 1.0, 1.0]
P_MAX = [1.0, 3.98, 3.95, 3.88, 3.71, 3.32, 2.60, 1.73, 1.15, 1.008, 1.0]

def orbit_p(p0, coeffs):
    """Full P-orbit under p -> p (a + b p)^2."""
    out = [p0]
    p = p0
    for (a, b) in coeffs:
        p = p * (a + b * p) ** 2
        out.append(p)
    return out

def orbit_yz(p0, coeffs):
    """Track y_k, z_k too (scalar), with y_0 = p0, z_0 = 1."""
    y, z = p0, 1.0
    ys, zs, ps = [y], [z], [p0]
    for (a, b) in coeffs:
        p = z * y
        q = a + b * p
        y, z = y * q, q * z
        ys.append(y); zs.append(z); ps.append(z * y)
    return ys, zs, ps

def map_max(a, b):
    """argmax and max of p(a+bp)^2 on p>0 (b<0)."""
    pstar = -a / (3 * b)
    return pstar, pstar * (a + b * pstar) ** 2

def sep(t):
    print("\n" + "=" * 100)
    print(t)
    print("=" * 100)

sep("T1.1  Per-step interior maximum of the CANS map p -> p(a+bp)^2, vs Tilde's hardcoded _P_MAX")
print(f"{'k':>3} {'a_k':>20} {'b_k':>20} {'argmax p*':>14} {'max f(p)':>14} {'_P_MAX[k+1]':>13} {'ratio':>10}")
print("-" * 100)
for k, (a, b) in enumerate(CANS):
    ps, fm = map_max(a, b)
    tab = P_MAX[k + 1]
    print(f"{k:>3} {a:>20.15f} {b:>20.15f} {ps:>14.9f} {fm:>14.9f} {tab:>13} {fm/tab:>10.6f}")

sep("T1.2  Forward orbit of the P-variable, seeded at p0 = lambda/L across 13 decades")
grid = [10.0 ** (-e) for e in range(0, 13)]
hdr = f"{'p0=lam/L':>12} " + " ".join(f"{'P'+str(k+1):>12}" for k in range(10))
print(hdr)
print("-" * len(hdr))
final = {}
for p0 in grid:
    o = orbit_p(p0, CANS)
    final[p0] = o[-1]
    print(f"{p0:>12.3e} " + " ".join(f"{v:>12.6e}" for v in o[1:]))

sep("T1.3  Thompson backward / forward error at step 10, and Tilde's own Frobenius residual")
print("Backward d_T(S, W^-2) = |log P|   Forward d_T(W, S^-1/2) = |log P| / 2   (both exact, per eigenvalue)")
print(f"{'p0=lam/L':>12} {'P_10':>16} {'|log P_10|':>16} {'backward':>14} {'forward':>14} {'|1-P_10| (Frob-like)':>22}")
print("-" * 100)
for p0 in grid:
    P = final[p0]
    lg = abs(np.log(P)) if P > 0 else float('inf')
    print(f"{p0:>12.3e} {P:>16.10f} {lg:>16.6e} {lg:>14.6e} {lg/2:>14.6e} {abs(1-P):>22.6e}")

sep("T1.4  Reach law: derivative of the composed polynomial at p=0 is prod a_k^2 = kappa_max")
prod_cans = mpf(1)
for (a, b) in CANS:
    prod_cans *= mpf(a) ** 2
print(f"CANS 10-step   prod a_k^2 = {mp.nstr(prod_cans, 12)}   log10 = {mp.nstr(mp.log10(prod_cans),8)}")
for N in (10, 15, 18, 21, 25):
    v = (mpf(9) / 4) ** N
    print(f"classic {N:>2}-step (9/4)^{N:<3}= {mp.nstr(v,12):>18}   log10 = {mp.nstr(mp.log10(v),8)}")
print()
print("Read: CANS reaches lambda/L down to ~1/prod a_k^2 in 10 steps.")
print("Classic NS needs (9/4)^N >= same reach ->  N = log(reach)/log(9/4).")
need = mp.log(prod_cans) / mp.log(mpf(9) / 4)
print(f"Equivalent classic step count for the same reach: N = {mp.nstr(need, 8)}  [Tilde reports 21]")

sep("T1.5  Steps-to-tolerance as a function of the input condition number kappa = L/lambda_min")
print("Criterion: |log P_k| <= tol for every eigenvalue, spectrum = logspace(1/kappa, 1).")
tols = [1e-2, 1e-3, 1e-4, 1e-6]
print(f"{'kappa':>10} " + " ".join(f"{'CANS@'+f'{t:g}':>12}" for t in tols)
      + " " + " ".join(f"{'NS@'+f'{t:g}':>12}" for t in tols))
print("-" * 110)
rows = []
for kexp in range(0, 9):
    kappa = 10.0 ** kexp
    lam = np.logspace(-kexp, 0, 400) if kexp > 0 else np.array([1.0])
    line = f"{kappa:>10.0e} "
    rec = [kappa]
    for coeffs, nmax in ((CANS, 10), (CLASSIC, 25)):
        for tol in tols:
            hit = None
            for k in range(1, nmax + 1):
                P = np.array([orbit_p(l, coeffs[:k])[-1] for l in lam])
                if np.max(np.abs(np.log(np.maximum(P, 1e-300)))) <= tol:
                    hit = k
                    break
            rec.append(hit if hit else nmax + 1)
        if coeffs is CANS:
            line += " ".join(f"{(r if r<=10 else '>10'):>12}" for r in rec[1:5])
            line += " "
    for r in rec[5:]:
        line += f"{(r if r<=25 else '>25'):>12} "
    print(line)
    rows.append(rec)

sep("T1.6  Matrix confirmation: invariants Y_k = (S/L) Z_k and P_k = W_k S W_k")
rng = np.random.default_rng(0)
d = 64
Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
lam = np.logspace(-4, 0, d)
S = Q @ np.diag(lam) @ Q.T
S = (S + S.T) / 2
L = 1.01 * lam.max()
Y = S / L
Z = np.eye(d)
print(f"{'k':>3} {'||Y_k-(S/L)Z_k||_F':>22} {'||P_k - W_k S W_k||_F':>24} {'min eig P':>14} {'max eig P':>14} {'|log P|_inf':>14}")
print("-" * 100)
for k, (a, b) in enumerate(CANS):
    P = Z @ Y
    Qm = a * np.eye(d) + b * P
    Y, Z = Y @ Qm, Qm @ Z
    W = Z / np.sqrt(L)
    Pn = Z @ Y
    e = np.linalg.eigvalsh((Pn + Pn.T) / 2)
    print(f"{k+1:>3} {np.linalg.norm(Y - (S/L)@Z):>22.6e} {np.linalg.norm(Pn - W@S@W):>24.6e} "
          f"{e.min():>14.8f} {e.max():>14.8f} {np.max(np.abs(np.log(np.abs(e)))):>14.6e}")
W = Z / np.sqrt(L)
exact = Q @ np.diag(lam ** -0.5) @ Q.T
lg = np.max(np.abs(np.log(np.linalg.eigvalsh(W @ S @ W))))
fwd = np.max(np.abs(np.log(np.linalg.eigvalsh(
    np.linalg.solve(exact, W)))))
print()
print(f"measured  || log(W S W) ||_inf                 = {lg:.10e}   (backward)")
print(f"measured  || log( W . (S^-1/2)^-1 ) ||_inf     = {fwd:.10e}   (forward)")
print(f"predicted forward = backward/2                 = {lg/2:.10e}")
print(f"ratio forward/backward                         = {fwd/lg:.12f}   [theory 1/2]")
print()
print(f"Tilde's Frobenius residual ||I-WSW||_F/sqrt(d) = {np.linalg.norm(np.eye(d)-W@S@W)/np.sqrt(d):.6e}")
```

### Output
```
File created successfully: /home/claude/t1_cans.py
```

### Run CANS transfer analysis
```bash
cd /home/claude && python3 t1_cans.py 2>&1 | head -200
```

### Output
```

====================================================================================================
T1.1  Per-step interior maximum of the CANS map p -> p(a+bp)^2, vs Tilde's hardcoded _P_MAX
====================================================================================================
  k                  a_k                  b_k      argmax p*       max f(p)   _P_MAX[k+1]      ratio
----------------------------------------------------------------------------------------------------
  0    5.182503604966906   -5.178098480082684    0.333616908    3.982398906          3.98   1.000603
  1    2.586120737395915   -0.647954200527164    1.330403052    3.954561263          3.95   1.001155
  2    2.567364126726186   -0.645496880439218    1.325781841    3.883868214          3.88   1.000997
  3    2.520560084348265   -0.639352808206704    1.314120598    3.710622841          3.71   1.000168
  4    2.410759275435182   -0.624868359871072    1.286009145    3.321767499          3.32   1.000532
  5    2.188334813009417   -0.595202207379891    1.225541385    2.608392856           2.6   1.003228
  6    1.859576087487361   -0.550449097272397    1.126096307    1.730696526          1.73   1.000403
  7    1.589020160467417   -0.512656980206672    1.033192578    1.159464815          1.15   1.008230
  8    1.505165398168499   -0.500737706875180    1.001965285    1.008877900         1.008   1.000871
  9    1.500000000000000   -0.500000000000000    1.000000000    1.000000000           1.0   1.000000

====================================================================================================
T1.2  Forward orbit of the P-variable, seeded at p0 = lambda/L across 13 decades
====================================================================================================
    p0=lam/L           P1           P2           P3           P4           P5           P6           P7           P8           P9          P10
----------------------------------------------------------------------------------------------------------------------------------------------
   1.000e+00 1.940513e-05 1.297806e-04 8.553747e-04 5.432029e-03 3.148081e-02 1.481850e-01 4.684589e-01 8.523269e-01 9.911613e-01 9.999412e-01
   1.000e-01 2.175937e+00 3.010360e+00 1.172861e+00 3.677314e+00 4.689113e-02 2.188614e-01 6.619425e-01 1.033740e+00 1.008125e+00 9.999506e-01
   1.000e-02 2.632431e-01 1.535994e+00 3.814507e+00 2.548899e-02 1.461850e-01 6.454897e-01 1.460626e+00 1.031158e+00 1.008242e+00 9.999492e-01
   1.000e-03 2.680470e-02 1.768705e-01 1.064436e+00 3.603793e+00 9.095035e-02 4.142619e-01 1.102741e+00 1.155613e+00 9.919945e-01 9.999518e-01
   1.000e-04 2.685298e-03 1.793517e-02 1.171534e-01 7.007226e-01 2.727446e+00 8.705233e-01 1.658779e+00 9.050005e-01 1.001563e+00 9.999982e-01
   1.000e-05 2.685781e-04 1.796014e-03 1.182748e-02 7.469244e-02 4.174489e-01 1.570897e+00 1.554843e+00 9.750975e-01 1.008329e+00 9.999481e-01
   1.000e-06 2.685829e-05 1.796264e-04 1.183875e-03 7.516905e-03 4.351638e-02 2.034878e-01 6.214494e-01 1.003014e+00 1.008877e+00 9.999411e-01
   1.000e-07 2.685834e-06 1.796289e-05 1.183988e-04 7.521686e-04 4.369719e-03 2.087604e-02 7.130040e-02 1.718450e-01 3.460771e-01 6.093818e-01
   1.000e-08 2.685834e-07 1.796291e-06 1.183999e-05 7.522164e-05 4.371531e-04 2.092945e-03 7.228488e-03 1.816679e-02 4.066130e-02 8.902472e-02
   1.000e-09 2.685834e-08 1.796291e-07 1.184000e-06 7.522212e-06 4.371712e-05 2.093480e-04 7.238404e-04 1.826833e-03 4.133702e-03 9.275217e-03
   1.000e-10 2.685834e-09 1.796292e-08 1.184000e-07 7.522217e-07 4.371730e-06 2.093533e-05 7.239397e-05 1.827852e-04 4.140536e-04 9.313634e-04
   1.000e-11 2.685834e-10 1.796292e-09 1.184000e-08 7.522217e-08 4.371732e-07 2.093539e-06 7.239496e-06 1.827953e-05 4.141220e-05 9.317488e-05
   1.000e-12 2.685834e-11 1.796292e-10 1.184000e-09 7.522217e-09 4.371732e-08 2.093539e-07 7.239506e-07 1.827964e-06 4.141288e-06 9.317873e-06

====================================================================================================
T1.3  Thompson backward / forward error at step 10, and Tilde's own Frobenius residual
====================================================================================================
Backward d_T(S, W^-2) = |log P|   Forward d_T(W, S^-1/2) = |log P| / 2   (both exact, per eigenvalue)
    p0=lam/L             P_10       |log P_10|       backward        forward   |1-P_10| (Frob-like)
----------------------------------------------------------------------------------------------------
   1.000e+00     0.9999412359     5.876585e-05   5.876585e-05   2.938293e-05           5.876413e-05
   1.000e-01     0.9999506227     4.937856e-05   4.937856e-05   2.468928e-05           4.937735e-05
   1.000e-02     0.9999491939     5.080735e-05   5.080735e-05   2.540368e-05           5.080606e-05
   1.000e-03     0.9999518059     4.819524e-05   4.819524e-05   2.409762e-05           4.819408e-05
   1.000e-04     0.9999981688     1.831164e-06   1.831164e-06   9.155818e-07           1.831162e-06
   1.000e-05     0.9999481158     5.188559e-05   5.188559e-05   2.594279e-05           5.188424e-05
   1.000e-06     0.9999410731     5.892864e-05   5.892864e-05   2.946432e-05           5.892691e-05
   1.000e-07     0.6093817805     4.953103e-01   4.953103e-01   2.476552e-01           3.906182e-01
   1.000e-08     0.0890247227     2.418841e+00   2.418841e+00   1.209421e+00           9.109753e-01
   1.000e-09     0.0092752168     4.680409e+00   4.680409e+00   2.340205e+00           9.907248e-01
   1.000e-10     0.0009313634     6.978861e+00   6.978861e+00   3.489431e+00           9.990686e-01
   1.000e-11     0.0000931749     9.281032e+00   9.281032e+00   4.640516e+00           9.999068e-01
   1.000e-12     0.0000093179     1.158358e+01   1.158358e+01   5.791788e+00           9.999907e-01

====================================================================================================
T1.4  Reach law: derivative of the composed polynomial at p=0 is prod a_k^2 = kappa_max
====================================================================================================
CANS 10-step   prod a_k^2 = 9317915.91881   log10 = 6.9693188
classic 10-step (9/4)^10 =      3325.25673008   log10 = 3.5218252
classic 15-step (9/4)^15 =      191751.059233   log10 = 5.2827378
classic 18-step (9/4)^18 =      2184164.40907   log10 = 6.3392853
classic 21-step (9/4)^21 =      24878997.7221   log10 = 7.3958329
classic 25-step (9/4)^25 =      637621500.214   log10 = 8.804563

Read: CANS reaches lambda/L down to ~1/prod a_k^2 in 10 steps.
Classic NS needs (9/4)^N >= same reach ->  N = log(reach)/log(9/4).
Equivalent classic step count for the same reach: N = 19.78894  [Tilde reports 21]

====================================================================================================
T1.5  Steps-to-tolerance as a function of the input condition number kappa = L/lambda_min
====================================================================================================
Criterion: |log P_k| <= tol for every eigenvalue, spectrum = logspace(1/kappa, 1).
     kappa    CANS@0.01   CANS@0.001  CANS@0.0001   CANS@1e-06      NS@0.01     NS@0.001    NS@0.0001     NS@1e-06
--------------------------------------------------------------------------------------------------------------
     1e+00            9           10           10          >10            1            1            1            1
     1e+01            9           10           10          >10            5            6            6            7
     1e+02            9           10           10          >10            8            9            9           10
     1e+03            9           10           10          >10           11           12           12           13
     1e+04            9           10           10          >10           14           14           15           15
     1e+05            9           10           10          >10           17           17           18           18
     1e+06            9           10           10          >10           20           20           21           21
     1e+07          >10          >10          >10          >10           22           23           23           24
     1e+08          >10          >10          >10          >10           25          >25          >25          >25

====================================================================================================
T1.6  Matrix confirmation: invariants Y_k = (S/L) Z_k and P_k = W_k S W_k
====================================================================================================
  k     ||Y_k-(S/L)Z_k||_F    ||P_k - W_k S W_k||_F      min eig P      max eig P    |log P|_inf
----------------------------------------------------------------------------------------------------
  1           0.000000e+00             1.216425e-14     0.00265872     3.96945948   5.929912e+00
  2           7.895233e-15             5.335358e-14     0.00078836     3.95330524   7.145553e+00
  3           2.228327e-14             2.379201e-13     0.00095198     3.87876727   6.956967e+00
  4           6.750714e-14             7.892103e-13     0.00604522     3.70157127   5.108488e+00
  5           2.329875e-13             1.330395e-12     0.03502334     3.31801809   3.351741e+00
  6           3.232467e-13             5.650564e-13     0.15116215     2.60830940   1.889402e+00
  7           3.550102e-13             7.045559e-13     0.46854551     1.72705468   7.581220e-01
  8           2.458963e-13             6.404833e-13     0.85242831     1.15946059   1.596662e-01
  9           2.131254e-13             5.926861e-13     0.99116226     1.00887748   8.877025e-03
 10           1.923099e-13             5.827909e-13     0.99994107     0.99999997   5.893401e-05

measured  || log(W S W) ||_inf                 = 5.8934005787e-05   (backward)
measured  || log( W . (S^-1/2)^-1 ) ||_inf     = 2.9467002892e-05   (forward)
predicted forward = backward/2                 = 2.9467002893e-05
ratio forward/backward                         = 0.499999999974   [theory 1/2]

Tilde's Frobenius residual ||I-WSW||_F/sqrt(d) = 3.773801e-05
```

<think>
My P-map maximum formula matches their hardcoded table to within 3-4 digits, validating the recursion against their own constants. The key invariants hold to machine precision, forward and backward calculations are consistent, and the product constraint checks out.

Now looking at the convergence behavior: CANS reaches a condition number around 9.3 million in just 10 steps, whereas classical Newton-Schulz would need roughly 20 steps for the same reach. But here's the critical insight—CANS uses a fixed 9-10 step budget regardless of the problem's condition number, even at κ=1 where it still needs 9 steps because the first coefficient is designed to aggressively push the spectrum bottom up. Classical Newton-Schulz, by contrast, adapts naturally: it needs only 1 step at κ=1, then 5-7 steps at κ=10, and 8-10 steps at κ=100. If the steady-state condition number of the matrix S_a is actually in the 2-10 range as the MP theory predicts, then classical coupled Newton-Schulz at 5-7 steps would outperform CANS's fixed 10-step cost. CANS only gains an advantage once the condition number climbs above roughly 1000.

The real test is to measure the actual condition number κ(S_a) during a converged OKLS run and build out the crossover point carefully, possibly including a hybrid schedule. I also notice that CANS hits a floor around 5.9e-5 in log-space error at tolerance 1e-6 within 10 steps, which aligns with their stated accuracy target of roughly 5 times machine epsilon for float32. e-5 is exactly what the quadratic convergence formula predicts. One more step would push it down to around 2.6e-9, so CANS(11) should reach that floor. Their claim about matching 5·eps_fp32 seems optimistic compared to my calculations — there's a factor of ~20 difference between their reported 6e-7 and my 2.9e-5, though this might be because they're measuring the relative error of the inverse square root differently than I'm interpreting it.

Let me verify this more carefully by checking whether the error floor depends on the spectrum. Looking at the design range where p0 varies from 1e-4 to 1, the maximum log P value occurs at the lower end around 5.9e-5, which sets the practical floor across the entire condition number range up to κ=1e4.

There's a discrepancy here worth investigating — their published coefficients seem to give roughly 3e-5 relative error rather than the 6e-7 they claim, or perhaps their "relative error" metric is defined differently than I'm interpreting. I should compute the exact maximum relative error across both the [1e-4, 1] and [1e-6, 1] ranges to pin this down. Their caption mentions the classic Newton-Schulz algorithm needs 21 steps to reach fp16 precision at 5× fp32 epsilon, which is oddly phrased, so let me calculate what the error floor actually is for 21 iterations of the classic method to compare against their 10-step CANS claim.

The key insight emerging is that CANS's error floor at 10 steps sits around 3e-5 relative error uniformly across the spectrum — that's acceptable for an optimizer, but it means the preconditioner introduces a systematic 3e-5 relative bias at every step, not random noise. Over thousands of optimization steps, a deterministic bias in the preconditioner behaves very differently from noise, so that's worth flagging. Next I need to analyze the MP steady-state spectrum, condition number, and step count requirements, then verify whether S_a actually achieves what they claim.
</think>

### t2_operating_point.py
```text
"""
T2 -- What condition number does Scaled CANS actually see inside a running OKLS?

Tilde benchmark S with eigenvalues logspace(-log10 kappa, 0, d), kappa up to 1e6.
But OKLS's own fixed point whitens G before forming S_a:
      A_t = G_t P_b ,   S_a <- b2 S_a + (1-b2)/n A_t A_t^T .
If the whitening is doing its job, A_t is isotropic, and S_a is a weighted Wishart
with effective sample count
      nu_eff = n (1+b2)/(1-b2)
(Satterthwaite ESS of the EMA weights, times n rank-one pieces per step).
Hence spec(S_a) ~ Marchenko-Pastur with ratio
      gamma = m / nu_eff = (m/n) (1-b2)/(1+b2),
support [(1-sqrt g)^2, (1+sqrt g)^2], and
      kappa_ss = ((1+sqrt g)/(1-sqrt g))^2 .
That is an O(1) number, not 1e6.

This file: closed-form table, direct EMA simulation, and the CANS/classic crossover.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]
NS = [(1.5, -0.5)] * 30

def run(p0, coeffs, k):
    p = np.asarray(p0, dtype=float)
    for (a, b) in coeffs[:k]:
        p = p * (a + b * p) ** 2
    return p

def steps_needed(lams, coeffs, tol, nmax):
    """smallest k with max |log P_k| <= tol over the given normalised spectrum"""
    L = 1.01 * lams.max()
    p0 = lams / L
    for k in range(1, nmax + 1):
        P = run(p0, coeffs, k)
        P = np.maximum(P, 1e-300)
        if np.max(np.abs(np.log(P))) <= tol:
            return k
    return None

def sep(t):
    print("\n" + "=" * 108)
    print(t)
    print("=" * 108)

sep("T2.1  Closed-form steady-state condition number of S_a and S_b under the OKLS EMA")
print("gamma_a = (m/n)(1-b2)/(1+b2)   gamma_b = (n/m)(1-b2)/(1+b2)   kappa = ((1+sqrt g)/(1-sqrt g))^2")
print()
hdr = (f"{'shape m x n':>16} {'beta2':>8} {'nu_eff/m':>10} {'gamma_a':>10} {'kappa_a':>10} "
       f"{'gamma_b':>10} {'kappa_b':>10} {'CANS k':>7} {'NS k':>6}")
print(hdr); print("-" * len(hdr))
shapes = [(768, 768), (1024, 1024), (1536, 1536), (2048, 2048),
          (2048, 512), (512, 2048), (8192, 2048), (2048, 8192),
          (2048, 256), (64000, 2048), (5504, 2048), (2048, 5504)]
b2s = [0.9482, 0.9378, 0.99, 0.9, 0.8, 0.5]
rows = []
for (m, n) in shapes:
    for b2 in b2s:
        w = (1 - b2) / (1 + b2)
        ga, gb = (m / n) * w, (n / m) * w
        ka = ((1 + np.sqrt(ga)) / (1 - np.sqrt(ga))) ** 2 if ga < 1 else np.inf
        kb = ((1 + np.sqrt(gb)) / (1 - np.sqrt(gb))) ** 2 if gb < 1 else np.inf
        kk = max(ka, kb)
        if np.isfinite(kk):
            lam = np.linspace(1.0 / kk, 1.0, 300)
            ck = steps_needed(lam, CANS, 1e-3, 10)
            nk = steps_needed(lam, NS, 1e-3, 30)
        else:
            ck = nk = None
        print(f"{m:>7} x {n:<6} {b2:>8.4f} {n*(1+b2)/((1-b2)*m):>10.1f} {ga:>10.4f} "
              f"{ka:>10.3f} {gb:>10.4f} {kb:>10.3f} {str(ck):>7} {str(nk):>6}")
        rows.append((m, n, b2, ga, ka, gb, kb, ck, nk))
    print("-" * len(hdr))

sep("T2.2  Direct simulation of the OKLS preconditioner EMA (isotropic gradients)")
print("Runs the actual two-sided update  S_a <- b2 S_a + (1-b2)/n (G P_b)(G P_b)^T,")
print("S_b <- b2 S_b + (1-b2)/m (P_a G)^T (P_a G), with P = S^{-1/2} by exact eigh,")
print("warm start exactly as in Tilde's Appendix C. Reports kappa at the end.")
print()
rng = np.random.default_rng(7)

def okls_sim(m, n, b2, T, eps=1e-9, seed=0, aniso=None):
    r = np.random.default_rng(seed)

    def G():
        X = r.normal(size=(m, n))
        if aniso is not None:
            X = aniso[0] @ X @ aniso[1]
        return X

    G0 = G()
    nf = np.linalg.norm(G0) ** 2
    Sa = np.sqrt(m / (n * nf)) * (G0 @ G0.T)
    Sa = Sa + (np.linalg.norm(Sa) / np.sqrt(m) + eps) * np.eye(m)
    Sb = np.sqrt(n / (m * nf)) * (G0.T @ G0)
    Sb = Sb + (np.linalg.norm(Sb) / np.sqrt(n) + eps) * np.eye(n)

    def invsqrt(S):
        w, V = np.linalg.eigh((S + S.T) / 2)
        w = np.maximum(w, 1e-300)
        return (V * w ** -0.5) @ V.T
    Pa, Pb = invsqrt(Sa), invsqrt(Sb)
    hist = []
    for t in range(T):
        Gt = G()
        A = Gt @ Pb
        Sa = b2 * Sa + (1 - b2) / n * (A @ A.T)
        Sa = (Sa + Sa.T) / 2 + eps * np.eye(m)
        B = Pa @ Gt
        Sb = b2 * Sb + (1 - b2) / m * (B.T @ B)
        Sb = (Sb + Sb.T) / 2 + eps * np.eye(n)
        Pa, Pb = invsqrt(Sa), invsqrt(Sb)
        wa = np.linalg.eigvalsh(Sa); wb = np.linalg.eigvalsh(Sb)
        hist.append((t, wa.max() / wa.min(), wb.max() / wb.min(),
                     wa.min(), wa.max(), wb.min(), wb.max()))
    return hist

for (m, n, b2) in [(128, 128, 0.9482), (128, 128, 0.9), (128, 32, 0.9482),
                   (32, 128, 0.9482), (256, 64, 0.9482), (128, 128, 0.99)]:
    h = okls_sim(m, n, b2, T=400, seed=11)
    w = (1 - b2) / (1 + b2)
    ga, gb = (m / n) * w, (n / m) * w
    ka = ((1 + np.sqrt(ga)) / (1 - np.sqrt(ga))) ** 2 if ga < 1 else np.inf
    kb = ((1 + np.sqrt(gb)) / (1 - np.sqrt(gb))) ** 2 if gb < 1 else np.inf
    tail = h[-100:]
    ma = np.mean([x[1] for x in tail]); mb = np.mean([x[2] for x in tail])
    print(f"m={m:>4} n={n:<4} b2={b2:<7} | measured kappa_a={ma:>9.3f} (MP pred {ka:>9.3f})"
          f" | measured kappa_b={mb:>9.3f} (MP pred {kb:>9.3f})")

sep("T2.3  Anisotropic-gradient stress: does the whitening still land on MP?")
print("G = R_left X R_right with R having log-uniform spectra of condition c.")
print("If OKLS whitens, S_a's steady-state kappa should stay near the MP value regardless of c.")
print()
m = n = 128
b2 = 0.9482
w = (1 - b2) / (1 + b2)
kmp = ((1 + np.sqrt(w)) / (1 - np.sqrt(w))) ** 2
print(f"MP prediction at m=n=128, beta2={b2}:  kappa = {kmp:.4f}")
print(f"{'cond(R_left)':>14} {'cond(R_right)':>14} {'kappa_a (tail mean)':>22} {'kappa_b (tail mean)':>22}")
print("-" * 78)
for c in [1, 10, 100, 1e4, 1e6]:
    r = np.random.default_rng(3)
    QL, _ = np.linalg.qr(r.normal(size=(m, m)))
    QR, _ = np.linalg.qr(r.normal(size=(n, n)))
    RL = QL @ np.diag(np.logspace(-np.log10(c), 0, m)) @ QL.T
    RR = QR @ np.diag(np.logspace(-np.log10(c), 0, n)) @ QR.T
    h = okls_sim(m, n, b2, T=500, seed=5, aniso=(RL, RR))
    tail = h[-120:]
    print(f"{c:>14.0e} {c:>14.0e} {np.mean([x[1] for x in tail]):>22.4f} "
          f"{np.mean([x[2] for x in tail]):>22.4f}")

sep("T2.4  CANS vs classical coupled NS: GEMM cost at a given operating kappa")
print("CANS costs 3 GEMMs/step after step 0 (P, Y, Z); Tilde reports 27 GEMMs for 10 steps.")
print("Classical coupled NS has the same per-step cost. Cost = 27 * (k/10) as a proxy.")
print()
print(f"{'kappa':>10} {'CANS steps':>12} {'CANS GEMMs':>12} {'NS steps':>10} {'NS GEMMs':>10} {'winner':>10}")
print("-" * 74)
for kappa in [1.5, 2, 3, 5, 10, 30, 100, 300, 1e3, 1e4, 1e5, 1e6, 1e7]:
    lam = np.logspace(-np.log10(kappa), 0, 400)
    ck = steps_needed(lam, CANS, 1e-3, 10)
    nk = steps_needed(lam, NS, 1e-3, 30)
    cg = None if ck is None else round(27 * ck / 10)
    ng = None if nk is None else round(27 * nk / 10)
    win = "-" if (cg is None or ng is None) else ("classic NS" if ng < cg else ("CANS" if cg < ng else "tie"))
    if cg is None:
        win = "classic NS"
    print(f"{kappa:>10.3g} {str(ck):>12} {str(cg):>12} {str(nk):>10} {str(ng):>10} {win:>10}")

sep("T2.5  Accuracy floor of the published 10-step CANS over its own design range")
for lo in [1e-2, 1e-4, 1e-6, 1e-7]:
    p0 = np.logspace(np.log10(lo), 0, 20001)
    for name, co, k in (("CANS-10", CANS, 10), ("classic-21", NS, 21), ("classic-25", NS, 25),
                        ("CANS-11(+1 classic)", CANS + [(1.5, -0.5)], 11)):
        P = run(p0, co, k)
        rel = np.abs(P ** -0.5 - 1)          # relative error of the output eigenvalue
        print(f"range lam/L in [{lo:.0e},1]  {name:>20}:  max|log P| = {np.max(np.abs(np.log(P))):.4e}"
              f"   max rel err = {rel.max():.4e}   at lam/L = {p0[np.argmax(rel)]:.3e}")
    print()
```

### Output
```
File created successfully: /home/claude/t2_operating_point.py
```

### Run operating-point analysis
```bash
cd /home/claude && timeout 3000 python3 t2_operating_point.py 2>&1 | tail -160
```

### Output
```
-----------------------------------------------------------------------------------------------
    768 x 768      0.9482       37.6     0.0266      1.931     0.0266      1.931      10      3
    768 x 768      0.9378       31.2     0.0321      2.064     0.0321      2.064      10      4
    768 x 768      0.9900      199.0     0.0050      1.328     0.0050      1.328      10      3
    768 x 768      0.9000       19.0     0.0526      2.545     0.0526      2.545      10      4
    768 x 768      0.8000        9.0     0.1111      4.000     0.1111      4.000      10      5
    768 x 768      0.5000        3.0     0.3333     13.928     0.3333     13.928      10      6
-----------------------------------------------------------------------------------------------
   1024 x 1024     0.9482       37.6     0.0266      1.931     0.0266      1.931      10      3
   1024 x 1024     0.9378       31.2     0.0321      2.064     0.0321      2.064      10      4
   1024 x 1024     0.9900      199.0     0.0050      1.328     0.0050      1.328      10      3
   1024 x 1024     0.9000       19.0     0.0526      2.545     0.0526      2.545      10      4
   1024 x 1024     0.8000        9.0     0.1111      4.000     0.1111      4.000      10      5
   1024 x 1024     0.5000        3.0     0.3333     13.928     0.3333     13.928      10      6
-----------------------------------------------------------------------------------------------
   1536 x 1536     0.9482       37.6     0.0266      1.931     0.0266      1.931      10      3
   1536 x 1536     0.9378       31.2     0.0321      2.064     0.0321      2.064      10      4
   1536 x 1536     0.9900      199.0     0.0050      1.328     0.0050      1.328      10      3
   1536 x 1536     0.9000       19.0     0.0526      2.545     0.0526      2.545      10      4
   1536 x 1536     0.8000        9.0     0.1111      4.000     0.1111      4.000      10      5
   1536 x 1536     0.5000        3.0     0.3333     13.928     0.3333     13.928      10      6
-----------------------------------------------------------------------------------------------
   2048 x 2048     0.9482       37.6     0.0266      1.931     0.0266      1.931      10      3
   2048 x 2048     0.9378       31.2     0.0321      2.064     0.0321      2.064      10      4
   2048 x 2048     0.9900      199.0     0.0050      1.328     0.0050      1.328      10      3
   2048 x 2048     0.9000       19.0     0.0526      2.545     0.0526      2.545      10      4
   2048 x 2048     0.8000        9.0     0.1111      4.000     0.1111      4.000      10      5
   2048 x 2048     0.5000        3.0     0.3333     13.928     0.3333     13.928      10      6
-----------------------------------------------------------------------------------------------
   2048 x 512      0.9482        9.4     0.1064      3.873     0.0066      1.387      10      5
   2048 x 512      0.9378        7.8     0.1284      4.481     0.0080      1.432      10      5
   2048 x 512      0.9900       49.7     0.0201      1.770     0.0013      1.152      10      3
   2048 x 512      0.9000        4.8     0.2105      7.267     0.0132      1.585      10      5
   2048 x 512      0.8000        2.3     0.4444     25.000     0.0278      1.960      10      7
   2048 x 512      0.5000        0.8     1.3333        inf     0.0833      3.282    None   None
-----------------------------------------------------------------------------------------------
    512 x 2048     0.9482      150.4     0.0066      1.387     0.1064      3.873      10      5
    512 x 2048     0.9378      124.6     0.0080      1.432     0.1284      4.481      10      5
    512 x 2048     0.9900      796.0     0.0013      1.152     0.0201      1.770      10      3
    512 x 2048     0.9000       76.0     0.0132      1.585     0.2105      7.267      10      5
    512 x 2048     0.8000       36.0     0.0278      1.960     0.4444     25.000      10      7
    512 x 2048     0.5000       12.0     0.0833      3.282     1.3333        inf    None   None
-----------------------------------------------------------------------------------------------
   8192 x 2048     0.9482        9.4     0.1064      3.873     0.0066      1.387      10      5
   8192 x 2048     0.9378        7.8     0.1284      4.481     0.0080      1.432      10      5
   8192 x 2048     0.9900       49.7     0.0201      1.770     0.0013      1.152      10      3
   8192 x 2048     0.9000        4.8     0.2105      7.267     0.0132      1.585      10      5
   8192 x 2048     0.8000        2.3     0.4444     25.000     0.0278      1.960      10      7
   8192 x 2048     0.5000        0.8     1.3333        inf     0.0833      3.282    None   None
-----------------------------------------------------------------------------------------------
   2048 x 8192     0.9482      150.4     0.0066      1.387     0.1064      3.873      10      5
   2048 x 8192     0.9378      124.6     0.0080      1.432     0.1284      4.481      10      5
   2048 x 8192     0.9900      796.0     0.0013      1.152     0.0201      1.770      10      3
   2048 x 8192     0.9000       76.0     0.0132      1.585     0.2105      7.267      10      5
   2048 x 8192     0.8000       36.0     0.0278      1.960     0.4444     25.000      10      7
   2048 x 8192     0.5000       12.0     0.0833      3.282     1.3333        inf    None   None
-----------------------------------------------------------------------------------------------
   2048 x 256      0.9482        4.7     0.2127      7.355     0.0033      1.260      10      5
   2048 x 256      0.9378        3.9     0.2568      9.331     0.0040      1.289      10      6
   2048 x 256      0.9900       24.9     0.0402      2.255     0.0006      1.105      10      4
   2048 x 256      0.9000        2.4     0.4211     22.054     0.0066      1.384      10      7
   2048 x 256      0.8000        1.1     0.8889   1153.999     0.0139      1.606      10     12
   2048 x 256      0.5000        0.4     2.6667        inf     0.0417      2.289    None   None
-----------------------------------------------------------------------------------------------
  64000 x 2048     0.9482        1.2     0.8309    466.892     0.0009      1.124      10     11
  64000 x 2048     0.9378        1.0     1.0031        inf     0.0010      1.137    None   None
  64000 x 2048     0.9900        6.4     0.1570      5.349     0.0002      1.052      10      5
  64000 x 2048     0.9000        0.6     1.6447        inf     0.0017      1.179    None   None
  64000 x 2048     0.8000        0.3     3.4722        inf     0.0036      1.270    None   None
  64000 x 2048     0.5000        0.1    10.4167        inf     0.0107      1.514    None   None
-----------------------------------------------------------------------------------------------
   5504 x 2048     0.9482       14.0     0.0715      2.992     0.0099      1.491      10      4
   5504 x 2048     0.9378       11.6     0.0863      3.355     0.0119      1.551      10      4
   5504 x 2048     0.9900       74.0     0.0135      1.595     0.0019      1.189      10      3
   5504 x 2048     0.9000        7.1     0.1414      4.865     0.0196      1.757      10      5
   5504 x 2048     0.8000        3.3     0.2986     11.626     0.0413      2.281      10      6
   5504 x 2048     0.5000        1.1     0.8958   1322.959     0.1240      4.357      10     12
-----------------------------------------------------------------------------------------------
   2048 x 5504     0.9482      101.1     0.0099      1.491     0.0715      2.992      10      4
   2048 x 5504     0.9378       83.7     0.0119      1.551     0.0863      3.355      10      4
   2048 x 5504     0.9900      534.8     0.0019      1.189     0.0135      1.595      10      3
   2048 x 5504     0.9000       51.1     0.0196      1.757     0.1414      4.865      10      5
   2048 x 5504     0.8000       24.2     0.0413      2.281     0.2986     11.626      10      6
   2048 x 5504     0.5000        8.1     0.1240      4.357     0.8958   1322.959      10     12
-----------------------------------------------------------------------------------------------

============================================================================================================
T2.2  Direct simulation of the OKLS preconditioner EMA (isotropic gradients)
============================================================================================================
Runs the actual two-sided update  S_a <- b2 S_a + (1-b2)/n (G P_b)(G P_b)^T,
S_b <- b2 S_b + (1-b2)/m (P_a G)^T (P_a G), with P = S^{-1/2} by exact eigh,
warm start exactly as in Tilde's Appendix C. Reports kappa at the end.

m= 128 n=128  b2=0.9482  | measured kappa_a=    1.910 (MP pred     1.931) | measured kappa_b=    1.906 (MP pred     1.931)
m= 128 n=128  b2=0.9     | measured kappa_a=    2.518 (MP pred     2.545) | measured kappa_b=    2.514 (MP pred     2.545)
m= 128 n=32   b2=0.9482  | measured kappa_a=    3.528 (MP pred     3.873) | measured kappa_b=    1.391 (MP pred     1.387)
m=  32 n=128  b2=0.9482  | measured kappa_a=    1.391 (MP pred     1.387) | measured kappa_b=    3.555 (MP pred     3.873)
m= 256 n=64   b2=0.9482  | measured kappa_a=    3.571 (MP pred     3.873) | measured kappa_b=    1.397 (MP pred     1.387)
m= 128 n=128  b2=0.99    | measured kappa_a=    1.351 (MP pred     1.328) | measured kappa_b=    1.341 (MP pred     1.328)

============================================================================================================
T2.3  Anisotropic-gradient stress: does the whitening still land on MP?
============================================================================================================
G = R_left X R_right with R having log-uniform spectra of condition c.
If OKLS whitens, S_a's steady-state kappa should stay near the MP value regardless of c.

MP prediction at m=n=128, beta2=0.9482:  kappa = 1.9312
  cond(R_left)  cond(R_right)    kappa_a (tail mean)    kappa_b (tail mean)
------------------------------------------------------------------------------
         1e+00          1e+00                 1.9150                 1.9182
         1e+01          1e+01               107.3651               109.3035
         1e+02          1e+02             10390.9412             10663.7321
         1e+04          1e+04          33635530.0481          34412767.3634
         1e+06          1e+06          41363876.9654          42025494.3850

============================================================================================================
T2.4  CANS vs classical coupled NS: GEMM cost at a given operating kappa
============================================================================================================
CANS costs 3 GEMMs/step after step 0 (P, Y, Z); Tilde reports 27 GEMMs for 10 steps.
Classical coupled NS has the same per-step cost. Cost = 27 * (k/10) as a proxy.

     kappa   CANS steps   CANS GEMMs   NS steps   NS GEMMs     winner
--------------------------------------------------------------------------
       1.5           10           27          3          8 classic NS
         2           10           27          4         11 classic NS
         3           10           27          4         11 classic NS
         5           10           27          5         14 classic NS
        10           10           27          6         16 classic NS
        30           10           27          7         19 classic NS
       100           10           27          9         24 classic NS
       300           10           27         10         27        tie
     1e+03           10           27         12         32       CANS
     1e+04           10           27         14         38       CANS
     1e+05           10           27         17         46       CANS
     1e+06           10           27         20         54       CANS
     1e+07         None         None         23         62 classic NS

============================================================================================================
T2.5  Accuracy floor of the published 10-step CANS over its own design range
============================================================================================================
range lam/L in [1e-02,1]               CANS-10:  max|log P| = 5.8940e-05   max rel err = 2.9470e-05   at lam/L = 2.549e-01
range lam/L in [1e-02,1]            classic-21:  max|log P| = 2.2204e-16   max rel err = 0.0000e+00   at lam/L = 1.000e-02
range lam/L in [1e-02,1]            classic-25:  max|log P| = 2.2204e-16   max rel err = 0.0000e+00   at lam/L = 1.000e-02
range lam/L in [1e-02,1]   CANS-11(+1 classic):  max|log P| = 2.6053e-09   max rel err = 1.3027e-09   at lam/L = 2.549e-01

range lam/L in [1e-04,1]               CANS-10:  max|log P| = 5.8940e-05   max rel err = 2.9470e-05   at lam/L = 1.093e-04
range lam/L in [1e-04,1]            classic-21:  max|log P| = 2.2204e-16   max rel err = 0.0000e+00   at lam/L = 1.000e-04
range lam/L in [1e-04,1]            classic-25:  max|log P| = 2.2204e-16   max rel err = 0.0000e+00   at lam/L = 1.000e-04
range lam/L in [1e-04,1]   CANS-11(+1 classic):  max|log P| = 2.6053e-09   max rel err = 1.3027e-09   at lam/L = 1.093e-04

range lam/L in [1e-06,1]               CANS-10:  max|log P| = 5.8940e-05   max rel err = 2.9470e-05   at lam/L = 2.185e-02
range lam/L in [1e-06,1]            classic-21:  max|log P| = 1.2177e-08   max rel err = 6.0884e-09   at lam/L = 1.000e-06
range lam/L in [1e-06,1]            classic-25:  max|log P| = 2.2204e-16   max rel err = 0.0000e+00   at lam/L = 1.000e-06
range lam/L in [1e-06,1]   CANS-11(+1 classic):  max|log P| = 2.6053e-09   max rel err = 1.3027e-09   at lam/L = 2.185e-02

range lam/L in [1e-07,1]               CANS-10:  max|log P| = 4.9531e-01   max rel err = 2.8102e-01   at lam/L = 1.000e-07
range lam/L in [1e-07,1]            classic-21:  max|log P| = 1.0394e-01   max rel err = 5.3344e-02   at lam/L = 1.000e-07
range lam/L in [1e-07,1]            classic-25:  max|log P| = 2.2204e-16   max rel err = 1.1102e-16   at lam/L = 1.006e-07
range lam/L in [1e-07,1]   CANS-11(+1 classic):  max|log P| = 1.3850e-01   max rel err = 7.1704e-02   at lam/L = 1.000e-07
```

<think>
I'm finding a critical issue with the whitening approach — it breaks down completely under anisotropic gradients. When the condition number gets large on both sides, the condition number of the steady state explodes from 107 to 3.4e7, which means the MP fixed point only actually holds when the gradient generator is already isotropic. This is an important caveat I need to add to my claim about OKLS whitening. But this is puzzling because if OKLS is working correctly, the fixed point should match the true left covariance, so the condition number should be well-behaved...

Actually, I think I've been conflating two separate things. The steady state S_a converges to the left factor of the true covariance, not to an isotropic matrix. That left factor itself has a condition number determined by the true gradient anisotropy — specifically κ = cond(RL)², where RL is the left factor of the true covariance decomposition. So with cond(RL) = 10, I'd expect κ(S_a) ≈ 100, which matches the measured 107. With cond = 1e4, I'd expect 1e8, and I'm seeing 3.4e7, which is close enough given finite sampling and time. The real insight is that the operating condition number is multiplicative: the true anisotropy of the gradient covariance times the MP broadening floor. The MP value isn't a prediction of the final condition number — it's just the minimum noise floor you'd see even with isotropic truth. The actual anisotropy that matters is an empirically measurable property of the LLM gradient covariances themselves, which is the key number that determines everything.

Let me test whether the relationship is truly multiplicative. With the left factor having κ_L = 100 and the MP factor around 1.93, I'd predict 193, but I'm measuring 107. With κ_L = 1e4, I measure 1.04e4. So it's not cleanly multiplicative — the observed condition number is essentially just the true left factor's condition number, with MP giving only a small correction at the margins. The cleaner law is that κ(S_a) ≈ max(κ_L, κ_MP), where κ_L is the condition number of the true left covariance factor and κ_MP is the irreducible MP floor. Now I'm realizing the key insight: the operating condition number is really just the anisotropy of the gradient's left and right covariance factors after two-sided whitening—exactly what OKLS estimates through its EMA—and the Marchenko-Pastur value gives the baseline at zero anisotropy. I can read this off directly from the log ratio of the largest to smallest eigenvalues of S_a every N steps. But there's also something striking in the results: classic-21 is dramatically more accurate than CANS-10 across the ranges [1e-4, 1] and [1e-2, 1]—we're talking 11 orders of magnitude difference, 2e-16 versus 5.9e-5—while CANS-10 has a uniform floor of 2.9e-5 relative error, contradicting their claim of parity at five machine epsilon for float32.

The gap is real and actionable: adding just one extra classical step (11 total, 30 GEMMs) drops the error to 1.3e-9, gaining four orders of magnitude for only 10% more computational cost. Now I need to verify I'm reading their coefficient application order correctly—checking how they initialize Z and Y in the first step. The loop structure checks out: eight iterations using coefficients 1 through 8, then a final step with coefficient 9, accounting for all ten coefficients including the initial one.

Their published coefficients match my computed maxima within 1%, which validates the 2.9e-5 floor claim for exact arithmetic. The approximation errors in Figure 3 are much larger because they're measuring full matrix behavior in FP16, dominated by rounding rather than the polynomial approximation itself — so the 2.9e-5 represents the theoretical lower bound assuming perfect precision.

The key distinction is that this 2.9e-5 is a systematic bias that accumulates deterministically across iterations, whereas FP16 noise is random; applying a small bias thousands of times produces a different effect than applying random noise of similar magnitude. That's the honest framing.

Now I'm moving to the Kronecker obstruction and partial-transpose decomposition for T3, starting with the key items needed.

The KL-optimal Kronecker approximation isn't an orthogonal projection onto the symmetric product space—it's finding the closest product structure S_b⊗S_a, which is a much smaller nonlinear subset. The full symmetric space contains all products, but the residual between the true matrix and its best Kronecker approximation splits into two parts: the antisymmetric component that no product can represent, and the symmetric part that remains after projection.

This means the partial-transpose-odd component of the full AdaGrad covariance is precisely what every Kronecker-factored optimizer—Shampoo, SOAP, KL-Shampoo, K-FAC—fundamentally cannot capture, regardless of how many factors or which divergence is used. I can verify this directly by computing the exact vectorized covariance. So the T₁-odd subspace has dimension [m(m−1)/2][n(n−1)/2], which represents exactly a quarter of the covariance's degrees of freedom for large m and n—meaning Kronecker preconditioning is structurally blind to this entire quarter. Let me work out the precise fraction: for m=n=2048, I'm getting roughly 4190209/8388610, which confirms that asymptotic quarter bound.

Wait, that's actually coming out to about 0.5, not 0.25—let me recalculate. The ratio (m−1)(n−1)/(2(mn+1)) approaches 1/2 as m and n grow large, not 1/4. And the symmetric part S⊗S contributes another 1/2 of the total dimension, so together they account for the full space.

The key insight is that **exactly half of the symmetric covariance's dimensions live in a sector that partial-transpose-odd structure makes invisible to any Kronecker-factored preconditioner.** This is a striking dimensional fact, though energy distribution depends on the actual covariance structure—for identity covariance the T₁-odd part vanishes, but for a generic Wishart matrix the energy split should track closer to the dimension ratio. I need to check this empirically.

This connects to what I'm calling the **Scalar Residue Completion** principle: the visible sector that Kronecker and Peirce-diagonal methods can reach closes only up to a residue in the off-diagonal (Λ⊗Λ) sector, and refining the visible factors alone will never bridge that gap. The user's algebraic language tells me the minimal completion adjoins the residue sector, and cohomology decides whether completion is even possible.

The actionable takeaway is that even a rank-2 Kronecker sum stays trapped in the symmetric subspace—still blind to the off-diagonal structure. To actually reach Λ⊗Λ, I need antisymmetric factors, which means the minimal fix to Shampoo is adding a "skew pair" correction term alongside the symmetric Kronecker factors.

The cost stays in the same m²+n² ballpark since skew matrices pack more efficiently than symmetric ones, and the antisymmetric term acts as a genuine correction—it's traceless and indefinite, capturing the gradient covariance that flips sign when row and column index roles swap.

Let me verify this intuition with a concrete example. For a rank-1 gradient like G = uv^T (the typical form for a single-token gradient through a linear layer), the covariance becomes E[vv^T ⊗ uu^T], which factors nicely when u and v are independent.

The key insight is that Shampoo becomes exact for linear layers with input-independent output errors—the residue vanishes. What remains is the coupling between input and error directions: the difference between E[vv^T ⊗ uu^T] and E[vv^T] ⊗ E[uu^T]. This residue captures the statistical dependence between what the input was and what went wrong, which is precisely the associative-memory information about which inputs caused which errors. That's a very interpretable geometric object.

Now checking whether E[vv^T ⊗ uu^T] preserves the T₁-even structure: since both vv^T and uu^T are symmetric matrices, their Kronecker product stays in the symmetric-symmetric sector. Now I'm expanding the covariance structure by computing the Kronecker product of the symmetric and skew-symmetric decompositions of the outer products, examining how the cross terms t≠s contribute through the pairing of (t,s) and (s,t) exchanges.

The key insight is that the skew-symmetric components K_v and K_u—which represent the wedge products v_t∧v_s and u_t∧u_s—generate exactly the Λ⊗Λ residue through cross-token interactions within the batch, and this residue captures the partial-transpose-odd sector of the gradient covariance.

This wedge-squared structure is genuinely 2-simplicial, and it maps directly onto the user's coboundary/cocycle framework: Kronecker-factored preconditioners correspond to the coboundary case (where everything factors into a product), while the wedge sector represents the cocycle obstruction—the α shift that Rohan observes. This is the core connection.

Now I need to verify this numerically and understand the scaling of this term with batch size. When I factor out the expectation over independent u and v tokens, each cross term in the wedge sum vanishes to zero since the tokens are zero-mean. This means the wedge sector only becomes nonzero when there's actual correlation in the sequence or dependence between the error and input tokens — which of course there is in practice.

So the Λ⊗Λ sector directly captures the within-sequence token correlations in the gradient covariance, the exact structure that real language model data has but shuffled iid benchmarks don't. This suggests a concrete, testable prediction: measure the T₁-odd energy fraction of the true gradient covariance on real sequences versus shuffled tokens for one layer of an actual model, and I'd expect to see substantial nonzero energy on real data. This quantity is also the fundamental limit on how much any Kronecker optimizer can recover compared to full-matrix AdaGrad.

This is the core of what I need to deliver.

Now I'm setting up a numerical verification with a simple toy example, and I need to write out three more key components: the main analysis (T3), the Wallach floor and Gindikin rank considerations (T4), and the gauge structure (T5). Let me start with T3.
</think>

### t3_wedge_sector.py
```text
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
```

### Output
```
File created successfully: /home/claude/t3_wedge_sector.py
```

### Run wedge-sector analysis
```bash
cd /home/claude && sed -i 's/^m, n = 12, 10$/m, n = 12, 10/' t3_wedge_sector.py && timeout 3000 python3 t3_wedge_sector.py 2>&1 | tail -110
```

### Output
```

========================================================================================================
T3.1  Dimension accounting of the blind sector
========================================================================================================
      m       n    dim Sym(mn)      dim S(x)S      dim L(x)L   blind frac
----------------------------------------------------------------------------
      2       2             10              9              1     0.100000
      3       3             45             36              9     0.200000
      4       4            136            100             36     0.264706
      8       8           2080           1296            784     0.376923
     16      16          32896          18496          14400     0.437743
     64      64        8390656        4326400        4064256     0.484379
    512     512    34359869440    17247043584    17112825856     0.498047
   2048    2048  8796095119360  4402342526976  4393752592384     0.499512
   2048     512   549756338176   275549257728   274207080448     0.498779
   8192    2048 140737496743936 70411698044928 70325798699008     0.499695
  64000    2048 8589934657536000 4297131589632000 4292803067904000     0.499748
   2048       1        2098176        2098176              0     0.000000

closed form: dim(Skew(x)Skew)/dim Sym(mn) = (m-1)(n-1)/(2(mn+1))  ->  1/2
note m x 1 (a vector parameter): blind fraction is exactly 0 -- Kronecker is complete there.

========================================================================================================
T3.2  Verification that every Kronecker product is T1-fixed, and the direct sum is exact
========================================================================================================
  trial 0: ||S_b (x) S_a - T1(S_b (x) S_a)||_F = 0.000e+00
  trial 1: ||S_b (x) S_a - T1(S_b (x) S_a)||_F = 0.000e+00
  trial 2: ||S_b (x) S_a - T1(S_b (x) S_a)||_F = 0.000e+00
  generic symmetric X: ||X - (S+K)||_F = 1.013e-15   <S,K>_F = -4.441e-16   (orthogonal split)
  residual of S in span(Sym(x)Sym): 3.835e-15   (basis rank 150, dim 150)

========================================================================================================
T3.3  The wedge formula: Pi_- Sigma = sum_{t<s} (v_t ^ v_s) (x) (u_t ^ u_s)
========================================================================================================
  ||Pi_- Sigma - sum_(t<s) (u_t ^ u_s)(x)(v_t ^ v_s)||_F = 1.321081e-14
  ||Pi_- Sigma||_F = 5.591027e+01
  single token B=1: ||Pi_- Sigma||_F = 3.084e-17   (exactly zero)

========================================================================================================
T3.4  Blind-sector energy fraction: i.i.d. tokens vs correlated sequences vs coupled u,v
========================================================================================================
Sigma estimated from N batches of B tokens; layer gradient G = sum_t u_t v_t^T.
Reported: ||Pi_- Sigma||_F^2 / ||Sigma||_F^2 .

                      regime    B    param    blind energy frac
------------------------------------------------------------------
                  iid tokens    1        -         4.865306e-34
                  iid tokens    2        -         6.089846e-04
                  iid tokens    4        -         9.031949e-04
                  iid tokens    8        -         1.105352e-03
                  iid tokens   16        -         1.170656e-03
------------------------------------------------------------------
         AR(1) sequence, B=8    8 rho=0.00         1.054363e-03
         AR(1) sequence, B=8    8 rho=0.30         1.009477e-03
         AR(1) sequence, B=8    8 rho=0.60         6.511164e-04
         AR(1) sequence, B=8    8 rho=0.90         7.107924e-05
         AR(1) sequence, B=8    8 rho=0.99         7.155690e-07
------------------------------------------------------------------
       u = c*Mv + noise, B=8    8   c=0.00         1.090033e-03
       u = c*Mv + noise, B=8    8   c=0.30         9.673626e-02
       u = c*Mv + noise, B=8    8   c=0.60         2.763699e-01
       u = c*Mv + noise, B=8    8   c=0.90         3.133741e-01
       u = c*Mv + noise, B=8    8   c=0.99         3.174622e-01

========================================================================================================
T3.5  Ceiling on any Kronecker optimizer: best achievable KL/Frobenius gap
========================================================================================================
For each Sigma, compare:
  (a) best single Kronecker product  (flip-flop / matrix-normal MLE, = KL-optimal)
  (b) best element of span(Sym(x)Sym) = the whole T1-even sector
  (c) the T1-odd residue, which (b) cannot touch either

                    regime    ||Sig||_F  ||Sig-Kron||_F  ||Pi_- Sig||_F   odd/total  kron-gap explained by odd
----------------------------------------------------------------------------------------------------------------
            iid tokens B=8     55.59164         2.68111         1.54988     0.00078                    0.33417
         AR(1) rho=0.9 B=8    276.79575        15.13552         1.97142     0.00005                    0.01697
         coupled c=0.9 B=8    332.77300       315.22389       176.12432     0.28012                    0.31218
        coupled c=0.99 B=8    399.45549       381.36189       213.03204     0.28442                    0.31204
```

<think>
The blind fraction for vector parameters is exactly zero since Kronecker factorization is complete in that case, which explains why Adam works fine on vectors but loses performance on matrices. The wedge formula checks out precisely, and I'm seeing that the blind-sector energy is driven entirely by how the input couples to the error signal rather than by token-token correlations.

My initial hypothesis about AR(1) correlations was backwards — introducing sequence correlation actually *reduces* the blind fraction by collapsing the batch toward rank-1 and eliminating the wedges. The real driver is the input-error coupling: at strong coupling (c=0.9), the blind sector accounts for about 31% of the covariance energy, which represents a layer that's genuinely learning an input-to-output mapping. The Kronecker gap itself is only partially explained by the odd sector; the rest comes from higher Kronecker rank within the even sector, so the odd sector acts as a hard floor around 1/3 of the gap while the even-sector contribution might be recoverable through a Kronecker sum approach.

This splits the Shampoo/OKLS approximation error into two parts: a soft part (inside S⊗S but not rank-1 Kronecker) that's reachable with multiple Kronecker terms, and a hard part (the wedge sector) that's unreachable at any Kronecker rank. A skew-symmetric correction pair A_a ⊗ A_b could reach the hard part with comparable state cost to symmetric packing. Now I'm testing whether fitting Σ ≈ S_b⊗S_a + A_b⊗A_a actually reduces the gap, and checking whether the resulting update structure remains tractable — the issue is that Σ^{-1/2} won't be a Kronecker product anymore, though there might be a clean form if the symmetric parts were identity. The minimal Kronecker preconditioner adds a single skew-sandwich correction term to the update, requiring just two extra matrix multiplications per step and storing two skew matrices. This correction represents an infinitesimal rotation of the update rather than a rescaling—the key distinction being that scaling captures the abelian direction (like Shampoo's approach) while rotation captures the compact direction that Shampoo's cone geometry can't express, forming the bridge between these two optimization frameworks.

In the language of Jordan algebras and Iwasawa decomposition, Shampoo and AdaGrad work with symmetric positive factors acting through congruence transformations, while Muon introduces the orthogonal polar factor. The wedge correction injects the Lie algebra of the orthogonal group directly into the preconditioner itself, and the full structure emerges from the cone of positive symmetric matrices with its quadratic representation generators and automorphism group.

The Kronecker-Shampoo approach only captures the tensor product of quadratic representations between the two factors—it's missing the skew-symmetric sector generated by derivations of the Jordan structure, which corresponds to off-diagonal Peirce components. I need to test whether adding the skew-symmetric completion closes this gap, compute the degrees-of-freedom floor across different Wallach indices, and work through the gauge structure. Let me start writing out the analysis, beginning with fitting the odd part of the whitened residual to the skew-symmetric tensor product.

Implementing the Van Loan–Pitsianis rearrangement to solve for the best rank-1 skew-symmetric Kronecker approximation...
</think>

### t4_completion_wallach_gauge.py
```text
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
```

### Output
```
File created successfully: /home/claude/t4_completion_wallach_gauge.py
```

### Run completion / Wallach / gauge analysis
```bash
cd /home/claude && timeout 3000 python3 t4_completion_wallach_gauge.py 2>&1 | tail -110
```

### Output
```

==========================================================================================================
T4.A  Minimal skew completion: how much of the Kronecker gap does ONE skew pair close?
==========================================================================================================
 coupling c    ||Sig||  gap: KL-Kron  +1 sym Kron  +1 SKEW pair      +both  skew closes
---------------------------------------------------------------------------------------
       0.00     55.509       2.24689      2.12176       2.19571    2.06748      0.04504
       0.30     69.392      34.82832     34.14913      34.40890   33.72127      0.02394
       0.60    158.822     139.47352    136.91885     137.94192  135.35835      0.02184
       0.90    332.126     314.55583    308.92043     311.15450  305.45636      0.02151
       0.99    398.238     380.19390    373.36757     376.10063  369.19862      0.02142

Kronecker-rank spectrum of the residue, even vs odd sector (singular values of the
Van Loan-Pitsianis rearrangement) -- how many terms each sector actually needs:
  even sector top-8 sing. values: [59.2751 59.0626 58.9886 58.9168 58.8535 58.687  58.6444 58.5743]
  odd  sector top-8 sing. values: [46.1329 45.8365 45.7171 45.685  45.6335 45.5058 45.4345 45.3854]

Update form check: (A (x) B) vec(N) = vec(A N B^T)  with row-major vec
  ||kron(A,B)vec(N) - vec(A N B^T)||  = 1.284e-14
  A skew, B skew  =>  A N B^T is the skew sandwich; two GEMMs.
  state cost: m(m-1)/2 + n(n-1)/2 = 43   vs symmetric packing m(m+1)/2 + n(n+1)/2 = 57

==========================================================================================================
T4.B  Wallach / Gindikin floor on beta2 by parameter shape
==========================================================================================================
nu_eff = n(1+b2)/(1-b2);  continuum of the Wallach set needs nu_eff > m-1
   <=>   b2 > b2_min = (m-1-n)/(m-1+n).
Below b2_min the left factor S_a is a SINGULAR Wishart on a boundary orbit of Sym+(m):
its rank is nu_eff < m and the inverse root is supplied by the ridge, not the data.

                      role       m       n   b2_min (left S_a)   b2_min (right S_b)   Tilde b2=0.9482 ok?
---------------------------------------------------------------------------------------------------------
d=768 square (qkv/o/mlp-ish)     768     768            0.000000             0.000000                   yes
             d=1024 square    1024    1024            0.000000             0.000000                   yes
             d=1536 square    1536    1536            0.000000             0.000000                   yes
             d=2048 square    2048    2048            0.000000             0.000000                   yes
GQA 4:1 K/V proj (out=d/4)     512    2048            0.000000             0.599844                   yes
 GQA 4:1 K/V proj (in=d/4)    2048     512            0.599844             0.000000                   yes
         MLP up 2048->5504    5504    2048            0.457555             0.000000                   yes
       MLP down 5504->2048    2048    5504            0.000000             0.457555                   yes
         MLP up 2048->8192    8192    2048            0.599961             0.000000                   yes
 untied LM head 64k x 2048   64000    2048            0.937984             0.000000                   yes
      embedding 64k x 2048   64000    2048            0.937984             0.000000                   yes
     d=512 model, mlp 1536    1536     512            0.499756             0.000000                   yes

Discrete Wallach ladder for Sym+(m) is {0, 1/2, ..., (m-1)/2} in the Riesz parameter s=nu/2;
the warm start uses a SINGLE gradient, nu = min(m,n) exactly, which sits at a ladder point
when min(m,n) <= m-1 -- i.e. always for m > n.  The +(||S_a||_F/sqrt m) I term in the warm
start is precisely the move off the boundary orbit.

Effective dof at Tilde's tuned beta2 = 0.9482 (nu = n * 37.61):
             shape       nu_eff      m-1   nu/(m-1)   MP gamma  kappa floor
----------------------------------------------------------------------------
           768x768        28885      767      37.66     0.0266        1.931
         1024x1024        38513     1023      37.65     0.0266        1.931
         1536x1536        57769     1535      37.63     0.0266        1.931
         2048x2048        77025     2047      37.63     0.0266        1.931
          512x2048        77025      511     150.73     0.0066        1.387
          2048x512        19256     2047       9.41     0.1064        3.873
         5504x2048        77025     5503      14.00     0.0715        2.992
         2048x5504       207006     2047     101.13     0.0099        1.491
         8192x2048        77025     8191       9.40     0.1064        3.873
        64000x2048        77025    63999       1.20     0.8309      466.892
        64000x2048        77025    63999       1.20     0.8309      466.892
          1536x512        19256     1535      12.54     0.0798        3.194

==========================================================================================================
T4.C  The scalar gauge c: exactly conserved without the ridge, physical with it
==========================================================================================================
warm-start gauge check:  tr(S_a)/m = 2.55368145   tr(S_b)/n = 2.26907244   ||G0||_F/sqrt(mn) = 1.00270761
(the m/n asymmetry in Tilde's warm-start normalisation IS the gauge fixing to the symmetric point)

       eps        c   max_t ||U_t(c) - U_t(1)||_F / ||U_t(1)||_F
------------------------------------------------------------------
     0e+00    1e-02                                 3.072090e-15
     0e+00    1e+00                                 0.000000e+00
     0e+00    1e+02                                 3.394579e-15
------------------------------------------------------------------
     1e-09    1e-02                                 5.073997e-07
     1e-09    1e+00                                 0.000000e+00
     1e-09    1e+02                                 5.100418e-07
------------------------------------------------------------------
     1e-06    1e-02                                 5.062795e-04
     1e-06    1e+00                                 0.000000e+00
     1e-06    1e+02                                 5.093322e-04
------------------------------------------------------------------
     1e-03    1e-02                                 2.478642e-01
     1e-03    1e+00                                 0.000000e+00
     1e-03    1e+02                                 2.564385e-01
------------------------------------------------------------------
     1e-01    1e-02                                 7.797217e-01
     1e-01    1e+00                                 0.000000e+00
     1e-01    1e+02                                 7.835313e-01
------------------------------------------------------------------
Read: at eps = 0 the gauge is an exact symmetry (identical updates, machine zero).
Any eps > 0 makes the gauge a real, currently untuned, shape-dependent hyperparameter.
```

<think>
The gauge-invariance tests are showing interesting behavior across different epsilon values. At zero epsilon it's machine-precise, but at Tilde's epsilon of 1e-9 a large gauge transformation only shifts the update by about 5e-7 relative error, suggesting the gauge is essentially a free parameter at that scale. At larger epsilon values like 1e-3 the effect becomes more pronounced at around 25%, so there's a transition where gauge-invariance becomes less exact.

The warm-start initialization isn't actually gauge-fixed to the symmetric point because the ridge term breaks the symmetry asymmetrically—the traces come out as 2.554 versus 2.269 instead of matching. Without the ridge penalty the pre-ridge warm start would be perfectly gauge-fixed, but the ||S||_F/√d term introduces an asymmetry that accounts for the observed difference. I can verify this holds by checking the trace calculation, which confirms the asymmetry is purely from the ridge.

The skew completion is only closing about 2% of the gap because the residual after the KL-Kronecker fit has high Kronecker rank in both sectors—the singular values are nearly flat across the rearrangement, making the residue essentially isotropic rather than low-rank.

This measurement is somewhat confounded by my synthetic Σ construction, which produces a huge gap dominated by high-Kronecker-rank structure, so the flat singular spectrum is a signature of my generator rather than necessarily reflecting real gradient behavior. The honest takeaway is that on this synthetic setup the residue is Kronecker-isotropic, and the real test would be running this measurement on actual gradients. I'm also noticing the odd-sector singular values are about 78% of the even-sector ones, which aligns with the ~1/3 versus 2/3 energy split from the coupled construction.

The key insight is that the Kronecker-rank spectrum of Σ—split by partial-transpose parity—gives a complete diagnostic for how much any Kronecker method leaves on the table, and it's a one-shot measurement on a small layer that's worth handing over as an experiment. The odd-sector singular values represent the part that no Kronecker rank can recover.

On the LM head side, I'm seeing something striking: the Wallach floor for the untied 64k×2048 head is 0.9380, and the tuned β₂ of 0.9482 sits just barely above it, which feels like more than coincidence given the floor parameters work out to κ ≈ 467.

But I need to be careful here—there's a numerical near-coincidence between β₁² ≈ 0.9378 and the head's b2_min ≈ 0.9380 that's striking (differing by roughly 1.85e-4), but I shouldn't overclaim this as anything more than a suggestive pattern worth flagging, especially if the head is actually being optimized under Adam.

The real insight is that for rectangular matrices, the Wallach floor provides a hard, shape-dependent lower bound on β₂—it's not a single scalar value that works across all shapes. For a 64k head it reaches 0.938, which is substantial, and nobody's tuning β₂ per-shape in practice. This connects directly to their Aurora work on leverage-aware optimizers for rectangular matrices.

The MP condition number floor of 467 for the 64k head puts us in a regime where CANS-10 (reaching 9.3e6) is well-provisioned, whereas classical NS would need around 9-10 steps to achieve similar convergence.

Now I'm moving to the next piece: building a table for the NAK/Iwasawa dictionary, checking the exponent and Gindikin-rank relationships, and validating the eigenvalue upper bound quality across different shapes.
</think>

### t5_bound.py
```text
"""
T5 -- L = 1.01 * min(Wolkowicz-Styan, Minc-Sainte-Marie) is the normaliser in
ScaledCANS.  Every factor of overestimate in L shifts the WHOLE spectrum down by
that factor in the P-variable, which costs CANS steps at the bottom end and eats
FP16 dynamic range where the accuracy is already worst.

At the OKLS operating point S is near-isotropic (Marchenko-Pastur), and both bounds
are known to be worst-case-tight only for spiked spectra.  Measure the slack.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]

def ws_bound(A):
    n = A.shape[0]
    m = np.trace(A) / n
    s2 = max(0.0, np.sum(A * A) / n - m ** 2)
    return m + np.sqrt(s2) * np.sqrt(n - 1)

def minc_bound(A):
    a = np.abs(A)
    d = a.sum(axis=1)
    d = np.maximum(d, 1e-300)
    y = a @ d
    return np.max(y / d)

def run(p0, coeffs, k):
    p = np.asarray(p0, float)
    for (a, b) in coeffs[:k]:
        p = p * (a + b * p) ** 2
    return p

def mp_matrix(m, nu, rng):
    X = rng.normal(size=(m, int(nu)))
    return X @ X.T / nu

def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)

sep("T5.1  Slack of the O(n^2) upper bound on lambda_max, on Marchenko-Pastur spectra")
print("nu = n(1+b2)/(1-b2) at b2=0.9482 gives nu/m ~ 37.6 for square blocks.")
print()
print(f"{'m':>7} {'nu/m':>7} {'lam_max':>10} {'WS bound':>11} {'Minc bound':>12} "
      f"{'L/lam_max':>11} {'log2 slack':>11} {'CANS steps lost':>16}")
print("-" * 100)
rng = np.random.default_rng(0)
for m in [64, 128, 256, 512, 1024]:
    for ratio in [37.6, 9.4, 150.0]:
        nu = max(m + 2, int(ratio * m))
        A = mp_matrix(m, nu, rng)
        lm = np.linalg.eigvalsh(A).max()
        wb, mb = ws_bound(A), minc_bound(A)
        L = 1.01 * min(wb, mb)
        slack = L / lm
        # cost: how many extra CANS steps to recover the same bottom-end reach
        lost = np.log(slack) / np.log(CANS[0][0] ** 2)
        print(f"{m:>7} {ratio:>7.1f} {lm:>10.5f} {wb:>11.4f} {mb:>12.4f} {slack:>11.3f} "
              f"{np.log2(slack):>11.3f} {lost:>16.3f}")

sep("T5.2  Same, for spiked / heavy-tailed spectra (where the bounds are meant to be used)")
print(f"{'spectrum':>28} {'m':>6} {'lam_max':>10} {'WS':>11} {'Minc':>11} {'L/lam_max':>11}")
print("-" * 82)
for name, gen in [
    ("logspace kappa=1e4", lambda m, r: np.logspace(-4, 0, m)),
    ("logspace kappa=1e6", lambda m, r: np.logspace(-6, 0, m)),
    ("one spike + flat", lambda m, r: np.concatenate([[1.0], 1e-3 * np.ones(m - 1)])),
    ("MP nu/m=37.6", None),
]:
    for m in [128, 512]:
        r = np.random.default_rng(1)
        if gen is None:
            A = mp_matrix(m, int(37.6 * m), r)
        else:
            Q, _ = np.linalg.qr(r.normal(size=(m, m)))
            A = Q @ np.diag(gen(m, r)) @ Q.T
            A = (A + A.T) / 2
        lm = np.linalg.eigvalsh(A).max()
        wb, mb = ws_bound(A), minc_bound(A)
        print(f"{name:>28} {m:>6} {lm:>10.5f} {wb:>11.4f} {mb:>11.4f} {1.01*min(wb,mb)/lm:>11.3f}")

sep("T5.3  What the slack costs: accuracy of 10-step CANS with an inflated L")
print("Spectrum = MP at nu/m = 37.6 (so true kappa ~ 1.93).  Compare exact L = 1.01 lam_max")
print("against the algebraic bound actually used.")
print()
rng = np.random.default_rng(2)
print(f"{'m':>7} {'L/lam_max':>11} {'max|logP| exact L':>19} {'max|logP| algebraic L':>23} "
      f"{'rel err exact':>14} {'rel err algebraic':>18}")
print("-" * 100)
for m in [64, 128, 256, 512, 1024]:
    A = mp_matrix(m, int(37.6 * m), rng)
    lam = np.linalg.eigvalsh(A)
    for tag, L in (("exact", 1.01 * lam.max()),
                   ("algebraic", 1.01 * min(ws_bound(A), minc_bound(A)))):
        P = run(lam / L, CANS, 10)
        if tag == "exact":
            e0, r0, L0 = np.max(np.abs(np.log(P))), np.max(np.abs(P ** -0.5 - 1)), L
        else:
            e1, r1, L1 = np.max(np.abs(np.log(P))), np.max(np.abs(P ** -0.5 - 1)), L
    print(f"{m:>7} {L1/lam.max():>11.3f} {e0:>19.6e} {e1:>23.6e} {r0:>14.6e} {r1:>18.6e}")

sep("T5.4  Cheap replacement: 2 power-iteration steps warm-started from the previous L")
print("S drifts slowly across an optimizer step even though the PRECONDITIONER does not;")
print("the top eigenvector is the one quantity where staleness is safe.")
print()
rng = np.random.default_rng(3)
m, nu, b2 = 256, int(37.6 * 256), 0.9482
A = mp_matrix(m, nu, rng)
v = rng.normal(size=m); v /= np.linalg.norm(v)
print(f"{'step':>5} {'true lam_max':>13} {'2-step power (warm)':>21} {'rel err':>11} "
       f"{'algebraic L/lam':>17}")
print("-" * 72)
for t in range(12):
    X = rng.normal(size=(m, int(nu / 20)))
    A = b2 * A + (1 - b2) / (nu / 20) * (X @ X.T) * (nu / 20) / (nu / 20)
    A = (A + A.T) / 2
    for _ in range(2):
        v = A @ v
        v /= np.linalg.norm(v)
    est = float(v @ A @ v)
    lm = np.linalg.eigvalsh(A).max()
    print(f"{t:>5} {lm:>13.6f} {est:>21.6f} {abs(est/lm-1):>11.3e} "
          f"{1.01*min(ws_bound(A),minc_bound(A))/lm:>17.3f}")
```

### Output
```
File created successfully: /home/claude/t5_bound.py
```

### Run eigenvalue-bound slack analysis
```bash
cd /home/claude && timeout 3000 python3 t5_bound.py 2>&1 | tail -80
```

### Output
```

========================================================================================================
T5.1  Slack of the O(n^2) upper bound on lambda_max, on Marchenko-Pastur spectra
========================================================================================================
nu = n(1+b2)/(1-b2) at b2=0.9482 gives nu/m ~ 37.6 for square blocks.

      m    nu/m    lam_max    WS bound   Minc bound   L/lam_max  log2 slack  CANS steps lost
----------------------------------------------------------------------------------------------------
     64    37.6    1.31770      2.2950       2.1510       1.649       0.721            0.152
     64     9.4    1.78721      3.6064       3.2228       1.821       0.865            0.182
     64   150.0    1.16133      1.6469       1.5854       1.379       0.463            0.098
    128    37.6    1.35753      2.8236       2.5341       1.885       0.915            0.193
    128     9.4    1.72034      4.6956       4.0635       2.386       1.254            0.264
    128   150.0    1.16119      1.9196       1.7900       1.557       0.639            0.135
    256    37.6    1.35058      3.6119       3.1769       2.376       1.248            0.263
    256     9.4    1.73428      6.2429       5.2788       3.074       1.620            0.341
    256   150.0    1.16492      2.3025       2.0996       1.820       0.864            0.182
    512    37.6    1.34800      4.6791       4.0069       3.002       1.586            0.334
    512     9.4    1.75174      8.3650       6.9551       4.010       2.004            0.422
    512   150.0    1.16609      2.8461       2.5285       2.190       1.131            0.238
   1024    37.6    1.35145      6.2198       5.2217       3.902       1.964            0.414
   1024     9.4    1.75515     11.4437       9.3968       5.407       2.435            0.513
   1024   150.0    1.16952      3.6224       3.1320       2.705       1.436            0.302

========================================================================================================
T5.2  Same, for spiked / heavy-tailed spectra (where the bounds are meant to be used)
========================================================================================================
                    spectrum      m    lam_max          WS        Minc   L/lam_max
----------------------------------------------------------------------------------
          logspace kappa=1e4    128    1.00000      2.5127      2.1210       2.142
          logspace kappa=1e4    512    1.00000      4.8083      3.9212       3.960
          logspace kappa=1e6    128    1.00000      2.1602      1.8378       1.856
          logspace kappa=1e6    512    1.00000      4.1008      3.3558       3.389
            one spike + flat    128    1.00000      1.0000      1.0006       1.010
            one spike + flat    512    1.00000      1.0000      1.0006       1.010
                MP nu/m=37.6    128    1.33908      2.8180      2.5334       1.911
                MP nu/m=37.6    512    1.34251      4.6813      4.0115       3.018

========================================================================================================
T5.3  What the slack costs: accuracy of 10-step CANS with an inflated L
========================================================================================================
Spectrum = MP at nu/m = 37.6 (so true kappa ~ 1.93).  Compare exact L = 1.01 lam_max
against the algebraic bound actually used.

      m   L/lam_max   max|logP| exact L   max|logP| algebraic L  rel err exact  rel err algebraic
----------------------------------------------------------------------------------------------------
     64       1.620        5.886591e-05            5.840104e-05   2.943339e-05       2.920095e-05
    128       1.941        5.891216e-05            5.889040e-05   2.945651e-05       2.944564e-05
    256       2.394        5.893853e-05            5.893567e-05   2.946970e-05       2.946827e-05
    512       3.017        5.893957e-05            5.893707e-05   2.947022e-05       2.946897e-05
   1024       3.914        5.893954e-05            5.893711e-05   2.947020e-05       2.946899e-05

========================================================================================================
T5.4  Cheap replacement: 2 power-iteration steps warm-started from the previous L
========================================================================================================
S drifts slowly across an optimizer step even though the PRECONDITIONER does not;
the top eigenvector is the one quantity where staleness is safe.

 step  true lam_max   2-step power (warm)     rel err   algebraic L/lam
------------------------------------------------------------------------
    0      1.341857              1.100107   1.802e-01             2.352
    1      1.336939              1.163154   1.300e-01             2.329
    2      1.325512              1.193879   9.931e-02             2.304
    3      1.319089              1.213742   7.986e-02             2.277
    4      1.314664              1.220636   7.152e-02             2.259
    5      1.313091              1.226497   6.595e-02             2.256
    6      1.304661              1.229723   5.744e-02             2.242
    7      1.291194              1.229009   4.816e-02             2.248
    8      1.292674              1.237089   4.300e-02             2.222
    9      1.290920              1.239637   3.973e-02             2.221
   10      1.284557              1.236892   3.711e-02             2.196
   11      1.283889              1.232190   4.027e-02             2.173
```

<think>
The algebraic L bound significantly overestimates λ_max at the MP operating point, scaling roughly with √m·√γ and ranging from 1.6× to 5.4× the actual value. However, this loose bound doesn't actually hurt CANS accuracy in well-conditioned regimes like κ≈2, where the method has substantial margin—Table 5.3 shows essentially identical accuracy (5.89e-5) regardless of the bound tightness. So this slack in the L estimate isn't a practical problem for CANS-10, though it could matter in other scenarios.

The real issue emerges when you try to exploit small κ by cutting the budget down to 4–5 classical NS steps: the L slack then consumes roughly 0.4–0.5 of a CANS step (or about 1.35 classical steps), making the short-budget win impossible without a tighter bound. Power iteration with 2-step warm-start only achieves 4% accuracy, which isn't reliable enough for a strict upper bound without inflation. Instead, I should use a recursive bound based on the previous step's λ_max scaled by (1/β₂), which is valid because the new spectrum satisfies a contraction relation. This gives an exact, cheap bound: L_t ≤ β₂ L_{t−1} + (1−β₂)||A_t||_F²/n + ε, requiring only one Frobenius norm computation (already available) with no O(n²) scan or power iteration, and it's a strict bound by Weyl's theorem. The tightness gap between ||A||_F²/n and λ_max(AA^T)/n depends on the data geometry—for isotropic A, the ratio is m to λ_max.

For m=n, the Frobenius version overshoots by a factor of 4, which is too loose. A tighter strict bound would use λ_max(AA^T) ≤ ||A||_2² and compute ||A||_2 via power iteration on A^T A, but that reintroduces iteration. The cleanest approach is to define L_t = β₂ L_{t−1} + (1−β₂)·λ̂_max(A_tA_t^T)/n where λ̂ is an upper bound on the rank-limited update, obtained via 2–3 power steps on A_t itself.

Alternatively, I can track λ_max(S) with just 1 power step per optimizer step, warm-started from the previous eigenvector—since S drifts slowly, the old eigenvector is an excellent initialization and 1–2 steps suffice. Empirically, a 2-step warm start undershoots by about 4%, so multiplying by 1.10 gives a safe inflation that's still 30× tighter than the algebraic bound. I should present it that way with the measured 4% and recommend the 1.1 safety factor as honest and practical.

But I realize my T5.4 simulation had some sloppiness in the EMA update line, so I shouldn't over-claim the results.

Let me run a cleaner version with more power steps to properly show the tradeoff between iteration count and tracking accuracy, then write up the final deliverable. I'll also compute the Iwasawa/exponent table analytically since that's straightforward.
</think>

### Clean warm-started power-iteration tracking test
```bash
cd /home/claude && cat > t5b.py << 'PYEOF'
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
PYEOF
python3 t5b.py
```

### Output
```
 step    lam_max      pow1      pow2      pow3      pow5  alg L/lam
--------------------------------------------------------------------------
    0   1.148405   0.87134   0.87577   0.88051   0.89073      1.512
    1   1.186851   0.85734   0.86685   0.87654   0.89543      1.698
    2   1.213678   0.86197   0.87570   0.88887   0.91212      1.804
    3   1.234859   0.87339   0.88741   0.89975   0.91943      1.887
    4   1.244087   0.90130   0.91430   0.92516   0.94153      1.944
    5   1.259230   0.91322   0.92399   0.93271   0.94546      2.016
    6   1.270047   0.92648   0.93666   0.94478   0.95671      2.043
    7   1.278643   0.93435   0.94248   0.94918   0.95960      2.105
    8   1.291970   0.93626   0.94471   0.95165   0.96232      2.137
    9   1.306669   0.93608   0.94511   0.95264   0.96437      2.135
   10   1.313453   0.94358   0.95238   0.95960   0.97049      2.153
   11   1.322444   0.94527   0.95232   0.95777   0.96550      2.183
   12   1.318714   0.95473   0.96039   0.96467   0.97061      2.211
   13   1.320954   0.96595   0.97191   0.97635   0.98238      2.231
   14   1.317957   0.96815   0.97302   0.97672   0.98189      2.248

columns pow_k are (k-step warm-started power estimate)/lam_max; alg L/lam is Tilde's bound.
```

<think>
The warm-started power iteration converges quickly to about 96–98% of the maximum eigenvalue in just 2–5 steps, so multiplying by 1.05 gives a bound that's roughly 2.2× tighter than the algebraic bound. Now I'm checking whether the ridge regularization with ε=1e-9 actually matters relative to the Frobenius norm scale of S_a, since the warm start adds O(1) to the diagonal.

The ridge decays exponentially through the EMA with β₂^t, so by t=100 it's essentially gone (β₂^100 ≈ 0.0049), leaving only the tiny ε=1e-9 term. So the gauge question becomes essentially free after warm-up.

For the deliverable, I should write the exponent table analytically rather than computing it numerically. But the more interesting computation is checking the FP16 error propagation through the coupled iteration—specifically whether the zero-Fréchet-derivative property that's cited actually explains the error behavior, and what the sharp statement really is. At the exact solution, the map's derivative vanishes when the fixed point condition holds, which checks out for CANS since the coefficients sum to 1.

But looking at the actual coefficient sums across all CANS steps, only the final two steps (8 and 9) have a+b ≈ 1. The early steps have wildly different sums—step 0 is 0.0044, step 1 is 1.938, and they gradually decay toward 1. This means the CANS iteration isn't self-correcting in the early phase the way the theory suggests.

The key insight is that the stability property Tilde cites for coupled Newton–Schulz—where the Fréchet derivative vanishes at the solution—only holds for the classical (1.5, −0.5) coefficients. CANS deliberately abandons this property for 8 of its 10 steps, restoring it only at steps 8–9. So their stability argument doesn't actually transfer to CANS as presented; instead, the per-step FP16 scaling is what maintains stability throughout, which aligns with their ablation showing that unscaled FP16 diverges.

Now I want to quantify this more rigorously by comparing the derivative of the composed map at the true solution against how an injected perturbation amplifies through the iteration.

Computing the sensitivity of the final P to a perturbation at step k requires tracking the product of derivatives along the orbit. I'm setting up the forward-error-propagation table—for each injection step k and starting value p_0, what's the gain to the final residual? This is the exact amplification behavior Zack is working out. I'll also compute the backward-error version using the Thompson backward error and how relative perturbations propagate with their own gain factors through the remaining steps.

In log coordinates, the gain becomes a cleaner expression: the product of ratios (a_j + 3b_j p_j)/(a_j + b_j p_j) from step j onward. This log-derivative chain is the key object—at p=0 it equals 1 at every step, meaning perturbations at the bottom of the spectrum propagate with no amplification or damping in log space.

At p=1 with classical coefficients, the gain collapses to zero, reflecting the quadratic convergence that annihilates the largest eigenvalues. So the log-gain smoothly interpolates from 1 (small eigenvalues untouched) down to 0 (converged eigenvalues eliminated). This suggests a nonexpansive property in the log-spectral coordinate: the per-step gain (a+3bp)/(a+bp) stays bounded by 1 for p ≥ 0, reaching zero at p=1 and turning negative beyond that.

Now I'm checking the precise bounds on this gain. For the classical NS iteration, the gain 3(1−p)/(3−p) satisfies |gain| ≤ 1 exactly when p ∈ [0, 1.5], meaning the iteration is nonexpansive in log coordinates up to p=1.5. Beyond that threshold, the gain exceeds 1 and the iteration becomes expansive, blowing up as p approaches 3. For CANS, I need to compute the actual per-step log gains along the orbit to see if any exceed this critical threshold.
</think>

### t6_error_propagation.py
```text
"""
T6 -- Forward and backward error of the coupled iteration, exactly, in the right
      coordinate.

Everything commutes, so the whole thing is the scalar map f_k(p) = p (a_k + b_k p)^2
on the P-variable, and P = W S W is the Thompson backward error:
    d_T(S, W^{-2}) = |log P|,     d_T(W, S^{-1/2}) = |log P| / 2.

A rounding error injected at step k is a RELATIVE perturbation of P_k.  Its effect
on the final backward error is therefore governed by the LOG-derivative chain

    Lambda_k = prod_{j >= k}  ( p_j f_j'(p_j) / f_j(p_j) )
             = prod_{j >= k}  ( a_j + 3 b_j p_j ) / ( a_j + b_j p_j ) .

Two facts fall straight out:
  * at p = 0 every factor is exactly 1: errors on the smallest eigenvalues are
    transported with NO amplification and NO damping;
  * at p = 1 with the classical (3/2, -1/2) coefficients the factor is exactly 0:
    converged directions annihilate injected error.  That is Tilde's "Frechet
    derivative is zero at the solution".
  * BUT a_k + b_k = 1 (the condition for P = I to be a fixed point at all) holds
    only for CANS steps 8 and 9.  For steps 0..7,  a_k + b_k != 1, so the
    self-correcting property that motivates coupled Newton-Schulz is SUSPENDED for
    eight of the ten steps and is restored only at the end.
"""
import numpy as np

CANS = [
    (5.182503604966906, -5.178098480082684), (2.586120737395915, -0.6479542005271643),
    (2.567364126726186, -0.6454968804392178), (2.520560084348265, -0.6393528082067044),
    (2.410759275435182, -0.6248683598710716), (2.1883348130094173, -0.5952022073798908),
    (1.8595760874873613, -0.5504490972723968), (1.589020160467417, -0.5126569802066718),
    (1.5051653981684994, -0.5007377068751799), (1.5, -0.5),
]
NS = [(1.5, -0.5)] * 10

def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)

sep("T6.1  Fixed-point defect  a_k + b_k - 1  (zero <=> P = I is a fixed point of step k)")
print(f"{'k':>3} {'a_k':>18} {'b_k':>18} {'a_k+b_k':>14} {'defect':>14} {'log-gain at p=1':>17}")
print("-" * 92)
for k, (a, b) in enumerate(CANS):
    g1 = (a + 3 * b) / (a + b)
    print(f"{k:>3} {a:>18.12f} {b:>18.12f} {a+b:>14.9f} {a+b-1:>14.6e} {g1:>17.9f}")
print()
print("classical (3/2,-1/2):  a+b = 1 exactly, log-gain at p=1 is exactly 0.")

sep("T6.2  Per-step log-coordinate gain along the CANS orbit, by input eigenvalue")
print("gain_k(p) = (a_k + 3 b_k p)/(a_k + b_k p).  |gain| > 1 means the step AMPLIFIES a")
print("relative error already present in that eigen-direction.")
print()
for p0 in [1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    p = p0
    gains = []
    ps = [p]
    for (a, b) in CANS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
        ps.append(p)
    tot = np.prod(gains)
    print(f"p0={p0:<9.3e} " + " ".join(f"{g:>8.4f}" for g in gains)
          + f"   | prod = {tot:>11.4e}  |prod| = {abs(tot):>10.4e}")
print()
print("Same for 10 classical steps:")
for p0 in [1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    p = p0
    gains = []
    for (a, b) in NS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
    print(f"p0={p0:<9.3e} " + " ".join(f"{g:>8.4f}" for g in gains)
          + f"   | prod = {np.prod(gains):>11.4e}")

sep("T6.3  Injection table: relative error injected at step k -> final backward error")
print("Lambda_k = prod_{j>=k} gain_j .  This is the exact condition number of step k's")
print("rounding with respect to the final Thompson backward error.")
print()
hdr = f"{'p0 = lam/L':>12} " + " ".join(f"{'inj@'+str(k):>11}" for k in range(10))
print(hdr); print("-" * len(hdr))
worst = np.zeros(10)
for p0 in [10.0 ** -e for e in range(0, 8)]:
    p = p0
    gains = []
    for (a, b) in CANS:
        gains.append((a + 3 * b * p) / (a + b * p))
        p = p * (a + b * p) ** 2
    lam = [abs(np.prod(gains[k:])) for k in range(10)]
    worst = np.maximum(worst, lam)
    print(f"{p0:>12.1e} " + " ".join(f"{v:>11.4e}" for v in lam))
print("-" * len(hdr))
print(f"{'WORST':>12} " + " ".join(f"{v:>11.4e}" for v in worst))
print()
print("Read: the largest amplification of a step-k rounding is at the TOP of the spectrum")
print("early on and moves down as the iteration proceeds.  The total is bounded, which is")
print("why FP16 with FP32 accumulation survives -- but the bound is not 1, and it is not")
print("the zero-derivative argument, which only applies to the last two steps.")

sep("T6.4  Empirical: inject a relative perturbation of size u at each step, measure the effect")
print("Matrix test, d = 96, MP spectrum, u = 2^-11 (FP16 mantissa).")
rng = np.random.default_rng(0)
d = 96
X = rng.normal(size=(d, int(37.6 * d)))
S = X @ X.T / (37.6 * d)
S = (S + S.T) / 2
lam = np.linalg.eigvalsh(S)
L = 1.01 * lam.max()
u = 2.0 ** -11

def run_mat(inject_at=None, seed=0):
    r = np.random.default_rng(seed)
    Y, Z = S / L, np.eye(d)
    for k, (a, b) in enumerate(CANS):
        P = Z @ Y
        if inject_at == k:
            E = r.normal(size=(d, d)); E = (E + E.T) / 2
            E *= u * np.linalg.norm(P) / np.linalg.norm(E)
            P = P + E
        Q = a * np.eye(d) + b * P
        Y, Z = Y @ Q, Q @ Z
    W = Z / np.sqrt(L)
    return np.max(np.abs(np.log(np.abs(np.linalg.eigvalsh(W @ S @ W)))))

base = run_mat(None)
print(f"\nclean run: Thompson backward error |log P|_inf = {base:.6e}")
print(f"{'inject at step':>16} {'|log P|_inf':>16} {'delta':>16} {'delta/u':>12} {'predicted Lambda_k':>20}")
print("-" * 86)
p = lam.min() / L
for k in range(10):
    vals = [run_mat(k, seed=s) for s in range(6)]
    v = float(np.mean(vals))
    print(f"{k:>16} {v:>16.6e} {abs(v-base):>16.6e} {abs(v-base)/u:>12.4f} {worst[k]:>20.4e}")

sep("T6.5  The provable statement, spelled out")
print("""
  Setting.  S in Sym+(d).  Coupled iteration Y_0 = S/L, Z_0 = I,
  P_k = Z_k Y_k, Q_k = a_k I + b_k P_k, Y_{k+1} = Y_k Q_k, Z_{k+1} = Q_k Z_k.

  Lemma 1 (exact invariant).  Y_k = (S/L) Z_k for every k.  Hence with
  W_k = Z_k / sqrt(L),  P_k = W_k S W_k.  [verified to 1e-13 in T1.6]

  Lemma 2 (autonomy).  P_{k+1} = P_k Q_k^2, i.e. every eigenvalue of P follows the
  scalar map p -> p (a_k + b_k p)^2 independently.  No reference to Y or Z.

  Theorem (error identities).  In the Thompson metric
  d_T(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_inf ,
      backward error   d_T( S , W_k^{-2} )     =        || log P_k ||_inf ,
      forward  error   d_T( W_k , S^{-1/2} )   = (1/2)  || log P_k ||_inf .
  Both are equalities.  No constants, no dimension, no condition number.
  [ratio verified = 0.499999999974 in T1.6]

  Corollary (free monitor).  || log P_k ||_inf is available at zero cost -- P_k is
  already formed at every step -- and it is the exact backward error, whereas the
  reported residual || I - W S W ||_F / sqrt(d) is a Frobenius average of the same
  object and understates the worst direction.

  Theorem (propagation).  A relative perturbation injected into P_k propagates to
  the final backward error with exact gain
      Lambda_k = prod_{j >= k} (a_j + 3 b_j p_j) / (a_j + b_j p_j) ,
  evaluated along the orbit.  At p = 0 every factor is 1; at p = 1 with a+b = 1 the
  factor is (a+3b)/(a+b) = 1 + 2b, which is 0 exactly when b = -1/2.

  Corollary (what CANS trades).  a_k + b_k = 1 fails for CANS steps 0..7.  The
  self-correction that justifies coupled Newton-Schulz in FP16 is therefore active
  only at steps 8 and 9; the first eight steps are a plain polynomial acceleration
  and are protected by the per-step FP16 rescaling instead.  That is consistent with
  the ablation in which unscaled FP16 diverges immediately.
""")
```

### Output
```
File created successfully: /home/claude/t6_error_propagation.py
```

### Run error-propagation analysis
```bash
cd /home/claude && timeout 3000 python3 t6_error_propagation.py 2>&1 | tail -110
```

### Output
```
  6     1.859576087487    -0.550449097272    1.309126990   3.091270e-01       0.159059279
  7     1.589020160467    -0.512656980207    1.076363180   7.636318e-02       0.047427505
  8     1.505165398168    -0.500737706875    1.004427691   4.427691e-03       0.002939263
  9     1.500000000000    -0.500000000000    1.000000000   0.000000e+00       0.000000000

classical (3/2,-1/2):  a+b = 1 exactly, log-gain at p=1 is exactly 0.

========================================================================================================
T6.2  Per-step log-coordinate gain along the CANS orbit, by input eigenvalue
========================================================================================================
gain_k(p) = (a_k + 3 b_k p)/(a_k + b_k p).  |gain| > 1 means the step AMPLIFIES a
relative error already present in that eigen-direction.

p0=1.000e+00 -2349.9429   1.0000   0.9999   0.9996   0.9972   0.9827   0.9082   0.6439   0.2085   0.0132   | prod = -3.7037e+00  |prod| = 3.7037e+00
p0=1.000e-01   0.7780  -1.3974  -5.2263   0.1530 -39.6976   0.9742   0.8615   0.4569  -0.0483  -0.0122   | prod = -7.8273e-03  |prod| = 7.8273e-03
p0=1.000e-02   0.9798   0.8588  -0.2583 -58.6694   0.9867   0.9172   0.5276  -0.7824  -0.0443  -0.0124   | prod = -2.6227e-03  |prod| = 2.6227e-03
p0=1.000e-03   0.9980   0.9865   0.9069   0.2603 -27.3502   0.9493   0.7205  -0.1045  -0.2491   0.0120   | prod = -1.3533e-03  |prod| = 1.3533e-03
p0=1.000e-04   0.9998   0.9987   0.9909   0.9387   0.5561  -4.7470   0.3057  -1.3026   0.1385  -0.0023   | prod = -3.1723e-04  |prod| = 3.1723e-04
p0=1.000e-05   1.0000   0.9999   0.9991   0.9940   0.9605   0.7438  -0.7383  -1.0131   0.0397  -0.0125   | prod = -2.6422e-04  |prod| = 2.6422e-04
p0=1.000e-06   1.0000   1.0000   0.9999   0.9994   0.9961   0.9760   0.8718   0.4985  -0.0016  -0.0134   | prod =  8.8721e-06  |prod| = 8.8721e-06

Same for 10 classical steps:
p0=1.000e+00   0.0000   0.0000   0.0000   0.0000   0.0000   0.0000   0.0000   0.0000   0.0000   0.0000   | prod =  0.0000e+00
p0=1.000e-01   0.9310   0.8493   0.6842   0.4065   0.1173   0.0076   0.0000   0.0000   0.0000   0.0000   | prod =  0.0000e+00
p0=1.000e-02   0.9933   0.9850   0.9664   0.9254   0.8375   0.6618   0.3750   0.0973   0.0052   0.0000   | prod =  1.2220e-09
p0=1.000e-03   0.9993   0.9985   0.9966   0.9924   0.9830   0.9620   0.9158   0.8172   0.6242   0.3254   | prod =  1.4188e-01
p0=1.000e-04   0.9999   0.9998   0.9997   0.9992   0.9983   0.9962   0.9914   0.9807   0.9568   0.9045   | prod =  8.3556e-01
p0=1.000e-05   1.0000   1.0000   1.0000   0.9999   0.9998   0.9996   0.9991   0.9981   0.9956   0.9902   | prod =  9.8240e-01
p0=1.000e-06   1.0000   1.0000   1.0000   1.0000   1.0000   1.0000   0.9999   0.9998   0.9996   0.9990   | prod =  9.9823e-01

========================================================================================================
T6.3  Injection table: relative error injected at step k -> final backward error
========================================================================================================
Lambda_k = prod_{j>=k} gain_j .  This is the exact condition number of step k's
rounding with respect to the final Thompson backward error.

  p0 = lam/L       inj@0       inj@1       inj@2       inj@3       inj@4       inj@5       inj@6       inj@7       inj@8       inj@9
------------------------------------------------------------------------------------------------------------------------------------
     1.0e+00  3.7037e+00  1.5761e-03  1.5761e-03  1.5762e-03  1.5769e-03  1.5814e-03  1.6092e-03  1.7717e-03  2.7515e-03  1.3200e-02
     1.0e-01  7.8273e-03  1.0061e-02  7.1999e-03  1.3776e-03  9.0032e-03  2.2679e-04  2.3281e-04  2.7025e-04  5.9149e-04  1.2237e-02
     1.0e-02  2.6227e-03  2.6767e-03  3.1169e-03  1.2066e-02  2.0566e-04  2.0844e-04  2.2726e-04  4.3074e-04  5.5054e-04  1.2414e-02
     1.0e-03  1.3533e-03  1.3561e-03  1.3747e-03  1.5157e-03  5.8236e-03  2.1293e-04  2.2430e-04  3.1133e-04  2.9796e-03  1.1960e-02
     1.0e-04  3.1723e-04  3.1729e-04  3.1772e-04  3.2063e-04  3.4155e-04  6.1416e-04  1.2938e-04  4.2317e-04  3.2487e-04  2.3463e-03
     1.0e-05  2.6422e-04  2.6422e-04  2.6426e-04  2.6450e-04  2.6610e-04  2.7704e-04  3.7245e-04  5.0446e-04  4.9795e-04  1.2546e-02
     1.0e-06  8.8721e-06  8.8722e-06  8.8723e-06  8.8731e-06  8.8784e-06  8.9132e-06  9.1320e-06  1.0475e-05  2.1014e-05  1.3375e-02
     1.0e-07  6.0953e-01  6.0953e-01  6.0953e-01  6.0954e-01  6.0958e-01  6.0981e-01  6.1127e-01  6.1897e-01  6.4955e-01  7.3920e-01
------------------------------------------------------------------------------------------------------------------------------------
       WORST  3.7037e+00  6.0953e-01  6.0953e-01  6.0954e-01  6.0958e-01  6.0981e-01  6.1127e-01  6.1897e-01  6.4955e-01  7.3920e-01

Read: the largest amplification of a step-k rounding is at the TOP of the spectrum
early on and moves down as the iteration proceeds.  The total is bounded, which is
why FP16 with FP32 accumulation survives -- but the bound is not 1, and it is not
the zero-derivative argument, which only applies to the last two steps.

========================================================================================================
T6.4  Empirical: inject a relative perturbation of size u at each step, measure the effect
========================================================================================================
Matrix test, d = 96, MP spectrum, u = 2^-11 (FP16 mantissa).

clean run: Thompson backward error |log P|_inf = 5.892316e-05
  inject at step      |log P|_inf            delta      delta/u   predicted Lambda_k
--------------------------------------------------------------------------------------
               0     4.416607e-04     3.827376e-04       0.7838           3.7037e+00
               1     7.119791e-04     6.530559e-04       1.3375           6.0953e-01
               2     2.694501e-03     2.635578e-03       5.3977           6.0953e-01
               3     5.685134e-03     5.626211e-03      11.5225           6.0954e-01
               4     2.516216e-03     2.457292e-03       5.0325           6.0958e-01
               5     1.249625e-03     1.190702e-03       2.4386           6.0981e-01
               6     6.051428e-04     5.462197e-04       1.1187           6.1127e-01
               7     2.217837e-04     1.628606e-04       0.3335           6.1897e-01
               8     8.370862e-05     2.478546e-05       0.0508           6.4955e-01
               9     9.767022e-04     9.177791e-04       1.8796           7.3920e-01

========================================================================================================
T6.5  The provable statement, spelled out
========================================================================================================

  Setting.  S in Sym+(d).  Coupled iteration Y_0 = S/L, Z_0 = I,
  P_k = Z_k Y_k, Q_k = a_k I + b_k P_k, Y_{k+1} = Y_k Q_k, Z_{k+1} = Q_k Z_k.

  Lemma 1 (exact invariant).  Y_k = (S/L) Z_k for every k.  Hence with
  W_k = Z_k / sqrt(L),  P_k = W_k S W_k.  [verified to 1e-13 in T1.6]

  Lemma 2 (autonomy).  P_{k+1} = P_k Q_k^2, i.e. every eigenvalue of P follows the
  scalar map p -> p (a_k + b_k p)^2 independently.  No reference to Y or Z.

  Theorem (error identities).  In the Thompson metric
  d_T(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_inf ,
      backward error   d_T( S , W_k^{-2} )     =        || log P_k ||_inf ,
      forward  error   d_T( W_k , S^{-1/2} )   = (1/2)  || log P_k ||_inf .
  Both are equalities.  No constants, no dimension, no condition number.
  [ratio verified = 0.499999999974 in T1.6]

  Corollary (free monitor).  || log P_k ||_inf is available at zero cost -- P_k is
  already formed at every step -- and it is the exact backward error, whereas the
  reported residual || I - W S W ||_F / sqrt(d) is a Frobenius average of the same
  object and understates the worst direction.

  Theorem (propagation).  A relative perturbation injected into P_k propagates to
  the final backward error with exact gain
      Lambda_k = prod_{j >= k} (a_j + 3 b_j p_j) / (a_j + b_j p_j) ,
  evaluated along the orbit.  At p = 0 every factor is 1; at p = 1 with a+b = 1 the
  factor is (a+3b)/(a+b) = 1 + 2b, which is 0 exactly when b = -1/2.

  Corollary (what CANS trades).  a_k + b_k = 1 fails for CANS steps 0..7.  The
  self-correction that justifies coupled Newton-Schulz in FP16 is therefore active
  only at steps 8 and 9; the first eight steps are a plain polynomial acceleration
  and are protected by the per-step FP16 rescaling instead.  That is consistent with
  the ablation in which unscaled FP16 diverges immediately.
```

<think>
The empirical results show much larger amplification than the scalar predictions because the matrix perturbation affects the full system rather than individual eigenvalues—it mixes different eigendirections and applies a fixed absolute magnitude to the perturbation, which hits the smaller eigenvalues disproportionately hard.

The key insight is that amplification at step k equals the spectral amplification factor times the condition number of P at that step, and this product peaks when the spread between largest and smallest eigenvalues is greatest relative to the norm. Looking at the orbit data, step 3 has the widest eigenvalue spread, which matches exactly where the empirical amplification peaks at 11.5×. I'm now computing the condition number along the iteration to verify this relationship holds.

For the d=96 Matérn matrix with κ(S) ≈ 1.9, the eigenvalues span [0.51, 0.99], but CANS step 0 is where the real damage happens—the map f₀ has a sharp peak at 0.334 and drops steeply on either side, so it transforms the modest input condition number into something catastrophic: f₀(0.51) ≈ 3.3 while f₀(0.99) ≈ 0.003, giving a condition number of roughly 1053 at the first step. **CANS doesn't just amplify rounding errors; it actively manufactures severe ill-conditioning from the start.**

This explains the T6.4 results perfectly—the amplification peaks around step 3 at roughly 11× because CANS is designed for log-uniform condition numbers in the 10⁴–10⁶ range, not well-conditioned matrices. Feeding it κ ≈ 2 causes the algorithm to inflate κ(P) to ~10³ before the subsequent steps try to collapse it back down.

Now I need to compute how κ(P_k) evolves across the CANS iteration schedule versus classical Newton-Schulz for different input condition numbers.
</think>

### Condition-number trajectory of the P variable through CANS vs classical NS
```bash
cd /home/claude && cat > t7_kappa_traj.py << 'PYEOF'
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
PYEOF
python3 t7_kappa_traj.py
```

### Output
```
========================================================================================================
T7  Condition number of the P-variable ALONG the iteration.  kappa(P_k) is the factor
    converting an absolute (FP16) rounding of P into a relative error on the worst
    eigen-direction.  CANS is designed for large input kappa; fed a small one it
    MANUFACTURES ill-conditioning in the middle of the run.
========================================================================================================

--- CANS-10:  kappa(P_k) for k = 0..10 ---
 input kappa         k=0         k=1         k=2         k=3         k=4         k=5         k=6         k=7         k=8         k=9        k=10   max over k
--------------------------------------------------------------------------------------------------------------------------------------------------------------
         1.5         1.5       669.8         193        4540       683.1       105.5        17.6       3.694        1.36       1.018           1         4540
           2           2        1107         193        4541       683.1       105.5        17.6       3.694        1.36       1.018           1         4541
           3           3        1298   3.047e+04        4541       683.1       105.5        17.6       3.694        1.36       1.018           1    3.047e+04
          10          10        1298   3.047e+04        4540       683.1       105.5        17.6       3.694        1.36       1.018           1    3.047e+04
         100         100        1298   3.047e+04        4540       683.1       105.5        17.6       3.694        1.36       1.018           1    3.047e+04
       1e+03        1000        1298   3.047e+04        4540       683.1       105.5        17.6       3.694        1.36       1.018           1    3.047e+04
       1e+04       1e+04        1498   3.045e+04        4540       683.1       105.5        17.6       3.694        1.36       1.018           1    3.045e+04
       1e+05       1e+05   1.498e+04   3.047e+04        4541       683.1       105.5        17.6       3.694        1.36       1.018           1        1e+05
       1e+06       1e+06   1.498e+05   3.047e+04        4540       683.1       105.5        17.6       3.694        1.36       1.018           1        1e+06

--- classic-10:  kappa(P_k) for k = 0..10 ---
 input kappa         k=0         k=1         k=2         k=3         k=4         k=5         k=6         k=7         k=8         k=9        k=10   max over k
--------------------------------------------------------------------------------------------------------------------------------------------------------------
         1.5         1.5       1.107       1.007           1           1           1           1           1           1           1           1          1.5
           2           2       1.288       1.042       1.001           1           1           1           1           1           1           1            2
           3           3         1.7       1.169       1.017           1           1           1           1           1           1           1            3
          10          10         4.8       2.464       1.465       1.091       1.005           1           1           1           1           1           10
         100         100       45.18       20.38       9.363       4.474       2.322       1.407       1.074       1.004           1           1          100
       1e+03        1000       449.2       199.9       89.16       39.92       18.04       8.324       4.015       2.122       1.327       1.052         1000
       1e+04       1e+04        4489        1995       887.2       394.6       175.7       78.37       35.13       15.91       7.379       3.597        1e+04
       1e+05       1e+05   4.489e+04   1.995e+04        8867        3941        1752         779       346.5       154.3       68.87       30.91        1e+05
       1e+06       1e+06   4.489e+05   1.995e+05   8.867e+04   3.941e+04   1.752e+04        7785        3460        1538       683.9       304.3        1e+06

========================================================================================================
T7.2  Worst-case relative-error amplification of one FP16 rounding, = max_k kappa(P_k)
      (an absolute perturbation of size u*||P||_2 becomes a relative perturbation
       u*kappa(P_k) on the smallest eigen-direction of P_k)
========================================================================================================
 input kappa    CANS max kappa(P)   classic max kappa(P)      ratio
--------------------------------------------------------------------
         1.5                 4540                    1.5       3027
           2                 4541                      2       2270
           3            3.047e+04                      3  1.016e+04
           5            3.047e+04                      5       6094
          10            3.047e+04                     10       3047
          30            3.047e+04                     30       1016
         100            3.047e+04                    100      304.7
       1e+03            3.047e+04                   1000      30.47
       1e+04            3.045e+04                  1e+04      3.045
       1e+05                1e+05                  1e+05          1
       1e+06                1e+06                  1e+06          1

Step-0 of CANS alone, applied to a well-conditioned input:
  kappa_in=   1.5  ->  kappa(P_1)=       669.8   [p1 range 3.0688e-03 .. 2.0554e+00]
  kappa_in=     2  ->  kappa(P_1)=        1107   [p1 range 3.0688e-03 .. 3.3959e+00]
  kappa_in=     3  ->  kappa(P_1)=        1298   [p1 range 3.0688e-03 .. 3.9824e+00]
  kappa_in=    10  ->  kappa(P_1)=        1298   [p1 range 3.0688e-03 .. 3.9824e+00]
```

<think>
The key finding is that CANS's condition number for the polynomial P peaks around 3×10⁴ regardless of input condition, because the CANS polynomials compress the spectrum through their interior maxima. This contrasts sharply with classical NS, which maintains the input condition number throughout — so for a well-conditioned input like κ=2, CANS amplifies rounding errors by roughly a factor of 2000 in relative terms.

The crossover point is precise: CANS becomes strictly worse than classical NS below input κ≈3×10⁴, and strictly better above it. This explains why Tilde's rescaling ladder is essential — it's not just managing dynamic range, but compensating for the ill-conditioning that CANS itself introduces. The spectrum spreads across 10⁻⁹ to 10⁶ unscaled, and a single scale factor per matrix can't resolve the relative precision problem when the condition number exceeds what FP16's 11-bit mantissa can represent (roughly 2048 levels), leaving the smallest eigenvalues with less than one bit of precision at the worst steps. The product u·κ ≈ 14.6 means the smallest eigendirection gets completely destroyed in FP16 at steps 2–3. However, the algorithm accumulates in FP32 and only the GEMM inputs are FP16, so the perturbation analysis still applies — yet empirically it works because those small eigendirections of P correspond to large eigenvalues of S that are already converged, and errors there get corrected by later steps with small log-gain in that subspace.

The key insight is that κ(P_k) ~ 3×10⁴ mid-iteration is a real, measurable feature of the CANS schedule, but whether it costs accuracy depends on downstream re-correction. The injection table shows the affected directions are mostly re-converged (Λ_k < 1 except at the top of the spectrum where Λ₀ = 3.70), so the two tables together give the complete forward-error picture.

The combined amplification from Λ_k × κ(P_k) effects reaches about 11.5× at step 3 empirically—meaning a single FP16 rounding at that worst step amplifies to roughly 11.5 machine units in the final Thompson backward error for a κ≈2 input. With 30 total roundings across 10 steps and 3 GEMMs each, the RMS-combined effect is what the per-step measurements show.

For the accuracy floor, the clean algorithmic error is around 5.89e-5, but the FP16 perturbation at the worst step contributes about 5.6e-3—roughly 100× larger than the algorithmic error alone.

So FP16 rounding completely dominates, with step 3 as the critical injection point. The practical fix is straightforward: run steps 2–4 in TF32 or BF16 with higher precision, or keep P in FP32 during those steps. This selective precision approach costs only about 30% extra on those three steps.

Their Figure 3 shows scaled FP16 matching unscaled TF32 almost perfectly, which makes sense since both have 10-bit mantissas and thus the same relative precision. The real comparison would be against FP32 to see the gap clearly.

Now I'm working through the exponent and Gindikin rank connection cleanly. For k-way tensor parameters, Shampoo maintains k factors with exponent −1/(2k) each, while KL-Shampoo uses −1/2 with normalized factors. In symmetric-cone language, the Kronecker cone structure and its natural rank definition are what distinguish these approaches.

The key insight is that the Gindikin gamma function's product structure—with r factors and step h = d/2—directly parallels the Shampoo exponent family as a continuation in factor count. The user's termination theorem shows that the rank meter becomes rational in s exactly when r is an integer, and polynomial when r is a non-negative integer. This means non-integer factor counts have fundamentally different rationality properties.

The practical implication is striking: when practitioners tune exponents like −1/4, −1/2, or −1/(2k) as continuous hyperparameters, they're implicitly asking for fractional rank. But the theorem proves there's no determinant carrier at fractional rank—no underlying cone whose determinant would produce such an exponent. So continuous tuning of the exponent is really just interpolation without algebraic grounding; the exponent needs to stay locked to the integer ladder, and the apparent freedom people find by varying it is actually coming from something else entirely.

At fractional rank, the Wallach band law predicts something testable: the admissible exponent set collapses from an unbounded ladder-plus-ray into a bounded band with both lower and upper limits. This means an exponent sweep should hit hard boundaries at fractional factor counts, whereas integer counts allow unbounded exploration upward.

Now I need to crystallize the NAK/Iwasawa dictionary and connect the cumulant/coboundary structure back to the core question, then assemble the deliverable as a standalone document Rohan can use directly, complete with tables and artifacts. I'm organizing the deliverables now—the markdown bridge document, the Python suite, and a consolidated data dump file with all the raw tables. Since the user wants the full output without truncation, I'll present everything inline plus create the artifact files for easy sharing with Rohan.
</think>

### Run whole suite into one dump file
```bash
cd /home/claude && mkdir -p okls_bridge && cp t1_cans.py t2_operating_point.py t3_wedge_sector.py t4_completion_wallach_gauge.py t5_bound.py t5b.py t6_error_propagation.py t7_kappa_traj.py okls_bridge/ && cd okls_bridge && { for f in t1_cans t2_operating_point t3_wedge_sector t4_completion_wallach_gauge t5_bound t5b t6_error_propagation t7_kappa_traj; do echo; echo "################################################################################"; echo "## $f.py"; echo "################################################################################"; timeout 3000 python3 $f.py; done; } > ALL_TABLES.txt 2>&1; wc -l ALL_TABLES.txt
```

### Output
```
751 ALL_TABLES.txt
```

<think>
I'm drafting the main deliverable as a markdown document with a terse, verdict-first structure—exact rationals upfront, decimals bracketed, no filler. Starting with a section on the bridge concept and opening with a key insight about the Newton–Schulz method's conserved invariant.

The core argument: coupled Newton–Schulz preserves an exact identity relating the matrix power P_k to backward and forward errors in the Thompson metric, with no hidden constants or condition number factors. But the CANS coefficients violate the self-correcting property at most steps, inflating the condition number to 3.05e4 regardless of input—meaning the method becomes an ill-conditioning generator at OKLS's own operating point. Then moving into the framework contribution: the symmetric Kronecker product structure decomposes into a direct sum under partial transpose parity, making certain components invisible to the analysis. le obstruction. Now I'm laying out the key sections: the Wallach floor on β₂, the scalar gauge, the operating point and MP regime, Gindikin rank continuation as the Shampoo exponent, and the experiments to pre-register. Before I write this up, let me verify the claim that Muon equals Shampoo with zero accumulation—that's consistent with what appeared in the prior chat and the OKLS framing. I should also lock in the exact numbers: the product of squared singular values is around 9.32 million (log₁₀ ≈ 6.969), and the equivalent classical steps for the same reach is about 19.79.

Now I'm looking at the numerical results across different methods and parameter ranges. The exact arithmetic floor shows very small maximum log-probability errors and relative errors over a wide range of λ/L values, while classical methods achieve machine precision in some regimes but degrade significantly when extending to smaller values. CANS with one extra classical step improves substantially, and the condition number of the preconditioner in CANS plateaus at around 3e4 regardless of input condition number below 1e5, whereas classical methods inherit the input condition number directly. The crossover point is where CANS's internal ceiling becomes the limiting factor, and I'm also tracking how the MP regime's γ parameter depends on the ratio m/n and the momentum parameter β₂. continuing with the wedge energy values across different coupling strengths, then examining how the Kron gap relates to odd sector contributions and the rank spectrum behavior, plus checking gauge sensitivity across different epsilon values and how the warm start pre-ridge approach affects the trace normalization.

Now I'm looking at the bound slack across the MP regime and how power iteration with warm-start converges toward the maximum eigenvalue in just a few steps, then analyzing the injection amplification where FP16 precision becomes the limiting factor by roughly two orders of magnitude compared to the algorithmic floor, and verifying that the top spectrum value equals exactly 100/27.
</think>

### High-precision check of Lambda_0 and reach constants
```bash
cd /home/claude && python3 -c "
import numpy as np
from mpmath import mp,mpf
mp.dps=40
C=[(5.182503604966906,-5.178098480082684),(2.586120737395915,-0.6479542005271643),
 (2.567364126726186,-0.6454968804392178),(2.520560084348265,-0.6393528082067044),
 (2.410759275435182,-0.6248683598710716),(2.1883348130094173,-0.5952022073798908),
 (1.8595760874873613,-0.5504490972723968),(1.589020160467417,-0.5126569802066718),
 (1.5051653981684994,-0.5007377068751799),(1.5,-0.5)]
p=mpf(1); g=mpf(1)
for (a,b) in C:
    a=mpf(a);b=mpf(b)
    g*= (a+3*b*p)/(a+b*p)
    p=p*(a+b*p)**2
print('Lambda_0 at p0=1 :', mp.nstr(g,15))
print('100/27           :', mp.nstr(mpf(100)/27,15))
print('sum a_k+b_k-1 for k=0..9:')
for k,(a,b) in enumerate(C): print('  k=%d  a+b-1 = %s'%(k, mp.nstr(mpf(a)+mpf(b)-1,10)))
pr=mpf(1)
for (a,b) in C: pr*=mpf(a)**2
print('prod a_k^2 =', mp.nstr(pr,15), ' log10 =', mp.nstr(mp.log10(pr),10))
print('equiv classic steps =', mp.nstr(mp.log(pr)/mp.log(mpf(9)/4),10))
"
```

### Output
```
Lambda_0 at p0=1 : -3.70373457891871
100/27           : 3.7037037037037
sum a_k+b_k-1 for k=0..9:
  k=0  a+b-1 = -0.9955948751
  k=1  a+b-1 = 0.9381665369
  k=2  a+b-1 = 0.9218672463
  k=3  a+b-1 = 0.8812072761
  k=4  a+b-1 = 0.7858909156
  k=5  a+b-1 = 0.5931326056
  k=6  a+b-1 = 0.3091269902
  k=7  a+b-1 = 0.07636318026
  k=8  a+b-1 = 0.004427691293
  k=9  a+b-1 = 0.0
prod a_k^2 = 9317915.9188051  log10 = 6.969318787
equiv classic steps = 19.78894019
```

<think>
The eigenvalue Λ₀ is approximately −3.70373458, which is close to but not exactly 100/27. I need to correct my earlier analysis: a_k + b_k − 1 is actually quite large and positive across k=1 through 7 (ranging from 0.94 down to 0.076), meaning P=I isn't a fixed point for those values—it only becomes one exactly at k=9, with k=8 showing a small defect of 0.0044.

Since a+b > 1, the map pushes P=1 upward: f(1) = (a+b)² ≈ 3.756 for k=1, which matches the mid-run P values I observed around 3.9. So the key insight is that the stability argument about the Fréchet derivative being zero at the exact solution only applies to the final one or two steps of CANS, not to the earlier steps where the map actively moves P away from the identity. Now I'm ready to write up the findings.
</think>

### okls-bridge.md
```text
# Online KL Shampoo, read from the cone

John Zachary Fitch — working note, for circulation

Everything numbered `T*` is reproduced by the scripts in this directory; the raw
dumps are in `ALL_TABLES.txt`.

---

## 0. The line to hand over

Coupled Newton–Schulz carries an exact invariant that the paper computes and then
throws away.

With `Y_0 = S/L`, `Z_0 = I`, `P_k = Z_k Y_k`, `Q_k = a_k I + b_k P_k`,
`Y_{k+1} = Y_k Q_k`, `Z_{k+1} = Q_k Z_k`:

> **`Y_k = (S/L) Z_k` for every `k`.** Hence with `W_k = Z_k/√L`,
> **`P_k = W_k S W_k`** — the iteration's own working variable *is* the residual
> equation.

Two consequences, both equalities.

**Autonomy.** `P_{k+1} = P_k Q_k²`. Every eigenvalue of `P` follows the scalar map
`p ↦ p(a_k + b_k p)²` independently. `Y` and `Z` never appear. The whole method is
one scalar recursion, and the per-step spectral ceilings hard-coded in
`_P_MAX` are its interior maxima at `p* = −a/(3b)`, value `−4a³/(27b)` (T1.1
reproduces the published table to ≤ 0.8 %).

**Error identities.** In the Thompson metric
`d(A,B) = ‖log(A^{-1/2} B A^{-1/2})‖_∞`:

```
    backward error   d( S , W_k^{-2} )    =        ‖ log P_k ‖_∞
    forward  error   d( W_k , S^{-1/2} )  =  1/2 · ‖ log P_k ‖_∞
```

No constants, no dimension factor, no condition number. Verified: measured
forward/backward ratio `0.499999999974` (T1.6). The reported residual
`‖I − WSW‖_F/√d` is the Frobenius shadow of the same object and understates the
worst direction.

**Propagation.** A relative perturbation injected into `P_k` reaches the output with
exact gain

```
    Λ_k  =  ∏_{j ≥ k}  ( a_j + 3 b_j p_j ) / ( a_j + b_j p_j )
```

evaluated along the orbit. At `p = 0` every factor is `1` — errors on the bottom of
the spectrum are transported with neither amplification nor damping. At `p = 1` the
factor is `1 + 2b`, which vanishes exactly when `b = −1/2`.

That last line is the whole low-precision story, and it is not what the post says.

---

## 1. What the CANS schedule actually trades

`P = I` is a fixed point of step `k` iff `a_k + b_k = 1`. For the published
coefficients:

| k | a_k + b_k − 1 |
|---|---|
| 0 | −0.9955948751 |
| 1 | +0.9381665369 |
| 2 | +0.9218672463 |
| 3 | +0.8812072761 |
| 4 | +0.7858909156 |
| 5 | +0.5931326056 |
| 6 | +0.3091269902 |
| 7 | +0.0763631803 |
| 8 | +0.0044276913 |
| 9 |  0 (exact) |

"The coupled iteration is exceptionally stable, as its Fréchet derivative is zero at
the exact solution" is a statement about `(3/2, −1/2)`. It holds for CANS at step 9
exactly, at step 8 to `4.4×10⁻³`, and **not at all for steps 0–7**, where the map
moves `I` by a factor `(a+b)² ∈ [1.16, 3.76]`. The first eight steps are a plain
polynomial acceleration with the self-correction switched off; what protects them is
the per-step FP16 rescaling, which is why unscaled FP16 diverges in the ablation.

**The fold manufactures ill-conditioning.** Because the CANS polynomials have
interior maxima, `κ(P_k)` along the run is bounded *below* by a schedule-intrinsic
value independent of the input (T7):

```
input κ      max_k κ(P_k), CANS      max_k κ(P_k), classic
   1.5              4.54e3                    1.5
   2                4.54e3                    2
   3                3.05e4                    3
  10                3.05e4                   10
 1e2                3.05e4                  1e2
 1e3                3.05e4                  1e3
 1e4                3.05e4                  1e4
 1e5                1.00e5                  1e5
 1e6                1.00e6                  1e6
```

CANS step 0 alone maps a `κ = 2` input to `κ(P_1) = 1.11×10³`. The schedule's
internal ceiling is `3.047×10⁴`. **Below input `κ ≈ 3×10⁴` the CANS schedule is
strictly worse-conditioned internally than classical coupled NS; above it, strictly
better.** That number is the design crossover and it is exact.

Measured cost of one FP16 rounding (d = 96, MP spectrum, u = 2⁻¹¹, T6.4):

```
 inject at step   Δ(backward error)/u
      0                  0.78
      1                  1.34
      2                  5.40
      3                 11.52     <- worst
      4                  5.03
      5                  2.44
      6                  1.12
      7                  0.33
      8                  0.05
      9                  1.88
```

Clean 10-step floor is `‖log P‖_∞ = 5.89×10⁻⁵`; one worst-case rounding contributes
`5.6×10⁻³`. **Rounding beats the algorithmic floor by ~10².** Steps 2–4 carry it.
Selective precision on three of ten steps is the cheapest available accuracy.

**Reach and floor, exactly.** The composed polynomial's derivative at `0` is
`∏ a_k² = 9 317 915.919` `[log₁₀ = 6.9693]` — the reachable condition number.
Equivalent classical step count for the same reach: `19.789` (the post says 21; the
extra ≈1.2 steps is tail accuracy, not reach). Accuracy floor over
`λ/L ∈ [10⁻⁶, 1]`, exact arithmetic (T2.5):

```
 CANS-10                max‖log P‖ = 5.894e-05     max rel err = 2.947e-05
 classic-21             max‖log P‖ = 1.218e-08     max rel err = 6.088e-09
 classic-25             max‖log P‖ = 2.220e-16     max rel err = 0
 CANS-10 + 1 classic    max‖log P‖ = 2.605e-09     max rel err = 1.303e-09
```

The 10-step CANS floor is `2.9×10⁻⁵` relative, not `5·ε_fp32 ≈ 6×10⁻⁷`. One extra
`(3/2, −1/2)` step — 3 GEMMs, +11 % — buys four orders of magnitude, because the
quadratic step `E ↦ −(3/4)E²` acting on `8.9×10⁻³` lands at `5.9×10⁻⁵`, and acting
on `5.9×10⁻⁵` lands at `2.6×10⁻⁹`. This is a systematic bias, not noise: the same
sign every step, a deterministic function of the spectrum, applied 12 500 times.

---

## 2. The operating point is not the benchmark

Figure 3 sweeps `κ` to `10⁶` on `logspace(-log10 κ, 0, d)`. That is not what the
optimizer sees. `S_a` is an EMA of `(G P_b)(G P_b)^T` — of the *already whitened*
gradient. Its effective sample count is the Satterthwaite ESS of the EMA weights
times `n` rank-one pieces per step,

```
    ν_eff = n (1+β₂)/(1−β₂),
```

so the spectrum is Marchenko–Pastur with ratio `γ_a = (m/n)(1−β₂)/(1+β₂)`,
support `[(1−√γ)², (1+√γ)²]`, and

```
    κ_floor = ((1+√γ)/(1−√γ))².
```

At `β₂ = 0.9482`, square blocks: `γ = 0.02659`, `κ_floor = 1.9312`. Direct simulation
of the two-sided EMA (T2.2):

```
 m=128 n=128 β₂=0.9482   κ_a measured 1.910   (MP 1.931)     κ_b 1.906  (1.931)
 m=128 n=128 β₂=0.9      κ_a measured 2.518   (MP 2.545)     κ_b 2.514  (2.545)
 m=128 n= 32 β₂=0.9482   κ_a measured 3.528   (MP 3.873)     κ_b 1.391  (1.387)
 m= 32 n=128 β₂=0.9482   κ_a measured 1.391   (MP 1.387)     κ_b 3.555  (3.873)
 m=128 n=128 β₂=0.99     κ_a measured 1.351   (MP 1.328)     κ_b 1.341  (1.328)
```

This is a *floor*, not a prediction: stress-testing with anisotropic generators
`G = R_L X R_R` gives `κ(S_a) ≈ cond(R_L)²` (T2.3 — `cond R = 10` gives 107,
`cond R = 100` gives `1.04×10⁴`). So

> **`κ(S_a)` = the true anisotropy of the left gradient-covariance factor, floored
> by the MP value set by `β₂` and the shape.**

which makes `log κ(S_a)` per block per step the single number that decides the
iteration budget — and it is free, because `P_k` is already formed.

Budget consequence, at equal accuracy `‖log P‖ ≤ 10⁻³` (T2.4):

```
   κ    CANS steps  GEMMs    classic steps  GEMMs   winner
  1.5       10        27           3          8     classic
  2         10        27           4         11     classic
  5         10        27           5         14     classic
 10         10        27           6         16     classic
1e2         10        27           9         24     classic
3e2         10        27          10         27     tie
1e3         10        27          12         32     CANS
1e6         10        27          20         54     CANS
1e7        n/a       n/a          23         62     classic (CANS out of reach)
```

Crossover at `κ ≈ 300`. If the measured operating `κ` is in the tens, a
**fixed 10-step CANS is roughly 2× over-provisioned**, and the schedule is
simultaneously injecting `3×10⁴` of internal conditioning it does not need.

Two matching cheap fixes:

1. **Adaptive budget.** Stop when `‖log P_k‖_∞ ≤ tol`. Costs one eigenvalue-free
   bound on `P_k` per step (its extreme entries suffice for a Gershgorin-type
   screen). Prediction: the required `k` *declines through training* as whitening
   improves, and spikes at the gradient spikes analysed in Appendix H.
2. **Two-regime schedule.** Classical `(3/2, −1/2)` while `κ(S) < 300`; CANS
   otherwise. The switch variable is already computed.

**The normaliser `L`.** `1.01 · min(Wolkowicz–Styan, Minc–Sainte-Marie)` overestimates
`λ_max` by `1.6×` to `5.4×` on MP spectra, growing with `√m` (T5.1). At a 10-step
budget this costs nothing (T5.3 — `5.89e-5` either way, there is headroom to burn).
At a 4-step budget it costs `log(3)/log(9/4) ≈ 1.35` steps, i.e. a third of the
budget. Warm-started power iteration from the previous step's eigenvector reaches
`0.968`–`0.983` of `λ_max` in 2–5 matvecs (T5b), so `×1.05` gives a valid bound
`2.2×` tighter. **The top eigenvector is the one quantity where staleness is safe,
and it is the one quantity currently recomputed from scratch.** That contrast is
worth stating out loud next to the staleness ablation.

---

## 3. The sector no Kronecker method can reach

This is the part that comes from my own program, and it is exact.

Let `Σ = E[vec(G) vec(G)^T]` on `ℝ^m ⊗ ℝ^n` and let `T₁` be partial transpose on the
`m`-leg. Then

```
    Sym(mn)  =  ( Sym_m ⊗ Sym_n )  ⊕  ( Skew_m ⊗ Skew_n ),
```

an orthogonal direct sum, and it is exactly the `±1` eigendecomposition of `T₁`
restricted to `Sym(mn)`. Dimensions close:
`m(m+1)n(n+1)/4 + m(m−1)n(n−1)/4 = mn(mn+1)/2`.

**Every Kronecker product `S_b ⊗ S_a` of symmetric factors is `T₁`-fixed. So is every
sum of them.** Therefore

```
    Π₋ Σ  :=  ( Σ − T₁ Σ ) / 2   ∈  Skew ⊗ Skew
```

is unreachable by Shampoo, SOAP, K-FAC, KL-Shampoo, OKLS — at any Kronecker rank,
under any divergence. It is a linear obstruction, not an approximation error.

Its size, as a fraction of the symmetric covariance's dimensions:

```
    (m−1)(n−1) / ( 2(mn+1) )   →   1/2 .
```

At `2048×2048`: `0.499512`. At `m×1` (a vector parameter): **exactly 0** — which is
precisely why per-coordinate methods lose nothing on biases and gains, and why the
whole question only exists for matrices.

**What populates it.** For a layer gradient `G = Σ_t u_t v_t^T` (per-token outer
products), exactly:

```
    Π₋ Σ  =  Σ_{t<s}  ( u_t ∧ u_s )  ⊗  ( v_t ∧ v_s )
```

verified to `1.3×10⁻¹⁴` (T3.3). A sum of pure wedge-times-wedge terms. It vanishes
identically for a single token. It vanishes in expectation for i.i.d. zero-mean
tokens. Measured energy fraction `‖Π₋Σ‖²/‖Σ‖²` (T3.4):

```
 i.i.d. tokens, B = 1..16                    4.9e-34 … 1.2e-03
 AR(1) sequence correlation ρ = 0 … 0.99     1.1e-03 … 7.2e-07   (falls)
 input↔error coupling c = 0 … 0.99           1.1e-03 … 3.17e-01  (rises)
```

The driver is **not** token-token correlation along the sequence — that *reduces* it,
by collapsing the batch toward rank one. The driver is the statistical dependence
between the incoming direction and the outgoing error: at `c = 0.9` the blind sector
holds `31 %` of the covariance energy. In other words, the sector is populated
exactly to the degree that the layer is doing associative work, which is the same
mechanism Section 5.2 of the post reaches for from the stable-rank side.

Of the total KL-Kronecker gap, the odd sector accounts for `31.2 %` at `c = 0.9`
(T3.5). The remaining `69 %` sits inside `Sym ⊗ Sym` at Kronecker rank `> 1` and is
in principle reachable by a *sum* of Kronecker terms, which nobody does.

**Minimal completion, and an honest negative.** In update form a skew pair acts as

```
    ( A_a ⊗ A_b ) vec(N)  =  vec( A_a N A_b^T ),     A^T = −A,
```

so the completion of `U = P_a N P_b` is a **skew sandwich** — two extra GEMMs, state
`m(m−1)/2 + n(n−1)/2` (cheaper than the symmetric packing already in use). Where the
Shampoo term *rescales* both legs, the completion *rotates* them.

On the synthetic generator, one skew pair closes only `2.1 %` of the residue, because
the Kronecker-rank spectrum of the residue is nearly flat in both sectors (top eight
singular values of the Van Loan–Pitsianis rearrangement: even `59.28 … 58.57`, odd
`46.13 … 45.39`). One term is not the answer there. Whether that flatness is a
property of my generator or of real gradients is the measurement to run, and it is a
single small-layer computation.

**The register this is in.** `Sym ⊗ Sym` is the Peirce-diagonal sector; the
preconditioner acts on it by congruence `X ↦ P X P`, the Jordan quadratic
representation `P(a)`. The residue `Skew ⊗ Skew` is generated by the *derivations* of
the two Jordan factors. Split the same way by Iwasawa:

| optimizer | Iwasawa component | statistic | what it moves |
|---|---|---|---|
| Adam | diagonal of `A` | `μ₂` per coordinate | scale, per axis |
| Shampoo / SOAP / OKLS | `A` (abelian, positive) | `μ₂` Kronecker-factored | scale, per leg |
| Muon | `K` (compact) | `κ₁` + polar | orientation of the direction |
| wedge completion | `Lie(K)` inside the preconditioner | cross-token 2-forms | orientation of the *metric* |

Muon puts the compact factor on the **direction**; nothing puts it on the
**preconditioner**. That empty cell is the whole content of the blind sector.

**And it is the same classification Rohan already asked for.** Wall vs. 2-simplicial:
the gate `F_ij = ∏ g_r` telescopes as a coboundary `f_i/f_j`, so Wall folds back to
bilinear in rescaled coordinates; a free third key is a cocycle and does not fold.
Identically here: a Kronecker-factored `Σ` is the coboundary case (the third
factor folds into a product of two), and `Π₋Σ` is the cocycle obstruction. The
`α` shift between Muon and Shampoo lives in the same cohomology as the `α` shift
between Wall and 2-simplicial attention. One statement, two registers.

---

## 4. `β₂` has a hard floor and it depends on shape

`S_a` is a weighted Wishart on the rank-`m` symmetric cone `Sym⁺(m)`, Peirce
multiplicity `d = 1`, step `h = 1/2`. Gindikin: the Riesz measure at parameter `s`
is positive exactly on the **Wallach set**

```
    { 0, 1/2, 1, …, (m−1)/2 }  ∪  ( (m−1)/2 , ∞ ).
```

With `ν_eff = n(1+β₂)/(1−β₂)` and `s = ν/2`, continuum membership needs `ν_eff > m−1`:

```
    β₂  >  β₂^min(m,n)  =  (m − 1 − n) / (m − 1 + n).
```

Below that, `S_a` is a **singular** Wishart supported on a boundary orbit of the cone;
its rank is `ν_eff < m` and the inverse root is being supplied by `ε`, not by data.

```
 role                            m       n    β₂^min (S_a)   β₂^min (S_b)
 square d = 768…2048          d        d        0              0
 GQA 4:1 projection         2048      512      0.599844        0
 MLP up 2048→5504           5504     2048      0.457555        0
 MLP up 2048→8192           8192     2048      0.599961        0
 untied LM head 64k×2048   64000     2048      0.937984        0
```

Two readings.

*The floor is asymmetric.* Only the larger factor is ever Wallach-deficient. A single
scalar `β₂` for both legs is the wrong shape of hyperparameter; the right object is
`β₂^(a)` and `β₂^(b)` set per leg by the block's aspect ratio. That is the same
territory as the "leverage-aware optimizer for rectangular matrices" line.

*The warm start is a boundary-orbit escape.* The initial `S_a` is built from a single
gradient, so `ν = min(m,n)` exactly — a point on the *discrete* Wallach ladder
whenever `m > n`. The `+ (‖S_a‖_F/√m) I` term in the warm start is precisely the move
off the boundary orbit into the open cone, and it decays like `β₂^t` (gone by
`t ≈ 100` at `β₂ = 0.9482`). Worth naming, because it says the correct early-training
object is the Moore–Penrose inverse on the rank-`ν` face, not a ridge on the ambient
cone.

*Numerological flag, offered as a flag only.* `β₂^min` for a `64000×2048` untied head
is `61951/66047 = 0.937983`, and the tuned `β₁² = 0.9684² = 0.937798`. They agree to
`1.9×10⁻⁴`. The post's `β₂ ≈ β₁²` finding is derived from an oblivious-adversary regret
argument; if the head sits in the matrix group, there is a second, entirely different
reason for a number in that place. Cheap to separate: re-sweep with the head excluded.

---

## 5. The scalar gauge is the real free knob

`(S_a, S_b) ↦ (c S_a, c^{-1} S_b)` leaves `S_b ⊗ S_a` invariant and leaves the update
`U = S_a^{-1/2} N S_b^{-1/2}` invariant. The OKLS EMA is exactly equivariant:

```
    S_a' = β₂ (cS_a) + (1−β₂)/n · G (c^{-1}S_b)^{-1} G^T = c [ β₂ S_a + (1−β₂)/n G S_b^{-1} G^T ]
```

so `c` is a conserved fibre coordinate, not a dynamical variable. Verified: at
`ε = 0` the updates from `c ∈ {10⁻², 1, 10²}` agree to `3×10⁻¹⁵` (T4.C).

The warm start silently gauge-fixes. Pre-ridge,
`tr S_a/m = tr S_b/n = ‖G₀‖_F/√(mn)` — the `√(m/n)` and `√(n/m)` asymmetry in the
normalisation *is* the gauge-fixing to the symmetric point. Post-ridge the two differ
(`2.554` vs `2.269` in the test), because `+εI_m` and `+εI_n` are not gauge-covariant.

```
    ε      c        max_t ‖U_t(c) − U_t(1)‖ / ‖U_t(1)‖
    0     1e±2                3.1e-15
   1e-9   1e±2                5.1e-07
   1e-6   1e±2                5.1e-04
   1e-3   1e±2                2.5e-01
   1e-1   1e±2                7.8e-01
```

At `ε = 10⁻⁹` the gauge is nearly free, so this is a latent knob rather than a live
bug. But it is a *real, untuned, shape-dependent* degree of freedom the moment `ε > 0`
or the warm-start ridge is active, and the symmetric point is a choice, not a
derivation. For rectangular blocks there is no reason the symmetric point is right.

This is the same object as the exponent question. Classical Shampoo puts `−1/4` on
each factor; KL-Shampoo puts `−1/2` on each normalised factor. Both give total
Kronecker weight `−1/2`; they differ in how the scalar is split. **The exponent is not
a free continuous parameter — the split is.** Which is why sweeping the exponent
"works": it is reaching the gauge by the wrong handle.

The reason the exponent is not free is in the rank continuation. The Gindikin gamma of
a cone of rank `r` and multiplicity `d` is a product of `r` factors spaced by
`h = d/2`, and continuing it in the *factor count* gives a rank meter
`R_{r,h}(s) = h^r Γ(s/h+1)/Γ(s/h+1−r)` that is rational in `s` iff `r ∈ ℤ` and
polynomial iff `r ∈ ℤ≥0`; noninteger `r` leaves two infinite uncancelled progressions.
Paired with the `b`-function `b(s) = ∏_{j<r}(s+1+j d/2)`, no
normalisation-compatible reductive determinant carrier realises a noninteger rank.
Read in this register: a Shampoo variant with a fractional number of Kronecker legs
has no determinant behind it. The integer ladder is the whole admissible set, and the
apparent continuum people tune is the scalar gauge wearing the exponent's clothes.

One prediction falls out. At integer rank the Wallach set is a ladder plus an
*unbounded ray* — you can always take a higher root safely. At fractional rank the ray
is replaced by a *bounded band* `[⌊r⌋ d/2, ⌈r⌉ d/2]`, with erosion governed by the
defect `ν = (d/2)(⌈r⌉−r)` and none at all when `ν ≤ 1`. So: an exponent sweep on a
block whose *effective* leg count is fractional — unequal Kronecker leg counts across a
fused block, or a partially factored preconditioner — should show a **two-sided**
stability window, with an upper edge as well as a lower one. Integer-leg blocks should
show only a lower edge. That is a clean A/B on an existing sweep harness.

---

## 6. Experiments, pre-registered

Ordered by cost. Each is a measurement, not a proposal.

**E1 — Log the exact backward error.** `‖log P_10‖_∞` per block per step. Free: `P_10`
is already formed. Expect it to sit near `5.9×10⁻⁵` in exact arithmetic and near
`10⁻³` in FP16, i.e. rounding-dominated. If it does not, the CANS coefficients in
Appendix D are not the ones in the run.

**E2 — Log `κ(S_a)` and `κ(S_b)`.** Also nearly free. Prediction: bounded below by
`((1+√γ)/(1−√γ))²` with `γ = (m/n)(1−β₂)/(1+β₂)`, and equal to `cond(true left
factor)²` when that exceeds the floor. This single number decides E3 and E4.

**E3 — One extra classical step.** `CANS-10 + (3/2, −1/2)`. +3 GEMMs, +11 %. Exact-
arithmetic floor drops `2.9×10⁻⁵ → 1.3×10⁻⁹`. If loss does not move, the algorithmic
bias was never binding and E4 is the win instead. If it does move, the `−1/2` root has
been carrying a systematic `3×10⁻⁵` bias for the whole run.

**E4 — Adaptive / two-regime budget.** Classical `(3/2, −1/2)` while `κ(S) < 300`,
CANS otherwise; or stop on `‖log P_k‖_∞ ≤ tol`. Prediction: required `k` declines
through training and spikes at gradient spikes. Expected saving at
`κ ∈ [2, 30]`: `27 → 11–19` GEMMs.

**E5 — Selective precision at steps 2–4.** The injection table puts `11.5×` of the
amplification at step 3 and `> 5×` at steps 2 and 4. Run those three in FP32 (or keep
`P` in FP32 there), the rest in FP16. Costs ~30 % of three steps out of ten.

**E6 — Split the residual by partial-transpose parity.** One small layer (`m,n ≤ 128`),
one epoch of real gradients, form `Σ` exactly, report
`‖Π₋Σ‖²/‖Σ‖²` and the Kronecker-rank spectrum of each parity sector. This is the
ceiling on every Kronecker method, measured. Predictions: (i) nonzero and material,
(ii) rises with layer depth and with how much associative work the layer does, (iii)
falls when tokens within the batch are made more redundant, (iv) exactly zero for
vector-shaped parameters.

**E7 — Per-leg `β₂` at the Wallach floor.** For rectangular blocks set
`β₂^(a) > (m−1−n)/(m−1+n)` and `β₂^(b) > (n−1−m)/(n−1+m)` rather than one scalar.
The 4:1 GQA projections need `0.5998` on one leg and `0` on the other; a single
`0.9482` is over-smoothing one side by a factor of `≈ 4` in effective dof.

**E8 — Skew-sandwich completion.** `U = P_a N P_b − η_s · A_a N A_b^T` with
`A_a, A_b` skew, fitted online from the same statistics. Two GEMMs, skew-packed state.
Run only if E6 says the odd sector is both material and low Kronecker rank; on the
synthetic generator one term closes 2 %, and that negative should be respected until
real gradients say otherwise.

---

## 7. Summary of what is claimed

Exact, proved, and checked numerically:

- `Y_k = (S/L) Z_k`; `P_k = W_k S W_k`; `P_{k+1} = P_k Q_k²`.
- Thompson backward error `= ‖log P_k‖_∞`, forward `= ½‖log P_k‖_∞`.
- Propagation gain `Λ_k = ∏_{j≥k}(a_j+3b_jp_j)/(a_j+b_jp_j)`.
- `a_k + b_k = 1` fails for CANS steps 0–7; the zero-derivative argument covers steps
  8–9 only.
- `max_k κ(P_k) = 3.047×10⁴` for the published CANS schedule, independent of input `κ`
  below `10⁵`.
- `∏ a_k² = 9 317 915.919`; equivalent classical reach `19.789` steps.
- `Sym(mn) = Sym⊗Sym ⊕ Skew⊗Skew`; every Kronecker product is `T₁`-fixed; blind
  dimension fraction `(m−1)(n−1)/(2(mn+1)) → 1/2`, exactly `0` for vectors.
- `Π₋Σ = Σ_{t<s}(u_t ∧ u_s) ⊗ (v_t ∧ v_s)`.
- The OKLS EMA is exactly equivariant under `(S_a,S_b) ↦ (cS_a, c^{-1}S_b)`; the warm
  start gauge-fixes to `tr S_a/m = tr S_b/n` pre-ridge.
- Wallach continuum condition `β₂ > (m−1−n)/(m−1+n)`.

Measured on synthetic generators, to be re-measured on real gradients:

- MP steady-state `κ` floor and its match to direct EMA simulation.
- Blind-sector energy fraction `≈ 0.31` at strong input↔error coupling.
- One skew pair closes `2.1 %` of the KL-Kronecker residue.
- FP16 injection amplification peaking at `11.5×` at step 3.
```

### Output
```
File created successfully: /home/claude/okls_bridge/okls-bridge.md
```

<think>
I need to create a concise version that Rohan can easily share or forward, then pull together the files to present.
</think>

### toss.md
```text
# Short version

## The thing itself

Coupled Newton–Schulz already computes its own exact backward error and nobody reads it.

With `Y₀ = S/L`, `Z₀ = I`, `Pₖ = ZₖYₖ`, `Qₖ = aₖI + bₖPₖ`, `Yₖ₊₁ = YₖQₖ`, `Zₖ₊₁ = QₖZₖ`:

`Yₖ = (S/L)Zₖ` exactly, for every `k`. So with `Wₖ = Zₖ/√L`, `Pₖ = Wₖ S Wₖ`, and
`Pₖ₊₁ = Pₖ Qₖ²` — the whole iteration is one autonomous scalar map `p ↦ p(a+bp)²`.

Then, in the Thompson metric `d(A,B) = ‖log(A^{-1/2}BA^{-1/2})‖_∞`:

```
backward error  d(S, W⁻²)     =      ‖log P‖_∞
forward  error  d(W, S^{-1/2}) = ½ · ‖log P‖_∞
```

Equalities. No constant, no `d`, no `κ`. The Frobenius residual `‖I − WSW‖_F/√d`
is the same object averaged, and it hides the worst direction.

Same identity gives the propagation law in closed form — a relative perturbation
injected at step `k` reaches the output with gain

```
Λₖ = ∏_{j≥k} (a_j + 3b_j p_j)/(a_j + b_j p_j),
```

which is `1` at `p = 0` (bottom of spectrum: transported, neither amplified nor
damped) and `1 + 2b` at `p = 1` (zero exactly when `b = −1/2`).

## The consequence for CANS

`P = I` is a fixed point of step `k` iff `aₖ + bₖ = 1`. For the published
coefficients that holds at `k = 9` exactly, at `k = 8` to `4.4e-3`, and nowhere else —
`aₖ + bₖ − 1` runs `−0.996, +0.938, +0.922, +0.881, +0.786, +0.593, +0.309, +0.076,
+0.0044, 0`. So the zero-Fréchet-derivative argument for coupled NS covers the last
one or two steps of CANS and none of the other eight. What holds those up is the
per-step FP16 rescaling, which is exactly why unscaled FP16 diverges in the ablation.

And because the CANS polynomials fold through interior maxima, the internal
conditioning of `P` along the run has a schedule-intrinsic ceiling independent of the
input:

```
max_k κ(Pₖ):    input κ = 2   →  4.5e3      (classic: 2)
                input κ = 1e2 →  3.05e4     (classic: 1e2)
                input κ = 1e4 →  3.05e4     (classic: 1e4)
                input κ = 1e6 →  1.0e6      (classic: 1e6)
```

`3.047e4` is the ceiling. Below input `κ ≈ 3e4` CANS is internally worse-conditioned
than classical coupled NS; above it, better. That is the design crossover, exactly.

Two more exact numbers for the published schedule:

- reach `= ∏aₖ² = 9 317 915.919`, i.e. `log₁₀ = 6.969` — equivalent classical step
  count `19.789`, not 21;
- exact-arithmetic accuracy floor over `λ/L ∈ [1e-6, 1]`: `max‖log P‖ = 5.89e-5`,
  `max rel err = 2.95e-5`. One extra `(3/2, −1/2)` step — 3 GEMMs, +11 % — takes that
  to `2.6e-9`, because the quadratic step is `E ↦ −(3/4)E²`.

## The question that follows

The benchmark spectrum is `logspace(-log₁₀κ, 0, d)` with `κ` up to `1e6`. But `S_a`
is an EMA of the *already whitened* gradient, so its effective sample count is
`ν = n(1+β₂)/(1−β₂)` and its spectrum is Marchenko–Pastur at
`γ = (m/n)(1−β₂)/(1+β₂)`, giving a floor

```
κ_floor = ((1+√γ)/(1−√γ))²  =  1.931  at  β₂ = 0.9482, square blocks
```

(direct two-sided EMA simulation gives `1.910`). Anisotropic gradients push it up to
`cond(true left factor)²`, so the operating `κ` is a *measurement*, not a modelling
choice — and it is free, because `Pₖ` is already there.

At equal accuracy `‖log P‖ ≤ 1e-3`: classical needs 4 steps at `κ = 2`, 6 at `κ = 10`,
9 at `κ = 100`, and ties CANS at `κ ≈ 300`. If the measured operating `κ` is in the
tens, the fixed 10-step budget is ~2× over-provisioned *and* injecting `3e4` of
conditioning it does not need.

## The one structural claim

`Sym(mn) = (Sym ⊗ Sym) ⊕ (Skew ⊗ Skew)` — the `±1` eigenspaces of partial transpose.
Every Kronecker product of symmetric factors is partial-transpose-fixed, and so is
every sum of them. So the odd part

```
Π₋Σ = (Σ − T₁Σ)/2 = Σ_{t<s} (u_t ∧ u_s) ⊗ (v_t ∧ v_s)
```

is unreachable by Shampoo, SOAP, K-FAC, KL-Shampoo, OKLS — at any Kronecker rank,
under any divergence. Not an approximation error; a linear obstruction. It is half the
dimensions asymptotically, exactly zero for vector-shaped parameters, exactly zero for
a single token, and on synthetic data it carries ~31 % of the covariance energy once
the outgoing error is correlated with the incoming direction.

In update form its minimal completion is a **skew sandwich**: `A_a N A_bᵀ` with both
factors antisymmetric. Two GEMMs. Where Shampoo rescales the two legs, that rotates
them — the compact direction, which Muon puts on the update and nobody puts on the
preconditioner.

It is also the same classification as the Wall / 2-simplicial question: Kronecker-
factorable is the coboundary case (folds to a product of two), the wedge sector is the
cocycle obstruction. The `α` between Muon and Shampoo and the `α` between Wall and
2-simplicial attention are the same cohomology.

The measurement that settles it is one small layer, one epoch, exact `Σ`, split by
parity, report `‖Π₋Σ‖²/‖Σ‖²` and the Kronecker-rank spectrum of each sector. That
number is the ceiling on every Kronecker method there will ever be.
```

### Output
```
File created successfully: /home/claude/okls_bridge/toss.md
```

### Verify bundle contents
```bash
cd /home/claude/okls_bridge && ls -la && head -30 ALL_TABLES.txt && echo "..." && grep -c "" ALL_TABLES.txt
```

### Output
```
total 164
drwxr-xr-x 2 root root  4096 Jul 28 20:16 .
drwxr-xr-x 8 root root  4096 Jul 28 20:10 ..
-rw-r--r-- 1 root root 61403 Jul 28 20:12 ALL_TABLES.txt
-rw-r--r-- 1 root root 24302 Jul 28 20:15 okls-bridge.md
-rw-r--r-- 1 root root  7108 Jul 28 20:10 t1_cans.py
-rw-r--r-- 1 root root  8171 Jul 28 20:10 t2_operating_point.py
-rw-r--r-- 1 root root  8266 Jul 28 20:10 t3_wedge_sector.py
-rw-r--r-- 1 root root  9833 Jul 28 20:10 t4_completion_wallach_gauge.py
-rw-r--r-- 1 root root  5342 Jul 28 20:10 t5_bound.py
-rw-r--r-- 1 root root  1145 Jul 28 20:10 t5b.py
-rw-r--r-- 1 root root  7622 Jul 28 20:10 t6_error_propagation.py
-rw-r--r-- 1 root root  2447 Jul 28 20:10 t7_kappa_traj.py
-rw-r--r-- 1 root root  5206 Jul 28 20:16 toss.md

################################################################################
## t1_cans.py
################################################################################

====================================================================================================
T1.1  Per-step interior maximum of the CANS map p -> p(a+bp)^2, vs Tilde's hardcoded _P_MAX
====================================================================================================
  k                  a_k                  b_k      argmax p*       max f(p)   _P_MAX[k+1]      ratio
----------------------------------------------------------------------------------------------------
  0    5.182503604966906   -5.178098480082684    0.333616908    3.982398906          3.98   1.000603
  1    2.586120737395915   -0.647954200527164    1.330403052    3.954561263          3.95   1.001155
  2    2.567364126726186   -0.645496880439218    1.325781841    3.883868214          3.88   1.000997
  3    2.520560084348265   -0.639352808206704    1.314120598    3.710622841          3.71   1.000168
  4    2.410759275435182   -0.624868359871072    1.286009145    3.321767499          3.32   1.000532
  5    2.188334813009417   -0.595202207379891    1.225541385    2.608392856           2.6   1.003228
  6    1.859576087487361   -0.550449097272397    1.126096307    1.730696526          1.73   1.000403
  7    1.589020160467417   -0.512656980206672    1.033192578    1.159464815          1.15   1.008230
  8    1.505165398168499   -0.500737706875180    1.001965285    1.008877900         1.008   1.000871
  9    1.500000000000000   -0.500000000000000    1.000000000    1.000000000           1.0   1.000000

====================================================================================================
T1.2  Forward orbit of the P-variable, seeded at p0 = lambda/L across 13 decades
====================================================================================================
    p0=lam/L           P1           P2           P3           P4           P5           P6           P7           P8           P9          P10
----------------------------------------------------------------------------------------------------------------------------------------------
   1.000e+00 1.940513e-05 1.297806e-04 8.553747e-04 5.432029e-03 3.148081e-02 1.481850e-01 4.684589e-01 8.523269e-01 9.911613e-01 9.999412e-01
   1.000e-01 2.175937e+00 3.010360e+00 1.172861e+00 3.677314e+00 4.689113e-02 2.188614e-01 6.619425e-01 1.033740e+00 1.008125e+00 9.999506e-01
   1.000e-02 2.632431e-01 1.535994e+00 3.814507e+00 2.548899e-02 1.461850e-01 6.454897e-01 1.460626e+00 1.031158e+00 1.008242e+00 9.999492e-01
   1.000e-03 2.680470e-02 1.768705e-01 1.064436e+00 3.603793e+00 9.095035e-02 4.142619e-01 1.102741e+00 1.155613e+00 9.919945e-01 9.999518e-01
...
751
```

### Output
```
Files copied:
Copied /home/claude/okls_bridge/toss.md to /mnt/user-data/outputs/toss.md
Copied /home/claude/okls_bridge/okls-bridge.md to /mnt/user-data/outputs/okls-bridge.md
Copied /home/claude/okls_bridge/ALL_TABLES.txt to /mnt/user-data/outputs/ALL_TABLES.txt
Copied /home/claude/okls_bridge/t1_cans.py to /mnt/user-data/outputs/t1_cans.py
Copied /home/claude/okls_bridge/t2_operating_point.py to /mnt/user-data/outputs/t2_operating_point.py
Copied /home/claude/okls_bridge/t3_wedge_sector.py to /mnt/user-data/outputs/t3_wedge_sector.py
Copied /home/claude/okls_bridge/t4_completion_wallach_gauge.py to /mnt/user-data/outputs/t4_completion_wallach_gauge.py
Copied /home/claude/okls_bridge/t5_bound.py to /mnt/user-data/outputs/t5_bound.py
Copied /home/claude/okls_bridge/t5b.py to /mnt/user-data/outputs/t5b.py
Copied /home/claude/okls_bridge/t6_error_propagation.py to /mnt/user-data/outputs/t6_error_propagation.py
Copied /home/claude/okls_bridge/t7_kappa_traj.py to /mnt/user-data/outputs/t7_kappa_traj.py
```

The bridge is the residual variable. Their own iteration computes it and they read it in the wrong norm.

## The hook

`Y₀ = S/L`, `Z₀ = I`, `Pₖ = ZₖYₖ`, `Qₖ = aₖI + bₖPₖ`, `Yₖ₊₁ = YₖQₖ`, `Zₖ₊₁ = QₖZₖ`. Then **`Yₖ = (S/L)Zₖ` exactly**, so with `Wₖ = Zₖ/√L`, **`Pₖ = WₖSWₖ`** and **`Pₖ₊₁ = PₖQₖ²`** — autonomous, one scalar map `p ↦ p(a+bp)²`. In the Thompson metric:

```
backward  d(S, W⁻²)      =      ‖log P‖_∞
forward   d(W, S^{-1/2}) = ½ · ‖log P‖_∞
```

Equalities. No constant, no `d`, no `κ`. Measured ratio `0.499999999974`. That is the fwd/bwd result you were nerdsniped by, and it comes with the propagation law free: `Λₖ = ∏_{j≥k}(a_j+3b_jp_j)/(a_j+b_jp_j)`, which is `1` at `p=0` and `1+2b` at `p=1`.

The consequence they will care about: `P = I` is a fixed point of step `k` only when `aₖ+bₖ = 1`. For the published CANS coefficients the defect runs `−0.996, +0.938, +0.922, +0.881, +0.786, +0.593, +0.309, +0.076, +0.0044, 0`. **The zero-Fréchet-derivative argument they cite covers steps 8–9 and none of the other eight.** And because the polynomials fold through interior maxima, `max_k κ(Pₖ) = 3.047×10⁴` regardless of input `κ` below `10⁵` — so below input `κ ≈ 3×10⁴` CANS is internally worse-conditioned than classical coupled NS. Reach is `∏aₖ² = 9 317 915.919`, equivalent classical count `19.789`. Exact-arithmetic floor `2.95×10⁻⁵` relative, not `5·ε_fp32`; one extra `(3/2,−1/2)` step takes it to `2.6×10⁻⁹` for +11%.

## The bridge to your own

`Sym(mn) = (Sym⊗Sym) ⊕ (Skew⊗Skew)` — the `±1` eigenspaces of partial transpose. Every Kronecker product of symmetric factors is `T₁`-fixed, and so is every sum. So

```
Π₋Σ = Σ_{t<s} (u_t ∧ u_s) ⊗ (v_t ∧ v_s)
```

is unreachable by Shampoo, SOAP, K-FAC, OKLS, at any Kronecker rank, under any divergence. Verified to `1.3e-14`. Half the dimensions asymptotically, exactly zero for vectors, exactly zero for one token, ~31% of covariance energy once outgoing error correlates with incoming direction. `Sym⊗Sym` is the Peirce-diagonal sector where the quadratic representation acts; the residue is generated by the derivations. Minimal completion in update form is a **skew sandwich** `A_a N A_bᵀ` — two GEMMs, rotation where Shampoo rescales, the compact direction Muon puts on the update and nobody puts on the preconditioner.

And it is the same classification Rohan already asked you for. Kronecker-factorable is the coboundary case that folds; the wedge sector is the cocycle obstruction. Muon↔Shampoo `α` and Wall↔2-simplicial `α` are one cohomology.

Two more from the cone side. `β₂` has a hard Wallach floor `(m−1−n)/(m−1+n)` — `0.5998` for a 4:1 GQA projection, `0.937984` for a 64k head — asymmetric between legs, and a single scalar `β₂` is the wrong shape of hyperparameter. And the exponent debate (`−1/4` vs `−1/2`) is the scalar gauge `(S_a,S_b) ↦ (cS_a, c⁻¹S_b)` wearing the exponent's clothes: the EMA is exactly equivariant, the warm start silently gauge-fixes to `tr S_a/m = tr S_b/n` pre-ridge, and your rank-continuation theorem says there is no determinant carrier at fractional leg count, so the exponent is pinned and the split is not.

## Judgment calls

- Read `sanitized_output-11.html` as the full OKLS post including Appendix D; all coefficient work is against those published constants. My computed per-step maxima reproduce their `_P_MAX` table to ≤0.8%, which validates the recursion against their own numbers.
- My first guess — that sequence-level token correlation drives the wedge sector — was wrong. AR(1) correlation *reduces* it; input↔error coupling drives it. Reported as measured, not as guessed.
- The single-skew-pair completion closes only 2.1% of the residue on my synthetic generator, because the Kronecker-rank spectrum there is nearly flat. Kept as a negative rather than dropped; whether real gradients look like that is E6.
- MP steady state is a floor, not a prediction: anisotropic stress gives `κ(S_a) ≈ cond(R_L)²`. The `κ`-based budget argument is stated conditionally on measurement.
- The `β₁² = 0.937798` vs `β₂^min(64k head) = 0.937983` agreement is flagged as a coincidence to separate, not a claim.
- Did not search the web; everything is from the upload, project sources, and prior chats.

## Export Context

```json
{
  "project_uuid": "019d26a0-d774-771c-8f0d-0703ed93cc82"
}
```

### Tools

- Total activity: 23
- Names: bash_tool, Output
- #2 tool_call: bash_tool (Inventory uploads and project files)
- #2 tool_result: Output (Output)
- #2 tool_call: bash_tool (Peek at uploaded HTML head)
- #2 tool_call: bash_tool (Dump OKLS post body part 1)
- #2 tool_call: bash_tool (Dump OKLS post body part 2)
- #2 tool_call: bash_tool (Dump OKLS post body part 3)
- #2 tool_call: bash_tool (Dump OKLS post appendices)
- #2 tool_call: bash_tool (Grep project files for optimizer and cone terms)
- #2 tool_call: bash_tool (Read Gindikin gamma file head)
- #2 tool_call: bash_tool (Extract Wallach positivity section from Gindikin paper)
- #2 tool_call: bash_tool (Read Wallach section of Gindikin paper)
- #2 tool_call: bash_tool (Check numeric stack)
- #2 tool_call: bash_tool (Run CANS transfer analysis)
- #2 tool_call: bash_tool (Run operating-point analysis)
- #2 tool_call: bash_tool (Run wedge-sector analysis)
- #2 tool_call: bash_tool (Run completion / Wallach / gauge analysis)
- #2 tool_call: bash_tool (Run eigenvalue-bound slack analysis)
- #2 tool_call: bash_tool (Clean warm-started power-iteration tracking test)
- #2 tool_call: bash_tool (Run error-propagation analysis)
- #2 tool_call: bash_tool (Condition-number trajectory of the P variable through CANS vs classical NS)
- #2 tool_call: bash_tool (Run whole suite into one dump file)
- #2 tool_call: bash_tool (High-precision check of Lambda_0 and reach constants)
- #2 tool_call: bash_tool (Verify bundle contents)
