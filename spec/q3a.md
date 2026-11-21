# 1. Show that this investor’s optimal consumption and portfolio allocation satisfy (3.2), (3.3), and (3.4)

Let C*_t and \omega^bar*_t be the maximizers of the investor problem. Then,

    V(W_t) = C*_t^{1 - \gamma} / (1 - \gamma) + \delta * E_t[V(W_{t+1})]

where (1) W_{t+1} = R_{w, t+1} * (W_t - C*_t), (2) R_{w, t+1} = R_{o, t+1} + \omega^bar*_t' * xR_{t+1}

FOC with respect to C_t (using \partial W_{t+1} / \partial C_t = -R_{w, t+1}):

    C*_t^{-\gamma} - \delta * E_t[\partial_W V(W_{t+1}) * R_{w, t+1}] = 0
    => C*_t^{-\gamma} = \delta * E_t[\partial_W V(W_{t+1}) * R_{w, t+1}]

FOC with respect to \omega^bar_t (using \partial W_{t+1} / \partial \omega^bar_t = (W_t - C*_t) * xR_{t+1}):

    \delta * E_t[\partial_W V(W_{t+1}) * (W_t - C*_t) * xR_{t+1}] = 0
    => E_t[\partial_W V(W_{t+1}) * xR_{t+1}] = 0

Envelope condition (differentiating with respect to W_t, holding C*_t and \omega^bar*_t fixed, so that \partial W_{t+1} / \partial W_t = R_{w, t+1}):

    \partial_W V(W_t) = \delta * E_t[\partial_W V(W_{t+1}) * R_{w, t+1}]

Combining the FOC with respect to C_t and the envelope condition (both right-hand sides are identical):

    \partial_W V(W_t) = C*_t^{-\gamma}

which holds for every t, so that \partial_W V(W_{t+1}) = C*_{t+1}^{-\gamma}.

Substituting into the FOC with respect to C_t and dividing by C*_t^{-\gamma}:

    1 = E_t[\delta * (C*_{t+1} / C*_t)^{-\gamma} * R_{w, t+1}] = E_t[M_{t+1} * R_{w, t+1}]    (3.2)

Substituting into the FOC with respect to \omega^bar_t and multiplying by \delta / C*_t^{-\gamma} (known at time t):

    0 = E_t[\delta * (C*_{t+1} / C*_t)^{-\gamma} * xR_{t+1}] = E_t[M_{t+1} * xR_{t+1}]    (3.3)

with

    M_{t+1} = \delta * (C*_{t+1} / C*_t)^{-\gamma}    (3.4)