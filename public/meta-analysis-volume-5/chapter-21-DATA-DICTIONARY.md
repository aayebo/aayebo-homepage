# Chapter 21 — synthetic data and reproduction guide

All files pertain to the deliberately simplified three-variable, fixed-known-covariance Gaussian summary model. Studies are fictional. X, M and Y denote illustrative self-efficacy, engagement and achievement; no causal effects are inferred.

- **studies.csv**: unique study ID, sample size n, prespecified small_set (S01–S08), latent generating true_z1–3, observed summary y1–3, and observed transformed structural quantities. y are exact Gaussian summary draws; not sample correlations computed from persons. a = XM, total = XY, r_MY = MY, b = coefficient of M, c_prime = coefficient of X, ab = product, det = determinant.
- **covariance.csv**: 3 x 3 fixed reference covariance constant A on the Fisher-vine scale; V_i=A/n_i, with coordinate order z1=atanh(r_XM), z2=atanh(r_XY), z3=atanh(partial r_MY|X).
- **design.csv**: seeds, evidence-set sizes, true hyperparameters and maximum 24- versus 48-node Gauss–Hermite discrepancy in the first 1,000 primary draws.
- **prior-predictive.csv**: five prior scenarios; theta_sd and tau_sd are normal and half-normal scales. Fractions refer to 30,000 independent latent new-study draws per scenario, not observed data.
- **grid.csv**: scenario, evidence set, tau grid node, normalized trapezoid mass, density approximation (mass divided by .001, with half weight at endpoints).
- **grid-means.csv**: quadrature posterior means for tau and three population coordinates, maximum refined-grid mean difference, mass above 1.9.
- **sensitivity.csv**: five priors x two evidence sets x 14 parameters/estimands, each from 40,000 independent approximate posterior mixture draws. mean, sd, median, lo and hi (equal-tailed .025 and .975 quantiles); p_positive and p_gt_005 are Monte Carlo proportions. For tau, these probabilities are mathematically less informative. For new_study_ab, the interval is predictive for an underlying exchangeable study.
- **reference-draws.csv**: 40,000 primary full-review grid mixture draws. Each row includes tau, theta1–3, indirect path at theta, mean of underlying paths, path at expected matrix, and new underlying study path. Population averages use 24-node scalar Gauss–Hermite quadrature.
- **mcmc-draws.csv**: 4 chains x 6,000 retained iterations, tau, theta1–3, ab; 1,500 warmup per chain excluded. Fixed log-tau proposal SD .5.
- **acceptance.csv**: chain-wise acceptance for all and retained iterations. **mcmc-diagnostics.csv**: parameter means, quadrature or grid-mixture reference, difference, batch-means MCSE, maximum rank-normalized/folded split Rhat, rank bulk ESS, minimum 5%/95% indicator tail ESS.
- **ppc.csv**: posterior mean observed total whitened square distance and maximum single-study distance; conditional chi-square replicated tail areas averaged over posterior draws. Not classical p-values.
- **shrinkage.csv**: smallest and largest sample latent coordinate posterior summaries and observed value; uncertainty includes hyperparameter uncertainty.
- **lab-data.json**, **lab.html**: embedded teaching data and offline laboratory. No arbitrary data fitting.
- **chapter-21.R**: independent base R direct-matrix workflow. Run from source directory; R not available in production environment.
- **tools/compute-21.py**: deterministic rerun from any directory (numpy, scipy, pandas, matplotlib). **tools/audit-21.py**: independent direct stacked-normal likelihood, covariance and numerical integration checks. **tools/make-21-lab.py**: regenerate standalone lab. Recreate Python outputs first, then lab. No external data or network required.

All filenames begin chapter-21- except the R script, manuscript and four ch21- figures. Prior counts and posterior Monte Carlo proportions may differ slightly under independent random-number generators. The study-level Gaussian experiment does not benchmark accuracy of a real sampling distribution or native package implementation.
