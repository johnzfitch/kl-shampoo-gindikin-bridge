#!/usr/bin/env python3
"""Verify every item in edits.txt landed in the revised source.

MUST_BE_GONE : substrings from the defective PDF that must no longer occur.
MUST_APPEAR  : substrings the reviewer specified that must now occur.
Whitespace is normalised before matching, so line breaks are irrelevant.
"""
import re, sys

src = open('/home/claude/out/gindikin-rank.tex').read()
old = open('/home/claude/work/gindikin-rank.tex').read()
flat = re.sub(r'\s+', ' ', src)
flat_old = re.sub(r'\s+', ' ', old)


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


MUST_BE_GONE = [
    ("1  false gamma ratios", r"the same factor is $(z-1)(z-2)$, $(z-1)$ and $1$ respectively"),
    ("1  O(e^{-a/2}) on full slit sector", r"$O(e^{-a/2})$ for $\lvert\arg a\rvert\le\pi-\delta$"),
    ("1  'same sector' completion", r"introduces only exponentially small errors in the same sector"),
    ("1  'equivalently' t^2K(t) gesture", r"equivalently, applied to the function $t^{2}K(t)$"),
    ("2  'any function' hypothesis", r"Let $\varphi$ be any function of one complex variable"),
    ("2  old (iii) iff h-periodic only", r"same unit-step quotient in $r$ if and only if $\varphi(s+h)=\varphi(s)$"),
    ("2  'If $\\varphi$ is continuous'", r"If $\varphi$ is continuous, (ii) and (iii) together force"),
    ("4  un-normal-ordered converse", r"every term containing $\partial_y$ annihilates $f^{\sigma+1}$"),
    ("5  W_N undefined at first use", None),  # positive check only
    ("5  length ideal off by one", r"familiar length ideal $\lambda_{\lceil r\rceil}\ge1$"),
    ("5  unqualified protecting ideal", r"so a protecting ideal exists precisely when"),
    ("5  h != 0 in Thm 5.1", r"Fix $h\ne 0$."),
    ("5  'shift quotient exists only at the integers'", r"its shift quotient exists only at the integers"),
    ("5  irrational-h overclaim", r"the family collapses and the algebraic identities determine"),
    ("5  abstract 'Gindikin gamma of the corresponding rank'", r"specializes exactly to the Gindikin gamma of the corresponding rank"),
    ("6  integer rank as test report", r"at every cutoff tested $(N=4,5,6)$"),
    ("7  abstract complex-r product", r"\prod_{j=0}^{r-1}\Gamma(s-jh)$"),
    ("7  'which of its structure survives'", r"which of its structure survives"),
    ("7  'quotient quotient'", r"rank-shift quotient quotient"),
    ("7  broken (44)/(44)/(42)", r"is a direct comparison of \eqref{eq:master-factors} and \eqref{eq:master-factors}"),
    ("7  stale one-cell erosion sentence", r"Erosion of the band is caused by a single family of partitions"),
    ("7  'does not reach directly:,'", r"does not reach directly:,"),
    ("7  Prop 7.4 envelope claim", r"the rank dependence is carried entirely by the envelope"),
    ("7  'separating example separates'", r"The separating example separates structural rank"),
    ("7  'verified symbolically'", r"verified symbolically"),
    ("7  'verified through $N=12$'", r"verified through $N=12$"),
    ("7  'the last sentence states'", r"The last sentence states what the sweep is"),
    ("7  'independently reproduced'", r"computed here and independently reproduced"),
    ("7  'all that survives in general'", r"is all that survives in general"),
    ("F2 label with literal space", r"\label{eq:b-is-shift quotient}"),
    ("F1 orphaned 'The second is that'", None),
]

