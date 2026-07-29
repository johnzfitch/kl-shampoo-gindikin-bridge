"""
R1b -- Decomposing the shipped kernel's error.  R1.5 showed the FP16 kernel
returns a W whose Thompson backward error is 2e-2 .. 3e0, against an
exact-arithmetic CANS-10 floor of 5.89e-5.  Three candidate causes:

  (a) the loose algebraic normalizer L = 1.01 * min(Wolkowicz-Styan,
      Minc-Sainte-Marie), which overestimates lambda_max and pushes the bottom
      of the spectrum further from the schedule's reach;
  (b) FP16 rounding in the 27 GEMMs;
  (c) the final symmetrization.

This isolates each, and then tests the note's E3 prediction (one extra
classical (3/2,-1/2) step) against the measured rounding floor.
"""
import math
import os
import sys

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "vendor", "online-kl-shampoo-release"))
from okls.scaled_cans_coupled_ns import (                       # noqa: E402
    scaled_cans_coupled_ns, _estimate_max_eigenvalue, CANS_COEFFS,
)

CANS = CANS_COEFFS
EXTRA = (1.5, -0.5)


def sep(t):
    print("\n" + "=" * 104)
    print(t)
    print("=" * 104)


def logop(M):
    if not np.all(np.isfinite(M)):
        return float("inf")
    try:
        e = np.linalg.eigvalsh((M + M.T) / 2)
    except np.linalg.LinAlgError:
        return float("inf")
    return float("inf") if e.min() <= 0 else float(np.max(np.abs(np.log(e))))


def spd(rng, d, kappa):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    lam = np.logspace(-math.log10(kappa), 0, d) if kappa > 1 else np.ones(d)
    S = Q @ np.diag(lam) @ Q.T
    return (S + S.T) / 2


def exact_cans(S, L, coeffs):
    """float64 coupled iteration with a prescribed normalizer L."""
    d = S.shape[0]
    Y, Z = S / L, np.eye(d)
    for (a, b) in coeffs:
        P = Z @ Y
        Q = a * np.eye(d) + b * P
        Y, Z = Y @ Q, Q @ Z
    return Z / math.sqrt(L)


sep("R1b.1  How loose is the algebraic normalizer, and what does that cost?")
print("L_kernel = 1.01 * min(Wolkowicz-Styan, Minc-Sainte-Marie);  L_tight = 1.01*lambda_max.")
print("Both runs are float64 -- no rounding at all.  The only difference is L.")
print()
hdr = (f"{'d':>6} {'kappa':>8} {'L_ker/L_tight':>14} {'||logP10|| tight':>17} "
       f"{'||logP10|| kernel L':>20} {'cost factor':>12}")
print(hdr)
print("-" * len(hdr))
for d in (256, 1024):
    for kexp in (0, 2, 4, 6):
        kappa = 10.0 ** kexp
        S = spd(np.random.default_rng(3 + d + kexp), d, kappa)
        S = S / np.linalg.eigvalsh(S).max()
        Lt = 1.01 * np.linalg.eigvalsh(S).max()
        Lk = float(_estimate_max_eigenvalue(
            torch.from_numpy(S).float().unsqueeze(0))[0]) * 1.01
        et = logop((lambda W: W @ S @ W)(exact_cans(S, Lt, CANS)))
        ek = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS)))
        print(f"{d:>6} {kappa:>8.0e} {Lk / Lt:>14.3f} {et:>17.4e} {ek:>20.4e} "
              f"{ek / et:>12.2f}")
print()
print("Read: up to kappa = 1e4 the loose normalizer costs exactly nothing in exact")
print("arithmetic -- the schedule has reach to burn, which is T5.3's claim and it")
print("holds.  At kappa = 1e6 it stops holding: L_ker/L_tight of 2.4-4.6 pushes the")
print("effective condition number to 2e6-5e6 against a reach of 9.3e6, and the")
print("floor jumps by 2-3 orders.  The claim needs the range attached.")

sep("R1b.2  Rounding is the whole story: FP32 vs FP16 at the identical normalizer")


def cans_torch(S, dtype_gemm, coeffs, sym=True):
    """Coupled iteration in torch with FP32 state; GEMM inputs cast to dtype_gemm.
    Uses the kernel's own normalizer.  No per-step magnitude rescaling -- so this
    isolates rounding from the scaling machinery."""
    B, d, _ = S.shape
    L = _estimate_max_eigenvalue(S) * 1.01
    Y = S / L.view(B, 1, 1)
    Z = torch.eye(d, device=S.device).unsqueeze(0).repeat(B, 1, 1)
    I = torch.eye(d, device=S.device).unsqueeze(0)
    for (a, b) in coeffs:
        Yc, Zc = Y.to(dtype_gemm), Z.to(dtype_gemm)
        P = torch.baddbmm(Zc, Zc, Yc, beta=0.0, alpha=1.0).float()
        Q = a * I + b * P
        Qc = Q.to(dtype_gemm)
        Y = torch.baddbmm(Y, Y.to(dtype_gemm), Qc, torch.float32, beta=0.0, alpha=1.0)
        Z = torch.baddbmm(Z, Qc, Z.to(dtype_gemm), torch.float32, beta=0.0, alpha=1.0)
    W = Z / torch.sqrt(L).view(B, 1, 1)
    return (W + W.mT) / 2 if sym else W


