# Data
1. 25_Portfolios_5x5.csv
2. F-F_Research_Data_Factors.csv

Sample Period: full sample from  Jul 1926 to the latest date

# Pre-Processing
1. Use 25_Portfolios_5x5.csv datasets and F-F_Research_Data_Factors.csv datasets.
2. For each monthly returns of porfolios on 25_Portfolios_5x5.csv (use value-weight monthly returns), substract RF from F-F_Research_Data_Factors.csv.
3. Apply PCAs to the 25 excess monthly returns of porfolios from 25_Portfolios_5x5.csv, and obtain the first three PCs.
4. Normalize each PCs to have the same volatility of market factor (Mkr-RF) on F-F_Research_Data_Factors.csv (by multiplying each pPC by \sigma_Mkt / \sigma_PC).

# Basics

1. For each PCs, do the following regression:

 - xR_{i, t} = \alpha + \beta * xR_{Mkt-RF, t} for i = 1, 2, 3

2. For each PCs, do the following regression:

 - xR_{i, t} = \alpha + \beta_Mkt-RF * xR_{Mkt-RF, t} + \beta_SMB * xR_{SMB, t} + \beta_HML * xR_{HML, t} for i = 1, 2, 3


Output should be table with the coefficient of \alpha and \beta, with respetive t-statistics using Newey and West (1987, 1994) method. R^2_adj should be included for each regression

Leave it as placeholder(blank) regarding (1) the explanation of motivation for the 3-Factor model of Fama and French and (2) discussion part

# Additional Decisions

1. PCA: eigenvectors of the sample covariance matrix of the 25 excess returns. Each PC is the loadings times the raw (not demeaned) excess returns.
2. PC sign: flip each eigenvector so its 25 loadings sum to a positive number.
3. Newey–West: the Newey–West (1994) automatic bandwidth, chosen per regression, with the Bartlett kernel.
4. Units: returns stay in percent per month, so alphas are in % per month.