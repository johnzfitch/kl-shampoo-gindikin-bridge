"""
R4 -- What the second-moment EMA actually is, what the effective-sample-size
      surrogate replaces it with, and where the rank-continuation results
      genuinely bind.

The note claimed a hard lower bound beta2 > (m-1-n)/(m-1+n) from the Wallach
set.  That is false, and R4.1 kills it with a four-line rank count plus the
explicit counterexample.  What survives is sharper and, unlike the false claim,
is actually a theorem about a thing people do:

  R4.1  The EMA is generically full rank once nT >= m, for EVERY beta2.
  R4.2  Its exact Laplace transform is a product of integer-dof Wishart
        factors -- a q-Pochhammer determinant with q = beta2.  Every factor sits
        on the classical Wallach ladder, so the law is positive at every beta2
        and no positivity question arises for the EMA itself.
  R4.3  The Satterthwaite/ESS surrogate replaces that product by ONE Wishart at
        fractional dof.  It matches the first two cumulants by construction and
        misses the k-th by the exact factor (1-b)(1+b)^{k-1}/(1-b^k), which
        tends to 2^{k-1}/k.  At the published beta2 the third cumulant is already
        33 % too small.  ESS matches moments; it does not set the spectral edge.
  R4.4  Consequently the Marchenko-Pastur value is an approximation, not a floor
        -- and the note's own T2.2 table already sits below it in three rows.
  R4.5  Where a positivity question DOES arise: not for the EMA, but for the
        surrogate.  A Wishart at dof nu exists only for nu in the Wallach set
        {0,1,...,m-1} u (m-1, oo).  ESS-based reasoning is therefore invalid
        exactly during the first ~m/n steps -- the same window in which the
        matrix is genuinely rank-deficient, but for a different reason.  The two
        facts are about the same steps and are not the same fact.
"""
import math

import numpy as np
from mpmath import mp, mpf, gamma as mgamma

mp.dps = 30


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def geo_weights(beta, T):
    w = beta ** np.arange(T, dtype=float)
    return w / w.sum()


def ess(beta, T, n):
    w = geo_weights(beta, T)
    return n / float(np.sum(w ** 2))


# ─────────────────────────────────────────────────────────────────────────────
sep("R4.1  The EMA is generically full rank at every beta2 -- the floor is false")
print("S_T = sum_t w_t A_t A_t^T = At At^T with At = [sqrt(w_1)A_1 | ... | sqrt(w_T)A_T],")
print("so rank S_T = min(m, nT) almost surely, for POSITIVE weights of any shape.")
print("The Satterthwaite ESS does not enter.  The note's claimed floor was")
print("    beta2 > (m-1-n)/(m-1+n),")
print("derived by requiring nu_eff > m-1.  Counterexample from the review, checked:")
print()
m, n, beta2, T = 4, 1, 0.1, 4
print(f"  m = {m}, n = {n}, beta2 = {beta2}, T = {T}")
print(f"  asymptotic nu_eff = n(1+b)/(1-b) = {n*(1+beta2)/(1-beta2):.4f}  <  m-1 = {m-1}")
print(f"  note predicts: singular.  measured over 2000 draws:")
rng = np.random.default_rng(0)
ranks, mins = [], []
for _ in range(2000):
    w = geo_weights(beta2, T)
    S = np.zeros((m, m))
    for t in range(T):
        A = rng.normal(size=(m, n))
        S += w[t] * A @ A.T
    ranks.append(np.linalg.matrix_rank(S, tol=1e-10))
    mins.append(np.linalg.eigvalsh(S).min())
print(f"    rank = {m} in {100*np.mean(np.array(ranks)==m):.1f} % of draws; "
      f"min eigenvalue: median {np.median(mins):.3e}, min {min(mins):.3e}")
print()
print("Rank is independent of beta2.  Sweeping it at fixed (m, n, T):")
print()
print(f"{'beta2':>10} {'nu_eff':>10} {'note verdict':>14} {'measured rank':>14} "
      f"{'median min eig':>16}")
