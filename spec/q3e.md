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



# 2. Show that the exogenous st = log(St) specification in Campbell and Cochrane (1999) given by (3.21) allows us to write the log SDF as (3.22).

Taking logs of Equation 3.20 (with \Delta c_{t+1} = log(C_{t+1} / C_t) and \Delta s_{t+1} = s_{t+1} - s_t):

    m_{t+1} = log(\delta) - \gamma * \Delta c_{t+1} - \gamma * \Delta s_{t+1}

From Equation 3.21 (where s_bar denotes the steady-state value of s_t),

    \Delta s_{t+1} = (1 - \phi) * s_bar + \phi * s_t + \lambda(s_t) * \Delta c~_{t+1} - s_t = (1 - \phi) * (s_bar - s_t) + \lambda(s_t) * \Delta c~_{t+1}

Also, \Delta c_{t+1} = E_t[\Delta c_{t+1}] + \Delta c~_{t+1} = g + \Delta c~_{t+1}, where \Delta c~_{t+1} is the consumption growth shock. Substituting both:

    m_{t+1} = log(\delta) - \gamma * (g + \Delta c~_{t+1}) - \gamma * ((1 - \phi) * (s_bar - s_t) + \lambda(s_t) * \Delta c~_{t+1})
            = a^{(CC)}_t - \gamma * (1 + \lambda(s_t)) * \Delta c~_{t+1}
            = a^{(CC)}_t - \gamma_t * \Delta c~_{t+1}    (3.22)

where a^{(CC)}_t = log(\delta) - \gamma * g - \gamma * (1 - \phi) * (s_bar - s_t) is known at time t, and \gamma_t = \gamma * (1 + \lambda(s_t)).


# 3. Finally, Using Equation 3.22, explain the intuition for how the habit model of LRR model of Campbell and Cochrane (1999) induces a more volatile equity premium than the canonical CCAPM, thereby explaining the “Excess Volatility Puzzle” we learned about in Module 1.

From Module 1, pd_t volatility requires a time-varying equity premium. In the canonical CCAPM, \gamma is constant, so the equity premium is nearly constant. In the CC model, \gamma_t = \gamma * (1 + \lambda(s_t)) is time-varying, with \lambda(s) decreasing in s. In bad times (low s_t), \gamma_t and the equity premium rise. But, in good times, they fall. Hence, the equity premium varies over time even with iid consumption growth, generating the observed pd_t volatility.
