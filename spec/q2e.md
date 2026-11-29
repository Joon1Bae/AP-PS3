# 1. Using the ICAPM Factors dataset, estimate the bvector in the SDF M_t = a − b_m*r_m − b_E * r_E − b_V * r_V

# Data
1. ICAPMfactors_2024.csv

Sample period: available full sample 

# Pre-Processing
1. Use rM, rE, and rV as the three factors, stacked as the vector r_t = (rM_t, rE_t, rV_t)'.
2. Treat all three factors as excess returns (zero-cost payoffs), consistent with the moment conditions E[M * r] = 0.
3. Keep the returns in decimal units as given in the file.

# Basics
1. The SDF is M_t = a - b' r_t, with b = (b_m, b_E, b_V)'.
2. I will use the normalization E[M] = 1, so that

    E[M] = a - b' E[r] = 1

3. The SDF must satisfy E[M * r] = 0 for each of the three factors. Plugging in M = a - b' r:

    a * E[r] = E[r r'] * b    =>    b = a * E[r r']^{-1} * E[r]

4. Combining 2 and 3, the closed-form (just-identified GMM) estimates are

    a = 1 / (1 - E[r]' E[r r']^{-1} E[r])
    b = a * E[r r']^{-1} * E[r]

5. Estimate E[.] by the time average over the full sample:

    E[r] = (1/T) * \sum_t r_t,    E[r r'] = (1/T) * \sum_t r_t r_t'

# Output
1. Report a^hat and b^hat = (b_m, b_E, b_V)'.
2. Report each b element multiplied by its factor volatility: b_m * \sigma_m, b_E * \sigma_E, b_V * \sigma_V, where \sigma is the sample standard deviation of each factor (computed with 1/T).
3. Newey-West (1987, 1994) t-statistics for each b element.
    - Moments g_t = [(a - b'r_t) r_t (3 rows); (a - b'r_t) - 1]. Just-identified GMM in (a, b) with the sandwich formula Var = D^-1 S D^-1' / T, where S is the Newey-West long-run covariance. This accounts for the sampling error in a-hat.

    - Newey-West (1994) automatic bandwidth, as in Q1(e). For a vector of moments, this needs a weighting vector; the standard choice is equal weights on all moment series.


# 2. Explain how one can justify this SDF based on (2c) to (2d)

Since E_t[vw_{t+1}] is known at time t, Cov_t[vw, xr_j] = Cov_t[vw~_{t+1}, xr_j]. Plugging Equation 2.11 (shifted one period forward) into Equation 2.8:

    E_t[xr_j] + 0.5 * (Var_t[r_j] - Var_t[r_o]) = \gamma * Cov_t[r_w, xr_j] + (\gamma - 1) * Cov_t[N_{E, t+1}, xr_j] - ((\gamma - 1)^2 / 2) * Cov_t[N_{V, t+1}, xr_j]

so that the implied log SDF is

    m_{t+1} = a_t - \gamma * r_{w, t+1} - (\gamma - 1) * N_{E, t+1} + 0.5 * (\gamma - 1)^2 * N_{V, t+1}

Hence, the ICAPM prices assets with three risk factors: (1) the market (r_w), (2) news about future expected returns (N_E), and (3) news about future volatility (N_V). This motivates the SDF M_t = a - b_m * r_m - b_E * r_E - b_V * r_V, where r_m proxies for r_w, and r_E and r_V are tradable factors that mimic N_E and N_V, respectively.


# 3. Relate the signs of the estimated b elements to the value of \gamma in (2c) to (2d)

The ICAPM SDF implies b_m = \gamma > 0, sign(b_E) = sign(\gamma - 1), and b_V < 0. The estimates b_m > 0, b_E > 0, and b_V < 0 (all significant) satisfy these restrictions jointly for any \gamma > 1, which is a reasonable level of risk aversion. Hence, the signs of the estimated b elements are consistent with the underlying ICAPM. (Note: only the signs are comparable, since the magnitudes depend on the normalization assumption (E[M] = 1 here) and on how well r_E and r_V mimic N_E and N_V)