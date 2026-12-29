# Appendix G — data dictionary

All records are independent fictional Gaussian summary vectors. No participant-level content. Seed 7122026; generator uses NumPy. The third transformed coordinate is the Fisher transformation of the partial correlation MY given X, not the transformation of a marginal MY correlation.

| File suffix | Contents |
|---|---|
| complete / masked | 40 rows each: study (1–40), context (0/1), flag (0/1), n (synthetic sample size), z1,z2,z3. Masked has 12 blank z3 cells, not zeros. |
| sampling | 360 rows, study and 1-based row/col, covariance value; order z1,z2,z3. |
| shape | 3×3 stipulated between-study covariance shape K, row and column order z1,z2,z3. |
| truth | context and generating mean coordinates, common true tau and observation offset for flagged studies. |
| grid | scenario, 601 tau nodes, quadrature probability mass, normalized-prior marginal log likelihood (conditional on tau). |
| conditional | seven nodes per scenario (0,.05,.12,.20,.40,.80,1.20), context, row/col, conditional mean of row coordinate repeated across columns, covariance. |
| summary | scenario ID, input, stipulated bias_shift, prior mean SD, prior half-normal tau SD, kind, study and observed counts; target, mean, SD, equal-tailed endpoints and median, posterior proportion >0 on 30,000 independent grid-mixture draws. |
| quadrature-check | scenario, step (.004,.002,.001), deterministic tau mean and SD, z30/z31 posterior means, mass in nodes >=1.18. |
| primary-draws | 30,000 draws: tau, mean vector z10/z20/z30 and z11/z21/z31 (coordinate then context), two context functions, their difference, and two latent future-study functions and difference. |
| prior-predictive | 6 prior settings, number of latent new-study draws, proportions |a|>.8, |b|>1, |ab|>.5 and indirect equal-tailed quantiles. |
| ppc | 2,000 posterior draws, observed and replicated Q, observed and replicated flagged-minus-unflagged z3 mean residual. |

Primary model: masked-s0.35-h0.2, fixed zero offset. Offset subtracts a stipulated amount from flagged reported z3 values; it does not modify the latent future-study target. Complete and masked inputs differ ONLY in 12 removed coordinates. Deletion models are masked; omit flag==1 or study==1. All 19 scenarios share K and known V_i. Posterior intervals and tail fractions are Monte Carlo summaries; the independent dense replay checks marginal log likelihood and conditional moments at seven nodes, normalized weights, refinement, and primary draw summaries. The data do not benchmark native MASEM software or empirical sampling covariance estimation.
