# Chapter 19: synthetic clustered moment benchmark

No real participants or reports are present. The data-generating model is Gaussian on the unbounded vector of raw correlations, with fixed moment covariance. It is a first-order sampling approximation, not actual correlation matrices generated from participant datasets. All 89 main reported matrices and all simulated pooled matrices happen to be admissible. The independent clusters in this artificial design are 30 cohorts; 89 reports contain 267 moment entries. There are 15,062 hypothetical participant occurrences, 11,242 distinct participants under the stipulated common-core design. The moment order is XM, XY, MY. True mean (.4,.3,.498); structural paths a=.4,b=.45,c=.12,ab=.18. Seed 190427.

- chapter-19-design.csv: cohort C01–C30, reports k, n per report, shared_n m (a common core shared by every pair in the cohort), overlap_fraction m/n, unique_n m+k(n−m).
- chapter-19-overlap-ledger.csv: cohort, report_1/report_2, shared_n, n1/n2. Pairs within cohorts have exactly the stated overlap in the synthetic design.
- chapter-19-moments.csv: cohort, report, n, shared_n, moment, generated estimate, sampling_variance, total marginal variance. Within cohort, rows in report-major order, then XM, XY, MY.
- chapter-19-reference.csv: 1-based row/col (three-moment order), Gaussian correlation influence covariance A, cohort heterogeneity H, report heterogeneity T. H and T diagonal, A full. Within each cohort V uses C ⊗ A/n, with C diagonal 1 and off-diagonal m/n. Total Omega = V + J ⊗ H + I ⊗ T.
- chapter-19-covariance.csv: cohort, 1-based row/col in report-major order, sampling_covariance V and total_covariance Omega. All blocks positive definite.
- chapter-19-moment-estimates.csv: method, moment, estimate, SE. Oracle true weights; report-independent correct report-marginal blocks but zero cross-report blocks; cluster-CR1 same estimates with G/(G−1) residual cluster sandwich; independent-true-variance uses the benchmark generating covariance in the exact fixed-weight sandwich.
- chapter-19-moment-vcov.csv: method, 1-based row/col in moment order, covariance.
- chapter-19-paths.csv: method, parameter (a,b,c,ab,total), estimate, SE, lower/upper nominal 95% delta intervals. CR1 uses t29 as illustrative small-cluster reference; other rows use normal critical values.
- chapter-19-scalar-reml.csv: cohort and report variance estimates, half negative restricted likelihood without constants, estimate_XM, conditional_SE, solver convergence, generating variances. Sampling covariance held known. Profile: chapter-19-scalar-profile.csv with fixed cohort variance, profiled report variance, twice increase in objective.
- chapter-19-sensitivity.csv: overlap and cohort variance multipliers; estimate_ab; working_SE and true_reference_SE (using generating covariance under working weights), lower and upper working normal intervals.
- chapter-19-cluster-bootstrap.csv: 2,000 whole-cohort resamples of the main benchmark using original known covariance blocks, parameter estimates and pooled admissibility.
- chapter-19-simulation-replicates.csv: scenario, replicate, method, parameter, estimate, SE, interval, covered, admissible. 800 independent reviews for each of 3 scenarios; matched draws for 3 methods and 2 parameters: 14,400 records. Scenario independent has no overlap or H, overlap-only has overlap and no H, overlap-shared has both. T persists. Oracle/independence use known marginal covariance, CR1 uses cohort residual scores. 
- chapter-19-simulation-summary.csv: scenario, method, parameter, replicates, admissible, bias, empirical_SD, mean_SE, coverage and plug-in MCSE.
- chapter-19-lab-data.json: embedded frozen summaries for interactive lab; not refitted by sliders.
- ch19-*.png: design effect, example covariance blocks, sensitivity, coverage.

Python tools/compute-19.py regenerates data, fits and figures; R chapter-19.R reproduces main calculations and analyzes frozen generated records. No claims of native-package MASEM or CR2 calibration. Numeric outputs are conditional on artificial known sampling covariance, cluster design and working weights; do not interpret as empirical education results.
