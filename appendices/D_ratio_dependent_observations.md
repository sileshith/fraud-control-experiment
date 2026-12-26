# Appendix D. Ratio Metrics and Dependent Observations

**Evidence status:** Project completion and revenue guardrail ratio calculations are implemented in [estimators](../scripts/estimators.py). The generic ratio example here is educational and does not establish full repeated-look guardrail inference.

## D.1 The ratio of sums versus average of ratios

For independently randomized **customers** \(i=1,\ldots,n\), let \(Y_i\) be total matured fraud loss (USD) and \(X_i\) the number of eligible attempts (transactions), with \(\mu_X>0\). Loss per attempt as a ratio of totals is

\[
\hat r=\frac{\sum_iY_i}{\sum_iX_i}=\frac{\bar Y}{\bar X}.
\]

A delta-method variance approximation is

\[
\widehat{\mathrm{Var}}(\hat r)
=\frac{s^2_{Y-\hat r X}}{n\,\bar X^2}
\approx\frac{\sigma_Y^2-2r\sigma_{XY}+r^2\sigma_X^2}{n\mu_X^2}.
\]

\(s^2\) is the sample variance across **customer-level** values, \(\sigma_{XY}\) is within-customer covariance between aggregate loss and attempts, and \(r\) has units USD/attempt. The standard error is the square root. For two independent arms, calculate each arm's variance and add them for the *difference of arm ratios*. More complex covariance is required if arms are dependent.

**Worked example:** customer 1 has $10 loss over one attempt; customer 2 has $0 loss over nine attempts. Ratio of totals = $10/10 = $1 per attempt; mean of customer ratios = (10/1+0/9)/2 = $5 per attempt. The latter gives each customer equal *ratio* weight, not each transaction equal weight. Neither estimand is automatically preferable: select the one specified by the business question.

## D.2 Why randomization units matter

Ten customers generating 50 attempts are still ten independent customer assignments, not 50 randomization units. A cluster bootstrap should resample whole customers *within their original arms*, preserving all attempts and outcomes. Transaction-level naive resampling generally underestimates uncertainty when customer records are correlated.

If treatment reduces checkout attempts, a loss-per-attempt contrast has a **treatment-affected denominator**. Even if loss per enrolled customer falls, a per-attempt metric can move in a different direction because the composition of surviving attempts changes. Thus the project's primary ITT outcome remains loss **per enrolled customer**, and ratio guardrails are subordinate.

## D.3 Diagnostics and limitations

- Examine missing and zero denominators, heavy contributors, cluster sizes and covariance.
- Use the same customer-level cutoff and label maturity in both arms.
- Inspect uncertainty with customer-preserving bootstrap if feasible.
- The delta approximation can fail for near-zero means, extreme tails, few clusters or strong time dependence.
- An arm-level ratio confidence bound is not automatically valid under optional stopping.

**Interview trap:** “Completion went from 94% to 92%, a 2% decline” is ambiguous. The difference is \(-2\) **percentage points** and about \(-2.13\%\) relative.

**Practice:** \`python appendices/examples/mastery_checks.py\` verifies \(\sum Y/\sum X\) equals \(\bar Y/\bar X\) and produces a positive delta-method SE on synthetic customer aggregates.

**References:** [project estimators](../scripts/estimators.py); [analysis addendum](../docs/analysis_plan_addendum.md); Deng et al. (2013) cited in [literature review](../docs/literature_review.md).
