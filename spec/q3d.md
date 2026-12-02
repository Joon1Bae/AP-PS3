# 1. Show that this investor’s optimal consumption and portfolio allocation satisfy (3.13), (3.14), and (3.15)

Let C*_t and \omega^bar*_t be the maximizers of the investor problem. Then,

    V(W_t) = [(1 - \delta) * C*_t^{1 - 1/\psi} + \delta * (E_t[V(W_{t+1})^{1 - \gamma}])^{(1 - 1/\psi) / (1 - \gamma)}]^{1 / (1 - 1/\psi)}

where (1) W_{t+1} = R_{w, t+1} * (W_t - C*_t), (2) R_{w, t+1} = R_{o, t+1} + \omega^bar*_t' * xR_{t+1}

Note that [...]^{1 / (1 - 1/\psi) - 1} = V(W_t)^{1/\psi}.

FOC with respect to C_t (using \partial W_{t+1} / \partial C_t = -R_{w, t+1}):

    V(W_t)^{1/\psi} * [(1 - \delta) * C*_t^{-1/\psi} - \delta * (E_t[V(W_{t+1})^{1 - \gamma}])^{(\gamma - 1/\psi) / (1 - \gamma)} * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * R_{w, t+1}]] = 0
    => (1 - \delta) * C*_t^{-1/\psi} = \delta * (E_t[V(W_{t+1})^{1 - \gamma}])^{(\gamma - 1/\psi) / (1 - \gamma)} * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * R_{w, t+1}]

Envelope condition (holding C*_t and \omega^bar*_t fixed, so that \partial W_{t+1} / \partial W_t = R_{w, t+1}):

    \partial_W V(W_t) = V(W_t)^{1/\psi} * \delta * (E_t[V(W_{t+1})^{1 - \gamma}])^{(\gamma - 1/\psi) / (1 - \gamma)} * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * R_{w, t+1}]

The last two terms are the right-hand side of the FOC with respect to C_t. Hence,

    \partial_W V(W_t) = (1 - \delta) * V(W_t)^{1/\psi} * C*_t^{-1/\psi}

which holds for every t, so that \partial_W V(W_{t+1}) = (1 - \delta) * V(W_{t+1})^{1/\psi} * C*_{t+1}^{-1/\psi}.

Substituting into the FOC with respect to C_t and dividing by (1 - \delta) * C*_t^{-1/\psi}:

    1 = E_t[\delta * (C*_{t+1} / C*_t)^{-1/\psi} * (V(W_{t+1}) / (E_t[V(W_{t+1})^{1 - \gamma}])^{1 / (1 - \gamma)})^{1/\psi - \gamma} * R_{w, t+1}]
      = E_t[e^{m_{t+1}} * R_{w, t+1}]    (3.13)

with

    e^{m_{t+1}} = \delta * (C*_{t+1} / C*_t)^{-1/\psi} * (V(W_{t+1}) / (E_t[V(W_{t+1})^{1 - \gamma}])^{1 / (1 - \gamma)})^{1/\psi - \gamma}


FOC with respect to \omega^bar_t (using \partial W_{t+1} / \partial \omega^bar_t = (W_t - C*_t) * xR_{t+1}):

    \delta * V(W_t)^{1/\psi} * (E_t[V(W_{t+1})^{1 - \gamma}])^{(1 - 1/\psi) / (1 - \gamma) - 1} * (W_t - C*_t) * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * xR_{t+1}] = 0

Since all terms outside the last expectation are positive and known at time t,

    E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * xR_{t+1}] = 0

Substituting \partial_W V(W_{t+1}) = (1 - \delta) * V(W_{t+1})^{1/\psi} * C*_{t+1}^{-1/\psi} and multiplying by \delta * C*_t^{1/\psi} * (E_t[V(W_{t+1})^{1 - \gamma}])^{-(1/\psi - \gamma) / (1 - \gamma)} / (1 - \delta) (known at time t):

    0 = E_t[\delta * (C*_{t+1} / C*_t)^{-1/\psi} * (V(W_{t+1}) / (E_t[V(W_{t+1})^{1 - \gamma}])^{1 / (1 - \gamma)})^{1/\psi - \gamma} * xR_{t+1}]
      = E_t[e^{m_{t+1}} * xR_{t+1}]    (3.14)

