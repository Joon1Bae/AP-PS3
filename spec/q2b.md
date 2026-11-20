# 1. Show that the investor’s optimal allocation from (2a) can be explicitly written as (2.7)

From Equation 2.6, the terms 0.5 * \varpi_{w, t}' diag(\Sigma_{xr, t}) and -0.5 * \varpi_{w, t}' \Sigma_{xr, t} \varpi_{w, t} are known at time t, so they drop out of the conditional covariance. Hence, only r_{o, t+1} + \varpi_{w, t}' xr_{t+1} remains:

    Cov_t[r_w, xr_j] ≈ Cov_t[r_o + \varpi_{w, t}' xr, xr_j] = Cov_t[r_o, xr_j] + \varpi_{w, t}' Cov_t[xr, xr_j]

Stacking over j = 1, ..., J:

    Cov_t[r_w, xr] ≈ Cov_t[r_o, xr] + \Sigma_{xr, t} \varpi_{w, t}

Next, the variance term on the left-hand side of Equation 2.5 can be rewritten. For each j,

    Var_t[xr_j] + 2 * Cov_t[xr_j, r_o] = Cov_t[xr_j, xr_j] + 2 * Cov_t[xr_j, r_o]
                                       = Cov_t[xr_j, r_j] + Cov_t[xr_j, r_o]
                                       = Cov_t[xr_j, r_j + r_o]
                                       = Cov_t[r_j - r_o, r_j + r_o]
                                       = Var_t[r_j] - Var_t[r_o]

so that, stacking over j,

    0.5 * (Var_t[r] - Var_t[r_o] * 1) = 0.5 * diag(\Sigma_{xr, t}) + Cov_t[r_o, xr]

Plugging both into Equation 2.5 (stacked over j):

    E_t[xr] + 0.5 * diag(\Sigma_{xr, t}) + Cov_t[r_o, xr] ≈ \gamma * Cov_t[r_o, xr] + \gamma * \Sigma_{xr, t} \varpi_{w, t} + (\gamma - 1) * Cov_t[vw, xr]

Solving for \varpi_{w, t}:

    \gamma * \Sigma_{xr, t} \varpi_{w, t} ≈ E_t[xr] + 0.5 * diag(\Sigma_{xr, t}) + (1 - \gamma) * Cov_t[r_o, xr] + (1 - \gamma) * Cov_t[vw, xr]

    \varpi_{w, t} ≈ (1/\gamma) * \Sigma^{-1}_{xr, t} * (E_t[xr] + 0.5 * diag(\Sigma_{xr, t}) + (1 - \gamma) * Cov_t[r_o, xr]) + (1/\gamma) * (1 - \gamma) * \Sigma^{-1}_{xr, t} * Cov_t[vw, xr]    (2.7)


# 2. Explain why the first term is known as “Myopic Demand” and the second as “Intertemporal Hedging demand".

If we replace V_{t+1} with next-period wealth W_{t+1}, then vw_{t+1} = log(V_{t+1} / W_{t+1}) = 0, so the vw term in Equation 2.5 drops out, and the Intertemporal Hedging Demand term in Equation 2.7 disappears. More generally, the second term vanishes whenever vw_{t+1} is non-stochastic (i.e., Cov_t[vw, xr] = 0).

Replacing V_{t+1} with W_{t+1} means that the investor only cares about next-period wealth and ignores how the investment opportunities after t+1 (i.e., returns from t+2 onward) affect the value of that wealth. Under this interpretation, the first term is the allocation of a single-period investor, which depends only on the one-period moments (E_t[xr], \Sigma_{xr, t}, Cov_t[r_o, xr]). Therefore, it is called "Myopic Demand". The second term depends on Cov_t[vw, xr], which captures how each asset co-moves with changes in future investment opportunities. Therefore, it is the demand to hedge against those changes, called "Intertemporal Hedging Demand".