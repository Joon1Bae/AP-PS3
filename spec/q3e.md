# 1. Show that this investor’s optimal consumption and portfolio allocation satisfy (3.18) and (3.19)

Let C*_t and \omega^bar*_t be the maximizers of the investor problem. Then,

    V(W_t, H_t) = (C*_t - H_t)^{1 - \gamma} / (1 - \gamma) + \delta * E_t[V(W_{t+1}, H_{t+1})]

where (1) W_{t+1} = R_{w, t+1} * (W_t - C*_t), (2) R_{w, t+1} = R_{o, t+1} + \omega^bar*_t' * xR_{t+1}

Since the habit is external, H_t and H_{t+1} are not affected by the investor's choices or by W_t.

FOC with respect to C_t (using \partial W_{t+1} / \partial C_t = -R_{w, t+1}):

    (C*_t - H_t)^{-\gamma} - \delta * E_t[\partial_W V(W_{t+1}, H_{t+1}) * R_{w, t+1}] = 0

FOC with respect to \omega^bar_t (using \partial W_{t+1} / \partial \omega^bar_t = (W_t - C*_t) * xR_{t+1}):

    \delta * (W_t - C*_t) * E_t[\partial_W V(W_{t+1}, H_{t+1}) * xR_{t+1}] = 0
    => E_t[\partial_W V(W_{t+1}, H_{t+1}) * xR_{t+1}] = 0

Envelope condition (holding C*_t and \omega^bar*_t fixed):

    \partial_W V(W_t, H_t) = \delta * E_t[\partial_W V(W_{t+1}, H_{t+1}) * R_{w, t+1}]

Combining the FOC with respect to C_t and the envelope condition:

    \partial_W V(W_t, H_t) = (C*_t - H_t)^{-\gamma}

which holds for every t, so that \partial_W V(W_{t+1}, H_{t+1}) = (C*_{t+1} - H_{t+1})^{-\gamma}.

Substituting into the FOC with respect to C_t and dividing by (C*_t - H_t)^{-\gamma}:

    1 = E_t[\delta * ((C*_{t+1} - H_{t+1}) / (C*_t - H_t))^{-\gamma} * R_{w, t+1}] = E_t[M_{t+1} * R_{w, t+1}]    (3.18)

Substituting into the FOC with respect to \omega^bar_t and multiplying by \delta / (C*_t - H_t)^{-\gamma} (known at time t):

    0 = E_t[\delta * ((C*_{t+1} - H_{t+1}) / (C*_t - H_t))^{-\gamma} * xR_{t+1}] = E_t[M_{t+1} * xR_{t+1}]    (3.19)

Since S_t = (C_t - H_t) / C_t, we have C_t - H_t = C_t * S_t. Hence,

    M_{t+1} = \delta * (C_{t+1} * S_{t+1} / (C_t * S_t))^{-\gamma} = \delta * (C_{t+1} / C_t * S_{t+1} / S_t)^{-\gamma}    (3.20)