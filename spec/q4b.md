# 1. Plot the Ere(s) function as well as equation (4.8) against S = e^s values

# Inputs (from Task 1)
- Converged PD(s) on the Task 1 grid.
- The same Gauss-Hermite nodes, weights, and shocks (\Delta c~_{ij}, \Delta d~_{ij}) as in Task 1.
- The same interpolation / extrapolation rules as in Task 1.

# Model
For each grid point s_k, compute

    E_re(s_k) = \sum_i \sum_j w_i * w_j * [(g + \Delta d~_{ij}) + log(1 + PD((1 - \phi) * s_bar + \phi * s_k + \lambda(s_k) * \Delta c~_{ij})) - log(PD(s_k))]

and the (constant) risk-free rate

    r_f = -log(\delta) + \gamma * g - (\gamma / 2) * (1 - \phi)

# Plot
- Plot E_re(s) and r_f on the same figure against S = exp(s).
- Annualize both by multiplying by 12 (footnote 10).


# Interpolation / Extrapolation
- Space for interpolation / extrapolation: s
- Interpolation between grid points: linear
- Extrapolation outside the grid: flat, i.e., PD(s') = PD(s_1) if s' < s_1 and PD(s') = PD(s_max) if s' > s_max


# Comparision with CC figure in the Lecture notes

As in Campbell and Cochrane (1999, Figure 4), E_re(s) decreases in S and falls to about the level of r_f near S_max, although expected returns in my figure are lower at low S.