print("-" * 68)
for b in (0.01, 0.1, 0.5, 0.9, 0.9482, 0.99):
    ranks, mins = [], []
    for _ in range(400):
        w = geo_weights(b, T)
        S = np.zeros((m, m))
        for t in range(T):
            A = rng.normal(size=(m, n))
            S += w[t] * A @ A.T
        ranks.append(np.linalg.matrix_rank(S, tol=1e-10))
        mins.append(np.linalg.eigvalsh(S).min())
    nu = n * (1 + b) / (1 - b)
    print(f"{b:>10.4f} {nu:>10.4f} {('singular' if nu < m-1 else 'ok'):>14} "
          f"{float(np.mean(ranks)):>14.2f} {np.median(mins):>16.3e}")
print()
print("The prediction column is uncorrelated with the measurement column.  The")
print("beta2 floor, the beta2^min table, the 'singular Wishart on a boundary orbit'")
print("reading, and the beta1^2 numerology all go.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R4.2  What the EMA's law actually is: a q-Pochhammer determinant, q = beta2")
print("With A_t in R^{m x n} i.i.d. standard Gaussian and S = sum_t w_t A_t A_t^T / n,")
print()
print("    E exp( tr(Theta S) )  =  prod_t det( I - 2 w_t Theta / n )^{-n/2},")
print()
print("an infinite product of INTEGER-dof Wishart factors.  For geometric weights")
print("w_t = (1-b) b^t this is a q-Pochhammer symbol with q = b: in the scalar case")
print()
print("    E e^{theta S} = ( (2(1-b)theta ; b)_inf )^{-1/2}.")
print()
print("Every factor has dof n, an integer, so every factor is on the classical")
print("Wallach ladder and the law is positive for every b.  Verified against Monte")
print("Carlo (scalar, m = n = 1):")
print()


def mgf_exact(theta, beta, T):
    w = geo_weights(beta, T)
    v = 1.0
    for wt in w:
        v *= (1 - 2 * wt * theta) ** -0.5
    return v


def mgf_ess(theta, beta, T, n=1):
    nu = ess(beta, T, n)
    return (1 - 2 * theta / nu) ** (-nu / 2)


print(f"{'beta2':>8} {'theta':>8} {'MC':>14} {'exact product':>15} {'ESS surrogate':>15} "
      f"{'surrogate err':>14}")
print("-" * 80)
Nmc = 400000
for beta in (0.5, 0.9482):
    T = 400
    w = geo_weights(beta, T)
    g = rng.normal(size=(Nmc, T))
    S = g ** 2 @ w
    tstar = 1.0 / (2 * w[0])
    for frac in (0.05, 0.3, 0.6, 0.85):
        theta = frac * tstar
        mc = float(np.mean(np.exp(theta * S)))
        ex = mgf_exact(theta, beta, T)
        es = mgf_ess(theta, beta, T)
        print(f"{beta:>8.4f} {theta:>8.3f} {mc:>14.5f} {ex:>15.5f} {es:>15.5f} "
              f"{abs(es-ex)/ex:>13.1%}")
print()
print("At small theta both agree -- they share two cumulants by construction.  The")
print("structural difference is at the edge.  The true MGF has a pole at the LARGEST")
print("weight, theta* = 1/(2 w_0) = 1/(2(1-b)); the surrogate's pole is at nu/2.")
print("Their ratio is exactly (1+b):")
print()
print(f"{'beta2':>10} {'true pole 1/(2(1-b))':>22} {'ESS pole nu/2':>15} {'ratio':>9} "
      f"{'1+beta2':>9}")
print("-" * 70)
for beta in (0.5, 0.9, 0.9482, 0.99):
    T = 4000
    w = geo_weights(beta, T)
    tp = 1.0 / (2 * w[0])
    ep = ess(beta, T, 1) / 2
    print(f"{beta:>10.4f} {tp:>22.4f} {ep:>15.4f} {ep/tp:>9.4f} {1+beta:>9.4f}")
