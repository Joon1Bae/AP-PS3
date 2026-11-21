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