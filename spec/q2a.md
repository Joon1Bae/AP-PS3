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