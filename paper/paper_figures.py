"""Figures for the paper.  Data recomputed here so the figures cannot drift
from the text; the same quantities appear in r1/r1b/r3/r4.

    python paper_figures.py [certificate] [cumulants] [parity]      (default: all)

Only `certificate` needs torch, CUDA and Tilde's kernel under vendor/."""
import math
import os
import sys

import numpy as np
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = next((p for p in (os.path.join(ROOT, "etch-and-sketch"),
                        os.path.join(os.path.dirname(ROOT), "tex", "etch-and-sketch"))
            if os.path.isdir(p)), os.path.join(ROOT, "etch-and-sketch"))
WANT = sys.argv[1:] or ["certificate", "cumulants", "parity"]
sys.path.insert(0, os.path.join(KIT, "python"))
sys.path.insert(0, os.path.join(ROOT, "vendor", "online-kl-shampoo-release"))
from es_figure import es_style, es_save                                # noqa: E402

es_style()

if "certificate" in WANT:
    import torch                                                        # noqa: E402
    from okls.scaled_cans_coupled_ns import (                           # noqa: E402
        scaled_cans_coupled_ns, _estimate_max_eigenvalue, CANS_COEFFS,
    )

OUT = os.path.join(HERE, "figs")
os.makedirs(OUT, exist_ok=True)


def logop(M):
    if not np.all(np.isfinite(M)):
        return np.nan
    try:
        e = np.linalg.eigvalsh((M + M.T) / 2)
    except np.linalg.LinAlgError:
        return np.nan
    return np.nan if e.min() <= 0 else float(np.max(np.abs(np.log(e))))


def spd(rng, d, kappa):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    lam = np.logspace(-math.log10(kappa), 0, d) if kappa > 1 else np.ones(d)
    S = Q @ np.diag(lam) @ Q.T
    return (S + S.T) / 2


def exact_cans(S, L, coeffs):
    d = S.shape[0]
    Y, Z = S / L, np.eye(d)
    for (a, b) in coeffs:
        P = Z @ Y
        Q = a * np.eye(d) + b * P
        Y, Z = Y @ Q, Q @ Z
    return Z / math.sqrt(L)


def cans_torch(S, dt, coeffs):
    B, d, _ = S.shape
    L = _estimate_max_eigenvalue(S) * 1.01
    Y = S / L.view(B, 1, 1)
    Z = torch.eye(d, device=S.device).unsqueeze(0).repeat(B, 1, 1)
    I = torch.eye(d, device=S.device).unsqueeze(0)
    for (a, b) in coeffs:
        Zc, Yc = Z.to(dt), Y.to(dt)
        P = torch.baddbmm(Zc, Zc, Yc, beta=0.0, alpha=1.0).float()
        Qc = (a * I + b * P).to(dt)
        Y = torch.baddbmm(Y, Y.to(dt), Qc, torch.float32, beta=0.0, alpha=1.0)
        Z = torch.baddbmm(Z, Qc, Z.to(dt), torch.float32, beta=0.0, alpha=1.0)
    W = Z / torch.sqrt(L).view(B, 1, 1)
    return (W + W.mT) / 2


# ── FIG 1: what the certificate reads, exact vs FP32 vs the shipped FP16 kernel ──
def certificate():
    print("fig 1 ...")
    d = 256
    kap = np.logspace(0, 6, 13)
    ex, f32, f16, shipped = [], [], [], []
    for i, k in enumerate(kap):
        S = spd(np.random.default_rng(100 + i), d, max(k, 1.0))
        S = S / np.linalg.eigvalsh(S).max()
        St = torch.from_numpy(S).float().cuda().unsqueeze(0)
        Lk = float(_estimate_max_eigenvalue(torch.from_numpy(S).float().unsqueeze(0))[0]) * 1.01
        W = exact_cans(S, Lk, CANS_COEFFS)
        ex.append(logop(W @ S @ W))
        for dt, acc in ((torch.float32, f32), (torch.float16, f16)):
            Wt = cans_torch(St, dt, CANS_COEFFS)[0].double().cpu().numpy()
            acc.append(logop(Wt @ S @ Wt))
        Wk = scaled_cans_coupled_ns(St)[0].double().cpu().numpy()
        shipped.append(logop(Wk @ S @ Wk))

    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.loglog(kap, ex, "o-", label="exact arithmetic (float64)", ms=4)
    ax.loglog(kap, f32, "s-", label="FP32 GEMMs", ms=4)
    ax.loglog(kap, shipped, "^-", label="shipped FP16 kernel", ms=5)
    ax.axhline(5.894e-5, ls=":", lw=1.0, color="0.45")
    ax.text(6.0, 1.3e-5, "schedule's own accuracy floor,  $5.89\\times10^{-5}$",
            fontsize=7.5, color="0.35")
    ax.axvspan(1.5, 4.0, alpha=0.10, color="0.5", lw=0)
    ax.text(2.4, 8e-8, "operating\nrange", fontsize=7.5, color="0.35", ha="center")
    ax.set_xlabel(r"condition number of the input, $\kappa(S)$")
    ax.set_ylabel(r"backward error $\;\|\log(WSW)\|_{\mathrm{op}}$")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_ylim(1e-8, 1e2)
    es_save(fig, os.path.join(OUT, "fig-certificate.pdf"))
    plt.close(fig)


