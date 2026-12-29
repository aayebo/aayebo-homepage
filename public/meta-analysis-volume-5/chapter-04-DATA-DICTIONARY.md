# Chapter 4 data and reproducibility

All records are synthetic and are separate from both the 12 E01–E12 study-level matrices and the raw examples from Chapters 2 and 3. No real participants, instrument items or papers are represented.

- **chapter-04-person-demo.csv** — 600 independent simulated rows, six continuous numeric indicator columns SE1–SE3 (self-efficacy) and EN1–EN3 (engagement); theoretical population means zero, factor variances one, latent correlation .45, loadings (.8,.7,.6,.85,.75,.65), independent normal residuals with variances 1−loading². Seed 452701 (NumPy default RNG).
- **chapter-04-population-correlation.csv** — exact generating covariance/correlation matrix. Not a sample estimate.
- **chapter-04-sample-covariance.csv** — covariance from raw rows, unbiased divisor n−1; row/column order SE1,SE2,SE3,EN1,EN2,EN3.
- **chapter-04-sample-correlation.csv** — correlation from raw rows, same ordering.
- **chapter-04-one-factor-implied.csv**, **chapter-04-two-orthogonal-implied.csv**, **chapter-04-two-correlated-implied.csv** — independently optimized fitted raw covariance matrices (ML n-divisor convention).
- Corresponding **-std-residual.csv** files — (observed ML covariance minus implied covariance) divided entrywise by products of the observed ML-scale standard deviations. These are not z-statistics.
- **chapter-04-fit-summary.csv** — model name, free covariance parameters, nominal df, normal-theory ML likelihood ratio statistic, associated asymptotic p, descriptive RMS of scaled lower-triangle covariance residuals (including diagonal), factor correlation (blank if one factor).
- **chapter-04-parameter-estimates.csv** — correlated two-factor model: indicator name, factor, original-indicator-unit loading under unit factor variance, uniqueness, standardized loading, common variance share.
- **chapter-04-reliability.csv** — factor block name; population omega and alpha of three-item sums; fitted omega and implied alpha of raw sums; alpha directly calculated from sampled raw covariance.
- **chapter-04-lab-data.json** — population model and fixed reference sample correlations for the self-contained HTML lab.
- **chapter-04.R** — R workflow: exact population, stored reference fits and optional lavaan analysis. Local outputs named chapter-04-local-lavaan-*.csv (not included in original release because R is not available in the preparation environment).
- **chapter-04-lab.html** — algebraic simulator; controls six standardized loadings and factor correlation. It does not estimate CFA.

Recompute the synthetic data and numerical comparisons with tools/compute-04.py (NumPy, SciPy, Matplotlib); rebuild the lab with tools/build-04-lab.py; test its logic with Node tools/check-04-lab.js. R code is documented but has not been executed here. Do not upload the private instructor solutions with public assets.
