"""Q2(e)(1)-(2): GMM estimate of b in the linear SDF M_t = a - b_m r_m - b_E r_E - b_V r_V.

Implements the student's specification in spec/q2e.md (data, pre-processing, closed-form
just-identified GMM with E[M] = 1, b times factor volatility, Newey-West t-statistics from the joint
4-moment GMM system). Run from the repository root:

    uv run python src/q2e.py

Outputs (UTF-8):
    output/q2e_results.csv   a-hat, b-hat, b * sigma, Newey-West standard errors and t-statistics
"""

from pathlib import Path

import numpy as np
import pandas as pd
from linearmodels.iv.covariance import kernel_optimal_bandwidth, kernel_weight_bartlett
from linearmodels.shared.covariance import cov_kernel

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "output"

# ------------------------------------------------------------------------------------------------
# Data and pre-processing (spec: "Data", "Pre-Processing"): full sample, r_t = (rM, rE, rV)',
# all treated as excess returns, decimal units as given.
# ------------------------------------------------------------------------------------------------
df = pd.read_csv(DATA / "ICAPMfactors_2024.csv")
if df[["rM", "rE", "rV"]].isna().any().any():
    raise ValueError("missing values in the factors; not covered by the spec")
FACTORS = ["rM", "rE", "rV"]
r = df[FACTORS].to_numpy()                 # (T, 3)
T = r.shape[0]

# ------------------------------------------------------------------------------------------------
# Point estimates (spec: "Basics" 4-5): time averages, then the closed form
#   a = 1 / (1 - E[r]' E[rr']^{-1} E[r]),   b = a E[rr']^{-1} E[r]
# ------------------------------------------------------------------------------------------------
Er = r.mean(axis=0)                        # (3,)
Err = r.T @ r / T                          # (3, 3)
Err_inv_Er = np.linalg.solve(Err, Er)
a_hat = 1 / (1 - Er @ Err_inv_Er)
b_hat = a_hat * Err_inv_Er

# ------------------------------------------------------------------------------------------------
# b times factor volatility (spec: "Output" 2): sigma = sample standard deviation with 1/T
# ------------------------------------------------------------------------------------------------
sigma = r.std(axis=0, ddof=0)
b_sigma = b_hat * sigma

# ------------------------------------------------------------------------------------------------
# Newey-West t-statistics (spec: "Output" 3): joint just-identified GMM in theta = (a, b')' with
#   g_t(theta) = [ (a - b'r_t) r_t (3 rows) ; (a - b'r_t) - 1 ],
#   Var(theta-hat) = D^{-1} S D^{-1}' / T,
# D = d mean(g_t) / d theta', S = Newey-West long-run covariance of g_t (Bartlett kernel) with the
# Newey-West (1994) automatic bandwidth computed on the equally weighted sum of the four moment series.
# ------------------------------------------------------------------------------------------------
M = a_hat - r @ b_hat                       # (T,)
g = np.column_stack([M[:, None] * r, M - 1])   # (T, 4)
assert np.allclose(g.mean(axis=0), 0, atol=1e-12)   # just identified: sample moments are 0 at the estimate

D = np.zeros((4, 4))
D[:3, 0] = Er                              # d/da of mean((a - b'r) r)
D[:3, 1:] = -Err                           # d/db'
D[3, 0] = 1.0                              # d/da of mean(a - b'r - 1)
D[3, 1:] = -Er                             # d/db'

bw = kernel_optimal_bandwidth(g @ np.ones(4), "bartlett")   # equal weights on all moment series
S = cov_kernel(g, kernel_weight_bartlett(bw, T - 1))        # (1/T) sum, Bartlett weights 1 - j/(bw+1)

D_inv = np.linalg.inv(D)
V = D_inv @ S @ D_inv.T / T
se = np.sqrt(np.diag(V))
theta = np.concatenate([[a_hat], b_hat])
tstat = theta / se

# ------------------------------------------------------------------------------------------------
# Output
# ------------------------------------------------------------------------------------------------
OUT.mkdir(exist_ok=True)
res = pd.DataFrame({
    "parameter": ["a", "b_m", "b_E", "b_V"],
    "factor": ["", *FACTORS],
    "estimate": theta,
    "sigma_factor": [np.nan, *sigma],
    "b_times_sigma": [np.nan, *b_sigma],
    "se_nw": se,
    "t_nw": tstat,
    "nw_bandwidth": bw,
    "T": T,
})
res.to_csv(OUT / "q2e_results.csv", index=False, encoding="utf-8")

first = f"{int(df.YEAR.iloc[0])}-{int(df.MONTH.iloc[0]):02d}"
last = f"{int(df.YEAR.iloc[-1])}-{int(df.MONTH.iloc[-1]):02d}"
print(f"Sample: {first} to {last}, T = {T}; Newey-West (1994) automatic bandwidth = {bw}")
print(f"E[M] check: mean(M) = {M.mean():.12f}")
print(res.to_string(index=False))
