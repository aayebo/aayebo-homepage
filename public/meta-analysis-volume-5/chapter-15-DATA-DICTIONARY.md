# Chapter 15 synthetic data dictionary

All moment summaries and results in this chapter are artificial. No participant-level records are used. The incremental archive leaves Chapters 1–14 and the original education pilot unchanged. The scenario key encodes the number of studies, residual heterogeneity, and direct path (e.g., K48-correlated-c14 denotes K=48, correlated T, c=.14). Within each scenario 1,200 independently generated data sets are shared across five estimators. Across eight scenarios this means 9,600 independent data sets and 48,000 estimator comparisons, each with restricted and full model fits.

## Files

| File suffix (chapter-15-) | Content |
|---|---|
| scenarios.csv | K, heterogeneity condition, true a/b/c, replication count, seed, and count of replications with at least one non-PD artificial moment matrix |
| example-studies.csv | First replication per scenario: study identifier, n, r_XM / r_XY / r_MY (the fixed order of moment vectors) |
| example-covariances.csv | First replication: study ID, row/column indices 1–3, full fixed first-order sampling reference V and generating residual covariance T |
| example-fits.csv | First replication's five fitted weight schemes per scenario, pooled moments, full and restricted parameters, discrepancy, diagnostic and standard error fields |
| replicates.csv | One row per scenario, replication, and method; all 48,000 comparisons |
| simulation-summary.csv | One row per scenario/method/target (120 rows); counts, performance metrics, and testing frequency |
| paired-comparisons.csv | Difference in restricted-b squared errors (method minus oracle), mean, SD, count and paired MCSE |
| projections.csv | Restricted population projections for each fixed method; feasible uses limiting oracle weights, not realized random weights |
| lab-data.json | Self-contained laboratory scenario metadata, summaries, example pooled and covariance matrices, fitted references, histogram counts and projections |
| lab.html | Interactive HTML laboratory with embedded data, no network requirement |
| .R | Base-R independent example and summary verification; optional independent R simulation. R RNG differs from NumPy. |

## Fields and definitions

All path and correlation estimates are on the raw standardized scale. In replicate and example-fits records, a and b are the restricted paths, Q is the minimized chain discrepancy, se_b is its tangent model-based standard error, se_b_robust is the study-score tangent SE. a_full, b_full and c_full are the full model parameters. se_c and se_c_robust are delta SEs using working and study-score covariance, respectively. ok records interior convergence and admissibility; valid_full records admissibility of the pooled matrix. score is the largest absolute coordinate of G'J(m-f) at the restricted fit. truncated_T means a negative eigenvalue of the unprojected method-of-moments residual covariance was truncated for the feasible method; false for methods that do not estimate that covariance.

Target restricted-b means compare the fitted chain b with .50 even when c=.14. This deliberately assesses generating-target mismatch; it is not coverage of the projected population target when false. Target full-b assesses point estimation only; missing standard error and coverage columns are intentional. Target full-c is assessed against generating c. bias, emp_sd, rmse, mean_se, mean_robust_se, coverage, robust_coverage and mcse_bias have the definitions in section 15.6. Q_reject is nominal chi-square(1) rejection of the chain restriction across all targets; robust_c_reject is nominal 1.96 study-score Wald rejection of c=0 in the full model. Truncation is the fraction of feasible fits with PSD eigenvalue projection. Example JSON C is the working covariance of pooled moments, Cr is the HC1-like study-score covariance, and Cfixed evaluates the known covariance at realized frozen weights (not the unconditional covariance of adaptive feasible GLS).

## Generating design

a=.42; b=.50; c=0 or .14. y_i is Gaussian with mean (a,ab+c,b+ac) and covariance V_i+T; V_i=Omega(mu)/(n_i-1), where Omega is the multivariate Gaussian correlation delta reference. Known generating mean supplies the frozen reference V_i, even under correlated T. n repeats 80,150,300,700. For T correlated, standard deviations .075,.065,.08, with correlations .55 between XM and XY, -.25 between XM and MY, .30 between XY and MY. T zero otherwise. One of the 9,600 reviews contained a non-PD individual moment vector under the Gaussian support; it was retained and identified at the scenario level. All pooled and fitted matrices were admissible.

The five estimators are specified in section 15.2. Feasible GLS subtracts mean V from the unbiased unweighted sample covariance, projects onto PSD and holds this estimate fixed for structural fitting. Stage-2 bounds on chain a/b are [-.98,.98]; all fitted solutions were interior. Coordinate updates from three starts, coarse grid profile comparison and score checks; 40 example fits also checked by scipy scalar profiling. Reproduce exact reference data by running tools/compute-15.py (NumPy, SciPy, pandas, matplotlib; record installed versions in a new extension). Then run tools/build-15-lab.py and tools/test-15-lab.js. The optional base-R simulation runs independently.

This is a controlled working-model study, not an exact participant-data simulation, empirical dataset, or direct comparison of actual metaSEM ML/REML/OSMASEM software implementations. None of the oracle covariance inputs are known in an actual research synthesis. A real review must audit inadmissible reported correlation matrices, estimate sampling covariances, assess overlapping samples and missingness, and validate model/uncertainty assumptions.
