# Appendix A. Acronyms and Causal Foundations

**Evidence status:** Background and educational reference. The customer-level randomized ITT design is implemented in the [frozen preregistration](../docs/preregistration.md). The observational estimands below are not claimed as project estimates.

## A.1 Abbreviations and what they mean

| Abbreviation | Full name | Meaning and use |
|---|---|---|
| A/A | A/A randomized check | Two arms with no simulated policy effect, useful for assessing false-positive behavior |
| A/B | A/B randomized experiment | Comparison of an assigned treatment policy and control policy |
| ATE | Average Treatment Effect | \(\mathbb E[Y(1)-Y(0)]\), average causal contrast in a target population |
| ITT | Intention to Treat | Effect by *assignment*, including noncompliance; the project's primary target |
| ATT | Average Treatment Effect on the Treated | \(\mathbb E[Y(1)-Y(0)\mid D=1]\) |
| LATE | Local Average Treatment Effect | IV estimand for compliers under additional assumptions |
| MDE | Minimum Detectable Effect | Effect size a specified test can detect with chosen power and error rate, not necessarily economically worthwhile |
| CI | Confidence Interval | Procedure with long-run coverage under its assumptions |
| SRM | Sample Ratio Mismatch | Unusual deviation of observed assignment counts from intended split |
| CUPED | Controlled-experiment Using Pre-Experiment Data | Pretreatment control-variate adjustment |
| SUTVA | Stable Unit Treatment Value Assumption | No relevant interference and well-defined treatment versions |
| FWER | Family-Wise Error Rate | Probability of at least one false rejection in a hypothesis family |
| FDR | False Discovery Rate | Expected false-discovery proportion among rejections, defined as zero if none |
| DiD | Difference-in-Differences | Change in treated versus change in comparison group |
| SCM | Synthetic Control Method | Weighted donor counterfactual for an aggregate treated unit |
| RDD | Regression Discontinuity Design | Local causal design at an assignment threshold |
| IV | Instrumental Variable | Variable affecting treatment assignment, with exclusion and other conditions |
| 2SLS | Two-Stage Least Squares | Linear IV estimator using fitted endogenous regressor(s) |
| TWFE | Two-Way Fixed Effects | Regression absorbing unit and time indicators; not universally valid in staggered adoption |
| ICC | Intraclass Correlation Coefficient | Within-cluster correlation relevant to effective information |
| MCSE | Monte Carlo Standard Error | Simulation uncertainty of an estimated performance measure |
| ADEMP | Aims, Data-generating mechanisms, Estimands, Methods, Performance measures | Simulation design reporting framework |
| FWL | Frisch–Waugh–Lovell | Partial-regression identity for OLS coefficients |
| DML | Double/Debiased Machine Learning | Orthogonal-score estimation with nuisance fitting, typically cross-fitting |
| OLS | Ordinary Least Squares | Least-squares linear regression |
| DGP | Data-Generating Process | Stochastic model for synthetic records |
| AIPW | Augmented Inverse Probability Weighting | Doubly robust estimating approach under identification and nuisance conditions |
| IPW | Inverse Probability Weighting | Weighting observations by treatment propensities |
| NI | Non-Inferiority | Tests whether harm does not exceed a prespecified adverse margin |
| SHA-256 | Secure Hash Algorithm, 256-bit | Deterministic customer assignment hash, not itself a guarantee of experimental validity |
| SE | Standard Error | Sampling variability of a statistic |
| pp | Percentage points | Absolute difference between two percentages |

## A.2 The causal question and mathematical target

Let \(Y_i(1)\) and \(Y_i(0)\) denote customer \(i\)'s 30-day *matured fraud loss in USD* under step-up verification and control. Let \(Z_i\in\{0,1\}\) denote **random assignment**, and \(D_i\) actual compliance/exposure, which need not equal \(Z_i\). Observed \(Y_i=Z_iY_i(1)+(1-Z_i)Y_i(0)\) under consistency. Only one potential outcome is observed for each customer. The primary intention-to-treat contrast is

\[
\tau_{\mathrm{ITT}}=\mathbb E[Y_i(1)-Y_i(0)]\quad\text{USD per enrolled customer}.
\]

Negative \(\tau\) favors treatment on fraud loss. For example, if average matured loss is $3.40 in control and $2.72 in treatment, \(\hat\tau=-\$0.68\) per enrolled customer, or \(-20\%\) *relative to the positive control mean*. These numbers illustrate the [synthetic assumptions](../docs/analysis_plan_addendum.md), not observed savings. The finite-sample mean of both simulated potential outcomes is known to the generator only; it is not a field available to real analysts.

**Identification:** correct assignment and eligibility records; consistency of the defined verification policy; no material interference across customers; mature outcomes measured comparably; and sound statistical accounting for independent randomized units. Random assignment gives population independence in expectation, not perfectly balanced sample covariates.

## A.3 Common mistakes and practical interpretation

- **Assignment versus actual completion:** comparing only customers who completed verification conditions on a post-assignment event and can create selection bias.
- **Superiority versus non-inferiority:** failure to reject zero difference is *not* evidence of equivalence. Completion NI requires a lower bound above the prespecified \(-2\) **percentage-point** margin; revenue NI uses a relative \(-2\%\) margin.
- **Absolute versus relative:** a change from 95% to 93% is \(-2\) pp and approximately \(-2.11\%\) relative. Do not confuse units.
- **Statistical versus practical:** a tiny effect can be statistically clear but financially unattractive after challenge costs and revenue friction.
- **Randomization versus random sampling:** the former supports a treatment contrast for the enrolled population; the latter concerns generalization to another population.

**Interview explanation:** “I estimate the customer-level assignment effect on matured dollars lost, not a per-transaction effect among successful challengers. I check enrollment and maturity before interpreting any uncertainty interval.”

**Do not use:** ATT, LATE or post-treatment subsets as interchangeable replacements for the frozen ITT estimand.

**References:** [project mathematical framework](../docs/mathematical_framework.md); Rubin, *Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies* (1974), https://doi.org/10.1037/h0037350; [frozen design](../docs/preregistration.md).
