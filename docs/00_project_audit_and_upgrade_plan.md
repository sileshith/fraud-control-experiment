# Project audit and upgrade plan
Audit date: 2026-12-26. Scope: local, synthetic research only. No repository or artifact is to be published, pushed, uploaded, or externally shared without the owner's final release decision.

## Baseline evidence
The prior skills audit identified this as substantial experiment-design evidence, not evidence of an executed experiment. The current local repository was inspected at main, commit 870887d; its working tree was clean and it had no configured remote. The files outside .git are README.md, docs/preregistration.md, docs/power_table.md, scripts/power_table.py, and .gitignore. No simulator, estimator, tests, configuration, notebook, or results were present.
The README describes a frozen design and analytic planning table, not a completed trial. The preregistration is marked frozen v1.0 on 2026-11-30, written before any simulator or estimator. Its outputs are to be described as in-simulation results under assumptions, never measured business effects. The prior payments project is contextual input, not this experiment's dataset.

## Design to preserve
- Customer-level 50/50 assignment by salted SHA-256; enrollment at the first eligible card-not-present transaction in the trailing-seven-day score percentile band [90, 98). Assignment is fixed by customer and analysis is intention-to-treat.
- Primary outcome is matured fraud loss in USD per enrolled customer over a 30-day exposure window. The estimand is treatment minus control; a negative difference is beneficial. Maturity is 30 days after a transaction, with the full exposure window matured before a customer contributes.
- The primary analysis is customer-level difference in means with Welch standard error and customer-level bootstrap cross-check; the preregistered CUPED covariate is pre-period transaction count over 60 days, with pooled coefficient and both adjusted and unadjusted estimates reported.
- G1 is legitimate checkout completion, a customer-clustered ratio; its 95% lower bound on treatment minus control must exceed -2.0 percentage points. G2 is legitimate revenue per enrolled customer; the lower bound on relative change must exceed -2.0%. Both inferential guardrails must pass. Challenge abandonment and added p95 latency are descriptive treatment-arm monitors.
- Run the 50/50 enrolled-customer SRM check first; p < 0.001 invalidates the result pending investigation. The primary uses three mature-information looks at 1/3, 2/3, and all of maximum enrollment, with two-sided Lan-DeMets O'Brien-Fleming-type boundaries 3.710, 2.511, and 1.993. Early efficacy needs a reduction crossing the boundary and both guardrails; early safety, no futility, and the final decision table remain as specified in the preregistration.
- The design-stage headline assumes 3.4% window fraud prevalence, conditional amount CV 1.5, a 20% relative reduction, alpha 0.05 and 80% power. The table gives 37,121 per arm fixed design and approximately 37,604 per arm maximum after sequential inflation. These are assumptions and approximations, not observed outcomes.
- Before the headline readout, the frozen plan calls for 1,000 full-procedure A/A simulations with false-positive rate 0.05 +/- 0.014, SRM sensitivity, hand-calculated estimator checks, CUPED unbiasedness against known truth, and simulation-based power; a gap is reported, not silently resized. Seed and parameters must be fixed and committed before the headline readout.

## Existing implementation and risks
scripts/power_table.py uses NumPy and SciPy to calculate normal-approximation sample sizes and numerical multivariate-normal group-sequential boundaries. It writes directly to docs/power_table.md: do not run it in place during preservation. The checked-in table is an approximation, explicitly not a simulation validation. Numerical integration reproducibility and independent verification remain open; no test run or scientific validation is claimed here.
The local base interpreter observed during audit was Python 3.11.13, NumPy 1.26.4 and SciPy 1.16.0. There is no declared environment lock or test runner in the repository. A clean-environment reproduction is not yet demonstrated. Preserve the original design documents byte-for-byte and compare their identity to the baseline hashes below.
Implementation details needing a dated pre-readout addendum include the exact byte encoding and salt serialization for assignment, boundary conventions for time windows and ties, maturity/look construction, missing or zero denominators, and finite-sample versus population truth. Clarifications must not change the frozen estimand, guardrails, or decision rules. A material conflict requiring a design change is blocked for owner decision; no headline results should be examined first.
Heavy-tailed zero-inflated outcomes, repeated customer transactions, sequential stopping, ratio guardrails, and conditional fraud severity create risks for naive standard errors or biased selection. The 3.4% input came from a transaction-level historical prevalence and is only a planning proxy for customer-window prevalence. Assumptions and calibration uncertainty must be explicit, and nominal coverage, type-I error, power, and achieved variance reduction must be measured rather than asserted.

## Sequence and gates
1. Literature: verify accessible primary and benchmark sources, licenses and attribution; record inaccessible items rather than claiming review.
2. Mathematical framework and dated addendum: reconstruct estimand, inference and decision rules, establish conventions before outcomes. Preserve the preregistration.
3. Synthetic generator: seeded, configurable customer/transaction potential outcomes with known truth, trigger, stable assignment and maturity; test determinism and plausibility.
4. Integrity and quality: fail closed on SRM, duplicate/customer assignment, data validity and leakage; exercise injected failures.
5. Analysis: implement preregistered ITT and CUPED first, guardrails and sequential decision; only then supplement with AIPW, clearly labeled.
6. Validation: run toy-value checks, null and alternative Monte Carlo, coverage, bias, power and sensitivity with Monte Carlo uncertainty; report failures and do not tune to headline results.
7. Decision framework: show effect, uncertainty, guardrails and friction trade-off without treating MDE as a business threshold.
8. Automation: configuration-driven local CLI, tests, smoke/demo/validation/report commands and reproducible environment, with a locally prepared CI workflow only; no deployment.
9. Research report and figures: communicate methods, known truth, limitations, assumptions and actual validated results; no invented metrics.
10. Independent verification and publication readiness: rerun from a clean environment, inspect artifacts, retain an evidence ledger and leave release to the owner. Publication readiness is not permission to publish.

## Baseline content identities
SHA-256 checksums recorded immediately after the read-only audit:

```
ea42550e714491fa34aa5a4ea2b0aef10ead98f2f2cc1c5968cdf79dca64dc8c  README.md
10b5fcd550c7ba45c00a8e32bbbab5b087a970d789ca121094443ff51f638a61  docs/preregistration.md
2002d7f55506f98694b272dd4d0ab7a3d117fc6735c4d822799d460ae9457438  docs/power_table.md
866d31f507d24b301f315d47ea5b063fc566d4fe8404a594c263ba4afe31bcc5  scripts/power_table.py
```