print("Unscaled coupled iteration, FP32 state, GEMM inputs cast as shown.")
print("Kernel column is the shipped scaled_cans_coupled_ns (with its per-step scaling).")
print()
hdr = (f"{'d':>6} {'kappa':>8} {'float64':>12} {'GEMM fp32':>12} {'GEMM fp16':>12} "
       f"{'GEMM bf16':>12} {'shipped kernel':>15}")
print(hdr)
print("-" * len(hdr))
for d in (256, 1024):
    for kexp in (0, 2, 4, 6):
        kappa = 10.0 ** kexp
        S = spd(np.random.default_rng(3 + d + kexp), d, kappa)
        S = S / np.linalg.eigvalsh(S).max()
        Lk = float(_estimate_max_eigenvalue(
            torch.from_numpy(S).float().unsqueeze(0))[0]) * 1.01
        e64 = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS)))
        St = torch.from_numpy(S).float().cuda().unsqueeze(0)
        out = {}
        for name, dt in (("fp32", torch.float32), ("fp16", torch.float16),
                         ("bf16", torch.bfloat16)):
            W = cans_torch(St, dt, CANS)[0].double().cpu().numpy()
            out[name] = logop(W @ S @ W)
        Wk = scaled_cans_coupled_ns(St)[0].double().cpu().numpy()
        print(f"{d:>6} {kappa:>8.0e} {e64:>12.3e} {out['fp32']:>12.3e} "
              f"{out['fp16']:>12.3e} {out['bf16']:>12.3e} "
              f"{logop(Wk @ S @ Wk):>15.3e}")
print()
print("Read: FP32 GEMMs track the float64 floor.  FP16 costs 2-3 orders.  The")
print("shipped kernel's per-step magnitude scaling is what keeps FP16 from")
print("diverging outright -- it does not recover the floor.")

sep("R1b.3  E3 re-tested: does one extra classical (3/2,-1/2) step help in FP16?")
print("Exact arithmetic: CANS-10 floor 5.89e-05 -> CANS-10+1 floor ~2.6e-09.")
print("In FP16 the rounding floor is ~2e-02, i.e. ~400x ABOVE the algorithmic")
print("floor the extra step is meant to remove.  Prediction: no gain, small loss")
print("(3 more GEMMs of rounding).  Measured:")
print()
hdr = (f"{'d':>6} {'kappa':>8} {'exact 10':>12} {'exact 11':>12} {'fp16 10':>12} "
       f"{'fp16 11':>12} {'change':>10}")
print(hdr)
print("-" * len(hdr))
for d in (256, 1024):
    for kexp in (0, 2, 4):
        kappa = 10.0 ** kexp
        S = spd(np.random.default_rng(23 + d + kexp), d, kappa)
        S = S / np.linalg.eigvalsh(S).max()
        Lk = float(_estimate_max_eigenvalue(
            torch.from_numpy(S).float().unsqueeze(0))[0]) * 1.01
        e10 = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS)))
        e11 = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS + [EXTRA])))
        St = torch.from_numpy(S).float().cuda().unsqueeze(0)
        W10 = cans_torch(St, torch.float16, CANS)[0].double().cpu().numpy()
        W11 = cans_torch(St, torch.float16, CANS + [EXTRA])[0].double().cpu().numpy()
        r10, r11 = logop(W10 @ S @ W10), logop(W11 @ S @ W11)
        print(f"{d:>6} {kappa:>8.0e} {e10:>12.3e} {e11:>12.3e} {r10:>12.3e} "
              f"{r11:>12.3e} {r11 / r10:>9.2f}x")
print()
print("Same test in FP32 GEMMs, where the algorithmic floor IS the binding term:")
print()
print(hdr.replace('fp16', 'fp32'))
print("-" * len(hdr))
for d in (256, 1024):
    for kexp in (0, 2, 4):
        kappa = 10.0 ** kexp
        S = spd(np.random.default_rng(23 + d + kexp), d, kappa)
        S = S / np.linalg.eigvalsh(S).max()
        Lk = float(_estimate_max_eigenvalue(
            torch.from_numpy(S).float().unsqueeze(0))[0]) * 1.01
        e10 = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS)))
        e11 = logop((lambda W: W @ S @ W)(exact_cans(S, Lk, CANS + [EXTRA])))
        St = torch.from_numpy(S).float().cuda().unsqueeze(0)
        W10 = cans_torch(St, torch.float32, CANS)[0].double().cpu().numpy()
        W11 = cans_torch(St, torch.float32, CANS + [EXTRA])[0].double().cpu().numpy()
        r10, r11 = logop(W10 @ S @ W10), logop(W11 @ S @ W11)
        print(f"{d:>6} {kappa:>8.0e} {e10:>12.3e} {e11:>12.3e} {r10:>12.3e} "
              f"{r11:>12.3e} {r11 / r10:>9.2f}x")

