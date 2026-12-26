# Simulation protocol — fixed-look validation (2026-12-26)

Status: prospective design, not evidence of validation. Synthetic only. No deployment decision. Commit this protocol and implementation before principal runs; retain deviations and failed runs.

## Aim and estimand
Assess baseline Welch and pooled-preperiod CUPED on the same independent synthetic cohorts. Primary estimand is population mean loss per enrolled customer, treatment minus control. For simulator parameters the truth is -reduction * loss_mean * ((1-high_share)*p_low + high_share*p_high). Also retain each cohort's paired potential-outcome mean difference as a diagnostic. Fixed-look intervals and tests are NOT sequentially adjusted.

## Matrix
Baseline is config/simulation.json, total N=75,210, 50/50 hash assignment, 20% reduction. One factor at a time:
| ID | Change from baseline |
|---|---|
| null | reduction 0 |
| below | reduction 0.10 |
| mde | reduction 0.20 |
| above | reduction 0.30 |
| weak-x | pre_count_low=20, pre_count_high=20 |
| strong-x | pre_count_low=5, pre_count_high=55 |
| sparse | p_low=0.01, p_high=0.0333333333333333 |
| less-sparse | p_low=0.04, p_high=0.1333333333333333 |
| heavy-tail | loss_cv=2.5 (positive loss severity) |
| half-n | N=37,605 |
| double-n | N=150,420 |

Compare sizes as total customer counts, not per-arm. Config's 3.4% event rate is an incidence; the 1.5 CV applies to positive severity, not the unconditional zero-inflated loss. Therefore the analytical table's CV assumption is not matched and a power discrepancy is expected; do not present this as a direct calibration.

## Reproducibility and precision
Use 1,000 independent cohort replicates per principal scenario, replicate IDs 0–999; generate uses separate baseline and outcome SeedSequence streams from committed config seeds keyed by replicate ID and SHA assignment keyed by ID. Across scenarios use common replicate IDs to enable paired comparisons; estimators share each cohort. Pilot IDs 100000–100009 are disjoint and exploratory. Record code commit, config/protocol hashes, environment, wall time, scenario overrides and all replicate rows. No silent exclusions: retain errors and denominators; failed estimators make the corresponding summary incomplete.
With 1,000 runs, MCSE of an estimated 5% error rate is about 0.0069; at 80% power it is about 0.0126. Report sqrt(p*(1-p)/R) and binomial intervals, with actual R. Pilot runtime before the full matrix; explicitly record unrun scenarios if infeasible, never relabel a pilot as validation.

## Analysis and diagnostic criteria
Record estimate, SE, p, CI endpoints, population and finite-cohort truths, theta and errors per replicate. Summarize bias against population truth, empirical variance and SD, RMSE, mean SE, mean interval width, coverage, two-sided rejection at 0.05, and paired variance reduction 1-var(CUPED)/var(Welch). Report null rejection as type I error and non-null rejection as power, with MC precision. Inspect null rejection and coverage outside nominal +/- 3 MCSE, bias relative to MCSE of the mean, non-finite values, and estimator failures; investigate rather than force convergence to nominal. Preserve unfavorable outcomes and reruns separately.

A/A sequential boundary crossing and guardrail operating characteristics require separate validation; this fixed-look protocol does not establish them. Bootstrap, AIPW, event timing/eligibility and real-data provenance are also not validated by this study. Do not use descriptive outputs for ship/hold decisions until all preregistered gates are independently met.
