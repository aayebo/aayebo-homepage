# Appendix H resource dictionary

Files are UTF-8 CSV with header rows unless noted. All examples are synthetic and use the previous frozen Appendix G summary. Blank template rows are intentionally absent; add records.

- source-manifest: path relative to source/, logical unit, file kind, byte count, lowercase hexadecimal SHA-256. Frozen A–G source snapshot only, excludes mutable _quarto.yml and root dotfiles; not a whole-release manifest. Does not include H resources, private solutions, QA or print proofs. No file manifest hashes itself.
- lab-directory: readable unit, book topic, HTML title, filename, editable manuscript, primary R script where present, count of same-unit files in prior snapshot. App H has no prior snapshot count. Opening linked labs requires the whole source folder or deployed reader.
- glossary: term, original concise definition, chapter/appendix location (numbers = chapters, letters = appendices), topic.
- checklist: ID, phase, requirement, suggested evidence, critical flag, review status, reviewer, evidence location, notes. Default status not reviewed. Critical is a conservative local publication gate, not a validated quality score.
- run-log: one row per execution (version, date, analyst, inputs/code, environment, seed, command, outputs, exit and warnings).
- claim-registry: one row per numerical claim (display location, estimand/scale, scenario, exact source selector, column, full precision, rounded display, absolute tolerance, verification and notes).
- claim-example: three completed illustrative rows from Appendix G Table G.5 with full precision median, lower and upper equal-tailed endpoints, rounding, tolerance.
- discrepancy-log: issue/version information, expected vs observed, steps, owner, resolution and retest.
- model-card: one row per modeled scenario; target, population, model and analysis decisions plus limitations.
- release-review: artifact-level rights, sensitivity and access classification, hash, proposed public inclusion decision. A blank row does not imply approval.
- protocol-amendments: dated original/revised plan, rationale, whether before outcomes reviewed and impact.
- lab-data.json: frozen subset of catalog, glossary, checklist, claim-example and metadata for offline UI. Does not hold every file's bytes.

The checklist is an original companion to systematic review reporting guidance, not PRISMA itself or an instrument for scoring quality. The stand-alone H laboratory includes searchable content and checklist export; its resource links resolve when placed in the full source directory. No answers or private data are stored in the lab.
