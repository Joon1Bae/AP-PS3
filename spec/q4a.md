# 1. Solve numerically for the PDt = Pt/Dt ratio in the CC model through function iteration

# Calibration (monthly, given in the problem)
- g = 0.0189 / 12
- \sigma_c = 0.0150 / sqrt(12)
- \sigma_d = 0.112 / sqrt(12)
- \rho_{c, d} = 0.2
- \phi = 0.87^{1/12}
- \delta = 0.89^{1/12}
- \gamma = 2.00
- S_bar = 0.057, s_bar = log(S_bar)

# Model
Solve for PD(s) from the functional equation

    PD(s) = E[f(s, \Delta c~, \Delta d~) * (1 + PD((1 - \phi) * s_bar + \phi * s + \lambda(s) * \Delta c~))]

where

    f(s, \Delta c~, \Delta d~) = exp(log(\delta) + (1 - \gamma) * g + \gamma * (1 - \phi) * (s - s_bar) - \gamma * (1 + \lambda(s)) * \Delta c~ + \Delta d~)

    \lambda(s) = (1 / S_bar) * sqrt(1 - 2 * (s - s_bar)) - 1    if s <= s_max
               = 0                                              if s >= s_max

    s_max = s_bar + 0.5 * (1 - S_bar^2),    S_max = exp(s_max)

# Grid
- 20 grid points equally spaced in S, excluding S = 0:

    S_k = k * S_max / 20,    k = 1, 2, ..., 20

- Corresponding state values: s_k = log(S_k)

# Initial Guess
- PD(s) = 0 for all grid points.

# Expectation (Monte Carlo)
- Draw (\Delta c~, \Delta d~) iid from N(0, \Omega) once, and keep the same draws fixed across all iterations, with

    \Omega = [\sigma_c^2, \rho_{c, d} * \sigma_c * \sigma_d; \rho_{c, d} * \sigma_c * \sigma_d, \sigma_d^2]

- Number of draws: N = 100

# Interpolation / Extrapolation
- Extrapolation outside the grid: linear
- Interpolation between grid points: linear
- Space for interpolation / extrapolation: S

# Iteration
- Update PD(s) on the grid using the functional equation until convergence.
- Convergence criterion: max over grid points of |PD_new(s) - PD_old(s)| / |PD_old(s)| < 0.001