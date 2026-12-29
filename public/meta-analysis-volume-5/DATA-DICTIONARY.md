# Education pathway pilot — synthetic data

Twelve independent synthetic samples, generated with fixed seed 20261226 from a standardized recursive three-variable model. No published studies or real people are represented. This is an initial foundational benchmark, not the ultimate education or health capstone dataset.

- X: learning self-efficacy; M: learning engagement; Y: academic achievement (standardized continuous illustrative constructs).
- study_id / sample_id: synthetic identifiers (one complete independent sample per study in this starting dataset).
- n: common complete-case sample size, same for each correlation in that sample.
- delivery_mode: alternating fictional study-level label, not a manipulated intervention and not a source of causal evidence.
- r_XM, r_XY, r_MY: sample Pearson correlations, rounded to eight decimal places.
- provenance: synthetic_complete, or observed_synthetic in long format.
- variable_1 and variable_2: construct pair identifiers; pair_n: common sample size; sample_rule: complete_case.

The generation script stores the population parameters privately, draws independent Gaussian disturbances and forms sample Pearson correlations. The rounded matrices are checked for positive definiteness. The pilot is not a quantitative review and must not be cited as empirical education evidence. Never use the long-format rows as independent effects within one sample.

The initial R inspection reconstructs each complete matrix and solves one standardized path regression per study. These values do not comprise a MASEM fit. The model algebra is checked in Python. R execution still requires an R installation.