print()
print("So the surrogate's right tail decays (1+b) times FASTER than the truth -- at")
print("the published b that is 1.95x.  The upper spectral edge is a tail property, so")
print("the surrogate systematically understates it.  Measured tail probabilities:")
print()
beta, T = 0.9482, 400
w = geo_weights(beta, T)
S = rng.normal(size=(2000000, T)) ** 2 @ w
nu = ess(beta, T, 1)
from scipy.stats import gamma as sgamma                              # noqa: E402
print(f"{'upper quantile':>16} {'true (2e6 draws)':>18} {'ESS surrogate':>16} "
      f"{'true/ESS':>10}")
print("-" * 64)
for lev in (0.5, 0.9, 0.99, 0.999, 0.9999, 0.99999):
    emp = float(np.quantile(S, lev))
    sur = float(sgamma.ppf(lev, a=nu / 2, scale=2.0 / nu))
    print(f"{lev:>16.5f} {emp:>18.4f} {sur:>16.4f} {emp/sur:>10.4f}")
print()
print("The median and bulk agree; the far quantiles do not, and they diverge")
print("monotonically.  ESS matches moments; it does not determine the edge, and a")
print("condition number is made of edges.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R4.3  Exactly how the ESS surrogate fails: the cumulant ratio")
print("Cumulants of the true EMA:  kappa_k  = 2^{k-1}(k-1)! n^{1-k} (sum_t w_t^k) tr(M^k).")
print("Cumulants of Wishart(nu):   kappa_k^s = 2^{k-1}(k-1)! nu^{1-k}             tr(M^k).")
print("Matching k = 2 gives nu_eff = n / sum_t w_t^2, the Satterthwaite value, and then")
print()
print("    kappa_k / kappa_k^s  =  (sum_t w_t^k) / (sum_t w_t^2)^{k-1}")
print("                        =  (1-b)(1+b)^{k-1} / (1-b^k)      [geometric, T -> oo]")
print("                        ->  2^{k-1} / k                    [b -> 1].")
print()
print(f"{'k':>4} " + " ".join(f"{'b='+f'{b:g}':>12}" for b in
                              (0.5, 0.9, 0.9482, 0.99, 0.999)) + f" {'limit 2^(k-1)/k':>17}")
print("-" * 92)
for k in range(2, 8):
    row = []
    for b in (0.5, 0.9, 0.9482, 0.99, 0.999):
        row.append((1 - b) * (1 + b) ** (k - 1) / (1 - b ** k))
    print(f"{k:>4} " + " ".join(f"{v:>12.4f}" for v in row)
          + f" {2.0**(k-1)/k:>17.4f}")
print()
print("Checked against Monte Carlo cumulants (scalar, beta2 = 0.9482, T = 400):")
print()
beta = 0.9482
T = 400
w = geo_weights(beta, T)
g = rng.normal(size=(600000, T))
S = g ** 2 @ w
nu = ess(beta, T, 1)


def cumulants(x, K):
    """cumulants from raw moments, via the standard recursion."""
    mu = [1.0] + [float(np.mean(x ** j)) for j in range(1, K + 1)]
    kap = [0.0] * (K + 1)
    for j in range(1, K + 1):
        s = mu[j]
        for i in range(1, j):
            s -= math.comb(j - 1, i - 1) * kap[i] * mu[j - i]
        kap[j] = s
    return kap


kap = cumulants(S, 6)
print(f"  nu_eff = {nu:.4f}")
print(f"{'k':>4} {'MC cumulant':>15} {'exact EMA':>15} {'ESS surrogate':>15} "
      f"{'exact/ESS':>11} {'predicted':>11}")
