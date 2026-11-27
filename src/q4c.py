"""Q4(c): simulate the Campbell-Cochrane (1999) economy and report annual excess-return moments.

Implements the student's specification in spec/q4c.md. Inputs from Task (a), as the spec requires:
the converged PD(s) on the Task (a) grid (read from output/q4a_pd.csv, written by src/q4a.py) and
the same interpolation / extrapolation rules (linear in s, flat outside the grid; imported from
src/q4a.py). Run from the repository root, after src/q4a.py:

    uv run python src/q4c.py

Outputs:
    output/q4c_moments.csv   E[r - r_f], sigma[r - r_f] (annual percent) and their ratio (UTF-8)
"""

import numpy as np
import pandas as pd

from q4a import OUT, K, Omega, delta, g, gamma, interp_pd, lam, phi, s_bar, s_grid

# ------------------------------------------------------------------------------------------------
# Inputs: converged PD(s) from Task (a)
# ------------------------------------------------------------------------------------------------
pd_a = pd.read_csv(OUT / "q4a_pd.csv")
if len(pd_a) != K or not np.allclose(pd_a["s"].to_numpy(), s_grid, rtol=1e-12, atol=0):
    raise ValueError("output/q4a_pd.csv does not match the Task (a) grid; re-run src/q4a.py")
if not pd_a["converged"].all():
    raise ValueError("PD(s) from Task (a) is marked as not converged")
PD = pd_a["PD"].to_numpy()

# ------------------------------------------------------------------------------------------------
# Simulation (spec: "Simulation"): seed 0, T = 500,000 iid monthly draws from N(0, Omega) (Eq. 4.5);
# the t-th draw is month t; s_0 = s_bar.
# ------------------------------------------------------------------------------------------------
T = 500_000
SEED = 0
shocks = np.random.default_rng(SEED).multivariate_normal(np.zeros(2), Omega, size=T)
dc, dd = shocks[:, 0], shocks[:, 1]

# Eq. 4.9, recursively: s[t] for t = 0, ..., T (s[0] = s_bar)
s = np.empty(T + 1)
s[0] = s_bar
for t in range(1, T + 1):
    s[t] = (1 - phi) * s_bar + phi * s[t - 1] + float(lam(s[t - 1])) * dc[t - 1]

PD_path = interp_pd(s, PD)                                   # PD(s_t), t = 0, ..., T
pd_t = np.log(PD_path[1:])                                   # Eq. 4.10, t = 1, ..., T
Dd = g + dd                                                  # Eq. 4.11
r_e = Dd + np.log(1 + PD_path[1:]) - np.log(PD_path[:-1])    # Eq. 4.12
rf = -np.log(delta) + gamma * g - (gamma / 2) * (1 - phi)    # Eq. 4.13 (constant, monthly)

# ------------------------------------------------------------------------------------------------
# Annual aggregation (spec: "Annual Aggregation"): A = floor(T / 12) years, the last T - 12 A months
# are dropped; r_a = sum of the 12 monthly r_e, r_{f,a} = 12 r_f.
# ------------------------------------------------------------------------------------------------
A = T // 12
r_a = r_e[: 12 * A].reshape(A, 12).sum(axis=1)
rf_a = 12 * rf
xr = r_a - rf_a

# ------------------------------------------------------------------------------------------------
# Output (spec: "Output"): annual percent; sigma is the sample standard deviation over the A years
# ------------------------------------------------------------------------------------------------
mean_xr = 100 * xr.mean()
sd_xr = 100 * xr.std(ddof=1)
sharpe = mean_xr / sd_xr

OUT.mkdir(exist_ok=True)
res = pd.DataFrame({"statistic": ["E[r - r_f] (% per year)", "sigma[r - r_f] (% per year)",
                                  "E[r - r_f] / sigma[r - r_f]"],
                    "value": [mean_xr, sd_xr, sharpe]})
res.to_csv(OUT / "q4c_moments.csv", index=False, encoding="utf-8")

print(f"T = {T}, A = {A} years ({T - 12 * A} months dropped), seed {SEED}")
print(f"r_f = {rf:.6f} per month, {rf_a:.6f} per year")
print(res.to_string(index=False))
# Diagnostics of the simulated path (not part of the spec's output)
S_path = np.exp(s[1:])
print(f"S_t: min {S_path.min():.3e}, mean {S_path.mean():.4f}, max {S_path.max():.4f}; "
      f"share below S_1 grid point {np.mean(s[1:] < s_grid[0]):.2e}, "
      f"share above s_max {np.mean(s[1:] > s_grid[-1]):.4f}")
print(f"pd_t: mean {pd_t.mean():.4f}, sd {pd_t.std(ddof=1):.4f}; "
      f"monthly r_e: mean {r_e.mean():.6f}, sd {r_e.std(ddof=1):.6f}")
