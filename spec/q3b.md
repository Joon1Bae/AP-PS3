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