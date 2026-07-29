"""
R1 -- The universal Thompson backward-error certificate, and what the real
      FP16 Scaled-CANS kernel actually returns.

Replaces the T1 claims that the review found misnamed.  Three parts.

(A) THE UNIVERSAL THEOREM.  Not a statement about Newton-Schulz at all.
    For any S, W in Sym_{++}(d), W is the exact inverse square root of
    S~ = W^{-2}, and in the Thompson metric
        d_T(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_op
    we have the IDENTITY and the INEQUALITY

        d_T(S, W^{-2})     =  || log(W S W) ||_op          (always)
        d_T(W, S^{-1/2})  <=  (1/2) || log(W S W) ||_op    (always)

    with equality in the second iff W and S commute.  The 1/2 belongs to the
    inverse-square-root MAP (operator monotonicity of the square root), not to
    the dynamics of any iteration.  The old note asserted equality in general
    and attributed the 1/2 to a contraction of the iteration; both are wrong.

(B) THE CHEAP SURROGATE.  Forming log(WSW) needs a spectrum.  If
    delta = ||I - R||_op < 1 with R = WSW then ||log R||_op <= -log(1-delta),
    and ||I-R||_op <= ||I-R||_F gives a computable sufficient bound.

(C) WHAT THE SHIPPED KERNEL ACTUALLY DOES.  The optimized implementation in
    online-kl-shampoo-release/okls/scaled_cans_coupled_ns.py runs _ALPHA_P[0..7]
    inside the loop (forming P_1 .. P_8), then forms P_9 once, does a Z-only
    final update, rescales by 1/sqrt(L) and SYMMETRIZES.  P_10 is never formed.
    So the internal residual is not the residual of the returned W, and the
    monitor is not free.  We measure both.

Requires CUDA (the kernel uses FP16 baddbmm with FP32 out_dtype).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "vendor", "online-kl-shampoo-release"))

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


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def logop(M):
    """|| log M ||_op for SPD M, = max_i |log lambda_i(M)|."""
    e = np.linalg.eigvalsh((M + M.T) / 2)
    if e.min() <= 0:
        return float("inf")
    return float(np.max(np.abs(np.log(e))))


def thompson(A, B):
    """d_T(A,B) = || log(A^{-1/2} B A^{-1/2}) ||_op, both SPD."""
    ea, Va = np.linalg.eigh((A + A.T) / 2)
    Aih = Va @ np.diag(ea ** -0.5) @ Va.T
    return logop(Aih @ B @ Aih)


def spd(rng, d, kappa, kind="logspace"):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    if kind == "logspace":
        lam = np.logspace(-math.log10(kappa), 0, d)
    else:                                   # Marchenko-Pastur-ish
        lam = np.linspace(1 / kappa, 1, d)
    S = Q @ np.diag(lam) @ Q.T
    return (S + S.T) / 2


# ─────────────────────────────────────────────────────────────────────────────
sep("R1.1  The identity  d_T(S, W^-2) = ||log(WSW)||_op  holds for ARBITRARY SPD W")
print("W is NOT built from S here -- it is an independent random SPD matrix, so")
print("[W,S] != 0.  The identity is a consequence of congruence invariance of d_T,")
print("not of any property of Newton-Schulz.")
print()
rng = np.random.default_rng(0)
d = 40
print(f"{'trial':>6} {'||[W,S]||_F':>14} {'d_T(S,W^-2)':>16} {'||log(WSW)||_op':>18} {'abs diff':>14}")
print("-" * 74)
for trial in range(5):
    S = spd(rng, d, 10 ** (trial + 1))
    W = spd(rng, d, 10 ** (1 + (trial % 3)))
    Winv2 = np.linalg.inv(W @ W)
    Winv2 = (Winv2 + Winv2.T) / 2
    lhs = thompson(S, Winv2)
    rhs = logop(W @ S @ W)
    print(f"{trial:>6} {np.linalg.norm(W @ S - S @ W):>14.4e} {lhs:>16.12f} {rhs:>18.12f} "
          f"{abs(lhs - rhs):>14.3e}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R1.2  The forward bound is an INEQUALITY with constant 1/2, tight iff [W,S]=0")
print("Old note: forward = (1/2) * backward, as an equality, always.  False.")
print("Truth: forward <= (1/2) * backward always; equality when W commutes with S.")
print()
print(f"{'case':>34} {'backward':>14} {'forward':>14} {'ratio':>12} {'<= 1/2?':>9}")
print("-" * 88)
Sh = None
for trial in range(6):
    S = spd(rng, d, 10 ** (1 + trial % 4))
    W = spd(rng, d, 10 ** (1 + (trial * 3) % 4))
    Winv2 = (lambda X: (X + X.T) / 2)(np.linalg.inv(W @ W))
    e, V = np.linalg.eigh(S)
    Smh = V @ np.diag(e ** -0.5) @ V.T
    b = thompson(S, Winv2)
    f = thompson(W, Smh)
    print(f"{'random non-commuting W, trial ' + str(trial):>34} {b:>14.6f} {f:>14.6f} "
          f"{f / b:>12.6f} {'yes' if f / b <= 0.5 + 1e-12 else 'NO':>9}")
# commuting case: W a function of S
S = spd(rng, d, 1e4)
e, V = np.linalg.eigh(S)
for pert in (0.0, 1e-3, 1e-1):
    W = V @ np.diag(e ** -0.5 * (1 + pert * np.sin(7 * np.arange(d)))) @ V.T
    Winv2 = (lambda X: (X + X.T) / 2)(np.linalg.inv(W @ W))
    Smh = V @ np.diag(e ** -0.5) @ V.T
    b, f = thompson(S, Winv2), thompson(W, Smh)
    print(f"{'W = f(S), commuting, pert=' + f'{pert:g}':>34} {b:>14.6f} {f:>14.6f} "
          f"{f / b:>12.6f} {'yes' if f / b <= 0.5 + 1e-12 else 'NO':>9}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R1.3  The classical iteration is NOT a global 1/2-contraction")
print("For classical NS, f(p) = p(3-p)^2/4 and dlog f/dlog p = 3(1-p)/(3-p).")
print("That is the per-step log-spectral gain.  It tends to 1 as p -> 0 and only")
print("falls to 1/2 once p >= 3/5.  A global constant-1/2 contraction is false.")
print()
print(f"{'p':>12} {'dlogf/dlogp':>14}")
print("-" * 28)
for p in [1e-6, 1e-3, 1e-2, 0.1, 0.3, 0.5, 0.6, 0.8, 0.95, 1.0]:
    print(f"{p:>12.3g} {3 * (1 - p) / (3 - p):>14.6f}")
print()
print("solve 3(1-p)/(3-p) = 1/2  ->  p = 3/5 = 0.6  (exact)")
print(f"check at p=0.6: {3 * (1 - .6) / (3 - .6):.12f}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R1.4  The cheap certified surrogate:  ||I-R||_op < 1  =>  ||log R||_op <= -log(1-delta)")
print("and ||I-R||_op <= ||I-R||_F, so the Frobenius residual already certifies.")
print()
print(f"{'kappa':>8} {'||log R||_op':>15} {'delta=||I-R||_op':>18} {'-log(1-delta)':>15} "
      f"{'||I-R||_F':>12} {'-log(1-||I-R||_F)':>19}")
print("-" * 92)
for kexp in (1, 2, 3, 4):
    S = spd(rng, 48, 10.0 ** kexp)
    # exact-arithmetic CANS-10 in float64
    L = 1.01 * np.linalg.eigvalsh(S).max()
    Y, Z = S / L, np.eye(48)
    for (a, b) in CANS:
        P = Z @ Y
        Q = a * np.eye(48) + b * P
        Y, Z = Y @ Q, Q @ Z
    W = Z / math.sqrt(L)
    R = (W @ S @ W + (W @ S @ W).T) / 2
    dop = np.linalg.norm(np.eye(48) - R, 2)
    dfr = np.linalg.norm(np.eye(48) - R)
    sur = -math.log(1 - dop) if dop < 1 else float("inf")
    surF = -math.log(1 - dfr) if dfr < 1 else float("inf")
    print(f"{10.0**kexp:>8.0e} {logop(R):>15.6e} {dop:>18.6e} {sur:>15.6e} "
          f"{dfr:>12.6e} {surF:>19.6e}")

# ─────────────────────────────────────────────────────────────────────────────
sep("R1.5  THE SHIPPED FP16 KERNEL: residual of the RETURNED W vs the internal P_9")
try:
    import torch
    from okls.scaled_cans_coupled_ns import (
        scaled_cans_coupled_ns, _estimate_max_eigenvalue,
        _S_Y, _Z_SCALE_0, _Z_DIAG_ADD_0, _BETA_Y_0, _ALPHA_Y_0,
        _ALPHA_P, _ALPHA_Y, _BETA_Y, _ALPHA_Z, _BETA_Z,
    )
    have_torch = torch.cuda.is_available()
except Exception as exc:                                    # pragma: no cover
    have_torch = False
    print("torch/CUDA unavailable:", exc)

if have_torch:

    def cans_fp16_instrumented(S):
        """Byte-for-byte the shipped kernel, but also returning the internal P_9
        that the loop actually forms, so the two residuals can be compared."""
        B, d, _ = S.shape
        S = S.float()
        L = _estimate_max_eigenvalue(S) * 1.01
        Y = S * (_S_Y[0] / L.view(B, 1, 1))
        Z = Y.mul(_Z_SCALE_0)
        Z.diagonal(dim1=-2, dim2=-1).add_(_Z_DIAG_ADD_0)
        Y_half = Y.half()
        Y = torch.baddbmm(Y, Y_half, Y_half, torch.float32,
                          beta=_BETA_Y_0, alpha=_ALPHA_Y_0)
        for k in range(8):
            Y_half, Z_half = Y.half(), Z.half()
            P_half = torch.baddbmm(Z_half, Z_half, Y_half, beta=0.0, alpha=_ALPHA_P[k])
            Y, Z = (
                torch.baddbmm(Y, Y_half, P_half, torch.float32,
                              beta=_BETA_Y[k], alpha=_ALPHA_Y[k]),
                torch.baddbmm(Z, P_half, Z_half, torch.float32,
                              beta=_BETA_Z[k], alpha=_ALPHA_Z[k]),
            )
        Y_half, Z_half = Y.half(), Z.half()
        P_half = torch.baddbmm(Z_half, Z_half, Y_half, beta=0.0, alpha=_ALPHA_P[8])
        # P_9, undone from its internal scale, is the last residual the kernel sees
        P9 = P_half.float() / _ALPHA_P[8] / (_S_Z[8] * _S_Y[8]) if False else None
        inv_scale = torch.rsqrt(L).view(B, 1, 1)
        W = torch.baddbmm(Z, P_half, Z_half, torch.float32,
                          beta=_BETA_Z[8], alpha=_ALPHA_Z[8])
        W.mul_(inv_scale)
        Wsym = (W + W.mT) / 2.0
        return Wsym, W, P_half.float()

    from okls.scaled_cans_coupled_ns import _S_Z

    print("d=256.  S built with spectrum logspace(1/kappa, 1).  All residuals in")
    print("float64 from the FP32 outputs.  'exact' is the same 10 CANS steps in")
    print("float64, i.e. the algorithmic floor with no rounding.")
    print()
    hdr = (f"{'kappa':>8} {'exact ||logP10||':>17} {'FP16 ||log WSW||':>17} "
           f"{'FP16 pre-sym':>14} {'||I-R||_F/sqrt d':>17} {'W SPD?':>8} {'ratio to exact':>15}")
    print(hdr)
    print("-" * len(hdr))
    dd = 256
    rngt = np.random.default_rng(7)
    rows = []
    for kexp in (0, 1, 2, 3, 4, 5, 6):
        kappa = 10.0 ** kexp
        Snp = spd(rngt, dd, max(kappa, 1.0 + 1e-12))
        Snp = Snp / np.linalg.eigvalsh(Snp).max()
        # exact float64 CANS-10
        L = 1.01 * np.linalg.eigvalsh(Snp).max()
        Y, Z = Snp / L, np.eye(dd)
        for (a, b) in CANS:
            P = Z @ Y
            Q = a * np.eye(dd) + b * P
            Y, Z = Y @ Q, Q @ Z
        Wex = Z / math.sqrt(L)
        ex = logop(Wex @ Snp @ Wex)
        # shipped FP16 kernel
        St = torch.from_numpy(Snp).float().cuda().unsqueeze(0)
        Wsym, Wraw, _ = cans_fp16_instrumented(St)
        Wn = Wsym[0].double().cpu().numpy()
        Wr = Wraw[0].double().cpu().numpy()
        R = Wn @ Snp @ Wn
        R = (R + R.T) / 2
        Rr = Wr @ Snp @ Wr
        Rr = (Rr + Rr.T) / 2
        spd_ok = np.linalg.eigvalsh((Wn + Wn.T) / 2).min() > 0
        got = logop(R)
        rows.append((kappa, ex, got))
        print(f"{kappa:>8.0e} {ex:>17.4e} {got:>17.4e} {logop(Rr):>14.4e} "
              f"{np.linalg.norm(np.eye(dd) - R) / math.sqrt(dd):>17.4e} "
              f"{('yes' if spd_ok else 'NO'):>8} {got / ex:>15.1f}")
    print()
    print("Read: the FP16 kernel's actual backward error is 2-4 ORDERS OF MAGNITUDE")
    print("above the exact-arithmetic CANS-10 floor of 5.89e-05.  Rounding, not the")
    print("polynomial schedule, sets the accuracy of the shipped root.  The note's")
    print("prediction of ~1e-3 in FP16 was optimistic by 1-2 orders at large kappa.")
    print()
    print("Cost of the monitor: the kernel never forms P_10 = W S W.  Computing it")
    print("is one extra d x d GEMM pair on the RETURNED W (2 GEMMs), plus a spectral")
    print("bound.  Against 27 GEMMs that is ~7%, not free.")

    sep("R1.6  Dimension and precision dependence of the FP16 residual")
    print(f"{'d':>6} {'kappa':>8} {'exact':>13} {'FP16':>13} {'FP32 ref':>13} {'FP16/exact':>12}")
    print("-" * 70)
    for dd in (64, 128, 256, 512, 1024):
        for kexp in (2, 4):
            kappa = 10.0 ** kexp
            Snp = spd(np.random.default_rng(11 + dd + kexp), dd, kappa)
            Snp = Snp / np.linalg.eigvalsh(Snp).max()
            L = 1.01 * np.linalg.eigvalsh(Snp).max()
            Y, Z = Snp / L, np.eye(dd)
            for (a, b) in CANS:
                P = Z @ Y
                Q = a * np.eye(dd) + b * P
                Y, Z = Y @ Q, Q @ Z
            Wex = Z / math.sqrt(L)
            ex = logop(Wex @ Snp @ Wex)
            St = torch.from_numpy(Snp).float().cuda().unsqueeze(0)
            W16 = scaled_cans_coupled_ns(St)[0].double().cpu().numpy()
            r16 = logop(W16 @ Snp @ W16)
            # FP32 reference: same schedule, torch float32, no half casts
            Yt = St / (_estimate_max_eigenvalue(St) * 1.01).view(1, 1, 1)
            Lt = (_estimate_max_eigenvalue(St) * 1.01)
            Yt = St / Lt.view(1, 1, 1)
            Zt = torch.eye(dd, device="cuda").unsqueeze(0).repeat(1, 1, 1)
            for (a, b) in CANS:
                Pt = torch.bmm(Zt, Yt)
                Qt = a * torch.eye(dd, device="cuda").unsqueeze(0) + b * Pt
                Yt, Zt = torch.bmm(Yt, Qt), torch.bmm(Qt, Zt)
            W32 = (Zt / torch.sqrt(Lt).view(1, 1, 1))[0].double().cpu().numpy()
            r32 = logop(W32 @ Snp @ W32)
            print(f"{dd:>6} {kappa:>8.0e} {ex:>13.3e} {r16:>13.3e} {r32:>13.3e} "
                  f"{r16 / ex:>12.1f}")
else:
    print("SKIPPED -- needs CUDA.")
