# Appendix F data dictionary

Everything is synthetic. NumPy seed 6122026. Correlation coordinate order XM, XY, MY. Context 0 and 1 contain 24 independent study-style records each. Study IDs F01–F48 are fictional. No individual-level data are generated.

| File prefix appendix-f- | Definition |
|---|---|
| studies.csv | study_id, context, n, 3 original moments, obs_ flags (1=reported in masked file) |
| masked.csv | same rows, 18 intentionally blank moment entries; do not interpret as zero |
| sampling.csv | 432 entries of the 48 named 3 × 3 within-study matrices, known population Gaussian K/n |
| T.csv | stipulated between-study covariance (raw r scale) |
| truth.csv | context path parameters and mean moments |
| pooled-moments.csv | 12 handoffs (2 mask × 3 weight × common/grouped); coordinate, estimate, SE, Q0 |
| pooled-covariance.csv | long-format full covariance C of pooled means; grouped labels context:coordinate |
| fits.csv | 30 fits: masked flag, weight, model, studies and observed entries, free mean parameter count, rank, stage 1/2/direct criteria, Stage 2 df and conditional p-value (blank if saturated), information condition number, max staged/direct parameter difference, max absolute half-score |
| coefficients.csv | ordered model parameter labels, staged/direct point estimates, local model-based SE |
| parameter-covariance.csv | ordered long-format full first-order coefficient covariance |
| contrasts.csv | context 0, 1, pooled or difference_1_minus_0; quantity a,b,cp,indirect,total; estimate, SE, 95% Wald bounds |
| uncertainty.csv | full vs diagonal-only coefficient covariance SEs of the primary model's indirect functions |
| study-diagnostics.csv | primary masked context full fit: reported coordinates, Q contribution, largest absolute raw residual |
| leave-one-out.csv | 48 independent-study omissions, indirect contrast and change from primary fit |
| lab-data.json | embedded stored results for offline comparison |
| appendix-f.R | base-R analysis plus opt-in native exploratory fit |
 
Weight full = V+T; diag_sampling = diag(V)+T; zero_T = V. T fixed known in all except zero-T. Stage 2 df is number of mean coordinates minus free path parameters; it is not a participant-level SEM fit index. Local coefficient covariance is an information/delta approximation conditional on stipulated weights. The generated summary vectors are not simulated empirical Pearson correlations or a native TSSEM/OSMASEM benchmark.
