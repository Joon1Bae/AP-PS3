"""Q4(a): price-dividend ratio PD(s) in the Campbell-Cochrane (1999) model by function iteration.

Implements the student's specification in spec/q4a.md (calibration, functional equation 4.1-4.5,
grid, initial guess, Monte Carlo expectation, interpolation/extrapolation, convergence rule, and
the Task (2) plot). Run from the repository root:

    uv run python src/q4a.py

Outputs:
    output/q4a_pd.csv   grid points k, S, s, lambda(s) and the converged PD(s) (UTF-8)
    output/q4a_pd.pdf   Task (2): PD(s) against S = exp(s), PD in monthly units
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"

# ------------------------------------------------------------------------------------------------
# Calibration (spec: "Calibration", monthly)
# ------------------------------------------------------------------------------------------------
g = 0.0189 / 12
sigma_c = 0.0150 / np.sqrt(12)
sigma_d = 0.112 / np.sqrt(12)
rho_cd = 0.2
phi = 0.87 ** (1 / 12)
delta = 0.89 ** (1 / 12)
gamma = 2.00
S_bar = 0.057
s_bar = np.log(S_bar)

# Eq. 4.4
s_max = s_bar + 0.5 * (1 - S_bar**2)
S_max = np.exp(s_max)


def lam(s: np.ndarray) -> np.ndarray:
    """Sensitivity function lambda(s), Eq. 4.3 (zero for s >= s_max)."""
    inside = np.clip(1 - 2 * (s - s_bar), 0.0, None)   # clip only avoids sqrt warnings where s > s_max
    return np.where(s <= s_max, np.sqrt(inside) / S_bar - 1, 0.0)


# ------------------------------------------------------------------------------------------------
# Grid (spec: "Grid"): 500 points equally spaced in s = log(S),
# s_k = s_low + (k - 1) (s_max - s_low) / 499 with s_low = log(1e-30); S_k = exp(s_k)
# ------------------------------------------------------------------------------------------------
K = 500
s_low = np.log(1e-30)
s_grid = s_low + np.arange(K) * (s_max - s_low) / (K - 1)
S_grid = np.exp(s_grid)
lam_grid = lam(s_grid)

# ------------------------------------------------------------------------------------------------
# Monte Carlo draws with moment matching (spec: "Expectation"): N = 20,000 iid draws from
# N(0, Omega) with seed 0, transformed so that their sample mean is exactly 0 and their sample
# covariance is exactly Omega; fixed across iterations.
# ------------------------------------------------------------------------------------------------
N = 20_000
SEED = 0
Omega = np.array([[sigma_c**2, rho_cd * sigma_c * sigma_d],
                  [rho_cd * sigma_c * sigma_d, sigma_d**2]])
raw = np.random.default_rng(SEED).multivariate_normal(np.zeros(2), Omega, size=N)
# Moment matching (implementation: Cholesky factors; sample covariance with the N - 1 divisor, as
# in np.cov): X~ = (X - mean) L_hat^{-T} L_Omega^T, where L_hat L_hat' = sample cov, L_Omega L_Omega' = Omega.
centered = raw - raw.mean(axis=0)
L_hat = np.linalg.cholesky(np.cov(centered, rowvar=False))
L_omega = np.linalg.cholesky(Omega)
draws = centered @ np.linalg.inv(L_hat).T @ L_omega.T
assert np.allclose(draws.mean(axis=0), 0, atol=1e-15) and np.allclose(np.cov(draws, rowvar=False), Omega, rtol=1e-12, atol=0)
dc, dd = draws[:, 0], draws[:, 1]

# f(s_k, dc_n, dd_n) (Eq. 4.2) and next-period state s'(s_k, dc_n) for every grid point and draw: (K, N)
f = np.exp(np.log(delta) + (1 - gamma) * g + gamma * (1 - phi) * (s_grid[:, None] - s_bar)
           - gamma * (1 + lam_grid[:, None]) * dc[None, :] + dd[None, :])
s_next = (1 - phi) * s_bar + phi * s_grid[:, None] + lam_grid[:, None] * dc[None, :]


# ------------------------------------------------------------------------------------------------
# Interpolation (spec: linear in s between grid points; flat outside the grid, i.e.
# PD(s') = PD(s_1) for s' < s_1 and PD(s') = PD(s_max) for s' > s_max). np.interp does exactly this.
# ------------------------------------------------------------------------------------------------
def interp_pd(s: np.ndarray, PD: np.ndarray) -> np.ndarray:
    return np.interp(s, s_grid, PD)


# ------------------------------------------------------------------------------------------------
# Plot styling shared by the Q4 figures (programming choice)
# ------------------------------------------------------------------------------------------------
def style_axes(ax) -> None:
    ax.set_xlim(0, S_max * 1.02)
    ax.grid(True, color="#e4e3df", linewidth=0.6)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#9a9994")
    ax.tick_params(colors="#52514e", labelsize=9)
    ax.xaxis.label.set_color("#0b0b0b")
    ax.yaxis.label.set_color("#0b0b0b")


# ------------------------------------------------------------------------------------------------
# Function iteration (spec: initial guess PD = 0; stop when max_k |PD_new - PD_old| / |PD_old| < 0.00001)
# ------------------------------------------------------------------------------------------------
TOL = 0.00001
MAX_ITER = 20_000   # spec: stop after 20,000 iterations with a warning if not converged
PROGRESS_EVERY = 500   # print a progress line every 500 iterations


def solve_pd() -> tuple[np.ndarray, int, float, bool]:
    """Return PD on the grid, the number of iterations, the last relative change, and whether the
    convergence criterion was met (False if MAX_ITER was reached first)."""
    PD = np.zeros(K)
    for it in range(1, MAX_ITER + 1):
        with np.errstate(over="ignore", invalid="ignore"):
            PD_new = (f * (1 + interp_pd(s_next, PD))).mean(axis=1)
        if not np.isfinite(PD_new).all():
            raise RuntimeError(f"PD(s) is no longer finite at iteration {it}: the iteration diverged")
        with np.errstate(divide="ignore", invalid="ignore"):
            # With PD_old = 0 (the initial guess) the relative change is undefined; it is treated as
            # infinite, i.e. not converged.
            rel = np.where(PD != 0, np.abs(PD_new - PD) / np.abs(PD), np.inf).max()
        PD = PD_new
        if it % PROGRESS_EVERY == 0:   # progress logging only (programming choice)
            print(f"iter {it:>8d}  max rel change {rel:.3e}  PD range [{PD.min():.4g}, {PD.max():.4g}]",
                  flush=True)
        if rel < TOL:
            return PD, it, rel, True
    print(f"WARNING: no convergence after {MAX_ITER} iterations (max relative change {rel:.3e} >= {TOL}); "
          "outputs are saved and marked as not converged", flush=True)
    return PD, MAX_ITER, rel, False


# ------------------------------------------------------------------------------------------------
# Output (only when run as a script; src/q4b.py imports the setup above and reads output/q4a_pd.csv)
# ------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    PD, it, rel, converged = solve_pd()

    OUT.mkdir(exist_ok=True)
    res = pd.DataFrame({"k": np.arange(1, K + 1), "S": S_grid, "s": s_grid, "lambda": lam_grid, "PD": PD,
                        "converged": converged})
    res.to_csv(OUT / "q4a_pd.csv", index=False, encoding="utf-8")

    # Task (2) plot (spec: "Plot"): PD(s) against S = exp(s), monthly units (not annualized)
    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    ax.plot(S_grid, PD, color="#2a78d6", linewidth=1.5)
    ax.set_xlabel(r"Surplus consumption ratio $S = e^{s}$")
    ax.set_ylabel(r"$PD(s)$ (price / monthly dividend)")
    style_axes(ax)
    if not converged:
        ax.set_title(f"NOT CONVERGED after {it} iterations", color="#b42318", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / "q4a_pd.pdf")
    fig.savefig(OUT / "q4a_pd.png", dpi=150)   # preview copy

    print(f"S_max = {S_max:.6f}, s_max = {s_max:.6f}")
    status = "Converged" if converged else "NOT converged"
    print(f"{status} after {it} iterations (max relative change {rel:.2e}; tolerance {TOL})")
    print(res.iloc[::50].to_string(index=False))
    print(res.tail(5).to_string(index=False))
