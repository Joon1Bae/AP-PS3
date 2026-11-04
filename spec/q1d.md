# 1. Using Equation 1.7, show that the maximum Sharpe ratio portfolio that combines Rm with all J market hedging strategies available is given by R_{max,t+1} = \omega_{m,t} * R_{m,t+1} + \Sigma^J_{j=1}\omega_{j,t} * R^{H}_{j,t+1}

According to the equation 1.7, weight that makes maximum sharpe ratio can be written as follows:

\omega^bar_{max, t} = \Sigma^-1_{xR, t} * E_t[xR] / (1' * \Sigma^-1_{xR, t} * E_t[xR])

I define xR as the column vector where ith element (1 <= i <= J)is xR^{H}_{i, t+1} = xR_{j, t+1} - \beta_{i, t} * xR_{m, t+1} and J+1th element is xR_{m, t+1}.

Then, E_t[xR] = [\alpha_{1, t}, ..., \mu_{m, t}]' and \Sigma_{xR, t} = B where B isin R^{(J+1) * (J+1)} and off-diagonal terms are all zero, and diagonal term is \sigma^2_{\epilon, i, t} for 1<= i <= J and \sigma^2_{m,t} for J+1th term.

From these basics, we can calculate xR_{max, t+1} as follows:

xR_{max, t+1} = \omega^bar_{max, t}' * xR = xR' * \omega^bar_{max, t}

Then, we can see that (1.12)-like equation as follows:

xR_{max, t+1} = \Sigma^J_{j=1} \omega_{j, t} * xR_{j, t} + \omega_{m, t} * xR_{m, t} where \Sigma^J_{j=1} \omega_{j, t} + \omega_{m, t} = 1

Therefore, we can write it as follows, which is the same in equation 1.12.

R_{max, t+1} = \Sigma^J_{j=1} \omega_{j, t} * R_{j, t} + \omega_{m, t} * R_{m, t} where \omega_{j, t} = (\alpha_{j, t} / \sigma^2_{epsilon, j, t}) / (\Sigma \alpha_{j, t} / \sigma^2_{epsilon, j, t} + \mu_{m,t} / \sigma^2_{m, t}) and \omega_{m, t} = (\mu_{m,t} / \sigma^2_{m, t}) / (\Sigma \alpha_{j, t} / \sigma^2_{epsilon, j, t} + \mu_{m,t} / \sigma^2_{m, t}).



# 2. Now, suppose we build a single hedging portfolio given by xRH t+1 = ∑J j=1 ωH j,t ·xRH j,t+1, which has Et[xRH ] = αH,t = ∑J j=1 ωH j,t · αj,t and Var  [xRH ] = σ2 ϵ,t = ∑J j=1(ωH j,t · σϵ,t)2

From equation (1.12), we can express as follows:

    (1) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + \Sigma^J_{j=1} \omega_{j, t} * R^H_{j, t+1}

    (2) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1- \omega_{m, t}) / (1 - \omega_{m, t}) * \Sigma^J_{j=1} \omega_{j, t} * R^H_{j, t+1}

    (3) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1- \omega_{m, t}) * \Sigma^J_{j=1} \omega_{j, t} / (1 - \omega_{m, t}) * R^H_{j, t+1}

    (4) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1- \omega_{m, t}) * \Sigma^J_{j=1} \omega^H_{j, t} * R^H_{j, t+1} where \omega^H_{j, t} = \omega_{j, t} / (1 - \omega_{m, t}) and \Sigma^J_j=1 \omega^H_{j, t} = 1 holds

    (5) R_{max, t+1} = \omega_{m, t} * R_{m, t+1} + (1- \omega_{m, t}) * R^H_{t+1} where R^H_{t+1} = \Sigma^J_{j=1} \omega^H_{j, t} * R^H_{j, t+1}



And equation (1.14) is expressed equivalently as shown below:

    (1) \alpha_{H,t} / \sigma_{\epsilon, H, t} = \sqrt(SR[xR_max]^2 - SR[xRm]^2)
    (2) (\alpha_{H,t} / \sigma_{\epsilon, H, t})^2 := SR[xR^H]^2 = SR[xR_max]^2 - SR[xRm]^2
    (3) SR[xR^H]^2 + SR[xRm]^2 = SR[xR_max]^2

And from the definition of \omega^H_{j, t} = \alpha_{j, t} / \sigma^2_{epsilon, j, t} / (\Sigma alpha_{j, t} / \sigma^2_{epsilon, j, t}), we can rewrite the \alpha_{H, t} and \sigma^2_{epsilon, H, t} as follows:

    1. \alpha_{H, t} = \Sigma \omega^H_{j, t} * \alpha_{j, t} = \Sigma^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{epsilon, j, t}) / (\Sigma^J_{k=1} (\alpha_{k, t} / \sigma^2_{epsilon, k, t}))

    2. \sigma^2_{epsilon, H, t} = \Sigma^J_{j=1} ((\omega^H_{j, t})^2 * \sigma^2_{epsilon, j, t}) = \Sigma^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{epsilon, j, t}) / (\Sigma^J_{k=1} (\alpha_{k, t} / \sigma^2_{epsilon, k, t}))^2

    3. Therefore, SR^2[xR^H] = \Sigma^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{epsilon, j, t})

    4. E_t[xR_m] = \mu_{m, t} and Var_t{xR_m} = \sigma^2_{m, t}. Therefore, SR^2[xR_m] = \mu_{m, t}^2 / \sigma^2_{m, t}

    5. And we know that
        (1) 1 - \pi_{H, t} = \mu_{m, t} / \sigma^2_{m, t} / (\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})

        (2) \pi_{H, t} = \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t} / (\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})

    6. E_t[xR_max] = (1 - \pi_{H, t}) * \mu_{m,t} + \pi_{H, t} * \alpha_{H, t} = \mu_{m, t} / \sigma^2_{m, t} / (\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) * \mu_{m,t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t} / (\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) * \Sigma^J_{j=1} (\alpha^2_{j, t} / \sigma^2_{epsilon, j, t}) / (\Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}) = (\mu^2_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha^2_{k, t} / \sigma^2_{\epsilon, k, t}) / ((\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t}))

    7. Var_t{xR_max} = (1 - \pi_{H, t})^2 * \sigma^2_{m,t} + \pi^2_{H, t} * \sigma^2_{\epsilon, H, t} = (\mu^2_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} alpha^2_{k, t} / sigma^2_{\epsilon, k, t}) / (\mu_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alpha_{k, t} / \sigma^2_{\epsilon, k, t})^2.
        Note that Cov_(xR_m, xR^H) = 0 because xR is a linear combination of alpha_j, t + epsilon_j, t. But, for every j, Cov_t(xR_m, alpha_j + epsilon_j) = 0 holds

    8. Therefore, SR^2[xR_{max}] = E^2_t[xR_max] / Var_t{xR_max} = \mu^2_{m, t} / \sigma^2_{m, t} + \Sigma^J_{k=1} \alph^2_{k, t} / \sigma^2_{\epsilon, k, t}


Therefore, we can easily check that SR^2[xR_m] + SR^2[xR^H] = SR^2[xR_{max}].