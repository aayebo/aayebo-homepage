# Chapter 23 synthetic psychosocial capstone — data dictionary

**All 72 independent studies, sample sizes, ages, settings, correlations and latent vectors are fictional.** These are Gaussian raw-correlation-coordinate summary draws, not calculated sample correlations or real clinical data. No hidden observations should be used in the primary synthesis. Study mean age is a study-level characteristic; the model is associative.

Fixed pair order: XS, XM, XY, SM, SY, MY; construct order X (stress), S (social support), M (adaptive coping), Y (distress). Setting 0 community-based research; 1 outpatient-based research. z=(study mean age−40)/10. 72 studies; 360 of 432 coordinates observed; latent and oracle entries are supplied only for validation. Mean age and fictional sample size are design covariates. Seed 230627 creates design, random effects and summary noise; seed 230628 produces 30,000 joint coefficient-normal draws. Python generator and independent file-based audit under tools in private checkpoint. Python packages: numpy, scipy, pandas, matplotlib. Base R workflow supplied but not executed here.

| File suffix after chapter-23- | Contents and interpretation |
|---|---|
| extraction.csv | study H01–H72; setting; mean_age years; z; n; pattern; sign_X, sign_S, sign_M, sign_Y; raw pair entries. Blank = unavailable, never zero. |
| harmonized.csv | primary harmonized pair coordinates with blanks, plus oracle_ (generated noisy full vector) and latent_ (underlying Gaussian summary mean deviation), neither used as observed primary inputs. |
| design.csv | three generating mean-moment terms in six-coordinate order, seed and known tau. |
| reference-correlation.csv | 4×4 reference for Gaussian influence covariance. |
| sampling-constant.csv | 6×6 A; study sampling covariance V=A/n on harmonized scale. |
| heterogeneity-shape.csv | 6×6 K; between-study covariance T=tau²K, tau=.048 primary. |
| heterogeneity.csv | ML and REML profile estimates, criterion excluding constants. Same adjusted observed-coordinate design. |
| stage1-fit.csv | ten named mean/design/covariance/availability variants; number of studies, reported coordinates, parameters, quadratic Q and residual df, tau. Diagonal variant diagonalizes V+T. |
| stage1-coefficients.csv | zero-based index, estimate, SE; contiguous six-coefficient blocks follow design terms intercept then setting and/or age as applicable. |
| stage1-covariance.csv | complete model-based covariance C, zero-based row and column for each scenario, including cross-terms. |
| anchor-moments.csv | six predicted mean moments for each scenario, setting and z∈{-1,0,1}, with conditional SE. Ages 30 and 50 are outside overlap. |
| path-estimates.csv | ten parameter values, delta SE and 95% intervals; rho_XS, a_X, a_S, b, c_X, c_S, I_X, I_S, D_X, D_S. |
| contrasts.csv | setting 1 minus setting 0 at fixed z; only scenarios with a setting term; derivative includes shared covariance. |
| structural-fits.csv | five restricted anchor models at z=0; parameters and df only for anchors (six age-slope terms profiled); Q2, regular asymptotic p (blank for saturated), Qstudy, Q1, minimum endpoint eigenvalue. |
| structural-paths.csv; structural-residuals.csv | fitted paths and observed/fitted/raw residuals for both age-40 anchors. |
| simulation-intervals.csv | 2.5%, median and 97.5% of 30,000 joint Gaussian coefficient draws for products at z=0 and contrast. Not posterior or nonparametric bootstrap. |
| conditional-completion.csv | one row per study/moment; observed flag; conditional expectation under fitted joint model (reported coordinate unchanged); oracle full generated value. |
| missing-sensitivity.csv | 51 deterministic shifts: 17 each of missing MY, SY or XY; products and contrasts, minimum completed correlation-matrix eigenvalue; point only, no nominal intervals. |
| residual-confounding.csv | 53 assumed residual correlations per setting; equivalent b,c,products, unchanged total regression associations, residual variances/covariance; rho_zero_b. Hypothetical family, not observed confounding. |
| influence.csv | 72 whole-study deletions, refitted I_X and I_S contrasts and changes at z=0. |
| lab-data.json; lab.html | embedded precomputed reference tables and offline interactive reader. |
| report.md; .R | editable capstone reporting template and base R reproduction workflow. |

The summary model is exactly Gaussian in this artificial benchmark, not necessarily bounded on the full correlation region; all realized full matrices and simulated anchor draws were admissible. Conditional uncertainty assumes known covariance or treats fitted scale as fixed. Setting and age contrasts are study-level, not effects of treatment, clinical recommendations, or claims about individual people.
