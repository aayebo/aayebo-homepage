# Chapter 17 — synthetic review and numerical references

All records are artificial. Study-level moderator z is a dimensionless centered support index. Setting is coded 0 or 1 (36 independent synthetic studies each). No observations from actual schools, universities, clinical sites or patients are used.

## Files

- `chapter-17-studies.csv`: M01–M72; setting; z; n (hypothetical sample size); observed raw correlation vector in XM, XY, MY order; mu_* are generating expected moments.
- `chapter-17-covariances.csv`: 9 elements per study (1-based row/column indices). V is oracle Gaussian first-order sampling covariance at generating R and n. T is the fixed common residual covariance. Both are in raw-correlation coordinates. Neither is estimated from observed correlations in the main analyses.
- `chapter-17-coefficients.csv`: 4 nested mean models; term and path identify coefficient order (intercept a,b,c, continuous slopes a,b,c if included, setting a,b,c if included); full-information SE and pointwise Wald CI and p.
- `chapter-17-parameter-covariance.csv`: complete coefficient covariance for each model in the preceding order.
- `chapter-17-model-fit.csv`: Q, nominal residual df and reference chi-square p. In this nonlinear Gaussian mean model chi-square interpretation is asymptotic, conditional on covariance.
- `chapter-17-model-comparisons.csv`: nested matched mean models, reduction of Q with the same known covariance and nominal degrees of freedom.
- `chapter-17-subgroups.csv`: saturated subgroup paths and independent group contrasts; setting '1-0' is a direct difference.
- `chapter-17-predictions.csv`: two settings x 81 moderator values x five structural quantities. supported indicates within observed setting-specific range; pointwise normal intervals, not simultaneous.
- `chapter-17-contrasts.csv`: three prespecified contrasts x five quantities using joint parameter covariance; setting contrast evaluated at z=0, continuous endpoints at ±.5.
- `chapter-17-T-sensitivity.csv`: covariance multiplier, profile minus twice log likelihood without constant, Q, selected slopes and their conditional (plug-in) SEs. Single scale shape fixed. Last row is profile ML estimate including boundary comparison.
- `chapter-17-design-variance.csv`: moment-specific variation of generating mean structure under the empirical design distribution (equal weight per row, denominator K); residual variance T diagonal and design-associated fraction.
- `chapter-17-simulation-replicates.csv`: 3 scenarios × 800 matched reviews × 3 coefficient tests, with replicate, estimated coefficient, model-based SE, conditional structural target, reject and cover indicators, paired fit admissibility and count of non-PD observed matrices. Unadjusted coefficient is a different estimand when moderator imbalance is present; coverage vs conditional target is diagnostic only. Observed non-PD counts repeat across methods, not independent events.
- `chapter-17-simulation-summary.csv`: attempted and successful replicates, mean estimate, comparison to conditional structural target, empirical SD, mean SE, rejection rate and MCSE, coverage relative to conditional target and non-PD count per method. All 2,400 reviews succeeded.
- `chapter-17-lab-data.json`: derived fitted coefficients, covariance, study design, contrasts and summary for offline laboratory.
- `chapter-17.R`: independent base R reproduction and comparison with the frozen benchmarks.

Generating paths: a=.34+.15 z+.06 g, b=.46-.09 z+.04 g, c=.10+.035 g.
Moment vector h=(a,ab+c,b+ac). Given the fixed design, r=h+L eta where eta is standard normal and LL'=V+T. This is a Gaussian working model, not participant-level generation or a bounded population distribution of correlation matrices. The controlled simulation holds V and T fixed even when generating means change. All observed and fitted matrices are admissible in the frozen experiment. The design-specific decomposition uses the generating mean structures and known T; this is not a fitted path-space R-squared.

Python 3, NumPy, SciPy, pandas, Matplotlib; seed 170427. Run tools/compute-17.py from any directory within the archive or by absolute path. Scripts refer to source relative to their own path. R script expects current directory source. The Python workflow creates numerical CSVs, four figures and embedded-lab JSON. It does not reproduce native package TSSEM/OSMASEM estimates. The R script is provided for execution on a computer with R.
