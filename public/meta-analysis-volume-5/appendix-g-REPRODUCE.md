# Appendix G reproducibility guide

Extract the starter ZIP so source/ and tools/ are siblings. Open source/appendix-g-lab.html locally; there is no network dependency. Read the data dictionary and manuscript first.

- Python (NumPy, pandas, SciPy, matplotlib): from extracted root run python tools/audit-app-g.py, which uses a dense marginal Gaussian formulation independent of the generating accumulator.
- Base R: from source/ run Rscript appendix-g.R, optionally append --draw to generate fresh joint posterior/predictive samples in appendix-g-user-draws.csv. The numerical tolerances check the frozen grid and conditional outputs; random draws need not agree draw for draw across languages. Native R is not installed in the authoring environment; execute this as part of final checks.
- To regenerate fixtures, use a *copy* of the entire source folder and run python tools/compute-app-g.py then python tools/make-app-g-lab.py. This rewrites synthetic data and summaries. Recheck the manuscript if changing any design. Run node tools/test-app-g-lab.js to test simulated DOM controls.
- Report the mask, coordinate definition, K, V, prior scales, stipulated offsets, exclusion criteria, grid accuracy, posterior and predictive target, and PPC discrepancies. This is a Gaussian transformed-summary model, not a native MASEM package fit.
