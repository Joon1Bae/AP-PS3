# 1. Using Equation 1.7, show that the maximum Sharpe ratio portfolio that combines R_m with all J market hedging strategies available is given by R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + \sum^J_{j=1} \omega_{j, t} * R^H_{j, t+1}

According to Equation 1.7, the weight that achieves the maximum Sharpe ratio is

    \omega^bar_{max, t} = \Sigma^{-1}_{xR, t} E_t[xR] / (1' \Sigma^{-1}_{xR, t} E_t[xR])

I define xR as the (J+1) x 1 vector whose i-th element (1 <= i <= J) is xR^H_{i, t+1} = xR_{i, t+1} - \beta_{i, t} * xR_{m, t+1} and whose (J+1)-th element is xR_{m, t+1}.

By Equation 1.10, xR^H_{i, t+1} = \alpha_{i, t} + \epsilon_{i, t+1}. Hence,

    Var_t[xR^H_i] = \sigma^2_{\epsilon, i, t},    Cov_t[xR^H_i, xR^H_k] = Cov_t[\epsilon_i, \epsilon_k] = 0 (i != k),    Cov_t[xR^H_i, xR_m] = Cov_t[\epsilon_i, xR_m] = 0

so that

    E_t[xR] = [\alpha_{1, t}, ..., \alpha_{J, t}, \mu_{m, t}]'
    \Sigma_{xR, t} = diag(\sigma^2_{\epsilon, 1, t}, ..., \sigma^2_{\epsilon, J, t}, \sigma^2_{m, t})

Since \Sigma_{xR, t} is diagonal,

    \Sigma^{-1}_{xR, t} E_t[xR] = [\alpha_{1, t} / \sigma^2_{\epsilon, 1, t}, ..., \alpha_{J, t} / \sigma^2_{\epsilon, J, t}, \mu_{m, t} / \sigma^2_{m, t}]'
    1' \Sigma^{-1}_{xR, t} E_t[xR] = \mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}

Plugging into Equation 1.7:

    \omega_{j, t} = (\alpha_{j, t} / \sigma^2_{\epsilon, j, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})
    \omega_{m, t} = (\mu_{m, t} / \sigma^2_{m, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})    (1.13)

and

    xR_{max, t+1} = \omega^bar_{max, t}' xR = \omega_{m, t} * xR_{m, t+1} + \sum^J_{j=1} \omega_{j, t} * xR^H_{j, t+1},    where \omega_{m, t} + \sum^J_{j=1} \omega_{j, t} = 1

Since the weights sum to one, adding R_{o, t+1} to both sides and defining R^H_{j, t+1} = R_{o, t+1} + xR^H_{j, t+1} yields

    R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + \sum^J_{j=1} \omega_{j, t} * R^H_{j, t+1}    (1.12)



# 2. Now, suppose we build a single hedging portfolio given by xR^H_{t+1} = \sum^J_{j=1} \omega^H_{j, t} * xR^H_{j, t+1}, which has E_t[xR^H] = \alpha_{H, t} = \sum^J_{j=1} \omega^H_{j, t} * \alpha_{j, t} and Var_t[xR^H] = \sigma^2_{\epsilon, H, t} = \sum^J_{j=1} (\omega^H_{j, t} * \sigma_{\epsilon, j, t})^2

From Equation 1.12, we can express R_{max, t+1} as follows:

    (1) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + \sum^J_{j=1} \omega_{j, t} * R^H_{j, t+1}

    (2) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1 - \omega_{m, t}) / (1 - \omega_{m, t}) * \sum^J_{j=1} \omega_{j, t} * R^H_{j, t+1}

    (3) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1 - \omega_{m, t}) * \sum^J_{j=1} \omega_{j, t} / (1 - \omega_{m, t}) * R^H_{j, t+1}

    (4) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1 - \omega_{m, t}) * \sum^J_{j=1} \omega^H_{j, t} * R^H_{j, t+1}    where \omega^H_{j, t} = \omega_{j, t} / (1 - \omega_{m, t}) and \sum^J_{j=1} \omega^H_{j, t} = 1

    (5) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1 - \omega_{m, t}) * R^H_{t+1}    where R^H_{t+1} = \sum^J_{j=1} \omega^H_{j, t} * R^H_{j, t+1}



And Equation 1.14 can be expressed equivalently as follows:

    (1) \alpha_{H, t} / \sigma_{\epsilon, H, t} = \sqrt(SR[xR_{max}]^2 - SR[xR_m]^2)
    (2) (\alpha_{H, t} / \sigma_{\epsilon, H, t})^2 := SR[xR^H]^2 = SR[xR_{max}]^2 - SR[xR_m]^2
    (3) SR[xR^H]^2 + SR[xR_m]^2 = SR[xR_{max}]^2

