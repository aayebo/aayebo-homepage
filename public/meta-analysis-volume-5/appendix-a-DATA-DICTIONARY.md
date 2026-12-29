# Appendix A data dictionary
All inputs are original fictional Gaussian teaching materials. No participant records or actual study results are included.

- matrix-cases: a, b, c = XM, XY, MY population correlations; det, eig_min/mid/max = determinant and sorted eigenvalues; lower/upper = feasible c bounds given a,b; condition = spectral condition number; partial = MY given X; residual_M/Y and residual_cov = Schur complement coordinates. Blank values suppress calculations not offered for singular or indefinite presets.
- matrix-reference: long format, matrix name, 1-based row and col, value. R standardized; Sigma original units with SDs 2,3,4; duplication, elimination, commutation, offdiag_selection use column-major order.
- covariance-reference: same long format for exact Gaussian covariance of vech(S) at n=100, J, raw and Fisher first-order sampling covariances.
- selector-example: observed XM and MY covariance, its inverse, and corresponding subblock of the inverse full covariance; these are different.
- simulation-draws: n, replicate, six unbiased sample covariance coordinates (XX,MX,YX,MM,YM,YY), three sample correlations (XM,XY,MY). Each row is one independent multivariate normal sample summary, not a participant. 8,000 at each n, seed 27122026. Fisher transforms derive from r columns.
- simulation-covariances: n, scale, named row/col coordinate, theoretical, empirical, difference. Covariance theory exact under design; raw and Fisher theories first-order.
- simulation-summary: n, scale, replicate count, relative Frobenius discrepancy.
- lab-data JSON: frozen presets, reference covariance and summary; environment JSON: generator details.
- appendix-a.R: independent base R implementation, from source directory. Run locally with R. The Python generator is tools/compute-app-a.py, independently checked by tools/audit-app-a.py.
