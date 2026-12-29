# Appendix C — data dictionary and independent-review instructions

All data, reports, counts, labels, author clarifications and locators are fictional. The canonical target is the zero-order baseline Pearson correlation among observed scores X (self-efficacy), M (engagement), Y (achievement); larger means more of each. D is verified reverse-coded engagement in this fixture only. No personal or clinical data.

## Files and relations

Use UTF-8 CSV with exact text identifiers (P01 etc.). Header-only "template" CSV files are blank starting points; "demo" files are worked examples, not research evidence. Blank cells mean unavailable or not applicable, never automatically zero. Keep raw records immutable; add reviewer/date/version/source details in a real review, or join to Chapter 6's review-management forms. Record report-to-sample relationships in a normalized linking table if many-to-many. Keep participant linkage private. In this fixture each report identifies one analytic sample.

| File suffix | Grain / key | Fields |
|---|---|---|
| reports | report_id | citation_or_title; cohort_id; sample_id; prespecified priority (1 highest, within report group); source_note |
| samples | sample_id | cohort_id; timepoint; n_recruited; n_common; common_set_confirmed (yes/no/unknown, subject to audit); analytic_set; independence_decision (primary/reserve_overlap) |
| construct-map | map_id | sample_id; reported_construct; canonical_construct; direction (+1 or -1); definition; review_status |
| extraction | record_id | report_id; sample_id; locator; analytic_set; canonical pair; two reported construct labels; effect_type; raw_value; sd1, sd2, df (conversion inputs when applicable); n_pair; sign1, sign2 (validated against map); decision |
| overlap | unordered sample ID pair | shared_n (verified or blank); evidence; action |
| adjudication | decision_id | record_id; issue; resolution; rationale |
| analysis-ledger | sample_id + pair | record_id (blank if unreported); raw_r (Pearson before direction); harmonized_r; n_pair; analytic_set; coordinate_status; sample_status; pair_analysis_eligible; fisher_z; fisher_variance |

Effect types are pearson, covariance, bivariate_t, partial_r, spearman. Covariance SDs must come from the same set; bivariate_t requires ordinary signed Pearson null test (or usual simple regression with intercept) and df=n-2. Pearson boundary values are held; adjusted or rank effects remain original raw_value, but raw_r and harmonized_r are blank. Valid Pearson records with missing n may retain the candidate value but are not eligible. Blank Fisher columns are intentional; these are included for eligible pairs only, with approximate marginal Fisher variance 1/(n-3), not joint covariance.

Coordinate statuses: selected (proposed in source ledger), duplicate, conflict_superseded (discard from canonical choice), ineligible_type, missing_n, boundary, unreported (no source record). The canonical grid has exactly one row per pair/sample and excludes duplicate/superseded alternatives. Sample statuses: joint_ready (common set verified, positive definite, independent priority); pairwise_only (partial data, no joint sampling covariance); quarantine_indefinite; quarantine_singular; reserve_overlap; hold_missing_or_ineligible. A selected coordinate can still have pair_analysis_eligible=no due to sample-level status. All three coordinates in quarantined matrices are held by the illustrative conservative rule. Do not use an eligible marginal coordinate as though jointly independent of other coordinates. In real applications make selection and numerical tolerances explicit in the protocol.

matrix-audit.csv: sample_status, determinant, min_eigenvalue, common_set_confirmed, n_common. Determinant/eigenvalue are blank when candidate Pearson values are incomplete. The computational singularity tolerance is 1e-10, not a rounding-error tolerance for publication. A positive determinant or eigenvalue does not establish source validity or independence.

## Expected checks

8 reports, 6 cohorts, 7 analytic samples, 22 raw cells, 21 canonical positions; 2 primary joint-ready samples (6 coordinates); one pairwise-only sample (2 additional eligible coordinates); 8 eligible marginal coordinates in total. S01/S05 overlap 40, union 160, S05 reserved. S02 raw XM=-.55, covariance=-9/(5*4)=-.45, harmonized XM=.55, MY=.45. S03 XM=0 with n=100; XY=3/sqrt(105), n=98; MY partial_r is ineligible. S04 determinant=-.106; S07 determinant=0; S06 XM n unavailable and XY rank correlation, MY unreported.

Reproduction: from the source directory, run appendix-c.R in R. The production archive's tools/compute-app-c.py generates the fixtures and PNGs; tools/audit-app-c.py independently verifies the frozen data. The HTML embeds the JSON; open it in a modern browser or read its reference data separately. Do not replace the actual source review with these fixture checks.
