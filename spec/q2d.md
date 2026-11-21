# 1. Combining this equation with Et[e^m_{t+1} * R_{w,t+1}] = 1, show that vwt satisfies the recursive equation (2.10)

Define v_{t+1} = r_{w, t+1} + vw_{t+1}. From Equation 2.4,

    m_{t+1} + r_{w, t+1} = a_t - \gamma * r_{w, t+1} - (\gamma - 1) * vw_{t+1} + r_{w, t+1} = a_t - (\gamma - 1) * v_{t+1}

Under the assumption that log returns and vw are jointly normal, v_{t+1} is normal. Then, E_t[e^{m_{t+1}} * R_{w, t+1}] = E_t[e^{m_{t+1} + r_{w, t+1}}] = 1 implies

    exp(a_t - (\gamma - 1) * E_t[v] + 0.5 * (\gamma - 1)^2 * Var_t[v]) = 1
    => a_t - (\gamma - 1) * E_t[v] + 0.5 * (\gamma - 1)^2 * Var_t[v] = 0

Plugging in Equation 2.9 and dividing by (\gamma - 1) (assume that \gamma != 1):

    (vw_t - \delta_0) / \delta - E_t[v] + 0.5 * (\gamma - 1) * Var_t[v] = 0
    => vw_t = \delta_0 + \delta * E_t[v] - 0.5 * \delta * (\gamma - 1) * Var_t[v]
    => vw_t = \delta_0 + \delta * E_t[r_w] + \delta * E_t[vw] - 0.5 * \delta * (\gamma - 1) * Var_t[v]    (2.10)


# 2. Show that this equation can be iterated forwards to yield (2.11) part

Shifting Equation 2.10 one period forward:

    vw_{t+1} = \delta_0 + \delta * E_{t+1}[r_{w, t+2}] + \delta * E_{t+1}[vw_{t+2}] - 0.5 * \delta * (\gamma - 1) * Var_{t+1}[v_{t+2}]

Substituting this into the right-hand side of Equation 2.10 and using the law of iterated expectations (E_t[E_{t+1}[.]] = E_t[.]):

    vw_t = \delta_0 * (1 + \delta) + \delta * E_t[r_{w, t+1}] + \delta^2 * E_t[r_{w, t+2}] + \delta^2 * E_t[vw_{t+2}]
           - 0.5 * \delta * (\gamma - 1) * (Var_t[v_{t+1}] + \delta * E_t[Var_{t+1}[v_{t+2}]])

Repeating this substitution m times:

    vw_t = \delta_0 * \sum^{m-1}_{h=0} \delta^h + \sum^m_{h=1} \delta^h * E_t[r_{w, t+h}] + \delta^m * E_t[vw_{t+m}]
           - 0.5 * (\gamma - 1) * \sum^m_{h=1} \delta^h * E_t[Var_{t+h-1}[v_{t+h}]]

Assuming lim_{m -> inf} \delta^m * E_t[vw_{t+m}] = 0 and letting m -> inf (with 0 < \delta < 1):

    vw_t = \delta_0 / (1 - \delta) + \sum^inf_{h=1} \delta^h * E_t[r_{w, t+h}] - 0.5 * (\gamma - 1) * \sum^inf_{h=1} \delta^h * E_t[Var_{t+h-1}[v_{t+h}]]


Taking E_{t-1}[.] on both sides of the expression for vw_t and using the law of iterated expectations (E_{t-1}[E_t[.]] = E_{t-1}[.]):

    E_{t-1}[vw_t] = \delta_0 / (1 - \delta) + \sum^inf_{h=1} \delta^h * E_{t-1}[r_{w, t+h}] - 0.5 * (\gamma - 1) * \sum^inf_{h=1} \delta^h * E_{t-1}[Var_{t+h-1}[v_{t+h}]]

Subtracting this from vw_t (the constant \delta_0 / (1 - \delta) cancels out):

    vw~_t = vw_t - E_{t-1}[vw_t]
          = (E_t - E_{t-1})[\sum^inf_{h=1} \delta^h * r_{w, t+h}] - ((\gamma - 1) / 2) * (E_t - E_{t-1})[\sum^inf_{h=1} \delta^h * Var_{t+h-1}[v]]
          = N_{E, t} - ((\gamma - 1) / 2) * N_{V, t}    (2.11)


# 3. Explain why the ICAPM is generally viewed as having as risk factors (i) a market risk factor and (ii) other risk factors that capture “Investment Opportunities”.

From Equation 2.11 (shifted one period forward), vw~_{t+1} = N_{E, t+1} - ((\gamma - 1) / 2) * N_{V, t+1}. Since E_t[vw_{t+1}] is known at time t, Cov_t[vw, xr_j] = Cov_t[vw~_{t+1}, xr_j]. Substituting into Equation 2.8:

    E_t[xr_j] = -0.5 * (Var_t[r_j] - Var_t[r_o]) + \gamma * Cov_t[r_w, xr_j] + (\gamma - 1) * Cov_t[N_{E, t+1}, xr_j] - ((\gamma - 1)^2 / 2) * Cov_t[N_{V, t+1}, xr_j]

Thus, the expected return of asset j is determined by its covariance with three factors:

    (i) Market risk factor: r_w, which is the market return due to market clearing.
    (ii) Investment opportunity factors: N_E (news about future expected market returns) and N_V (news about future volatility). These capture changes in future investment opportunities.