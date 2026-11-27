# 1. Plot the Ere(s) function as well as equation (4.8) against S = e^s values

# Inputs (from Task 1)
- Converged PD(s) on the grid s_k = s_low + (k - 1) * (s_max - s_low) / 499,    k = 1, 2, ..., 500.
- The same moment-matched draws X~_n = (\Delta c~_n, \Delta d~_n)', n = 1, ..., N (seed 0, N = 20,000).
- The same interpolation / extrapolation rules as in Task 1 (linear interpolation in S, flat extrapolation outside the grid).

# Model
For each grid point s_k, compute

    E_re(s_k) = (1/N) * \sum_n [(g + \Delta d~_n) + log(1 + PD((1 - \phi) * s_bar + \phi * s_k + \lambda(s_k) * \Delta c~_n)) - log(PD(s_k))]

and the (constant) risk-free rate

    r_f = -log(\delta) + \gamma * g - (\gamma / 2) * (1 - \phi)

# Plot
- Plot E_re(s) and r_f on the same figure against S = exp(s).
- Annualize both by multiplying by 12 (footnote 10).
