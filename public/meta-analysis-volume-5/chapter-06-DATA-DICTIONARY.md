# Chapter 6 — Fictional review and extraction exercise

All retrieved citations, family IDs, report locations, participant counts and values are fabricated educational examples. They are distinct from the synthetic education pilot in Chapters 1–3. No real reports or participants are represented. Do not cite these data as empirical research evidence.

- **records.csv** (chapter-06 prefix on all files): 18 bibliographic records, 15 retained, 3 duplicate links.
- **reports.csv**: 15 report IDs A–O; screening_decision distinguishes title, full-text exclusions and 10 included reports. Semicolon-separated sample IDs represent many-to-many report linkage. family_id links related reports.
- **samples.csv**: ten candidate sample units; sample_rule distinguishes common cases, partial reporting, unequal pair counts and adjusted-only output. n_total is a fictional sample enrollment/total count, not necessarily a pair-specific contributing count. overlap_group O01 links S09 and nested S09B. audit_status is the reference workflow disposition, not a generalized algorithm.
- **extraction-raw.csv**: three canonical target pairs per unit in XM, XY, MY order. X self-efficacy; M engagement; Y achievement. Raw labels are simplified fictional labels. Directions are approved ±1 sign indicators, not inferred from effect signs. effect_type pearson_r or partial_r; pair_n blank if no value reported. Source locator identifies fictional source. timepoint baseline. none vs prior achievement adjustment. NR is represented by blank numeric value and source_status not_reported, not 0.
- **extraction-harmonized.csv**: raw value, sign product, transformed value, moment type, pair n, reference sample disposition and usable_ref. Numeric values held/excluded are retained for audit. Do not pool all numeric entries. S02 reported XY=0; S05 XY missing. S07 transformed partial_r does not become Pearson.
- **matrix-audit.csv**: determinant/minimum eigenvalue only for complete common-case Pearson moment matrices (including S09B diagnostically). Blank values indicate no appropriate complete/common-case check. A positive-definite check is not scientific eligibility.
- **coverage.csv**: eligible observed pairs only, sample IDs, count of independent candidate units and descriptive summed pair n. Not a pooled sample size.
- **screening-flow.csv**: record, report, family, candidate and disposition counts in the fictional review.
- **adjudication-example.csv**: fictional two-extractor disagreement for S01-XY; .34 is the reconciled value.
- **template-*.csv**: blank header-only reusable forms for search, reports, samples, extraction and adjudication. Adapt to real protocol; preserve versioning.
- **lab-data.json**, **lab.html**: standalone study audit laboratory. Hypothetical S05 completion does not modify raw records, eligibility, or coverage. All-candidate view withholds summed n and usable co-availability.
- **chapter-06.R**: base-R reproduction of linkage, orientation, admissibility and inventory. R was not available in the production environment. See independent Python/Node tests in qa/chapter06.

The reference inventory consists of S01, S02, S03, S04, S05, S09; S05 is incomplete. S06/S07/S08 are held for different reasons. S09B overlaps and is excluded. The complete-only sensitivity inventory contains S01,S02,S03,S04,S09. All files are for teaching and pre-synthesis audit, not MASEM estimation.
