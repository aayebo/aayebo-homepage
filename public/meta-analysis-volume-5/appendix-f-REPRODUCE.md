# Appendix F workflow starter

Extract the ZIP with its source/ and tools/ folders. Open source/appendix-f-lab.html in a modern browser (offline). Read the data dictionary before using either the complete or masked file.

From source/, run Rscript appendix-f.R (base R) to recompute 30 fixed-covariance fits and compare with the frozen outputs. Native R execution remains to be verified. Optional --native invokes metaSEM on complete input using package-estimated diagonal heterogeneity, with a different sampling covariance and estimand than the conditioned reference; it is not expected to agree with oracle results. Review package versions, status and model matrices before interpreting results.

With NumPy, pandas, SciPy and Matplotlib installed, from extracted root run python tools/audit-app-f.py to independently verify the saved handoffs, fits and deletion results. Run python tools/compute-app-f.py only on a copy if you wish to regenerate the frozen fixtures, followed by python tools/make-app-f-lab.py to embed the new output. The original frozen outputs are authoritative for the manuscript's displayed tables. For a simulated DOM test, node tools/test-app-f-lab.js.

All inputs are synthetic and do not establish any real causal effect. Keep instructor and production QA material private.
