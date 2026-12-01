# Pre-registration: step-up verification for medium-risk card-not-present payments

**Status:** FROZEN v1.0 (2026-11-30). Frozen by the git commit that set this line. Every later change goes in §12 with a date and a reason.

**Written:** 2026-11-28, before any simulator, estimator or analysis code exists. The only code in the repo at this point is `scripts/power_table.py`, which reads no data.

**Data:** synthetic. Every result from this design is a result *in simulation, under stated assumptions*, never a measured business effect.

---

## 1. Decision

A payments risk team scores every card-not-present transaction. Transactions above the review budget are sent to manual review. Transactions below it pass straight through.

**Question:** for transactions in a *medium-risk band* just below the review cut-off, should we add a step-up verification challenge (for example, a one-time code)?

- **Treatment:** medium-risk transactions get a challenge. Fraudsters mostly fail it; some legitimate customers abandon.
- **Control:** current policy. Medium-risk transactions pass straight through.

**Ship** the challenge only if it lowers fraud loss *and* the cost to legitimate customers stays within the margins in §5. Otherwise **hold**.

## 2. Population and eligibility (trigger)

- **Eligible transaction:** card-not-present, model score in the medium-risk band, i.e. score percentile in [90, 98) of the trailing 7 days of traffic. The top 2% is the review budget, matching the largest budget in the prior project (`payments-risk-monitoring-fraud-detection/src/fraudrisk/metrics.py`, `BUDGETS`).
- **Enrolment:** a customer enters the experiment at their **first eligible transaction**. Eligibility is computed and logged identically in both arms, so control has a valid counterfactual trigger.
- **Analysed population:** all enrolled customers, by assigned arm (intention to treat). Transactions in either arm before enrolment are pre-period data, used only for CUPED.

## 3. Randomization

