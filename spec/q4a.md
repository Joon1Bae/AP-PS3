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
- 500 grid points equally spaced in s = log(S):

    s_k = s_low + (k - 1) * (s_max - s_low) / 499,    k = 1, 2, ..., 500

  with s_low = log(10^{-30}) and s_max = s_bar + 0.5 * (1 - S_bar^2).

- Corresponding surplus ratios: S_k = exp(s_k)

# Interpolation / Extrapolation
- Space for interpolation / extrapolation: s
- Interpolation between grid points: linear
- Extrapolation outside the grid: flat, i.e., PD(s') = PD(s_1) if s' < s_1 and PD(s') = PD(s_max) if s' > s_max

# Initial Guess
- PD(s) = 0 for all grid points.

# Expectation (Monte Carlo w/ Moment Matching)
- Draw (\Delta c~, \Delta d~) iid from N(0, \Omega) once, and keep the same draws fixed across all iterations, with

    \Omega = [\sigma_c^2, \rho_{c, d} * \sigma_c * \sigma_d; \rho_{c, d} * \sigma_c * \sigma_d, \sigma_d^2]

- Number of draws: N = 20,000
- Set the random seed to 0.

- Use "Moment matching": transform the draws so that their sample mean is exactly 0 and their sample covariance is exactly \Omega.

- Use the transformed draws X~_n, fixed across all iterations, to compute the expectation as the sample average.

# Interpolation / Extrapolation
- Space for interpolation / extrapolation: S
- Interpolation between grid points: linear
- Extrapolation outside the grid: flat, i.e., PD(S') = PD(S_1) if S' < S_1 and PD(S') = PD(S_max) if S' > S_max

# Iteration
- Update PD(s) on the grid using the functional equation until convergence.
- Convergence criterion: max over grid points of |PD_new(s) - PD_old(s)| / |PD_old(s)| < 0.00001


# Plot (Task 2)
- Plot PD(s) against S = exp(s), with PD in monthly units (price over monthly dividend; not annualized).


# Output
- With the solved PD, you should plot the PD(s) function against S = e^s values. For now, you don't have to list the figure 3 by CC side by side.