sep("R1b.4  The operating point: OKLS actually roots an EMA of a whitened gradient")
print("Steady-state S_a from the two-sided OKLS EMA has kappa near 2, not 1e6.")
print("Residual of the shipped kernel there, at realistic block shapes:")
print()
hdr = (f"{'m':>6} {'n':>6} {'beta2':>8} {'kappa(S_a)':>12} {'exact':>12} "
       f"{'fp16 kernel':>13} {'ratio':>9}")
print(hdr)
print("-" * len(hdr))
for (m, n, b2) in ((256, 256, 0.9482), (256, 256, 0.99), (512, 128, 0.9482),
                   (1024, 1024, 0.9482)):
    rng = np.random.default_rng(5)
    Sa, Sb = np.eye(m), np.eye(n)
    Pa, Pb = np.eye(m), np.eye(n)
    for t in range(600):
        G = rng.normal(size=(m, n))
        GPb = G @ Pb
        PaG = Pa @ G
        Sa = b2 * Sa + (1 - b2) / n * (GPb @ GPb.T)
        Sb = b2 * Sb + (1 - b2) / m * (PaG.T @ PaG)
        Sa, Sb = (Sa + Sa.T) / 2, (Sb + Sb.T) / 2
        ea, Va = np.linalg.eigh(Sa)
        eb, Vb = np.linalg.eigh(Sb)
        Pa = Va @ np.diag(np.maximum(ea, 1e-30) ** -0.5) @ Va.T
        Pb = Vb @ np.diag(np.maximum(eb, 1e-30) ** -0.5) @ Vb.T
    ea = np.linalg.eigvalsh(Sa)
    kap = ea.max() / ea.min()
    Sn = Sa / ea.max()
    Lk = float(_estimate_max_eigenvalue(
        torch.from_numpy(Sn).float().unsqueeze(0))[0]) * 1.01
    ex = logop((lambda W: W @ Sn @ W)(exact_cans(Sn, Lk, CANS)))
    St = torch.from_numpy(Sn).float().cuda().unsqueeze(0)
    Wk = scaled_cans_coupled_ns(St)[0].double().cpu().numpy()
    r = logop(Wk @ Sn @ Wk)
    print(f"{m:>6} {n:>6} {b2:>8} {kap:>12.4f} {ex:>12.3e} {r:>13.3e} {r / ex:>8.0f}x")

sep("R1b.5  Operating-point residual over seeds, and how far the Frobenius")
print("       residual understates the worst direction.")
print()
hdr = (f"{'m':>6} {'n':>6} {'seed':>5} {'kappa(S_a)':>11} {'||log WSW||_op':>15} "
       f"{'||I-R||_F/sqrt d':>17} {'understatement':>15}")
print(hdr)
print("-" * len(hdr))
allr, allu = [], []
for (m, n) in ((256, 256), (512, 128)):
    for seed in range(4):
        rng = np.random.default_rng(100 + seed)
        Sa, Sb = np.eye(m), np.eye(n)
        Pa, Pb = np.eye(m), np.eye(n)
        for t in range(400):
            G = rng.normal(size=(m, n))
            GPb, PaG = G @ Pb, Pa @ G
            Sa = 0.9482 * Sa + (1 - 0.9482) / n * (GPb @ GPb.T)
            Sb = 0.9482 * Sb + (1 - 0.9482) / m * (PaG.T @ PaG)
            Sa, Sb = (Sa + Sa.T) / 2, (Sb + Sb.T) / 2
            ea, Va = np.linalg.eigh(Sa)
            eb, Vb = np.linalg.eigh(Sb)
            Pa = Va @ np.diag(np.maximum(ea, 1e-30) ** -0.5) @ Va.T
            Pb = Vb @ np.diag(np.maximum(eb, 1e-30) ** -0.5) @ Vb.T
        ea = np.linalg.eigvalsh(Sa)
        kap = ea.max() / ea.min()
        Sn = Sa / ea.max()
        St = torch.from_numpy(Sn).float().cuda().unsqueeze(0)
        Wk = scaled_cans_coupled_ns(St)[0].double().cpu().numpy()
        R = Wk @ Sn @ Wk
        R = (R + R.T) / 2
        r = logop(R)
        f = np.linalg.norm(np.eye(m) - R) / math.sqrt(m)
        allr.append(r); allu.append(r / f)
        print(f"{m:>6} {n:>6} {seed:>5} {kap:>11.4f} {r:>15.3e} {f:>17.3e} {r / f:>14.2f}x")
print()
print(f"backward error over {len(allr)} runs: median {np.median(allr):.3e}, "
      f"range [{min(allr):.3e}, {max(allr):.3e}]")
print(f"Frobenius understatement factor: median {np.median(allu):.2f}x, "
      f"range [{min(allu):.2f}, {max(allu):.2f}]")
print()
print("Read: the reported Frobenius residual is an average over directions and")
print("understates the worst direction by a factor of a few.  The Thompson number")
print("is the one an optimizer's stability actually depends on.")
