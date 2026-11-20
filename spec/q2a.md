# 1. Show that this investor’s optimal consumption satisfies C_t = (1 − δ) · W_t

Let C*_t and \omega^bar*_t be the maximizers of the investor problem. Then,

    log(V_t) = (1 - \delta) * log(C*_t) + \delta / (1 - \gamma) * log(E_t[V^{1-\gamma}_{t+1}])

where (1) W_{t+1} = R_{w, t+1} * (W_t - C*_t), (2) R_{w, t+1} = R_{o, t+1} + \omega^bar*_t' * xR_{t+1}

Differentiating both sides with respect to W_t and applying the envelope theorem (so that C*_t and \omega^bar*_t are held fixed and \partial W_{t+1} / \partial W_t = R_{w, t+1}), we get

    (LHS) \partial_W log(V(W_t)) = \partial_W V(W_t) / V(W_t)
    (RHS) \delta * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * R_{w, t+1}] / E_t[V(W_{t+1})^{1 - \gamma}]


FOC with respect to C_t (using \partial W_{t+1} / \partial C_t = -R_{w, t+1}):

    (1 - \delta) / C*_t + \delta / (1 - \gamma) * E_t[(1 - \gamma) * V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * (-R_{w, t+1})] / E_t[V(W_{t+1})^{1 - \gamma}] = 0
    => (1 - \delta) / C*_t = \delta * E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * R_{w, t+1}] / E_t[V(W_{t+1})^{1 - \gamma}]

FOC with respect to \omega^bar_t (using \partial W_{t+1} / \partial \omega^bar_t = (W_t - C*_t) * xR_{t+1}):

    \delta / (1 - \gamma) * E_t[(1 - \gamma) * V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * (W_t - C*_t) * xR_{t+1}] / E_t[V(W_{t+1})^{1 - \gamma}] = 0
    => E_t[V(W_{t+1})^{-\gamma} * \partial_W V(W_{t+1}) * xR_{t+1}] = 0


Combining the FOC with respect to C_t and the envelope condition (both right-hand sides are identical):

    \partial_W V(W_t) / V(W_t) = (1 - \delta) / C*_t

Using the conjecture that V_t / W_t is independent of W_t (i.e., \partial_W V(W_t) = V(W_t) / W_t):

    1 / W_t = (1 - \delta) / C*_t
    => C*_t = (1 - \delta) * W_t    (2.2)


# 2. Show that this investor’s optimal portfolio allocation satisfies E_t[M_{t+1} * xR_{t+1}] = 0

Now, applying the same conjecture at t+1 (\partial_W V(W_{t+1}) = V(W_{t+1}) / W_{t+1}) to the FOC with respect to \omega^bar_t:

    E_t[V(W_{t+1})^{1 - \gamma} / W_{t+1} * xR_{t+1}] = 0

Define vw_{t+1} = log(V_{t+1} / W_{t+1}), so that V_{t+1} = W_{t+1} * exp(vw_{t+1}). Also, by (2.2), W_{t+1} = R_{w, t+1} * (W_t - C*_t) = \delta * W_t * R_{w, t+1}. Then,

    V(W_{t+1})^{1 - \gamma} / W_{t+1} = W_{t+1}^{-\gamma} * exp((1 - \gamma) * vw_{t+1})
                                      = (\delta * W_t)^{-\gamma} * exp(-\gamma * r_{w, t+1} - (\gamma - 1) * vw_{t+1})

Since (\delta * W_t)^{-\gamma} > 0 is known at time t, it can be divided out:

    E_t[exp(-\gamma * r_{w, t+1} - (\gamma - 1) * vw_{t+1}) * xR_{t+1}] = 0

Multiplying both sides by exp(a_t), where a_t is known at time t:

    0 = E_t[e^{m_{t+1}} * xR_{t+1}]    (2.3)

with

    m_{t+1} = a_t - \gamma * r_{w, t+1} - (\gamma - 1) * vw_{t+1}    (2.4)


# 3. Assuming log returns and vware jointly normally distributed (conditionally), show that Equation 2.3 implies Et[xrj] + 0.5·(Vart[rj]−Vart[ro]) = γ·Covt[rw,xrj] + (γ−1)·Covt[vw,xrj]

Since xR_{j, t+1} = R_{j, t+1} - R_{o, t+1}, Equation 2.3 can be written as

    E_t[e^{m_{t+1}} * R_{j, t+1}] = E_t[e^{m_{t+1}} * R_{o, t+1}]
    => E_t[e^{m_{t+1} + r_{j, t+1}}] = E_t[e^{m_{t+1} + r_{o, t+1}}]

Since m_{t+1} is linear in r_{w, t+1} and vw_{t+1}, joint normality of log returns and vw implies that m_{t+1} + r_{j, t+1} and m_{t+1} + r_{o, t+1} are normal. Using E[e^X] = e^{E[X] + 0.5 * Var[X]} for normal X:

    exp(E_t[m + r_j] + 0.5 * Var_t[m + r_j]) = exp(E_t[m + r_o] + 0.5 * Var_t[m + r_o])

Taking logs on both sides:

    E_t[m] + E_t[r_j] + 0.5 * Var_t[m] + 0.5 * Var_t[r_j] + Cov_t[m, r_j] = E_t[m] + E_t[r_o] + 0.5 * Var_t[m] + 0.5 * Var_t[r_o] + Cov_t[m, r_o]
    => E_t[xr_j] + 0.5 * (Var_t[r_j] - Var_t[r_o]) = -Cov_t[m, xr_j]

where xr_{j, t} = r_{j, t} - r_{o, t}. Plugging in Equation 2.4 (a_t is known at time t, so it drops out of the covariance):

    -Cov_t[m, xr_j] = -Cov_t[a_t - \gamma * r_w - (\gamma - 1) * vw, xr_j] = \gamma * Cov_t[r_w, xr_j] + (\gamma - 1) * Cov_t[vw, xr_j]

Hence,

    E_t[xr_j] + 0.5 * (Var_t[r_j] - Var_t[r_o]) = \gamma * Cov_t[r_w, xr_j] + (\gamma - 1) * Cov_t[vw, xr_j]    (2.5)