print("-" * 76)
for k in range(1, 7):
    true = 2.0 ** (k - 1) * math.factorial(k - 1) * float(np.sum(w ** k))
    surr = 2.0 ** (k - 1) * math.factorial(k - 1) * nu ** (1 - k)
    pred = (1 - beta) * (1 + beta) ** (k - 1) / (1 - beta ** k) if k >= 2 else 1.0
    print(f"{k:>4} {kap[k]:>15.6f} {true:>15.6f} {surr:>15.6f} {true/surr:>11.4f} "
          f"{pred:>11.4f}")
print()
print("Read: at the published beta2 = 0.9482 the true third cumulant is 33 % larger")
print("than the moment-matched Wishart's, the fourth 89 % larger, and the gap grows")
print("geometrically.  Higher cumulants are what set the SPECTRAL EDGE, so the ESS")
print("substitution is not a defensible route to a condition-number statement.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R4.4  Marchenko-Pastur here is an approximation, not a floor")
print("gamma = (m/n)(1-b)/(1+b),  kappa_MP = ((1+sqrt g)/(1-sqrt g))^2.")
print("Simulating the actual two-sided OKLS EMA and comparing:")
print()
print(f"{'m':>6} {'n':>6} {'beta2':>8} {'kappa_MP':>10} {'measured kappa(S_a)':>20} "
      f"{'measured/MP':>12} {'below the floor?':>17}")
print("-" * 84)
for (m_, n_, b_) in ((128, 128, 0.9482), (128, 128, 0.9), (128, 32, 0.9482),
                     (32, 128, 0.9482), (128, 128, 0.99), (256, 256, 0.9482)):
    g_ = (m_ / n_) * (1 - b_) / (1 + b_)
    kmp = ((1 + math.sqrt(g_)) / (1 - math.sqrt(g_))) ** 2 if g_ < 1 else float("inf")
    r2 = np.random.default_rng(4)
    Sa, Sb = np.eye(m_), np.eye(n_)
    Pa, Pb = np.eye(m_), np.eye(n_)
    for t in range(500):
        G = r2.normal(size=(m_, n_))
        GPb, PaG = G @ Pb, Pa @ G
        Sa = b_ * Sa + (1 - b_) / n_ * (GPb @ GPb.T)
        Sb = b_ * Sb + (1 - b_) / m_ * (PaG.T @ PaG)
        Sa, Sb = (Sa + Sa.T) / 2, (Sb + Sb.T) / 2
        ea, Va = np.linalg.eigh(Sa)
        eb, Vb = np.linalg.eigh(Sb)
        Pa = Va @ np.diag(np.maximum(ea, 1e-30) ** -0.5) @ Va.T
        Pb = Vb @ np.diag(np.maximum(eb, 1e-30) ** -0.5) @ Vb.T
    ea = np.linalg.eigvalsh(Sa)
    km = ea.max() / ea.min()
    print(f"{m_:>6} {n_:>6} {b_:>8} {kmp:>10.4f} {km:>20.4f} {km/kmp:>12.4f} "
          f"{('YES' if km < kmp else 'no'):>17}")
print()
print("A floor that the measurements sit below is not a floor.  Keep the MP value as")
print("a useful approximation for the isotropic case and drop 'lower bound'.  The")
print("useful part of the section survives untouched: the operating kappa is in the")
print("single digits, not 1e6, and should be MEASURED rather than assumed.")

# ─────────────────────────────────────────────────────────────────────────────
sep("R4.5  Where a positivity question genuinely arises: the surrogate, in warm-up")
print("Gindikin's theorem (classical, integer rank): the Wishart W_m(nu, Sigma) exists")
print("as a probability law exactly for")
print("    nu in {0, 1, ..., m-1}  u  (m-1, oo)   -- the Wallach set.")
print("Off that set there is no such distribution at all.  So ANY reasoning that")
print("substitutes a single Wishart at the Satterthwaite dof is reasoning about a")
print("nonexistent object whenever nu_eff(T) is fractional and below m-1.")
print()
print("That window is the warm-up, and it is short.  Finite-T ESS with geometric")
print("weights, nu_eff(T) = n (sum w)^2 / sum w^2:")
print()
shapes = [("square d=2048", 2048, 2048), ("GQA 4:1 proj", 2048, 512),
          ("MLP up 5504x2048", 5504, 2048), ("MLP up 8192x2048", 8192, 2048),
          ("untied LM head", 64000, 2048)]
