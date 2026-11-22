"""Q1(e)(1): principal components of the 25 Size/BM portfolios regressed on the FF3 factors.

Implements the student's specification in spec/q1e.md (data, pre-processing, regressions, and the
"Additional Decisions" section). Run from the repository root:

    uv run python src/q1e.py

Outputs (UTF-8):
    output/q1e_table.tex     LaTeX table included in tex/ps3_solution.tex
    output/q1e_results.csv   the same estimates in machine-readable form
"""

from io import StringIO
from pathlib import Path

import numpy as np
import pandas as pd
from linearmodels.iv import IV2SLS

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "output"


# ------------------------------------------------------------------------------------------------
# Data loading (spec: "Data")
# ------------------------------------------------------------------------------------------------
def read_ff_block(path: Path, header_line: str | None = None, title: str | None = None) -> pd.DataFrame:
    """Read one monthly block of a Kenneth French CSV file.

    The block starts at the line after `title` (if given) or at the first line equal to
    `header_line`, and ends at the first blank line. Only rows with a YYYYMM index are kept.
    """
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if title is not None:
        start = next(i for i, l in enumerate(lines) if l.strip() == title) + 1
    else:
        start = next(i for i, l in enumerate(lines) if l.strip() == header_line)
    end = next((i for i in range(start + 1, len(lines)) if not lines[i].strip()), len(lines))
    df = pd.read_csv(StringIO("\n".join(lines[start:end])), index_col=0)
    df.index = df.index.astype(str).str.strip()
    df = df[df.index.str.fullmatch(r"\d{6}")]
    df.index = pd.PeriodIndex(df.index, freq="M")
    df.columns = df.columns.str.strip()
    return df.astype(float)


ports = read_ff_block(DATA / "25_Portfolios_5x5.csv",
                      title="Average Value Weighted Returns -- Monthly")   # value weighted, % / month
ff = read_ff_block(DATA / "F-F_Research_Data_Factors.csv", header_line=",Mkt-RF,SMB,HML,RF")

# Spec: full sample from Jul 1926 to the latest date (common months of both files).
idx = ports.index.intersection(ff.index)
ports, ff = ports.loc[idx], ff.loc[idx]
if (ports <= -99.99).any().any():
    raise ValueError("missing-value codes found in the portfolio returns; not covered by the spec")

# ------------------------------------------------------------------------------------------------
# Pre-processing (spec: "Pre-Processing" and "Additional Decisions" 1, 2, 4)
# ------------------------------------------------------------------------------------------------
# Step 2: excess returns, in percent per month (Decision 4).
xr = ports.sub(ff["RF"], axis=0)

# Step 3 / Decision 1: eigenvectors of the sample covariance matrix of the 25 excess returns;
# each PC is the loadings times the raw (not demeaned) excess returns.
cov = np.cov(xr.to_numpy(), rowvar=False)
eigval, eigvec = np.linalg.eigh(cov)
order = np.argsort(eigval)[::-1][:3]
loadings = eigvec[:, order]
# Decision 2: flip each eigenvector so that its 25 loadings sum to a positive number.
loadings = loadings * np.sign(loadings.sum(axis=0))
pcs = pd.DataFrame(xr.to_numpy() @ loadings, index=xr.index, columns=["PC1", "PC2", "PC3"])

# Step 4: normalize each PC to the volatility of Mkt-RF (multiply by sigma_Mkt / sigma_PC).
pcs = pcs * (ff["Mkt-RF"].std() / pcs.std())

# ------------------------------------------------------------------------------------------------
# Regressions (spec: "Basics"; Decision 3: Newey-West (1994) automatic bandwidth, Bartlett kernel)
# ------------------------------------------------------------------------------------------------
MODELS = {"CAPM": ["Mkt-RF"], "FF3": ["Mkt-RF", "SMB", "HML"]}

rows = []
for model, factors in MODELS.items():
    X = ff[factors].copy()
    X.insert(0, "alpha", 1.0)
    for pc in pcs.columns:
        res = IV2SLS(pcs[pc], X, None, None).fit(cov_type="kernel", kernel="bartlett")
        # bandwidth=None (default) -> automatic Newey-West (1994) bandwidth for this regression.
        bw = res.cov_config["bandwidth"]
        k = len(factors)
        r2_adj = 1 - (1 - res.rsquared) * (res.nobs - 1) / (res.nobs - k - 1)
        for name in X.columns:
            rows.append({"model": model, "pc": pc, "term": name, "coef": res.params[name],
                         "t_nw": res.tstats[name], "r2_adj": r2_adj, "nw_bandwidth": bw,
                         "nobs": res.nobs})

results = pd.DataFrame(rows)

# ------------------------------------------------------------------------------------------------
# Output
# ------------------------------------------------------------------------------------------------
OUT.mkdir(exist_ok=True)
results.to_csv(OUT / "q1e_results.csv", index=False, encoding="utf-8")

TERM_TEX = {"alpha": r"$\alpha$", "Mkt-RF": r"$\beta_{Mkt}$", "SMB": r"$\beta_{SMB}$",
            "HML": r"$\beta_{HML}$"}


def panel(model: str, factors: list[str]) -> list[str]:
    terms = ["alpha"] + factors
    sub = results[results.model == model]
    out = []
    for pc in pcs.columns:
        r = sub[sub.pc == pc].set_index("term")
        coef = " & ".join(f"${r.loc[t, 'coef']:.3f}$" for t in terms)
        tst = " & ".join(f"$({r.loc[t, 't_nw']:.2f})$" for t in terms)
        pad = " & " * (3 - len(factors))
        out.append(f"{pc} & {coef}{pad} & {r['r2_adj'].iloc[0]:.3f} & {int(r['nw_bandwidth'].iloc[0])} \\\\")
        out.append(f" & {tst}{pad} & & \\\\[2pt]")
    return out


T = len(xr)
first, last = xr.index[0].strftime("%b %Y"), xr.index[-1].strftime("%b %Y")
tex = [
    "% Generated by src/q1e.py -- do not edit by hand.",
    r"\begin{table}[htbp]",
    r"\centering\small",
    r"\caption{Q1(e)(1): regressions of the first three principal components of the 25 Size/BM"
    r" portfolio excess returns on the Fama--French factors.}",
    r"\label{tab:q1e}",
    r"\begin{tabular}{lrrrrrr}",
    r"\toprule",
    r" & $\alpha$ & $\beta_{Mkt}$ & $\beta_{SMB}$ & $\beta_{HML}$ & $R^2_{adj}$ & NW lags \\",
    r"\midrule",
    r"\multicolumn{7}{l}{\textit{Panel A: (ii) market model}} \\[2pt]",
    *panel("CAPM", MODELS["CAPM"]),
    r"\midrule",
    r"\multicolumn{7}{l}{\textit{Panel B: (iii) three-factor regression}} \\[2pt]",
    *panel("FF3", MODELS["FF3"]),
    r"\bottomrule",
    r"\end{tabular}",
    r"\par\smallskip",
    r"\parbox{0.92\linewidth}{\footnotesize "
    f"Monthly data, {first}--{last} ($T = {T}$). Returns in percent per month; $\\alpha$ in percent "
    r"per month. Each PC is scaled to the volatility of Mkt-RF. Newey--West t-statistics in "
    r"parentheses, Bartlett kernel with the Newey--West (1994) automatic bandwidth chosen for each "
    r"regression (``NW lags'').}",
    r"\end{table}",
]
(OUT / "q1e_table.tex").write_text("\n".join(tex) + "\n", encoding="utf-8")

print(f"Sample: {first} - {last}, T = {T}")
print(results.to_string(index=False))
