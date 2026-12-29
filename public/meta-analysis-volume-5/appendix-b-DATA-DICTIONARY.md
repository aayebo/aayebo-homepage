# Appendix B — resource dictionary

All examples are synthetic; there are no participant data or real study results.

- covariance-matrices: matrix name, one-based row and column, numeric value. Reference R0; observed S contains two deliberate deviations. Independence, one-factor, residual-12 and saturated are covariance likelihood fits. Unweighted, diagonal and full-GLS are correlation-only fits.
- parameters: covariance model, parameter name, estimated value. lambda1–lambda4 are variance-fixed loadings, theta1–theta4 uniqueness variances, theta12 residual covariance. Saturated sIJ names use lower-triangle column-major order.
- identification: covariance coordinate count, free parameter count, rank, count df, image codimension, nullity and smallest singular value. Numerical rank tolerance 1e-9; codimension is not automatically valid test df in redundant cases.
- singular-values: case, descending singular value index, value.
- fit-measures: model, stipulated n, number of free parameters, df, F_ML, chi-square, tail probability, RMSEA, CFI, unclipped TLI, SRMR and relative AIC/BIC. Covariance scale, centered normal reference T=(n-1)F; blank means undefined. Same fixed moment matrix at each n; no additional sample generation. Relative AIC/BIC omit a common saturated-likelihood contribution.
- nested: stipulated n, ordinary ML difference statistic, df difference and chi-square tail probability for one-factor versus residual 12.
- summary-weight: 1-based ordered correlation coordinate indices, pair labels (21,31,41,32,42,43), full first-order joint covariance V at reference R0 and multiplier 1/249.
- summary-fit: fitted correlation loadings and minimized objective under each weight, plus common full GLS criterion for comparison. Unit variances constrain uniquenesses to 1-lambda^2. No invented total meta-analysis sample size.
- lab-data JSON: frozen matrices, covariance fit discrepancies, rank and nested fixtures, summary fits. Environment JSON records generator versions.
- appendix-b.R: base R covariance fit reconstruction and verification of summary objectives. Run from source/.
- tools/compute-app-b.py: full deterministic benchmark generator, four numerical starts per covariance fit; tools/audit-app-b.py is an independent verification.
