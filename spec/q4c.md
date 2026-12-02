# 1. Given the PD(s) function, simulate the CC model economy.

# Inputs (from Task 1)
- Converged PD(s) on the Task 1 grid.
- The same interpolation / extrapolation rules as in Task 1 (linear in s, flat outside the grid).

# Simulation
- Set the random seed to 0.
- Draw (\Delta c~_t, \Delta d~_t)' iid from N(0, \Omega) for t = 1, ..., T with T = 500,000 (Eq. 4.5), where the t-th draw corresponds to month t.
- Initialize s_0 = s_bar.
- For each t = 1, ..., T, compute

    s_t = (1 - \phi) * s_bar + \phi * s_{t-1} + \lambda(s_{t-1}) * \Delta c~_t    (4.9)
    pd_t = log(PD(s_t))    (4.10)
    \Delta d_t = g + \Delta d~_t    (4.11)
    r_{e, t} = \Delta d_t + log(1 + PD(s_t)) - log(PD(s_{t-1}))    (4.12)
    r_f = -log(\delta) + \gamma * g - (\gamma / 2) * (1 - \phi)    (4.13)

# Annual Aggregation
- Number of years: A = floor(T / 12) = 41,666 (the remaining 8 months are dropped).
- For each year a = 1, ..., A, sum over months t = 12 * (a - 1) + 1, ..., 12 * a:

    r_a = \sum_t r_{e, t},    r_{f, a} = 12 * r_f

# Output
- Report, in annual percent: E[r - r_f], \sigma[r - r_f] (sample standard deviation over the A years), and E[r - r_f] / \sigma[r - r_f].
- Compare with the dividend claim in Table 2 of Campbell and Cochrane (1999).
    - 1. E(r - r_f) = 6.52
    - 2. \sigma(r - r_f) = 20.0
    - 3. E(r - r_f) / \sigma(r - r_f) = 0.33


# Comparision with CC

The simulated equity premium, volatility, and Sharpe ratio are lower than those in Campbell and Cochrane (1999, Table 2), but the model still generates a sizable and volatile equity premium with iid consumption growth.
