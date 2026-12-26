# Appendix J. Propensity Scores, Matching and AIPW

**Evidence status:** Separate synthetic **educational examples**. Propensity matching or observational AIPW are not the project's preregistered randomized estimator.

## J.1 Identification before prediction

Let \(D_i\in\{0,1\}\) indicate actual treatment, \(X_i\) the vector of **pre-treatment** covariates, and \(Y_i(d)\) potential loss under \(d\). The propensity score is

\[
e(X)=P(D=1\mid X).
\]

To interpret effects, one ordinarily needs conditional exchangeability \((Y(0),Y(1))\perp D\mid X\), positivity \(0<e(X)<1\) where the target is evaluated, consistency and appropriate independent-unit or cluster structure. Even perfectly balanced measured covariates cannot eliminate bias from **unmeasured** fraud risk.

ATE \(=E[Y(1)-Y(0)]\) targets an eligible population. ATT \(=E[Y(1)-Y(0)\mid D=1]\) targets those who actually received treatment. Propensity trimming can change both the population and the scientific question.

## J.2 Matching design checklist

Before estimating outcomes, specify: eligibility and time zero; covariates available before treatment; logistic-score model or other propensity method; distance scale and caliper; with/without replacement; direction of matching; unmatched record handling; estimand; and uncertainty method. Inspect overlap histograms, extreme scores, standardized mean differences (SMD), retained fractions and subgroup imbalance.

For binary or continuous \(X\), a basic SMD is \(SMD=(\bar X_T-\bar X_C)/\sqrt{(s_T^2+s_C^2)/2}\). This is a diagnostic, not a universal cutoff-based guarantee of causal validity. Matching can achieve good balance while making the target population narrower.

**Small educational case:** A merchant-level historical rollout treated mostly high-risk merchants. Direct treated-minus-control loss difference confounds baseline risk. Matching treated merchants to comparable untreated merchants can reduce **measured** imbalance, but merchants with no comparable controls must be disclosed. It does not turn historical assignment into randomization.

## J.3 AIPW and double robustness

If \(m_d(X)=E[Y\mid D=d,X]\), a common augmented inverse probability weighted ATE score is

\[
\psi_i=m_1(X_i)-m_0(X_i)
+\frac{D_i(Y_i-m_1(X_i))}{e(X_i)}
-\frac{(1-D_i)(Y_i-m_0(X_i))}{1-e(X_i)}.
\]

\(\hat\tau_{\rm AIPW}=n^{-1}\sum_i\psi_i\). Outcomes and estimates use USD/customer; propensity is dimensionless. Under exchangeability, consistency, positivity and adequate regularity, consistent propensity **or** outcome nuisance estimation can protect consistency, although inference and efficiency need further conditions. Extreme propensities produce unstable weights. Cross-fitting is often useful with flexible nuisance fits.

**Executable example:** [mastery checks](examples/mastery_checks.py) generate synthetic \(e(X)=.5+.2X\), \(m_0(X)=1+.4X\), \(m_1=m_0-.75\), and verify an AIPW estimate near the known \(-\$0.75\) causal truth. This is a **known-nuisance demonstration**, not a fitted observational pipeline and not empirical evidence.

## J.4 Interview traps and non-use

- A propensity classifier's AUC is not the target metric; balance and overlap matter.
- A “fake treatment” placebo can catch some implementation issues but cannot rule out unmeasured confounding.
- Excluding mixed-exposure customers can condition on behavior affected by the policy.
- Ordinary bootstrap inference is not automatically valid for every nearest-neighbor matching estimator.
- Propensity scores should not be imposed on a well-run customer randomized trial as a substitute for intention-to-treat.

**References:** Rosenbaum and Rubin (1983), *Biometrika* 70(1):41–55, DOI https://doi.org/10.1093/biomet/70.1.41; [synthetic DGP details](../docs/synthetic_data.md); [educational checks](examples/mastery_checks.py).