Since \alpha_{H, t} > 0 and \sigma_{\epsilon, H, t} > 0, (1) and (3) are equivalent.

From (4), since 1 - \omega_{m, t} = \sum^J_{k=1} (\alpha_{k, t} / \sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}), we have \omega^H_{j, t} = \omega_{j, t} / (1 - \omega_{m, t}) = (\alpha_{j, t} / \sigma^2_{\epsilon, j, t}) / \sum^J_{k=1} (\alpha_{k, t} / \sigma^2_{\epsilon, k, t}). Then, we can rewrite \alpha_{H, t} and \sigma^2_{\epsilon, H, t} as follows:

    1. \alpha_{H, t} = \sum^J_{j=1} \omega^H_{j, t} * \alpha_{j, t} = \sum^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{\epsilon, j, t}) / \sum^J_{k=1} (\alpha_{k, t} / \sigma^2_{\epsilon, k, t})

    2. \sigma^2_{\epsilon, H, t} = \sum^J_{j=1} (\omega^H_{j, t})^2 * \sigma^2_{\epsilon, j, t} = \sum^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{\epsilon, j, t}) / (\sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})^2

    3. Therefore, SR[xR^H]^2 = \alpha^2_{H, t} / \sigma^2_{\epsilon, H, t} = \sum^J_{j=1} \alpha^2_{j, t} / \sigma^2_{\epsilon, j, t}

    4. E_t[xR_m] = \mu_{m, t} and Var_t[xR_m] = \sigma^2_{m, t}. Therefore, SR[xR_m]^2 = \mu^2_{m, t} / \sigma^2_{m, t}

    5. Note that xR^H_{t+1} = \alpha_{H, t} + \sum^J_{j=1} \omega^H_{j, t} * \epsilon_{j, t+1}, so Cov_t[xR_m, xR^H] = 0 and xR^H is itself a market hedging strategy. Applying Equation 1.13 to the special case of J = 1 with xR^H as the single hedging asset:

        \pi_{H, t} = (\alpha_{H, t} / \sigma^2_{\epsilon, H, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \alpha_{H, t} / \sigma^2_{\epsilon, H, t})

       From 1 and 2, \alpha_{H, t} / \sigma^2_{\epsilon, H, t} = \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}. Hence,

        (1) 1 - \pi_{H, t} = (\mu_{m, t} / \sigma^2_{m, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})

        (2) \pi_{H, t} = (\sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})

    6. E_t[xR_{max}] = (1 - \pi_{H, t}) * \mu_{m, t} + \pi_{H, t} * \alpha_{H, t}
                     = (\mu_{m, t} / \sigma^2_{m, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) * \mu_{m, t}
                       + (\sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) * \sum^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{\epsilon, j, t}) / \sum^J_{k=1} (\alpha_{k, t} / \sigma^2_{\epsilon, k, t})
                     = (\mu^2_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha^2_{k, t} / \sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})

    7. Using Cov_t[xR_m, xR^H] = 0 from 5,
       Var_t[xR_{max}] = (1 - \pi_{H, t})^2 * \sigma^2_{m, t} + \pi^2_{H, t} * \sigma^2_{\epsilon, H, t}
                       = (\mu^2_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha^2_{k, t} / \sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})^2

    8. Therefore, SR[xR_{max}]^2 = E_t[xR_{max}]^2 / Var_t[xR_{max}] = \mu^2_{m, t} / \sigma^2_{m, t} + \sum^J_{k=1} \alpha^2_{k, t} / \sigma^2_{\epsilon, k, t}


Therefore, we can easily check that SR[xR_m]^2 + SR[xR^H]^2 = SR[xR_{max}]^2, which is equivalent to Equation 1.14.


# 3. Using this result and your knowledge of the SDF theory, provide a justification for reduced-form multifactor models.

Fact 1 (Eq. 1.14). (\alpha_{H, t} / \sigma_{\epsilon, H, t})^2 = SR[xR_{max}]^2 - SR[xR_m]^2. Hence, if any \alpha_{j, t} != 0, a hedging portfolio with \alpha_{H, t} != 0 exists, and the market alone is not the maximum Sharpe ratio portfolio.

Fact 2 (Eq. 1.15). The maximum Sharpe ratio portfolio is a combination of the market and a single hedging portfolio that maximizes \alpha_{H, t} / \sigma_{\epsilon, H, t}.

SDF theory. A linear SDF M_{t+1} = a_t - b_t' f_{t+1} prices all assets if and only if the factors f span the maximum Sharpe ratio portfolio.

Justification. By Facts 1 and 2 and SDF theory, M_{t+1} = a_t - b_t * xR_{m, t+1} - c_t * xR^H_{t+1} prices all assets. Factors only need to span the maximum Sharpe ratio portfolio, so they can be chosen by a statistical criterion without an economic theory behind them.