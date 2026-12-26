# Appendix G. ADEMP and Simulation Validation

**Evidence status:** Fixed-look 11-scenario and corrected three-scenario sequential synthetic results were executed. The following guidance includes proposed stress tests that are **not** claimed to have been run.

## G.1 ADEMP: plan a simulation before running it

Morris, White and Crowther's **ADEMP** framework asks for **Aims, Data-generating mechanisms, Estimands, Methods and Performance measures**.

| Component | Fraud-control application | Retained project evidence |
|---|---|---|
| Aims | Check false rejection, interval coverage, power and failure patterns | [fixed-look protocol](../docs/simulation_protocol.md) |
| Data-generating mechanisms | Seeded customer mixture, fraud incidence, positive loss severity, assignment, completion, revenue | [config](../config/simulation.json) and [generator](../scripts/simulate.py) |
| Estimands | Population USD/customer ITT plus finite-sample truth | [framework](../docs/mathematical_framework.md) |
| Methods | Welch and pooled-preperiod CUPED, corrected stopping follow-up | [estimators](../scripts/estimators.py) and [stopping code](../scripts/validate_stop_followup.py) |
| Performance | Bias, empirical SE, average SE, coverage, rejection, failures, runtimes, MCSE | [fixed-look results](../results/fixed_20261226/) and [corrected summary](../results/stop_followup_corrected_20261226/) |

The fixed-look protocol specified 11 scenarios at 1,000 replicates each. Compare null, 10/20/30% reductions, strength of preperiod correlation, rare/less-rare fraud, heavier tails and sample sizes. The fixed-look simulation does **not** establish repeated-look safety.

## G.2 What each performance metric means

Let \(R\) denote **independent successful simulation replicates** under a defined scenario and method, \(\theta\) known data-generating truth, \(\hat\theta_r\) the replicate estimate, \(\widehat{SE}_r\) its estimated standard error, and \(I_r\) a nominal interval.

- **Bias:** \(\overline{\hat\theta}-\theta\), in USD/customer.
- **Empirical SE:** sample standard deviation of \(\hat\theta_r\), in USD/customer.
- **Average model SE:** \(R^{-1}\sum_r\widehat{SE}_r\); compare to empirical SE.
- **Coverage:** \(R^{-1}\sum_r 1\{\theta\in I_r\}\).
- **Null rejection:** empirical Type I error when the null is true.
- **Non-null rejection:** empirical power for a specified effect.
- **Failure rate:** (failed requested replicates)/(all requested replicates), with explicit error classes.
- **RMSE:** \(\sqrt{R^{-1}\sum_r(\hat\theta_r-\theta)^2}\).
- **Computational cost:** runtime, memory and environment under recorded inputs.

For a Bernoulli performance rate \(\hat p=k/R\) estimated from independent replicates,

\[
MCSE(\hat p)\approx\sqrt{\frac{\hat p(1-\hat p)}{R}}.
\]

**Example:** 48 crossings out of 1,000 gives 4.8% with MCSE 0.676 pp. The ordinary normal MCSE estimate becomes misleading near zero or one. Use exact binomial or suitable bounded intervals there. Paired method comparisons on the same simulated cohorts should use the variance of **within-cohort differences**, not pretend their estimates are independent.

## G.3 Better failure reporting

The generator, data-collection/QA gate, estimator and decision layer can fail for different reasons. Separate missing labels, SRM invalidity, degeneracy/nonfinite estimates, and unrun replicates. Retain both numerator and denominator, code hashes, seeds, Python dependencies and prospective protocol. Never silently discard errors to report a nicer power estimate.

## G.4 Transfer and interview traps

**Unrun educational extensions:** skew changes, repeated transactions, missingness, differential maturity, severe legitimate-customer harm, bootstrap calibration, interference and comprehensive joint safety behavior should be distinctly described as future experimental designs, not completed validation.

**Interview question:** “A model showed 84% power on simulations. Is it validated for payment operations?” No. That is generator-conditional power. Ask whether realistic data-generating assumptions, labeling, customer clustering and decision rules were reproduced.

**When not to use:** after-the-fact scenario choice to make results meet a target. Prospective protocols must remain identifiable.

**References:** Morris, White and Crowther (2019), *Statistics in Medicine* 38:2074–2102, DOI https://doi.org/10.1002/sim.8086; [published validation interpretation](../docs/validation_results_20261226.md).
