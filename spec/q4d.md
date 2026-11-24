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