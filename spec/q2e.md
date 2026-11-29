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