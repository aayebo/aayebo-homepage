# Appendix D — local R project starter

Meta-Analysis Made Practical, Volume V | Abraham Ayebo

These are educational synthetic covariance and correlation fixtures, not actual studies. No actual R lockfile, output transcript, SE results or real data are pre-supplied. Native runs require your local verified R environment.

## Quick start

1. Extract the whole bundle to a new dedicated directory. Open that directory in a terminal or open AppendixD.Rproj (optional RStudio project).
2. From that directory, run `Rscript appendix-d.R`. It uses base R only.
3. Install packages deliberately, using the instructions in the appendix; for a simple non-isolated test, review and run `Rscript appendix-d-setup.R --install`. For an isolated project, use the renv workflow below instead.
4. Run `Rscript appendix-d.R --native`. Review the entire console output and all warnings. The common scenario is an exact repeated moment target. The separate `--varied-rem` option is exploratory.
5. Keep a new run log, complete the environment template, and record actual checks. Do not edit the fictional input to force a pass.

## Isolated renv project (recommended)

Launch R in this directory; install renv from your intended repository and use `renv::init(bare=TRUE)`. Restart the project session. Verify .libPaths(), install needed packages with `renv::install(c("lavaan","OpenMx","metaSEM","rmarkdown"))`, run both scripts and check actual native results. Generate a genuine lockfile only after success, using `renv::snapshot(type="all")`. Check `renv::status()`. To reproduce a recorded environment, use the real lockfile and `renv::restore()` on an appropriate R/system setup. Do not fabricate a lockfile or treat it as a substitute for system dependencies.

## Expected reference

Covariance-scale slopes a=.75, b=.64, cp=.48; correlation-scale a=.50, b=.48, cp=.24. Those are algebraic point-estimate targets, not verified package output. Read the data dictionary for remaining quantities and sample assumptions. The common and varied scenarios are alternatives, each 12 entries, never pooled together.

Open appendix-d-lab.html offline to check the six matrix fixtures, compare manually entered slope estimates, and view the scenario rows. The browser lab is not R and does not inspect your computer.

No native R tests were executed in the production environment. If a package check fails, report the actual error and version. Do not fabricate a successful transcript. Once the environment is working, archive the source files, lockfile and vetted logs; keep local installed libraries and private logs outside public Git repositories.
