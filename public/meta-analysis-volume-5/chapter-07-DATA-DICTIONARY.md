# Chapter 7 data dictionary

All study coefficients and labels are synthetic. The twelve-study education pilot is inherited without modification. The Monte Carlo cases are newly generated Gaussian teaching experiments, not study observations.

## Files

- `education-pilot-wide.csv`: original twelve-study complete matrix data, one row per independent synthetic sample; see the book's original DATA-DICTIONARY.md.
- `chapter-07-pilot-effects.csv`: 36 rows. study_id, n, pair (XM=1, XY=2, MY=3 in matrix ordering), r, fisher_z=atanh(r), se_z_n_minus_3=1/sqrt(n-3), lower_r and upper_r (back-transformed pointwise 95% limits), var_r_first_order=(1-r^2)^2/(n-1), var_z_first_order=1/(n-1).
- `chapter-07-pilot-covariances.csv`: nine ordered cells per study (108 rows). pair1, pair2 identify covariance entries; cov_r and cov_z_first_order are plug-in normal-theory first-order variances/covariances; sampling_corr normalizes either matrix. Off-diagonal quantities refer to estimation errors, not participant correlations.
- `chapter-07-pilot-contrasts.csv`: one row per study; difference_XM_XY, covariance_r, se_dependent and se_independence (counterfactual incorrect independence comparator), lower and upper (first-order approximate 95% raw difference limits).
- `chapter-07-pairwise-benchmarks.csv`: one equal-effects benchmark per distinct pair, k, sum_weights=n-3 summed across studies, pooled_z, backtransformed_r, lower and upper, weighted_raw_r (same weights on raw scale; a different descriptive target).
- `chapter-07-sampling-simulation.csv`: 27 rows (9 scenario/sample-size combinations × 3 pairs). scenario, n, replications=15000, pair, rho (population correlation), empirical_mean_r, empirical_sd_r, approx_sd_r, empirical_mean_z, empirical_sd_z, approx_sd_z (conventional n-3), coverage_95 (fraction of transformed intervals covering the population target).
- `chapter-07-sampling-covariance-simulation.csv`: 81 rows; scenario, n, pair1, pair2, empirical_cov_r, approx_cov_r, empirical_cov_z, approx_cov_z. The approximate covariance matrices use n-1 throughout, and covariance simulations are computed from the same replications as the preceding summary. 
- `chapter-07-lab-data.json`: fixed pilot data, Gaussian model example, and XM simulation summary used in the self-contained interactive laboratory.

## Simulation design

Population correlations in the order XM, XY, MY: moderate (.20,.15,.30), strong (.80,.35,.40), shared (.60,.35,.50). Moderate and strong use n=20,100,400; shared uses n=25,100,400. All are valid positive definite matrices. Python uses SciPy Wishart sampling with df=n-1 and population correlation matrix as scale, 15,000 independent replicates per scenario/sample size, 135,000 matrices overall, random seed 72207. Pearson correlations are calculated by scaling the sampled scatter matrix. R independently simulates Gaussian person-level observations (different RNG and B), not a reconstruction of the original pilot samples.

The conventional Fisher variance 1/(n-3) is used for marginal intervals and univariate weights. The first-order joint covariance uses denominator n-1 throughout, with diagonal 1/(n-1) on Fisher scale. These conventions are explicitly separated. No sample-size substitution or correlation clipping is performed.