MUST_APPEAR = [
    ("1  right half-sector restriction stated", r"the estimates of this paragraph are asserted for"),
    ("1  exponential bound in |a|", r"O_{\varepsilon,\mathcal{K}}\bigl(e^{-c_\varepsilon\lvert a\rvert/2}\bigr)"),
    ("1  remainder locally uniform in z", r"O_{\mathcal{K},h,\varepsilon,M}\bigl(\lvert a\rvert^{-M-1}\bigr)"),
    ("1  Cauchy estimate on dz E_M(0,a)", r"\partial_zE_M(0,a)=O_{h,\varepsilon,M}\bigl(\lvert a\rvert^{-M-1}\bigr)"),
    ("1  correct Gamma(z-2)/Gamma(z)", r"\frac{\Gamma(z-2)}{\Gamma(z)}=\frac{1}{(z-1)(z-2)}"),
    ("1  correct Gamma(z-1)/Gamma(z)", r"\frac{\Gamma(z-1)}{\Gamma(z)}=\frac{1}{z-1}"),
    ("1  correct Gamma(z)/Gamma(z)", r"\frac{\Gamma(z)}{\Gamma(z)}=1"),
    ("1  Ruijsenaars notation map", r"The present case is $N=2$ with $a_1=1$, $a_2=h$, so that $f(t)=t^{2}K(t)$"),
    ("1  Ruijsenaars source-notation cited", r"Ruijsenaars writes $\zeta_N(s,w\mid a_1,\dots,a_N)$"),
    ("1  truncation index shift", r"$M'=M+2$"),
    ("1  remainder order matches source", r"O\bigl(\lvert a\rvert^{\,N-M'-1}\bigr)=O\bigl(\lvert a\rvert^{-M-1}\bigr)"),
    ("1  Psi_N identified with F_h", r"his $\Psi_N(w)=\partial_s\zeta_N(s,w)|_{s=0}$ \cite[(3.12)]{Ruij} is our"),
    ("1  cited theorem retained", r"\cite[Prop.~2.3 and (3.13)--(3.15)]{Ruij}"),
    ("2  phi entire", r"Let $\varphi$ be entire"),
    ("2  lifted increment clause", r"the lifted $r\mapsto r+1$ increment of $\log\widetilde{\Gc}_h$"),
    ("2  exponentiated criterion", r"\varphi(s)-\varphi(s-h)\;=\;2\pi ik"),
    ("2  characters from k != 0", r"the nonzero values of $k$ give the characters"),
    ("2  proof of exponentiated case", r"an entire function with values in a discrete set is constant"),
    ("4  normal order sentence", r"Write $Q$ in \emph{normal order}, with all coefficient polynomials to the left"),
    ("4  partial_y y = y partial_y + 1 caveat", r"$\partial_yy=y\partial_y+1$"),
    ("4  sextonion pinpoint in statement", r"nilpotent radical \cite[Def.~3.1]{Westbury}, \cite[\S3--\S4]{LM}"),
    ("4  structural input pinpointed in proof", r"The structural input is the sextonion presentation of \cite[Def.~3.1]{Westbury}"),
    ("4  norm from Westbury Def 3.1", r"the norm is $n(q+\eta)=\det q$, so $N$ is precisely the radical of the polar form"),
    ("4  trace from the conjugation", r"the conjugation is $\overline{q+\eta}=\bar q-\eta$, so the trace $t(x)=x+\bar x$ kills $N$"),
    ("4  H_3 splitting marked as derived", r"is the consequence of these facts derived below"),
    ("4  Landsberg-Manivel bib entry", r"\bibitem{LM} J.~M.~Landsberg, L.~Manivel"),
    ("4  Westbury bib entry", r"\bibitem{Westbury} B.~W.~Westbury"),
    ("5  W_N defined", r"\mathcal{W}_N(r,d) =\bigl\{\,s\in\Rr:\pi_\lambda(s)\ge0\ \text{ for every }|\lambda|\le N\,\bigr\}"),
    ("5  W_infinity defined", r"\mathcal{W}_\infty(r,d)=\bigcap_{N\ge0}\mathcal{W}_N(r,d)"),
    ("5  corrected length ideal", r"familiar length ideal $\lambda_{\lceil r\rceil+1}\ge1$, equivalently $\ell(\lambda)>\lceil r\rceil$"),
    ("5  corrected ideal cell", r"the cell is $(\lceil r\rceil+1,1)$"),
    ("5  first-subdiagonal qualification", r"so a first-subdiagonal protecting ideal exists precisely when"),
    ("5  Thm 5.1 domain h>0", r"Fix $h>0$. The shift quotient"),
    ("5  corrected termination sentence", r"the shift quotient is rational only at integral rank and polynomial only at nonnegative integral rank"),
    ("5  corrected irrational-h claim", r"the periodic coboundary ambiguity disappears for a fixed logarithmic lift, although the function-level characters $e^{2\pi ikr}$ remain"),
    ("5  abstract geometric qualification", r"whenever $(N,2h)$ is realized by a symmetric cone, this is its Gindikin gamma function"),
    ("6  integer-rank theorem", r"\begin{theorem}{Integer rank recovers the classical Wallach set}{intrank}"),
    ("6  closed-form locus", r"\bigl\{\,jD:0\le j<R-1\,\bigr\}\;\cup\;\bigl[(R-1)D,\;\infty\bigr)"),
    ("6  ladder-point column argument", r"the cell $(j+1,1)$ contributes $jD-jD=0$"),
    ("6  gap witness column", r"take the column $\lambda=(1^{\,j+2})$"),
    ("6  s<0 excluded by (1)", r"the partition $(1)$ has positive rank factor $RD$ and negative spectral factor $s$"),
    ("7  abstract N-indexed product", r"(2\pi)^{h\binom{N}{2}}\prod_{j=0}^{N-1}\Gamma(s-jh)$"),
    ("7  abstract r as continuation parameter", r"replaced by a complex continuation parameter $r$"),
    ("7  abstract cutoff qualification", r"at every partition cutoff exceeding $\lceil r\rceil$"),
    ("7  abstract open all-cutoff case", r"the all-cutoff locus at general nonintegral defect is left open"),
    ("7  'which parts ... survive'", r"determine which parts of its structure survive"),
    ("7  repaired master-factors sentence", r"The two identities in \eqref{eq:master-factors} follow by comparing each cell with \eqref{eq:pivot}"),
    ("7  clean colon", r"does not reach directly: for $r>0$ noninteger"),
    ("7  shared envelope", r"the two profiles share the common envelope"),
    ("7  reworded separating example", r"The carrier therefore separates structural rank from formal rank"),
    ("7  balanced point scoped", r"is the only point guaranteed by the general argument"),
    ("F1 orphan repaired: first member supplied", r"The first is the arithmetic one just recorded"),
    ("F1 orphan repaired: second retained", r"The second is that \Cref{prop:coboundary} is a statement about $\log\Gc_h$"),
    ("F1 character cross-referenced, not repeated", r"$\varphi(s)=2\pi i k s/h$ of \Cref{prop:coboundary}(iii)"),
    ("F2 label repaired", r"\label{eq:b-is-shift}"),
]

fails = []
print("=" * 78)
print("A. DEFECTS THAT MUST BE GONE")
print("=" * 78)
for tag, pat in MUST_BE_GONE:
    if pat is None:
        continue
    p = norm(pat)
    was = p in flat_old
    now = p in flat
    status = "OK " if not now else "FAIL"
    if now:
        fails.append(("still present", tag))
    print(f"[{status}] {tag:<50} (was in original: {was})")

print()
print("=" * 78)
print("B. REPAIRS THAT MUST BE PRESENT")
print("=" * 78)
for tag, pat in MUST_APPEAR:
    p = norm(pat)
    now = p in flat
    status = "OK " if now else "FAIL"
    if not now:
        fails.append(("missing", tag))
    print(f"[{status}] {tag}")

print()
print("=" * 78)
if fails:
    print(f"{len(fails)} FAILURES:")
    for kind, tag in fails:
        print(f"  {kind}: {tag}")
    sys.exit(1)
print("ALL CHECKS PASSED")
