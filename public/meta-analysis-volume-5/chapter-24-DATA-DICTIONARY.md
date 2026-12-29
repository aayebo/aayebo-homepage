# Chapter 24 — replay and reporting audit

All numerical data are derived from the explicitly artificial Chapter 23 Gaussian-summary benchmark. There are no real publications or human participants. Do not reinterpret any value as clinical evidence.

## Inputs (unchanged from Chapter 23)
- chapter-23-extraction.csv: one row per fictional independent study (72 rows); scale signs, mean age, setting, sample size and six raw correlations. Blank cells are unavailable coordinates. The replay reads only this observed ledger, not oracle or latent columns.
- chapter-23-sampling-constant.csv and chapter-23-heterogeneity-shape.csv: fixed six-by-six benchmark matrices A and K, ordered XS, XM, XY, SM, SY, MY. B_i = A/n_i + tau² K. These are supplied known/reference matrices, not empirically estimated in this chapter.
- chapter-24-input-manifest.csv: SHA-256 fingerprints and byte counts for these three inputs. A checksum detects change, not correctness or permission.

## Outputs
- chapter-24-replay.csv: 12 rows, two conditional contrasts for each of six scenarios. Age is 40 in adjusted models, not adjusted otherwise. Estimate = setting 1 minus setting 0 path product; se = joint delta standard error; lower/upper = estimate ± 1.96 SE (approximate fixed-working-covariance intervals). Not causal effects.
- chapter-24-fit-summary.csv: six rows; independent studies, observed moment count, coefficient count, GLS discrepancy Q, residual df, known working heterogeneity scale tau.
- chapter-24-coefficients.csv: primary 18 coefficients in term-major order, 0-based indices for intercept, setting, mean age in decades centered at 40; each block uses the six pair labels above.
- chapter-24-coefficient-covariance.csv: 324 full covariance entries, 0-based row/col indices.
- chapter-24-claim-reference.csv: 12 claims C01–C12, specification tags, full-precision values, nullable interval endpoints, display precision, source filename and kind. Age "not applicable" for aggregate counts/fit statistics; "not adjusted" for unadjusted contrasts.
- chapter-24-draft-claims.csv: intentionally erroneous fictional draft, nine registered claims with discrepancies; never treat as reportable results.
- chapter-24-corrected-claims.csv: corrected display values; still needs human review.
- chapter-24-claim-audit.csv: numeric/metadata check status and field list for each candidate. Passing does not certify the scientific validity of a claim.
- chapter-24-semantic-review.csv: six paired fictional statements, suggested corrections and reasons. Human judgment is necessary.
- chapter-24-environment.json: actual Python replay environment at regeneration. No random seed needed for deterministic replay; prior Chapter 23 generator seed belongs to that earlier experiment. R script supplied but not executed in this environment.
- chapter-24-lab-data.json and chapter-24-lab.html: offline interactive report audit and checklist using embedded copies of results, not a fit engine or a live filesystem/hash verifier.
- chapter-24-report-template.md, chapter-24-project-plan.md, chapter-24-claim-template.csv, chapter-24-discrepancy-template.csv: reusable blank templates.
- ch24-*.png: generated figures.

Python: from the archive root, run `python tools/compute-24.py` then `python tools/audit-24.py`. The second compares against immutable Chapter 23 reference outputs. Use a disposable working copy to avoid modifying the original archive. Use `Rscript chapter-24.R` from the source directory if R is installed. Preserve input bytes and document runtime versions; rerunning in a new environment may change low-order digits or figure bytes.
