# Using Equation 1.7, show that the maximum Sharpe ratio portfolio that combines Rm with all J market hedging strategies available is given by R_{max,t+1} = \omega_{m,t} * R_{m,t+1} + \Sigma^J_{j=1}\omega_{j,t} * R^{H}_{j,t+1}

According to the equation 1.7, weight that makes maximum sharpe ratio can be written as follows:

\omega^bar_{max, t} = \Sigma^-1_{xR, t} * E_t[xR] / (1' * \Sigma^-1_{xR, t} * E_t[xR])

I define xR as the column vector where ith element (1 <= i <= J)is xR^{H}_{i, t+1} = xR_{j, t+1} - \beta_{i, t} * xR_{m, t+1} and J+1th element is xR_{m, t+1}.

Then, E_t[xR] = [\alpha_{1, t}, ..., \mu_{m, t}]' and \Sigma_{xR, t} = B where B isin R^{(J+1) * (J+1)} and off-diagonal terms are all zero, and diagonal term is \sigma^2_{\epilon, i, t} for 1<= i <= J and \sigma^2_{m,t} for J+1th term.

From these basics, we can calculate xR_{max, t+1} as follows:

xR_{max, t+1} = \omega^bar_{max, t}' * xR = xR' * \omega^bar_{max, t}

Then, we can see that (1.12)-like equation as follows:

xR_{max, t+1} = \Sigma^J_{j=1} \omega_{j, t} * xR_{j, t} + \omega_{m, t} * xR_{m, t} where \Sigma^J_{j=1} \omega_{j, t} + \omega_{m, t} = 1

Therefore, we can write it as follows, which is the same in equation 1.12.

R_{max, t+1} = \Sigma^J_{j=1} \omega_{j, t} * R_{j, t} + \omega_{m, t} * R_{m, t} where \omega_{j, t} = (\alpha_{j, t} / \sigma_{epsilon, j, t}) / (\Sigma \alpha_{j, t} / \sigma_{epsilon, j, t} + \mu_{m,t} / \sigma^2_{m, t}) and \omega_{m, t} = (\mu_{m,t} / \sigma^2_{m, t}) / (\Sigma \alpha_{j, t} / \sigma_{epsilon, j, t} + \mu_{m,t} / \sigma^2_{m, t}).

