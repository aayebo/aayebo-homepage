# Chapter 10 resource dictionary

All examples and simulation draws are synthetic; earlier education-pilot-wide.csv and chapter-08-pilot-V.csv are unchanged. Pair order XM, XY, MY. Raw-correlation Gaussian working model for pilot. The stored covariance subblocks come from the complete pilot, not estimable from missing correlations alone.

- chapter-10-masked-pilot.csv: study_id, original sample size n, XM/XY/MY; blank denotes artificial removal, never zero. Original values remain in education-pilot-wide.csv.
- chapter-10-model-fits.csv: data view, ML/REML, CE/ID/DIAG/CS/UN; count of effects and studies, nominal covariance parameter count, minimized negative log-likelihood (REML omits design-only constant), residual discrepancy (not a calibrated post-fit Q test), minimum eigenvalues of heterogeneity T and reconstructed mean R, optimizer status, count of starts and objective spread; AIC only for ML. Values printed to 10 decimals; near-zero eigenvalues are boundary diagnostics.
- chapter-10-pooled-estimates.csv: by data view, method, structure and coordinate; raw mean, conditional plug-in SE, heterogeneity SD tau, mean confidence and new latent truth prediction intervals using 1.96. They exclude covariance-estimation uncertainty and are not exact small-sample intervals.
- chapter-10-model-matrices.csv: T and C by named row/column. C is conditional mean covariance, not T.
- chapter-10-masked-predictions.csv: masked CS restricted latent true-effect predictions, reported flag and observed value if reported. The two SE columns are fixed-T Gaussian prediction-error SDs for known or estimated mean. Not imputations of sample estimates.
- chapter-10-ID-profile.csv: shared variance grid and ML/REML negative log-likelihoods, means and mean SEs, separately for corresponding data views.
- chapter-10-missingness-simulation.csv: three mechanisms and three estimators per coordinate; independent replicate count within each scenario, mean fraction reporting coordinate two, truth, mean estimate, bias, empirical SD, RMSE, mean SE, nominal coverage fraction. 5,000 paired arrays x 40 studies per scenario; Fisher-scale Gaussian working model; T and V known, not estimated.
- chapter-10-lab-data.json: complete reference inputs, reporting mask, saved REML fits and simulation rows for self-contained lab. The mask hides observations in analysis, not secret data.
- chapter-10.R: R reconstruction, fitting and independent shorter simulation; optional metafor cross-check. R execution pending.
- chapter-10-lab.html: self-contained reference and manual fixed-covariance explorer.
- ch10-*.png: four original figures rendered by tools/compute-10.py.
