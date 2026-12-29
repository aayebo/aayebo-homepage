# Chapter 9 data dictionary

All data are synthetic. The original education-pilot-wide.csv and Chapter 8 covariance file chapter-08-pilot-V.csv are unchanged. Pair order XM, XY, MY; X=self-efficacy, M=engagement, Y=achievement. Run tools/compute-09.py for the Python references, chapter-09.R from source/ for base-R reproduction. Exact finite-sample statements apply only to the known-covariance Gaussian-effect benchmark, not estimated sample correlations.

## Named matrix CSVs (all prefix chapter-09-)

The first column is row label. Remaining columns use the same coordinate labels. Matrices raw-C, fisher-C, fisher-back-C describe pooled covariance on raw, Fisher, and delta back-transformed scales respectively. pilot-diagonal-working-C uses the diagonal assumption; pilot-diagonal-actual-C propagates the original full reference V through diagonal weights. “Actual” means conditional on those full reference covariance matrices, not an observed truth about empirical data. pilot-pooled-R is the reconstructed three-variable participant correlation matrix, labeled X,M,Y.

## Other CSVs

| File (prefix chapter-09-) | Contents |
|---|---|
| toy-input.csv | Two abstract two-coordinate study vectors, two variances and cross covariance each. |
| feasibility-input.csv | Artificial precision pattern: two admissible 3-variable correlation matrices, three known working variances per study. Not complete-case normal-theory covariance. |
| pilot-summary.csv | Methods and coordinate; working estimate and SE in analysis scale; r estimate and marginal interval; working Q repeated across coordinates; nominal p only for full GLS models. Missing entries indicate not calculated. |
| pilot-weights.csv | Study, output pair, input pair; raw and Fisher matrix-weight entries (signed). |
| pilot-influence.csv | Study Q contribution, trace weight, residual quadratic using V_i−C, leave-one-out vector and SE, Q and norm of deletion shift. |
| pilot-sensitivity.csv | lambda in [0,1] multiplying reference off-diagonals; three pooled raw estimates and SEs; difference SE under working and propagated reference covariance; Q and pooled-R smallest eigenvalue. |
| known-V-sim.csv | Two scenarios, 30,000 replications each, shared errors across scenarios. GLS estimand, empirical mean and SD, theory SE, coverage, mean Q and expected Q; rejection rates, noncentrality, joint region coverage for weighted target. Scenario shifted uses deterministic shifts, not stochastic random effects. |
| correlation-sim.csv | Two sample sizes, six studies each, 5,000 replications per sample size. Oracle first-order, full plug-in and diagonal plug-in methods use identical simulated Pearson matrices within scenario. Columns record true r, mean, bias, empirical SD, mean working SE, coverage, mean working Q, nominal Q exceedance rate. |

The four ch09- PNGs show pooled intervals, joint ellipses, contributions/omission influence and simulated Q distributions. chapter-09-lab-data.json is an embedded copy of the named input arrays and summaries used by the offline laboratory. R uses independent random generators and fewer simulation replications; compare stochastic outputs within Monte Carlo error, not bit-for-bit.
