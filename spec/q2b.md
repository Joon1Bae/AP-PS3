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

The first term depends only on one-period moments (E_t[xr], \Sigma_{xr, t}, Cov_t[r_o, xr]). It is the allocation of an investor who cares only about next-period wealth (V_{t+1} = W_{t+1}, so vw = 0), hence "Myopic Demand".

The second term depends on Cov_t[vw, xr], where vw reflects future investment opportunities. It is the demand to hedge against changes in those opportunities, hence "Intertemporal Hedging Demand". It vanishes when vw is non-stochastic.


# 3. Assuming \gamma >1, describe the effect of the Intertemporal Hedging Demand on the portfolio allocation of this investor

The Intertemporal Hedging Demand can be written as ((1 - \gamma) / \gamma) * \beta_{vw}, where \beta_{vw} = \Sigma^{-1}_{xr, t} Cov_t[vw, xr] is the coefficient vector from regressing vw onto xr. When \gamma > 1, (1 - \gamma) / \gamma < 0. Hence:

    1. If \beta_{vw, j} > 0 (asset j co-moves positively with vw), the investor holds less of asset j relative to the myopic demand.
    2. If \beta_{vw, j} < 0 (asset j co-moves negatively with vw), the investor holds more of asset j.

Since a high vw reflects good future investment opportunities, an asset with \beta_{vw, j} < 0 delivers high returns exactly when future investment opportunities deteriorate. Thus, it acts as "insurance" against bad future investment opportunities, and the investor demands more of it.