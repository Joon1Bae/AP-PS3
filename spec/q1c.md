### 1. Show that the solution to this problem is given by ~ 

Let \mu_p(\varpi_t) = \varpi_t' E_t[xR] and \sigma_p(\varpi_t) = (\varpi_t' \Sigma_{xR, t} \varpi_t)^{1/2}, so that SR_t = \mu_p / \sigma_p. Their derivatives with respect to \varpi_t are

    \partial \mu_p / \partial \varpi_t = E_t[xR]
    \partial \sigma_p / \partial \varpi_t = \Sigma_{xR, t} \varpi_t / \sigma_p

Using the quotient rule (f/g)' = (f'g - fg') / g^2, the FOC is

    (E_t[xR] * \sigma_p - \mu_p * \Sigma_{xR, t} \varpi_t / \sigma_p) / \sigma_p^2 = 0
    => E_t[xR] = (\mu_p / \sigma_p^2) * \Sigma_{xR, t} \varpi_t
    => \varpi_t = (\sigma_p^2 / \mu_p) * \Sigma^{-1}_{xR, t} E_t[xR]

Since \sigma_p^2 / \mu_p is a scalar, \varpi_{max, t} is proportional to \Sigma^{-1}_{xR, t} E_t[xR]. Imposing the normalization 1' \varpi_{max, t} = 1:

    (\sigma_p^2 / \mu_p) * 1' \Sigma^{-1}_{xR, t} E_t[xR] = 1
    => \sigma_p^2 / \mu_p = 1 / (1' \Sigma^{-1}_{xR, t} E_t[xR])

Hence,

    \varpi_{max, t} = \Sigma^{-1}_{xR, t} E_t[xR] / (1' \Sigma^{-1}_{xR, t} E_t[xR])    (1.7)



### 2. Then, show that (1.8) where xRmax,t+1 = \omega_{max,t} = xR_{t+1}

Let xR_{max, t+1} = \varpi_{max, t}' xR_{t+1}. Using Equation 1.7 and the symmetry of \Sigma^{-1}_{xR, t}:

    E_t[xR_{max}] = \varpi_{max, t}' E_t[xR]
                  = E_t[xR]' \Sigma^{-1}_{xR, t} E_t[xR] / (1' \Sigma^{-1}_{xR, t} E_t[xR])

    Var_t[xR_{max}] = \varpi_{max, t}' \Sigma_{xR, t} \varpi_{max, t}
                    = E_t[xR]' \Sigma^{-1}_{xR, t} \Sigma_{xR, t} \Sigma^{-1}_{xR, t} E_t[xR] / (1' \Sigma^{-1}_{xR, t} E_t[xR])^2
                    = E_t[xR]' \Sigma^{-1}_{xR, t} E_t[xR] / (1' \Sigma^{-1}_{xR, t} E_t[xR])^2    (1.8)