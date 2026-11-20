# 1a Show that this investor’s optimal portfolio allocation is given by ~

By substituting the constraint R_{\gamma, t+1} = R_{o, t+1} + \varpi_t' xR_{t+1} into the objective function, we get the following equation:

    (1) E_t[R_{\gamma, t+1}] = E_t[R_o] + \varpi_t' E_t[xR]
    (2) Var_t[R_{\gamma, t+1}] = Var_t[R_o] + 2 \varpi_t' Cov_t[R_o, xR] + \varpi_t' \Sigma_{xR, t} \varpi_t

So the problem becomes as follows:

    max_{\varpi_t} E_t[R_o] + \varpi_t' E_t[xR] - 0.5 * \gamma_t * (Var_t[R_o] + 2 \varpi_t' Cov_t[R_o, xR] + \varpi_t' \Sigma_{xR, t} \varpi_t)

Taking the FOC with respect to \varpi_t:

    E_t[xR] - \gamma_t * Cov_t[R_o, xR] - \gamma_t * \Sigma_{xR, t} \varpi_{\gamma, t} = 0

Solving for \varpi_{\gamma, t}:

    \varpi_{\gamma, t} = (1/\gamma_t) * \Sigma^{-1}_{xR, t} E_t[xR] - \Sigma^{-1}_{xR, t} Cov_t[R_o, xR]    (1.2)

Since the baseline asset R_o can be chosen arbitrarily, we can set R_{o, t+1} = R_{f, t} when a risk-free asset exists. Because R_{f, t} is known at time t, its conditional covariance with any other asset is zero (i.e., Cov_t[R_f, xR] = 0). Hence, Equation 1.2 reduces to

    \varpi_{\gamma, t} = (1/\gamma_t) * \Sigma^{-1}_{xR, t} E_t[xR]    (1.3)