- **Unit:** customer. This keeps one customer from seeing both arms and keeps their transactions independent across arms.
- **Mechanism:** `arm = treatment if SHA-256(salt + customer_key) mod 1000 < 500 else control`, with the salt fixed in `config/` before the first run.
- **Split:** 50/50.
- **Customer key:** the simulator issues a synthetic customer ID. (The prior project's IEEE-CIS data has no true customer ID; this design does not use that data.)

## 4. Primary metric

**Fraud loss per enrolled customer** (USD), summed over the customer's eligible-or-later transactions in their 30-day exposure window, counted only from chargebacks that have **matured**.

- **Maturity:** a transaction's fraud label is final 30 days after the transaction, matching `label_delay_days = 30` in `payments-risk-monitoring-fraud-detection/reports/v2_tabular_core.json`. A customer counts toward the analysis only when their whole exposure window plus 30 days has passed.
- **Estimand:** the difference in mean loss per enrolled customer, treatment minus control. Also reported as a relative change.
- **Direction:** two-sided test, but ship requires the effect to be a reduction.

## 5. Guardrails

Ship requires **every** inferential guardrail to pass. This is an intersection-union test, so no multiplicity adjustment is applied to the guardrails.

| ID | Metric | Type | Rule |
|---|---|---|---|
| G1 | Legitimate checkout completion rate (completed / attempted, legitimate sessions) | Non-inferiority, one-sided α = 0.025 | Lower bound of the 95% CI on (treatment − control) must be above **−2.0 pp** |
| G2 | Legitimate revenue per enrolled customer | Non-inferiority, one-sided α = 0.025 | Lower bound of the 95% CI on the relative change must be above **−2.0%** |
| M1 | Challenge abandonment rate (treatment arm only) | Monitor, not a ship criterion | Reported with a Wilson CI |
| M2 | Added p95 latency (treatment arm only) | Monitor, not a ship criterion | Reported descriptively |

**Confirmed by the owner on 2026-11-30, before freezing:** the band [90, 98), the −2.0 pp margin and the −2.0% margin. They are business decisions, not statistical results. Changing them after freezing must be logged in §12.

## 6. Analysis plan

Run in this order. Do not compute any metric until step 1 passes.

1. **Sample-ratio mismatch (SRM).** Chi-square goodness-of-fit on enrolled counts against 50/50. If p < 0.001, stop: the result is invalid until the cause is found and documented.
2. **Primary.** Difference in means, customer level, Welch standard error. Cross-checked with a customer-level paired-draw bootstrap (2,000 resamples), adapted from `day_block_bootstrap` in the prior project with the unit changed from day to customer.
3. **CUPED** on the primary, covariate = the customer's pre-period transaction count over the previous 60 days. θ is estimated on pooled data from both arms. Both the unadjusted and the CUPED estimate are reported; **the CUPED estimate is the decision estimate** only if it was enabled here before freezing (it is). The achieved variance reduction is reported as measured.
4. **Guardrails.** G1 is a ratio metric with several sessions per customer, so its variance comes from the **delta method** at customer level. G2 is the difference in mean legitimate revenue divided by the control mean; its interval uses delta-method variance for that ratio.
5. **Monitors** M1 and M2, descriptively.

**Intervals:** Wilson for single proportions; delta-method or bootstrap for differences. Wald intervals on proportions are not used (fraud and abandonment rates are small).

## 7. Sample size and sequential monitoring

**Headline scenario** (from `docs/power_table.md`; every input is an assumption that table sweeps):

- 3.4% of enrolled customers have any fraud loss in the window (matches the prior project's prevalence);
- coefficient of variation of fraud amount 1.5;
- true reduction in loss 20%;
- two-sided α = 0.05, power 80%.

→ fixed-design **37,121 customers per arm**; with three looks, maximum **37,604 per arm** (inflation factor 1.013), about **75,200 total**.

G1 at that size: with control completion 0.95, a true drop of 0.5 pp and a 2 pp margin needs 3,471 per arm, so the primary metric sets the size.

**Monitoring:** group-sequential, Lan-DeMets O'Brien–Fleming-type spending, two-sided α = 0.05, three looks at 1/3, 2/3 and all of the maximum matured customers.

| Look | Matured customers (both arms) | Stop for efficacy if abs(z) ≥ |
|---:|---:|---:|
| 1 | ≈ 25,070 | 3.710 |
| 2 | ≈ 50,140 | 2.511 |
| 3 (final) | ≈ 75,210 | 1.993 |

- **Early stop for efficacy** requires the primary to cross its boundary in the reduction direction **and** G1 and G2 to pass at that look.
- **Early stop for harm:** at looks 1 and 2, stop if G1's point estimate is worse than −2.0 pp with abs(z) ≥ 3 (Haybittle–Peto). This uses no α from the primary.
- **No futility stop.** Not planned, so the boundaries above are not adjusted for it.
- Looks happen on matured information only. Because of the 30-day maturity, the first look cannot happen before day ≈ 30 + exposure window + 30 of the experiment, and continuous monitoring would gain nothing.

**Why not mSPRT:** results arrive in 30-day-lagged batches, so always-valid inference adds little over three scheduled looks and is harder to explain. Noted as an alternative in the README.

## 8. Decision rule

At the look where the test stops, or at look 3:

| Primary | Guardrails | Decision |
|---|---|---|
| Significant reduction (boundary crossed) | G1 and G2 pass | **Ship** |
| Significant reduction | Any guardrail fails | **Hold**; report the fraud-vs-friction trade-off |
| Not significant at look 3 | any | **Hold**; report the CI and the effect it rules out |
| Significant increase in loss | any | **Hold**; investigate |
| SRM failed | any | **No decision**; result invalid |

## 9. Validation before any readout

These must pass, and be reported, before the headline scenario is analysed:

1. **A/A:** 1,000 simulated experiments with no treatment effect, run through the full sequential procedure. The overall false-positive rate must be within 0.05 ± 0.014 (≈ 95% Monte Carlo band at 1,000 runs).
2. **SRM sensitivity:** a deliberately skewed assignment (e.g. 51/49 at the headline size) must trigger the SRM check.
3. **Estimator unit test:** the primary estimator, the delta method and CUPED match hand-computed values on a small toy table.
4. **CUPED unbiasedness:** across simulations with a known effect, the mean CUPED estimate matches the true effect within Monte Carlo error.
5. **Simulation-based power:** at the headline scenario, the share of runs that ship must be near 80%. If it is not, report the gap next to the analytic table; do not quietly re-size.

## 10. Simulator commitments

- **Seeds:** every run is seeded. The headline scenario's seed and parameters are written in `config/` and committed **before** the headline readout is run.
- **What is calibrated vs assumed:** fraud prevalence (3.4%) and label delay (30 days) come from the prior project. Daily volume, the medium-band fraud rate, challenge pass rates for fraudsters and legitimate customers, abandonment and amounts are **assumptions**, listed with ranges in `docs/data_card.md` and swept.
- **Volume:** the simulator's eligible-customer volume is set so the test fits a few months. For context, the prior project's data averages about 2,750 transactions per day in its test window (118,109 rows over 43 days). At that merchant's scale the 20%-effect test above would take far longer than a quarter. That is itself a finding, and the README will say so.
- **Honesty about the setup:** the author also writes the simulator, so pre-registration here cannot hide the truth from the analyst. Its job is to fix the analysis before outcomes are seen, so that no analysis choice is tuned to the result. The A/A and power checks in §9 are what show the procedure works.

## 11. What will be reported regardless of outcome

- SRM result, primary estimate (unadjusted and CUPED) with 95% CI, guardrail estimates with CIs against margins, the look at which the test stopped, and the decision.
- A/A false-positive rate, simulation power and achieved CUPED variance reduction.
- A sensitivity sweep over the assumed friction parameters showing where the decision flips.

## 12. Deviation log

| Date | Section | Change | Reason |
|---|---|---|---|
| — | — | — | — |
