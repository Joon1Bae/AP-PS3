"""Q4(a)(1): price-dividend ratio PD(s) in the Campbell-Cochrane (1999) model by function iteration.

Implements the student's specification in spec/q4a.md (calibration, functional equation 4.1-4.5,
grid, initial guess, Monte Carlo expectation, interpolation/extrapolation, convergence rule).
Run from the repository root:

    uv run python src/q4a.py

Output (UTF-8):
    output/q4a_pd.csv   grid points k, S, s, lambda(s) and the converged PD(s)
"""

from pathlib import Path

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
# Grid (spec: "Grid"): 20 points equally spaced in S, S_k = k * S_max / 20
# ------------------------------------------------------------------------------------------------
K = 20
S_grid = np.arange(1, K + 1) * S_max / K
s_grid = np.log(S_grid)
lam_grid = lam(s_grid)

# ------------------------------------------------------------------------------------------------
# Monte Carlo draws (spec: "Expectation"): N = 100 iid draws from N(0, Omega), fixed across iterations
# ------------------------------------------------------------------------------------------------
N = 100
SEED = 0   # programming choice: fixed seed so the draws (and results) are reproducible
Omega = np.array([[sigma_c**2, rho_cd * sigma_c * sigma_d],
                  [rho_cd * sigma_c * sigma_d, sigma_d**2]])
draws = np.random.default_rng(SEED).multivariate_normal(np.zeros(2), Omega, size=N)
dc, dd = draws[:, 0], draws[:, 1]

# f(s_k, dc_n, dd_n) (Eq. 4.2) and next-period state s'(s_k, dc_n) for every grid point and draw: (K, N)
f = np.exp(np.log(delta) + (1 - gamma) * g + gamma * (1 - phi) * (s_grid[:, None] - s_bar)
           - gamma * (1 + lam_grid[:, None]) * dc[None, :] + dd[None, :])
s_next = (1 - phi) * s_bar + phi * s_grid[:, None] + lam_grid[:, None] * dc[None, :]
S_next = np.exp(s_next)


# ------------------------------------------------------------------------------------------------
# Interpolation (spec: linear in S between grid points, linear extrapolation outside the grid)
# ------------------------------------------------------------------------------------------------
def interp_linear(x: np.ndarray, xp: np.ndarray, fp: np.ndarray) -> np.ndarray:
    """Piecewise-linear interpolation of (xp, fp) at x; beyond the end points the first/last
    segment is extended linearly."""
    j = np.clip(np.searchsorted(xp, x) - 1, 0, len(xp) - 2)
    slope = (fp[j + 1] - fp[j]) / (xp[j + 1] - xp[j])
    return fp[j] + slope * (x - xp[j])


# ------------------------------------------------------------------------------------------------
# Function iteration (spec: initial guess PD = 0; stop when max_k |PD_new - PD_old| / |PD_old| < 0.001)
# ------------------------------------------------------------------------------------------------
TOL = 0.001
MAX_ITER = 1_000_000   # safeguard only

PD = np.zeros(K)
for it in range(1, MAX_ITER + 1):
    with np.errstate(over="ignore", invalid="ignore"):
        PD_new = (f * (1 + interp_linear(S_next, S_grid, PD))).mean(axis=1)
    if not np.isfinite(PD_new).all():
        raise RuntimeError(f"PD(s) is no longer finite at iteration {it}: the iteration diverged")
    with np.errstate(divide="ignore", invalid="ignore"):
        # With PD_old = 0 (the initial guess) the relative change is undefined; it is treated as
        # infinite, i.e. not converged.
        rel = np.where(PD != 0, np.abs(PD_new - PD) / np.abs(PD), np.inf).max()
    PD = PD_new
    if rel < TOL:
        break
else:
    raise RuntimeError(f"no convergence after {MAX_ITER} iterations")

# ------------------------------------------------------------------------------------------------
# Output
# ------------------------------------------------------------------------------------------------
OUT.mkdir(exist_ok=True)
res = pd.DataFrame({"k": np.arange(1, K + 1), "S": S_grid, "s": s_grid, "lambda": lam_grid, "PD": PD})
res.to_csv(OUT / "q4a_pd.csv", index=False, encoding="utf-8")

print(f"S_max = {S_max:.6f}, s_max = {s_max:.6f}")
print(f"Converged after {it} iterations (max relative change {rel:.2e} < {TOL})")
print(res.to_string(index=False))
