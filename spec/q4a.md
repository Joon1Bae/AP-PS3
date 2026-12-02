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
- PD(s) = 1 for all grid points.

# Expectation (Quadrature)
- Use quadrature with n = 20 nodes per dimension (n x n = 400 scenarios in total).
- Nodes and weights: (z_i, w_i), i = 1, ..., n, from numpy.polynomial.hermite_e.hermegauss(n)
- For each pair (i, j), construct the shocks

    (\Delta c~_{ij}, \Delta d~_{ij})' = L * (z_i, z_j)'

  where L is the Cholesky factor of \Omega (\Omega = L * L'), with

    \Omega = [\sigma_c^2, \rho_{c, d} * \sigma_c * \sigma_d; \rho_{c, d} * \sigma_c * \sigma_d, \sigma_d^2]

- Use w_i / sqrt(2*pi), so the weights sum to 1 in each dimension and the double sum is a true expectation under N(0, I)

- Compute the expectation as the weighted sum over all pairs:

    E[h(\Delta c~, \Delta d~)] = \sum_i \sum_j w_i * w_j * h(\Delta c~_{ij}, \Delta d~_{ij})

# Iteration
- Update PD(s) on the grid using the functional equation until convergence.
- Convergence criterion: max over grid points of |PD_new(s) - PD_old(s)| / |PD_old(s)| < 0.00001
- Maximum number of iterations: 20,000. If reached without convergence, stop and print a warning.
- Progress log: every 500 iterations, print the iteration count, the max relative change, and the min and max of PD over the grid.


# Plot and Output (Task 2)
- Solve and store PD(s) in monthly units (price over monthly dividend), since Q4(b) and Q4(c) use it as is.
- For the plot and any reported table only, annualize PD by dividing it by 12 (price over annual dividend), following the convention in Campbell and Cochrane (1999).
- Plot PD(s)/12 against S = exp(s). Label the y-axis as "PD(s), price over annual dividend".
- For now, you don't have to put Figure 3 of CC side by side.


# Comparision with CC figure in the Lecture notes

As in Campbell and Cochrane (1999, Figure 3), PD(s) increases in S, but level in my output is higher (about 38 vs. 25 at S_max in annual units).