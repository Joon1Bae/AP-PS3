# 1.b Derivation of 1.4 from market clearing

Imposing market clearing (\varpi_{\gamma, t} = \varpi_{m, t}) on Equation 1.2:

    \varpi_{m, t} = (1/\gamma_t) * \Sigma^{-1}_{xR, t} E_t[xR] - \Sigma^{-1}_{xR, t} Cov_t[R_o, xR]

Multiplying both sides by \gamma_t * \Sigma_{xR, t}:

    \gamma_t * \Sigma_{xR, t} \varpi_{m, t} = E_t[xR] - \gamma_t * Cov_t[R_o, xR]
    => E_t[xR] = \gamma_t * (\Sigma_{xR, t} \varpi_{m, t} + Cov_t[R_o, xR])

Define xR_{w, t+1} = R_{w, t+1} - R_{o, t+1} = \varpi_{m, t}' xR_{t+1}. Writing \Sigma_{xR, t} = Cov_t[xR, xR], we have

    \Sigma_{xR, t} \varpi_{m, t} = Cov_t[xR, \varpi_{m, t}' xR] = Cov_t[xR, xR_w]

Substituting this back:

    E_t[xR] = \gamma_t * (Cov_t[xR, xR_w] + Cov_t[xR, R_o])
            = \gamma_t * Cov_t[xR, xR_w + R_o]
            = \gamma_t * Cov_t[R_w, xR]

Looking at the j-th element:

    E_t[xR_j] = \gamma_t * Cov_t[R_w, xR_j]    for all j = 1, 2, ..., J    (1.4)


# 1.b Derivation of 1.5 from 1.4

Multiplying Equation 1.4 by \varpi_{m, j, t} for each j and summing over j = 1, ..., J:

    LHS: \Sigma^J_{j=1} \varpi_{m, j, t} * E_t[xR_j] = E_t[\varpi_{m, t}' xR_{t+1}] = E_t[R_{w, t+1} - R_{o, t+1}] = E_t[xR_w]
    RHS: \gamma_t * \Sigma^J_{j=1} \varpi_{m, j, t} * Cov_t[R_w, xR_j] = \gamma_t * Cov_t[R_w, \varpi_{m, t}' xR_{t+1}] = \gamma_t * Cov_t[R_w, xR_w]

so that

    E_t[xR_w] = \gamma_t * Cov_t[R_w, xR_w]
    => \gamma_t = E_t[xR_w] / Cov_t[R_w, xR_w]

Plugging \gamma_t back into Equation 1.4:

    E_t[xR_j] = (Cov_t[R_w, xR_j] / Cov_t[R_w, xR_w]) * E_t[xR_w]    for all j = 1, 2, ..., J

Since the baseline asset R_o can be chosen arbitrarily, we choose R_o such that Cov_t[R_w, R_o] = 0 (i.e., a zero-beta asset). Then,

    Cov_t[R_w, xR_w] = Var_t[R_w] - Cov_t[R_w, R_o] = Var_t[R_w]

Hence,

    E_t[xR_j] = (Cov_t[R_w, xR_j] / Var_t[R_w]) * E_t[xR_w] = \beta_{j, t} * E_t[xR_w]    for all j = 1, 2, ..., J    (1.5)