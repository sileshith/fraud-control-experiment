# Appendix L. Industry Case and Interview Mastery

**Evidence status:** Historical third-party case and educational interview preparation. No Netflix experiment is reproduced or claimed as this project's evidence.

## L.1 Netflix's historical quasi-experiment discussion

Netflix engineers Colin McFarland, Michael Pow and Julia Glick published [*Quasi Experimentation at Netflix*](https://netflixtechblog.com/quasi-experimentation-at-netflix-566b57d2e362) on September 19, 2018. It discusses cases where ordinary member randomization is not feasible, including city-level billboards and server-level delivery changes, and the role of pre-treatment information, comparison regions and design care.

**Correct interpretation:** Randomly assigning whole cities or servers is *cluster-level randomization*, even if the operational discussion uses the label “quasi-experiment.” The inference unit, number of independent clusters, interference and design determine validity. More before/after time periods do not magically provide more independent experimental units. Removing an intervention does not guarantee immediate return to baseline because of carryover. Observational comparisons are not universally less precise or inherently invalid; the identification argument matters more than a label.

**Fraud transfer:** verification at a merchant or geographic level could create interference and changes in merchant mix, so a customer randomization assumption may no longer apply unchanged. Separate assignment logs and preperiod adjustment remain useful, but an industry article is neither a statistical proof nor an implementation test.

## L.2 Seven interview cases: a good answer and the trap

| Interview case | Clarifying question and integrity check | Statistical and business reasoning | Wrong answer to avoid |
|---|---|---|---|
| Fraud loss down, completion down | Is loss per **enrolled** customer and completion per legitimate attempt? Are labels mature? | Verify efficacy direction and both lower-bound NI margins; estimate friction and costs | “Fraud fell, so ship” |
| “Metric dropped by 3%” | Percentage points or relative percent? What denominator and calendar window? | Calculate absolute/relative change and CI; inspect impact on the frozen guardrail | Confuse 3 pp with 3% |
| SRM after release | Did assignment, eligibility or logging change? | Block inferential action, reconcile independent event logs, retain invalid cases | Delete imbalanced records |
| Weak CUPED improvement | Is preperiod correlation genuinely low or missing? | Report variance reduction, units and model uncertainty; do not force gains | Increase covariates after seeing favorable effects |
| Different segment estimates | Were segments prespecified? Adequate power? | Estimate interaction, correct multiplicity, inspect composition | Call a few subgroup p-values “personalization proof” |
| Immature fraud labels | When is the final chargeback known? Are arms equally mature? | Delay analysis or use justified delayed-outcome method; distinguish pending from zero | Fill missing final labels with zero |
| Early significance or failed sensitivity | Which look and boundary? Did guardrails and QA pass? | Apply registered stopping and safety rules, report adverse assumptions | Treat an ordinary 95% fixed-look CI as a sequential ship rule |

## L.3 Structured five-step response template

1. **Clarify the business estimand and decision rule.** State population, assignment unit, units and direction.
2. **Audit design and data integrity.** Verify eligibility, exposure, denominator, SRM, maturity and counterfactual credibility.
3. **Identify the estimator and uncertainty.** Explain CI, Type I error, power and if repeated looks or multiple testing matter.
4. **Discuss operational tradeoffs.** Customer abandonment, fraud savings, revenue and verification cost.
5. **Choose an evidence-consistent action.** Ship only if all valid gates pass. Otherwise hold, investigate, or collect more evidence.

**Failure case:** apparent post-launch lift could be seasonal or due to a platform release. A time-series pattern alone cannot prove novelty, learning, anticipation or policy effects.

**References:** [Netflix original historical case](https://netflixtechblog.com/quasi-experimentation-at-netflix-566b57d2e362); [project decision framework](../docs/decision_framework.md); [frozen preregistration](../docs/preregistration.md).
