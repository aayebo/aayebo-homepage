# Appendix E data dictionary

All data are synthetic; seed 5342026 (NumPy default_rng). Variable order X,M,Y,W; distinct correlation order XM,XY,XW,MY,MW,YW. Every named covariance matrix is square with matching header and row labels; matrix entries retain numerical precision. No personal data.

| File (prefix appendix-e-) | Contents |
|---|---|
| population-R.csv | 4 × 4 unconditional correlation |
| mixture-plus.csv, mixture-minus.csv | conditional covariance matrices, not correlation matrices |
| population-moments.csv | coordinate, rho, Fisher z at population |
| K-{normal,t6,mixture}.csv | leading coefficient n Cov(r), not divided by n |
| Kz-{normal,t6,mixture}.csv | leading coefficient n Cov(z) |
| simulation-draws.csv | 36,000 rows: distribution, n, replicate (within cell), six r, Fisher contrast, normal and influence plug-in contrast variances |
| simulation-covariances.csv | 648 entries: distribution, n, r/z scale, row, column, empirical n-times covariance, leading coefficient, empirical minus leading |
| simulation-summary.csv | nine cells: replicate count, relative Frobenius errors, contrast bias, empirical and oracle SD |
| coverage.csv | 36 rows: method, coverage fraction, binomial MC SE, average estimated SE, average interval width |
| overlap-draws.csv | 16,000 pairs: shared count, replicate, rXM, rXY |
| overlap-summary.csv | n1=180, n2=160, shared, replication count, empirical/theoretical covariance, approximate MC SE from covariance-product contributions, empirical/theoretical variance of difference |
| person-demo.csv | 500 independent mixture rows; row_id and four continuous synthetic variables |
| person-V-{normal,influence,bootstrap}.csv | actual first-order/estimated raw correlation covariance, not n-times covariance |
| bootstrap-draws.csv | 1,200 complete-row resampled r vectors with replicate |
| person-summary.csv | coordinate, sample r, SEs from the three covariance methods |
| lab-data.json | frozen population matrices, cell summaries, coverage and overlap values for offline lab |
| appendix-e.R | base-R checks; optional new simulation (not exact NumPy replay) |

Coverage uses normal Wald intervals, 1.959963984540054 multiplier. Oracle means true leading variance, not exact finite-n variance. Empirical covariance across replicates uses B−1; plug-in influence covariance uses n² divisor for sums of influence products. Simulation sandwich variances are saved; full participant rows from the 36,000 replicate samples are not retained. The 500-row illustration is separate.
