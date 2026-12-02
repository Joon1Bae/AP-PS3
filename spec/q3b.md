# 1. Show that 1 = Et[e^m_{t+1} * R_{f,t}] = Et[e^m_{t+1} * R_{e,t+1}] implies (3.6) and (3.7)

Since log returns and \Delta c are jointly normal, m_{t+1} = log(\delta) - \gamma * \Delta c_{t+1} is normal, and we use E_t[e^X] = e^{E_t[X] + 0.5 * Var_t[X]} for normal X.

(1) Risk-free asset. Since r_{f, t} is known at time t,

    1 = E_t[e^{m_{t+1} + r_{f, t}}] = exp(r_{f, t} + log(\delta) - \gamma * E_t[\Delta c] + 0.5 * \gamma^2 * Var_t[\Delta c])
    => r_{f, t} = -log(\delta) + \gamma * E_t[\Delta c] - 0.5 * \gamma^2 * Var_t[\Delta c]    (3.6)

(2) Equity market index.

    1 = E_t[e^{m_{t+1} + r_{e, t+1}}] = exp(log(\delta) - \gamma * E_t[\Delta c] + E_t[r_e] + 0.5 * Var_t[r_e - \gamma * \Delta c])
    => E_t[r_e] + 0.5 * Var_t[r_e] = -log(\delta) + \gamma * E_t[\Delta c] - 0.5 * \gamma^2 * Var_t[\Delta c] + \gamma * Cov_t[\Delta c, r_e]

Subtracting (3.6) from (2), and using that r_{f, t} is known at time t (so Var_t[r_e] = Var_t[xr_e] and Cov_t[\Delta c, r_e] = Cov_t[\Delta c, xr_e]) with xr_{e, t+1} = r_{e, t+1} - r_{f, t}:

    E_t[xr_e] + 0.5 * Var_t[xr_e] = \gamma * Cov_t[\Delta c, xr_e]    (3.7)


# 2. Explain the intuition for how each component of Equation 3.6 affects the risk-free rate and the intuition for how γ and Covt[∆c,xre] affect the equity premium


Intuition for Equation 3.6 (the consumption path is fixed by the endowment, so r_{f, t} adjusts to clear the market):

1. \delta: A higher \delta lowers r_{f, t}. A more patient investor wants to save more, which raises the price of the risk-free asset and lowers its return.

2. E_t[\Delta c]: A higher E_t[\Delta c] raises r_{f, t}. With higher future consumption, tomorrow's marginal utility is lower, so the investor wants to borrow. r_{f, t} must rise to make the investor willing to save.

3. Var_t[\Delta c]: A higher Var_t[\Delta c] lowers r_{f, t} (precautionary saving). Since marginal utility is convex, higher variance raises expected future marginal utility, so the investor wants to save more. r_{f, t} must fall to offset this.


Intuition for Equation 3.7 (the investor must hold the equity market in equilibrium, so its expected return adjusts):

1. \gamma: A higher \gamma raises the equity premium (given Cov_t[\Delta c, xr_e] > 0). A more risk-averse investor requires a higher expected excess return to keep holding equity.

2. Cov_t[\Delta c, xr_e]: A higher covariance raises the equity premium. Such equity pays off when consumption is high (marginal utility is low), so it is a poor hedge and less valuable to the investor. Its expected excess return must rise to compensate.


# 3. Then, explain the “Equity Premium Puzzle” using Equation 3.7.

In the data, the equity premium (left-hand side of Equation 3.7) is large, while Cov_t[\Delta c, xr_e] is very small because consumption growth is smooth and only weakly correlated with equity returns. Hence, Equation 3.7 requires an implausibly large \gamma to match the equity premium. Even if we accept this large \gamma, plugging it into Equation 3.6 requires an implausible \delta to match the low risk-free rate. The model can fit the data only with implausible values of both risk aversion and time preference.

# 4. Finally, also use Equation 3.7 to explain why the canonical CCAPM cannot produce the level of equity premium volatility that is needed to explain the “Excess Volatility Puzzle” we learned about in Module 1

From Module 1, pd_t variation mostly comes from time variation in E_t[xr_e]. By Equation 3.7, E_t[xr_e] ≈ \gamma * Cov_t[\Delta c, xr_e]. Since \gamma is constant and consumption growth is smooth and close to iid, Cov_t[\Delta c, xr_e] is nearly constant. Hence, the equity premium is nearly constant and cannot generate the observed pd_t volatility.

A larger \gamma does not help. Taking the unconditional mean and standard deviation of Equation 3.7 over time,

    E[E_t[xr_e]] ≈ \gamma * E[Cov_t[\Delta c, xr_e]],    \sigma(E_t[xr_e]) ≈ \gamma * \sigma(Cov_t[\Delta c, xr_e])

so that

    \sigma(E_t[xr_e]) / E[E_t[xr_e]] ≈ \sigma(Cov_t[\Delta c, xr_e]) / E[Cov_t[\Delta c, xr_e]]

does not depend on \gamma. Since \gamma scales the level and the volatility of the equity premium proportionally, it cannot match both at the same time.