Log SDF. Taking logs of e^{m_{t+1}}:

    m_{t+1} = log(\delta) - (1/\psi) * \Delta c_{t+1} + (1/\psi - \gamma) * (log(V_{t+1}) - log(E_t[V_{t+1}^{1 - \gamma}]) / (1 - \gamma))

Define vc_{t+1} = log(V_{t+1} / C_{t+1}), so that log(V_{t+1}) = c_t + \Delta c_{t+1} + vc_{t+1}. Then,

    m_{t+1} = log(\delta) - (1/\psi) * \Delta c_{t+1} + (1/\psi - \gamma) * (c_t + \Delta c_{t+1} + vc_{t+1} - log(E_t[V_{t+1}^{1 - \gamma}]) / (1 - \gamma))
            = a^{(vc)}_t - \gamma * \Delta c_{t+1} - (\gamma - 1/\psi) * vc_{t+1}    (3.15)

where a^{(vc)}_t = log(\delta) + (1/\psi - \gamma) * (c_t - log(E_t[V_{t+1}^{1 - \gamma}]) / (1 - \gamma)) is known at time t.

# 2. Explain the intuition for how the LRR model induces a higher equity premium than the canonical CCAPM


LRR SDF. Since E_t[vc_{t+1}] is known at time t, write vc_{t+1} = E_t[vc_{t+1}] + vc~_{t+1} and absorb E_t[vc_{t+1}] into the constant. Using Equation 3.16 (shifted one period forward), vc~_{t+1} = N_{\Delta c, t+1} - ((\gamma - 1) / 2) * N_{V, t+1}, so Equation 3.15 becomes

    m_{t+1} = a^{(LRR)}_t - \gamma * \Delta c_{t+1} - (\gamma - 1/\psi) * N_{\Delta c, t+1} + 0.5 * (\gamma - 1/\psi) * (\gamma - 1) * N_{V, t+1}

Equity premium. Assume a risk-free asset exists and that m_{t+1} and log returns are jointly normal. From 1 = E_t[e^{m_{t+1} + r_{e, t+1}}] and 1 = E_t[e^{m_{t+1} + r_{f, t}}]:

    E_t[m_{t+1}] + E_t[r_e] + 0.5 * Var_t[m_{t+1} + r_e] = 0
    E_t[m_{t+1}] + r_{f, t} + 0.5 * Var_t[m_{t+1}] = 0

Subtracting the second from the first:

    log(E_t[R_e]) - log(R_{f, t}) = E_t[r_e - r_f] + 0.5 * Var_t[r_e] = -Cov_t[m_{t+1}, r_e]

Plugging in Equation 3.15:

    E_t[r_e - r_f] + 0.5 * Var_t[r_e] = \gamma * Cov_t[\Delta c, r_e] + (\gamma - 1/\psi) * Cov_t[vc, r_e]

and, using the LRR SDF above,

    E_t[r_e - r_f] + 0.5 * Var_t[r_e] = \gamma * Cov_t[\Delta c, r_e] + (\gamma - 1/\psi) * Cov_t[N_{\Delta c}, r_e] - 0.5 * (\gamma - 1/\psi) * (\gamma - 1) * Cov_t[N_V, r_e]


The LRR model adds two priced risks. Equity falls on bad long-run growth news and on higher volatility news, so Cov_t[N_{\Delta c}, r_e] > 0 and Cov_t[N_V, r_e] < 0. With \gamma > 1/\psi and \gamma > 1, both terms raise the equity premium. Since N_{\Delta c} reflects persistent growth shocks, its covariance with equity is large. Hence, a moderate \gamma suffices.


If \gamma = 1/\psi, then (1/\psi - \gamma) = 0, so a^{(vc)}_t = log(\delta) and the vc term drops out. Hence, m_{t+1} = log(\delta) - \gamma * \Delta c_{t+1}, which is Equation 3.5.