# Chapter 14 — One-stage MASEM resources

All observations and study identifiers are synthetic. No empirical educational study or person-level data are represented.

## Benchmark provenance

The 64-study example is independent of the original twelve-study education pilot and the 48-study Chapter 12 benchmark. The fixed study-level moderator design has eight values (-1, -.75, -.5, -.25, .25, .5, .75, 1), each repeated eight times. The moderator has no units and represents a hypothetical normalized study characteristic. The seed is 141427 (NumPy default RNG). Sample sizes are drawn as integers 150 to 500 inclusive. The conditional standardized structural mean has a(z)=.40+.13z, b(z)=.36-.17z, c(z)=.18. Independent signs with equal probabilities perturb each of the three mean correlation entries by ±.05, ±.06, ±.055 respectively. This discrete bounded distribution has correlation-space residual covariance diag(.0025,.0036,.003025); all support matrices at design points and on the reviewed fine grid are positive definite. Independent normal person-level samples are generated only in memory. Their Pearson correlations are exported. The exact sampled population correlations and random signs' perturbations are in the private truth file; the generating functions are described publicly for reproducibility.

The masked dataset is a copy of the same realization. Eighteen randomly selected studies each retain only one of the three correlations; six retain each pair. All 64 sample sizes and moderator values are preserved. Blanks mean not observed, never zero. There are 156 observed entries, compared with 192 in the original complete version. Masks do not represent actual selective outcome reporting.

The original 12-study pilot (education-pilot-wide.csv) is unchanged. No moderator has been assigned; z=0 for computational convenience. The fixed pilot heterogeneity is Chapter 12's weighted-reference DIAG ML estimate, not known external variance.

## Input and reference covariance files

- chapter-14-moderator-benchmark.csv and chapter-14-masked-benchmark.csv: study_id, n, z, r_XM, r_XY, r_MY. X=self-efficacy, M=engagement, Y=achievement are hypothetical standardized constructs. n is number of simulated participants in a study, not moderator-level sample size. Observed correlations are raw Pearson correlations.
- chapter-14-sampling-covariances.csv: dataset (complete, masked, pilot), sampling (weighted or oracle), study_id, row and column pair labels in XM, XY, MY order, covariance V, and reference_row/reference_column. Only observed subblocks are exported. Weighted uses n-weighted averages of each pair across studies with that pair available; checks that assembled reference is PD. Oracle uses generating population covariance coefficient. Both use the jointly normal first-order delta coefficient divided by n-1 and freeze V during fitting. The oracle is not available in real data. Missing covariance entries outside observed blocks are not zeros.

## Fitted reference files

Every result is keyed by dataset, sampling, model, heterogeneity. Structural specifications: constant, a-only, ab, abc, chain-ab, chain-constant. Parameters in order a0,b0,c0,a1,b1,c1, where a(z)=a0+a1*z etc. chain fixes c0,c1 to 0. Heterogeneity zero fixes all residual variances to zero; fixed uses generating diagonal covariance for benchmark (Chapter 12 pilot estimate for pilot instead); diag jointly estimates 3 nonnegative variances.

- chapter-14-fits.csv: observed_moments = number of retained correlation entries, parameters = free mean and variance parameters of the fitted likelihood (conditional count for fixed T), minus2logL = -2 log Gaussian working likelihood including constants, AIC = minus2logL + 2*parameters (omitted for pilot fixed T, previously estimated from same studies), T_XM/T_XY/T_MY = estimated or fixed residual correlation-space variances, min_psi = minimum structural residual variance checked on support grid, projected_gradient = maximum absolute projected score of negative log likelihood, variance_boundary = whether fitted residual diagonal variance at zero. Compare objective/AIC only for matched observed data and covariance inputs.
- chapter-14-parameters.csv: parameter, estimate, SE (joint observed inverse Hessian at regular interior fit), free (whether parameter estimated). Fixed coefficient SE=0 is bookkeeping, not evidence its value known in reality. Covariance and SE suppressed at variance boundaries/non-PD Hessian.
- chapter-14-parameter-covariances.csv: row/column labels and covariance of structural coefficients after including variance nuisance parameters in joint inverse curvature (when applicable); fixed rows/columns zero padded.
- chapter-14-predictions.csv: z, a/b/c conditional paths, implied_XM/XY/MY, indirect=a*b, total=c+a*b, SE_indirect=first-order model-based SE with full parameter covariance, psi_M/psi_Y=mean model residual variances. Not individual or new-study prediction intervals.
- chapter-14-study-contributions.csv: study-specific q_i (observed count), quadratic, logdet, nll for the main weighted ab diagonal ML fits on complete and masked data.
- chapter-14-b1-profile.csv: candidate b1, profile_LR (all other free parameters reoptimized), fixed_other_LR (vary b1 only); 41 points. Small negative roundoff at optimum expected. Profile grid nodes are not exact CI endpoints.
- chapter-14-lab-data.json: embedded dataset observed subblocks and fitted reference parameters for the standalone HTML. The lab evaluates the likelihood live; it does not perform optimization. Reference JSON does not include individual simulated participant data.
- chapter-14.R: base R replication using supplied frozen covariance blocks; optional documented package-native metaSEM fit uses its own sampling covariance. R execution and full Quarto render remain pending.
- ch14-*.png: original numerical figures generated by tools/compute-14.py.

The Gaussian working likelihood approximates bounded, finite-sample raw correlations and the discrete generating heterogeneity. A positive-definite implied mean does not guarantee the support of a Gaussian random-effects distribution is valid. This single-realization example does not establish coverage, estimator bias, or causal claims. Model-based tests and SEs are illustrative and conditional on the modeled sampling covariance.