# ── FIG 2: how far the ESS surrogate misses the higher cumulants ──
def cumulants():
    print("fig 2 ...")
    ks = np.arange(2, 9)
    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    for b, lab in ((0.5, r"$\beta_2 = 0.5$"),
                   (0.9482, r"$\beta_2 = 0.9482$  (published)")):
        r = [(1 - b) * (1 + b) ** (k - 1) / (1 - b ** k) for k in ks]
        ax.semilogy(ks, r, "o-", ms=4, label=lab)
    ax.semilogy(ks, [2.0 ** (k - 1) / k for k in ks], "k--", lw=1.1,
                label=r"limit $2^{k-1}/k$  ($\beta_2 \to 1$)")
    ax.axhline(1.0, ls=":", lw=1.0, color="0.45")
    ax.text(6.4, 1.06, "matched by construction", fontsize=7.5, color="0.35")
    ax.set_xlabel("cumulant order $k$")
    ax.set_ylabel("true EMA cumulant / ESS-Wishart cumulant")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    es_save(fig, os.path.join(OUT, "fig-cumulants.pdf"))
    plt.close(fig)


# ── FIG 3: the parity ceiling ──
def parity():
    print("fig 3 ...")


    def T1(Sig, m, n):
        return Sig.reshape(m, n, m, n).transpose(2, 1, 0, 3).reshape(m * n, m * n)


    def oddfrac(Sig, m, n):
        K = (Sig - T1(Sig, m, n)) / 2
        return np.linalg.norm(K) ** 2 / np.linalg.norm(Sig) ** 2


    m_, n_, N = 12, 10, 30000
    cs = [0.0, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.99]
    fr = []
    for c in cs:
        r = np.random.default_rng(int(1000 * c) + 7)
        Sg = np.zeros((m_ * n_, m_ * n_))
        M = np.zeros((m_, n_))
        M[:min(m_, n_), :min(m_, n_)] = np.eye(min(m_, n_))
        for _ in range(N):
            V = r.normal(size=(8, n_))
            U = c * (V @ M.T) + math.sqrt(max(1e-12, 1 - c * c)) * r.normal(size=(8, m_))
            v = (U.T @ V).ravel()
            Sg += np.outer(v, v)
        fr.append(oddfrac(Sg / N, m_, n_))

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 3.0))
    sizes = np.array([1, 2, 4, 8, 16, 64, 256, 1024, 2048])
    a1.semilogx(sizes, [(s - 1) * (s - 1) / (2 * (s * s + 1)) for s in sizes], "o-", ms=4)
    a1.axhline(0.5, ls="--", lw=1.0, color="0.45")
    a1.text(2.2, 0.455, "$1/2$", fontsize=8, color="0.35")
    a1.set_xlabel("square block size $m = n$")
    a1.set_ylabel("blind fraction of dimensions")
    a1.set_ylim(-0.03, 0.56)
    a1.annotate("vectors: exactly 0", xy=(1, 0), xytext=(3.0, 0.10), fontsize=7.5,
                color="0.35", arrowprops=dict(arrowstyle="-", lw=0.7, color="0.55"))

    cc = np.linspace(0.05, 1.0, 200)
    a2.plot(cc, 441 * cc**4 / (24 + 28 * cc**2 + 1336 * cc**4), "-", lw=1.2, color="C0",
            label="population")
    a2.plot(cs[1:], fr[1:], "o", ms=4, color="C0", label="30,000 draws")
    a2.plot(cs[:1], fr[:1], "o", ms=5, mfc="white", color="C0", clip_on=False)
    a2.annotate("$c=0$: exactly 0;\nnoise only", xy=(cs[0], fr[0]), xytext=(0.17, 2.2e-3),
                fontsize=7.5, color="0.35", va="center",
                arrowprops=dict(arrowstyle="-", lw=0.7, color="0.55"))
    a2.set_yscale("log")
    a2.set_ylim(8e-4, 0.6)
    a2.legend(frameon=False, fontsize=8, loc="lower right")
    a2.set_xlabel("input$\\,\\leftrightarrow\\,$error coupling $c$")
    a2.set_ylabel(r"$\|\Pi_-\Sigma\|_F^2 / \|\Sigma\|_F^2$")
    fig.tight_layout()
    es_save(fig, os.path.join(OUT, "fig-parity.pdf"))
    plt.close(fig)


for name in WANT:
    {"certificate": certificate, "cumulants": cumulants, "parity": parity}[name]()
print("wrote:", os.listdir(OUT))