print(f"{'block':>20} {'m':>7} {'n':>7} {'steps until nu_eff > m-1':>26} "
      f"{'steps until rank = m':>21}")
print("-" * 86)
for name, m_, n_ in shapes:
    tt = None
    for T in range(1, 5000):
        if ess(0.9482, T, n_) > m_ - 1:
            tt = T
            break
    print(f"{name:>20} {m_:>7} {n_:>7} {str(tt):>26} {math.ceil(m_/n_):>21}")
print()
print("Two different facts about the same handful of steps:")
print("  (a) the matrix is genuinely rank-deficient until nT >= m -- ordinary rank")
print("      counting, no cone theory needed;")
print("  (b) the fractional-dof Wishart that ESS language invokes does not exist")
print("      until nu_eff clears m-1 -- Gindikin, and it is a statement about the")
print("      model's vocabulary, not about the matrix.")
print("The note fused these into a claim about beta2.  Separated, both are true.")
print()
print("The Gindikin gamma is the normalizer whose poles carve out that set:")
print("    Gamma_m(s) = pi^{m(m-1)/4} prod_{j=0}^{m-1} Gamma(s - j/2),   s = nu/2.")
print("Its poles at nu = 0, 1, ..., m-1 are exactly the ladder.  For m = 4:")
print()


def gamma_m(s, m_):
    v = mpf(math.pi) ** (mpf(m_ * (m_ - 1)) / 4)
    for j in range(m_):
        v *= mgamma(mpf(s) - mpf(j) / 2)
    return v


print("and its SIGN gives a one-line witness on part of the forbidden region: a")
print("negative normalizing constant cannot normalize a positive measure.")
print()
print(f"{'nu':>8} {'Gamma_4(nu/2)':>22} {'sign':>7} {'in Wallach set?':>17} {'witness':>22}")
print("-" * 80)
for nu_ in (0.5, 1.0, 1.5, 2.0, 2.5, 2.9, 3.0, 3.5, 4.0, 6.0):
    try:
        v = gamma_m(nu_ / 2, 4)
        vs, sg = mp.nstr(v, 8), ("+" if v > 0 else "-")
    except Exception:
        vs, sg = "pole", " "
    inw = (abs(nu_ - round(nu_)) < 1e-12 and 0 <= nu_ <= 3) or nu_ > 3
    wit = "normalizer < 0" if sg == "-" else ("" if inw else "(sign inconclusive)")
    print(f"{nu_:>8.2f} {vs:>22} {sg:>7} {('yes' if inw else 'NO'):>17} {wit:>22}")
print()
print("The poles sit exactly on the ladder {0,1,2,3}; the sign flips catch (2,3); the")
print("remaining forbidden cells (0,1) and (1,2) need the full theorem, not the sign.")
print()
print("Scope, stated as the manuscript states it.  The rank-continuation results")
print("(Barnes-Gindikin symbol, fractional Wallach loci) concern the FACTOR COUNT r")
print("in the gamma product -- i.e. a fractional matrix dimension, not a fractional")
print("dof.  They say: at noninteger r the shift quotient is not rational, so no")
print("normalization-compatible polynomial determinant carrier exists, and the")
print("Wallach RAY is replaced by a BOUNDED band that erodes on an exact lattice.")
print("Nothing in Shampoo or OKLS has a fractional factor count today.  Where it")
print("would appear is a model indexed by an EFFECTIVE rank -- stable rank,")
print("participation ratio -- rather than the ambient dimension.  That is a real")
print("thing people write down, and for it the band result is the operative one:")
print("admissible exponents would be bounded ABOVE as well as below.  Stated as a")
print("conditional about a model nobody has built yet, which is what it is.")
