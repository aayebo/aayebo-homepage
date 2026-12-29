# Chapter 11 — Common-effect Stage 1 resources

All records are synthetic teaching data. X = learning self-efficacy, M = engagement, Y = achievement. Correlation pair order throughout is XM, XY, MY. `education-pilot-wide.csv` is unchanged.

- `chapter-11-block-pilot.csv`: artificial subset of the original pilot. `variables` lists the observed variables in order (XMY, XY, XM, MY). Blank cells are unobserved, never zeros. Each block uses the original joint sample size. No real selective reporting is being modeled.
- `chapter-11-common-benchmark.csv`: independent multivariate Gaussian sample correlations generated using NumPy PCG64 seed 20261227 and the pilot sample sizes, true correlations (.42,.37,.45); not the actual population or participant data of the pilot.
- `chapter-11-stage1-estimates.csv`: four fits, with pair estimate, expected and observed information SE, 95% expected-information Wald limits, discrepancy Q, degrees of freedom, nominal chi-square p, smallest fitted P eigenvalue, and maximum absolute optimization-coordinate gradient. Pilot n weights uses n; others n-1. Under pilot heterogeneity, SEs are conditional working-model measures.
- `chapter-11-stage1-covariance.csv`: raw correlation covariance C, expected and observed curvature, pair order XM, XY, MY. Values are covariance of pooled estimates, not pooled raw correlations or heterogeneity covariance.
- `chapter-11-study-diagnostics.csv`: fitted scale parameters for standardized input, per-study discrepancy and observed-minus-pooled residuals for available pairs only. No per-study independent p-values.
- `chapter-11-two-study-profile.csv`: grid of discrepancy values with weights 79,219 and observed r=.18,.70.
- `chapter-11-lab-data.json`: embedded reference fits and study data used by the offline lab; the bivariate profile is recalculated interactively.
- `chapter-11.R`: optional executable R workflow; Python computation is the executed independent reference. metaSEM requires installation and verification under local version.

See tools/compute-11.py for generation; the chapter uses n-1 normal-theory discrepancy weights unless otherwise labeled. No clinical or educational empirical claims arise from these synthetic results.
