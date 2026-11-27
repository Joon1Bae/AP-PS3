"""Q4(b): expected log equity return E[r_e](s) and the risk-free rate r_f in the CC model.

Implements the student's specification in spec/q4b.md. Inputs from Task (a), as the spec requires:
the converged PD(s) on the 500-point grid in s (read from output/q4a_pd.csv, written by src/q4a.py),
the same Gauss-Hermite nodes, normalized weights and shock pairs, and the same interpolation /
extrapolation rules in s (imported from src/q4a.py). Run from the repository root, after src/q4a.py:

    uv run python src/q4b.py

Outputs:
    output/q4b_returns.csv   grid points k, S, s, E[r_e](s) and r_f, monthly and annualized (UTF-8)
    output/q4b_returns.pdf   Task (2): annualized E[r_e](s) and r_f against S = exp(s)
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from q4a import (OUT, K, S_grid, s_grid, S_max, s_next, dd, delta, expect, g, gamma, interp_pd, phi,
                 style_axes)

# ------------------------------------------------------------------------------------------------
# Inputs: converged PD(s) from Task (a)
# ------------------------------------------------------------------------------------------------
pd_a = pd.read_csv(OUT / "q4a_pd.csv")
if len(pd_a) != K or not np.allclose(pd_a["s"].to_numpy(), s_grid, rtol=1e-12, atol=0):
    raise ValueError("output/q4a_pd.csv does not match the Task (a) grid; re-run src/q4a.py")
PD = pd_a["PD"].to_numpy()
converged = bool(pd_a["converged"].all())
if not converged:
    print("WARNING: PD(s) from Task (a) did not converge; results are marked as not converged", flush=True)

# ------------------------------------------------------------------------------------------------
# Model (spec: "Model"), monthly
# ------------------------------------------------------------------------------------------------
# E[r_e](s_k) = sum_i sum_j w_i w_j [ (g + dd_ij) + log(1 + PD(s'_kij)) - log(PD(s_k)) ],
# s'_kij = (1 - phi) s_bar + phi s_k + lambda(s_k) dc_ij  (s_next, from src/q4a.py)
Ere = expect((g + dd)[None, :] + np.log(1 + interp_pd(s_next, PD)) - np.log(PD)[:, None])

# r_f = -log(delta) + gamma g - (gamma / 2)(1 - phi)  (Eq. 4.8, constant)
rf = -np.log(delta) + gamma * g - (gamma / 2) * (1 - phi)

# Annualize by multiplying by 12 (spec: "Plot"; footnote 10)
Ere_ann, rf_ann = 12 * Ere, 12 * rf

# ------------------------------------------------------------------------------------------------
# Output
# ------------------------------------------------------------------------------------------------
res = pd.DataFrame({"k": np.arange(1, K + 1), "S": S_grid, "s": s_grid,
                    "Ere_monthly": Ere, "rf_monthly": rf, "Ere_annual": Ere_ann, "rf_annual": rf_ann,
                    "converged": converged})
res.to_csv(OUT / "q4b_returns.csv", index=False, encoding="utf-8")

# Plot (spec: "Plot"): both series on one axis, annualized; shown in percent per year (display only)
BLUE, ORANGE = "#2a78d6", "#eb6834"
fig, ax = plt.subplots(figsize=(6.0, 3.6))
ax.plot(S_grid, 100 * Ere_ann, color=BLUE, linewidth=1.5, label=r"$\mathbb{E}r_e(s)$")
ax.plot(S_grid, np.full(K, 100 * rf_ann), color=ORANGE, linewidth=1.5, label=r"$r_f$")
# direct labels at the right end; the lower series' label hangs below, the upper one sits above
ere_low = Ere_ann[-1] < rf_ann
ax.text(S_grid[-1], 100 * Ere_ann[-1], r"  $\mathbb{E}r_e(s)$", color="#0b0b0b", fontsize=9,
        va="top" if ere_low else "bottom", ha="left")
ax.text(S_grid[-1], 100 * rf_ann, r"  $r_f$", color="#0b0b0b", fontsize=9,
        va="bottom" if ere_low else "top", ha="left")
ax.set_xlabel(r"Surplus consumption ratio $S = e^{s}$")
ax.set_ylabel("Annualized log return (% per year)")
style_axes(ax)
ax.set_xlim(0, S_max * 1.12)   # room for the direct labels
ax.legend(frameon=False, fontsize=9, loc="upper right")
if not converged:
    ax.set_title("PD(s) from Task (a) NOT CONVERGED", color="#b42318", fontsize=10)
fig.tight_layout()
fig.savefig(OUT / "q4b_returns.pdf")
fig.savefig(OUT / "q4b_returns.png", dpi=150)   # preview copy

print(f"r_f = {rf:.6f} per month, {rf_ann:.6f} per year")
print(res.iloc[::50].to_string(index=False))
print(res.tail(5).to_string(index=False))
