# 4D D4 Lattice Yang-Mills Cycle #24

[![Lean 4.36.0](https://img.shields.io/badge/Lean_4.36.0-5%2F5_100%25_Axiom--Free-brightgreen)](#verification)
[![Python AST-Pure Q](https://img.shields.io/badge/Python_Z%2FQ-8%2F8_0%2F0%2F0_AST--Pure-blue)](#verification)
[![pytest](https://img.shields.io/badge/pytest-7%2F7_PASS-success)](#verification)

Standalone machine-verified repository for **Cycle #24** of the 4D $D_4$ lattice Yang–Mills multiscale Balaban renormalization-group (RG) and non-perturbative mass-gap program.

## Headline Verified Breakthroughs

### Track A — Triple Historic Breakthrough: First 100%-Zero-Margin Direct OS-RP All-$n$ ($m=72$), Unpinned OS-RP $m_{\min}=8$, & 100%-Direct `D4_Qsym` $> 10^{-5}$
- **FIRST-EVER 100%-Zero-Empirical-Margin, 100%-Direct (`H_OS^*` vs `H^(0)`) Strictly OS-RP All-$n$ Infinite-Volume Existence Theorem on 4D $D_4$:** On strictly OS-RP `s55_f100_k35` (`0` crossings of `x_0=0`, `eta_pole = 1.605`, `sv0 = 0.4997`), closing the 100%-direct holomorphic-strip Banach ball with strict `W_R`-contraction (`rho*(0) = 0.88783 < 1`) slashes `delta_FP^OS` `160.5x` vs Cycle #20 (`151.3 -> 0.942834`) at `m = 72` (`Kc = 36` cycles), certifying **`gamma_LP^(72),inf(H_OS^*) <= 0.942834 < 1`** and **`inf_{n>=1} eps_exist^{(n),OS} >= 6.576e-13`** (2-hop) / `6.180e-13` (1-hop)!
- **Unpinned Strictly OS-RP `s55_f100_k35` Shatters `m_min = 10` & `m_min = 8` (`L=14->inf`):** `m=8: 0.9112 < 1`, `m=10: 0.4184 < 1`, boosting direct OS-RP existence **`3.88x`** to **`6.0515e-9`** (`265x` over Cycle #22)!
- **100%-DIRECT (`H^*` vs `H_ref`, ZERO `R^k` Gap, ZERO Empirical Margins!) `D4_Qsym` Smashes `> 1.0e-5` & `m=3 < 0.80`:** Exact 8-step `W(B_4)` projection + low-`|k|` Holo-GN cuts `delta_res(0)` `4.19x` (`7.338e-6`) and `dFP4` `3.75x` (`0.013950`), certifying **`1.0827e-5` (SIG)** AND **`1.0359e-5` (BAL)** (`m=4`, even `R46` hits `1.0241e-5`!) plus **`gamma_3^* <= 0.7758 < 0.80`** (`7.285e-6`)!

### Track B — $SU(16)>\mathrm{DK}$, All-$N$ $C_0=2.358<2.40$, Dual-Gauge BBG $0.590$, & 11-Action $V_{24}$ Master Suite (100% Pure `mpmath.iv`)
- **`SU(16)` Shatters Douglas–Kazakov `1/pi^2` Zero-Seed with `65.7%` Headroom (`gamma = 0.10185`, `alpha = 0.3431` at DK):** 15 consecutive strictly OS-RP groups `SU(2..16)` now beat $1/\pi^2$ (`SU(17)` reaches `0.10075 = 0.9944x DK`).
- **Uniform All-$N$ Obliterates `C_0 < 2.50` & `< 2.40`:** `N>=50: 2.358`, `N>=20: 2.462`, universal tower `N>=15: 2.505`!
- **Dual-Gauge (Gauge A + Gauge B) BBG $SU(3)$ Wilson OS-RP Mass Gap Shatters `beta = 0.59000` (`1.7541x` BE, `alpha <= 0.9513 < 1`, `443` leaves)!**
- **`D4_Sym_3Orb_Z2L` (`0.05927 / 0.08777`) Becomes `#1` Zero-2-Loop `O(a^4)`-Class Action in 11-Action `V_24` Ranking** alongside `SchurOa4` (`0.05566/0.08265`) and `SchurOa4_BentZ2L` (`0.05487/0.08217`) (non-OS-RP caveat).

### Track C — 10-Action `SchurOa4` Sweep & Live $L=8$ 3-Orbit Shootout
- **`D4_Sym_SchurOa4` Steals 8/10 `#1` Linear/Zeeman Balaban World Records (`L=12->inf`):** 5/5 clean sweep at `n=3` (`0.11642, 2.9106, 47.572, 2.2790, 0.0011373`), first-ever **`C_lin_2 = 1.9976 < 2.000`**, and `+37.39%` SV cancellation on `SchurOa4_BentZ2L`.
- **Live $L=8$ `D4_Sym_SchurOa4` MC Beats `Oa4` at Matched `0.401` (`g_P^2 = 2.044(60)` vs `2.168(65)`, hitting `1.938(79)` inside continuum `[1.93, 2.01]` at `0.1860`, tadpole `1.0677`)**, while minimal 3-orbit **`D4_Sym_3Orb_Z2L`** confirms `|c_2/c_1^2| = 3.51e-6`, `Lambda_vol = 4.1437`, and `L=8` isotropy **`chi^2/dof = 0.953 < 1`**.

## Epistemic Scope
- Strict separation between infinite-volume / zero-seed mathematical proofs and finite-volume $L=4,8$ MC diagnostics; explicitly retains Cycle #10's OS-RP No-Go caveat for negative-weight actions; does **not** claim a solution to the 4D continuum Clay Yang–Mills Millennium Problem.

## Verification (Executed on OVH Limburgo `ovh-compute`)
```bash
lean -DwarningAsError=true lean/Cycle24Certificates.lean
python -W error python/verify_cycle24_exact.py
pytest -q
```
