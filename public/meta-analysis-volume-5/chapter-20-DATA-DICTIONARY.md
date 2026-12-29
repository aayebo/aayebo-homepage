# Chapter 20 data dictionary

All records are synthetic; no empirical or participant-level observations. Candidate design: 72 independent three-correlation study vectors, moment order **XM, XY, MY**, printed path order **a, b, c (direct c'), ab (indirect), total**. Generating raw correlation mean (.42,.20,.48). Sampling covariance A/n from Gaussian correlation influence evaluated at the fixed reference; marginal covariance V+T, T diagonal (.025²,.035²,.025²). The generator uses Gaussian moment summaries, not sampled individual data or fitted native MASEM. Seed 20261227; 600 matched reviews. Values written to 12 significant digits.

## Files

| File suffix (chapter-20-) | Description |
|---|---|
| studies.csv | study, n; diagnostic XM,XY,MY with S01 and S02 engineered replacements; clean_XM,clean_XY,clean_MY (unmodified draw); min_eigen of diagnostic matrix; flag. |
| covariance.csv | study; row,col = 1-based indices in moment order; sampling and total covariance. Fully populated 3x3 blocks. |
| reference.csv | row,col, correlation influence covariance A, T between-study covariance, population_R (X,M,Y variable order for R). |
| diagnostics.csv | n, leverage = trace(C Wi), mahalanobis = within-study residual distance squared, p_residual (Gaussian marginal reference), cook = deletion displacement/3 in C^{-1} geometry, loo_XM/XY/MY, loo_ab/c, delta_ab/c (deletion minus primary), loo_min_eigen. |
| paths.csv | method, parameter, estimate, SE, lower, upper (normal delta 95% intervals with known covariance); unmodified reference is synthetic. |
| restricted.csv | method, k, a,b,ab, Q (Stage 2 WLS), p (asymptotic chi-square 1), grad_norm, converged, min_eigen, jacobian_condition. |
| reporting.csv | study, threshold_XY = 1.96 times known sampling SE, uniform (matched synthetic reporting draw), whole_report, MAR_XY_observed, MNAR_XY_observed (1 observed, 0 unobserved). |
| missing-fits.csv | same path columns, studies and XY_observed; observed-data fit using each specified mask. Normal intervals are nominal formulas; they are not valid corrections for nonignorable selection. |
| egger.csv | method, k, intercept, SE, p (conventional regression), slope. Descriptive only. |
| selection.csv | fixed relative reporting probability rho, fitted XM,XY,MY,ab,c; min_eigen, grad_norm, min_info_eigen, converged, objective (negative log likelihood omitting rho-dependent constants and other constants; do not compare objectives across rho). |
| pattern-mixture.csv | delta (conditional SD shifts), completed-data point estimates, min_eigen of fitted pooled matrix, n_missing; no confidence intervals from deterministic completion. |
| simulation-replicates.csv | rep, method, parameter (c or ab), n_observed_XY, estimate, SE, covered (nominal interval contains generating truth), admissible; gradient_norm/converged for fixed-known-rho selection fits. Missing SE/coverage for selection point estimates is intentional. |
| simulation-summary.csv | reps, truth, bias, MCSE_bias, RMSE, coverage, mean_SE, mean_XY, admissible count, converged count. The last count for closed-form analyses is the number of completed fits. |
| lab-data.json | subset of the frozen diagnostic, path, reporting, and simulation records for the offline HTML lab. |

The reporting ledger depends on the unmodified clean realization, never the engineered diagnostic dataset. In the MAR pattern, retention is 1 if observed XM > .42, .25 otherwise. For whole and MNAR-pair selection, retention is 1 if XY > 1.96*samplingSE, .25 otherwise. The same uniforms are used for matched comparisons. The conditional likelihood treats known rho as a sensitivity parameter, not a fact identifiable from actual reports. Pattern-mixture completion varies missing XY by delta conditional standard deviations relative to an observed-data Gaussian conditional prediction. All 17 completion scenarios produce admissible individual and pooled matrices (smallest individual eigenvalue .22648).

The source script tools/compute-20.py reproduces all reference files; tools/audit-20.py implements independent verification from exported data; chapter-20.R supplies sequential base R code. Real review data require estimated nuisance covariance, scale harmonization, dependence modeling, admissibility and package-specific checks.
