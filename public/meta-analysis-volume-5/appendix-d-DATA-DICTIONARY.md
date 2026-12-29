# Appendix D — fixture and setup files

All inputs are deterministic fictional moment matrices, not actual observed study data. The common and varied scenarios are **alternatives**, never combine them as 24 independent studies. The sample counts are hypothetical analytic sample sizes for demonstrating package input. No actual inferential benchmark or package-specific finite-sample calibration is claimed.

- appendix-d-covariance.csv: named S matrix (order X,M,Y), SDs 2,3,4; hypothetical n=240. Matrix values are provided as an exact working covariance fixture; use rescaling choices explicitly and compare only slopes.
- appendix-d-correlation.csv: correlation matrix from S by diagonal standardization.
- appendix-d-expected.csv: independent algebraic reference quantities on covariance and correlation scales. a: M on X, b: Y on M controlling X, cp: Y on X controlling M, indirect=a*b, total=cp+a*b, var_x, two residual variances, minimum eigenvalue, determinant.
- appendix-d-study-moments.csv: scenario, study_id, n, r_XM, r_XY, r_MY. 12 records per scenario, hypothetical total n=2,495. Common repeats R exactly, ideal for deterministic point-estimate checking. Varied is constructed by varying standardized path coefficients and computing valid correlation matrices. No random draws or observed sampling error.
- appendix-d-diagnostic-fixtures.csv: six valid/invalid cases for a complete-case input gate. Blank means unavailable, not zero. Expected status describes an initial input gate, not a research inclusion decision.
- appendix-d-lab-data.json: embedded values used by the offline teaching lab.
- appendix-d.R: base R checks and explicitly requested native lavaan, OpenMx, metaSEM smoke runs. Native checks were not executed during production because R was not installed; mathematical fixtures and JavaScript tests were independently verified.
- appendix-d-setup.R: explicit opt-in installer for missing packages; does not update installed packages or create a lockfile.
- appendix-d-environment-template.txt: blank execution record; generate sessionInfo and actual renv lockfile locally after successful validation.

Open the lab locally. Extract the separate starter bundle to a dedicated directory, review and run scripts from that directory. Use the project-specific renv setup in the appendix; do not use a fabricated lockfile. Keep source files fixed for each run. No private inputs are included.
