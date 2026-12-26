# Formula and Symbol Atlas

**Companion to the 13 appendices | Educational reference | December 2026**

Use this sheet to read the project's equations without confusing **estimands**, **estimators**, **test statistics**, **design assumptions** or **simulation measures**. The frozen [preregistration](../docs/preregistration.md) governs the fraud-control comparison. This atlas does not add confirmatory analyses.

## 1. Universal notation and unit definitions

| Symbol | Meaning | Unit or range |
|---|---|---|
| \(i\) | Randomized customer index | Customer |
| \(n,n_0,n_1\) | Total and arm-specific independent customer counts | Customers |
| \(Z_i\) | Random assignment (0 control, 1 challenge) | Binary |
| \(D_i\) | Actual exposure or compliance (can differ from assignment) | Binary or explicitly specified exposure unit |
| \(Y_i(d)\) | Potential matured fraud loss under assigned policy \(d\) | USD per enrolled customer |
| \(Y_i\) | Observed matured loss | USD per enrolled customer |
| \(X_i\) | Pretreatment covariate, e.g., transaction count over 60 days | Transactions per customer |
| \(\bar Y_a,s_a^2\) | Sample mean and variance in arm \(a\) | USD/customer, (USD/customer)\(^2\) |
| \(\tau,\delta\) | Population mean contrast and minimum absolute effect size | USD per enrolled customer |
| \(\sigma,\operatorname{SE}\) | Outcome SD and estimator standard error | USD per customer |
| \(\alpha,\beta\) | Type I and Type II error probabilities | Unitless, in (0,1) |
| \(R,k\) | Requested or valid simulation replicate count (state which); successes | Replicates |
| \(p,\hat p\) | Bernoulli incidence probability or estimated event frequency (context-specific) | Unitless |
| \(e(X)\) | Propensity score, \(P(D=1\mid X)\) | Unitless |
| \(m_d(X)\) | Conditional outcome mean under \(D=d\) | USD/customer |
| \(\rho,\mathrm{ICC}\) | Correlation coefficient or within-cluster correlation | Unitless |
| \(\mu_X,r\) | Mean denominator and outcome/denominator ratio | Denominator units, outcome per denominator |

**Rule:** An effect is not meaningful without the *target population, intervention contrast, outcome unit, denominator and measurement horizon*.

## 2. Core randomized effects and uncertainty

### Average treatment effect / intention to treat

\[
\tau_{\mathrm{ITT}}=E[Y_i(1)-Y_i(0)],\qquad
\hat\tau=\bar Y_1-\bar Y_0.
\]

The first is a **population estimand**. The second is a **sample estimator**. Random assignment identifies the contrast under valid eligibility, consistent interventions, mature outcomes and no relevant interference. Negative means lower matured fraud loss for treatment.

### Welch uncertainty

\[
\widehat{\operatorname{SE}}(\hat\tau)
=\sqrt{s_1^2/n_1+s_0^2/n_0},
\quad
\nu\approx
\frac{(s_1^2/n_1+s_0^2/n_0)^2}
{(s_1^2/n_1)^2/(n_1-1)+(s_0^2/n_0)^2/(n_0-1)}.
\]

Here \(\nu\) is the Welch–Satterthwaite approximate degrees of freedom. A fixed-look two-sided 95% interval is \(\hat\tau\pm t_{\nu,.975}\widehat{\operatorname{SE}}(\hat\tau)\). It is *not* automatically valid after early sequential stopping.

### CUPED and FWL

\[
Y_i^*=Y_i-\theta(X_i-\bar X),\quad
\theta=\operatorname{Cov}(X,Y)/\operatorname{Var}(X).
\]

\(X\) must precede treatment. If \(\theta\) is estimated, account for finite-sample and inference details. Ideal per-outcome variance reduction is \(1-\rho_{XY}^2\), not a blanket guarantee for the treatment-estimator variance.

For OLS \(Y=W\gamma+D\tau+\varepsilon\), \(M_W=I-W(W^\top W)^{-1}W^\top\) and \(\hat\tau=(D^\top M_WD)^{-1}D^\top M_WY\). The intercept belongs in \(W\). Residualizing only \(Y\), or ignoring standard error degrees of freedom, is wrong.

**Review:** [Appendix A](A_acronyms_causal_foundations.md), [Appendix C](C_fwl_cuped.md).

## 3. Power, skewness, dependence and ratios

For independent continuous outcomes and equal allocation,

\[
n_{\text{per arm}}\approx\frac{2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2}{\delta^2}.
\]

Rare-loss mixture \(Y=IA\), \(I\sim\mathrm{Bernoulli}(p)\), \(A>0\), gives \(E[Y]=pE[A]\) and \(CV_Y^2=(1+CV_A^2)/p-1\). This explains why a simple Gaussian toy sample-size calculation is much too optimistic for heavy-tailed zero-inflated losses.

The cluster-size shortcut is \(DE=1+(m-1)\mathrm{ICC}\), where \(m\) is average cluster size under simplifying equal-size/exchangeable conditions.

For independent customer aggregates \(Y_i\) (USD) and \(X_i>0\) (attempts),

\[
\hat r=\frac{\sum_iY_i}{\sum_iX_i},\quad
\widehat{\operatorname{Var}}(\hat r)
\approx\frac{s^2_{Y-\hat r X}}{n\bar X^2}.
\]

Here \(r\) is USD/attempt, not the primary USD/customer ITT. If treatment changes attempts, the denominator is treatment-sensitive. For customer-based repeated events, resample customers rather than individual transactions when bootstrapping.

**Review:** [Appendix B](B_power_sample_size.md), [Appendix D](D_ratio_dependent_observations.md).

## 4. Integrity, guardrails and sequential actions

**SRM:** In equal allocation with total \(N\), check assignment counts against \(N/2,N/2\) and independently reconcile roster, eligibility and logging. An SRM \(p\)-value is a diagnostic, not a specific root cause.

**Guardrail G1 (completion):** if \(c_a\) is completed legitimate attempts and \(t_a\) attempted legitimate sessions in arm \(a\), define \(q_a=c_a/t_a\) with customer-aware variance. To pass the frozen guardrail the lower 95% bound on \(q_1-q_0\) must exceed \(-0.02\) in **proportion units**, equivalent to -2.0 percentage points.

**Guardrail G2 (relative revenue):** \(r_{\rm rev}=\bar R_1/\bar R_0-1\) with a positive control revenue mean. The lower 95% bound must exceed \(-0.02\), meaning a -2% *relative* margin. The two numerical \(-0.02\) thresholds are different economic quantities because the metrics differ.

**Decision:** favorable negative efficacy crossing *and* both NI conditions *and* QA/maturity/integrity gates are required. Model-based safety stops are separately specified. Never equate boundary crossing with SHIP.

Three prespecified absolute \(z\) boundaries are 3.710, 2.511 and 1.993 at 25,070, 50,140 and 75,210 mature customers respectively. A fixed-look \(p<.05\) after repeated peeking is not a valid substitution.

**Multiple testing:** Bonferroni checks \(p_j\le\alpha/m\). Holm checks sorted \(p_{(j)}\le \alpha/(m-j+1)\) until the first failure. BH finds the largest sorted rank satisfying \(p_{(k)}\le kq/m\), under its validity assumptions. The independent all-null FWER formula \(1-(1-\alpha)^m\) does not hold without its conditions.

**Review:** [Appendix E](E_integrity_multiple_testing.md), [Appendix F](F_sequential_monitoring.md).

## 5. Monte Carlo validation

\[
\text{Bias}=\overline{\hat\theta}-\theta,\qquad
\text{RMSE}=\sqrt{R^{-1}\sum_{r=1}^R(\hat\theta_r-\theta)^2}.
\]

\[
\text{Coverage}=R^{-1}\sum_r1\{\theta\in CI_r\},\quad
\widehat{\mathrm{MCSE}}(\hat p)=\sqrt{\hat p(1-\hat p)/R}.
\]

The Monte Carlo SE estimates *uncertainty of the simulated performance estimate*, not real-world treatment uncertainty. For 48/1,000 A/A crossings, \(\hat p=.048\), \(\mathrm{MCSE}\approx.00676\) (0.676 percentage points). Near 0 or 1, use suitable bounded interval procedures, as in the retained exact binomial CI.

**Review:** [Appendix G](G_ademp_simulation_validation.md), [corrected summary](../results/stop_followup_corrected_20261226/summary.json).

## 6. Observational causal alternatives (separate educational models)

- **DiD:** \((\bar Y_{T,post}-\bar Y_{T,pre})-(\bar Y_{C,post}-\bar Y_{C,pre})\). Requires a credible untreated parallel-trends counterfactual.
- **SCM:** \(\hat Y_{1t}(0)=\sum_jw_jY_{jt}\), often \(w_j\ge0,\sum_jw_j=1\). Requires unaffected donors and credible stable counterfactual structure.
- **RDD:** the jump in \(E[Y\mid X=x]\) approaching the cutoff from each side. Identification is local and requires continuity/no precise manipulation.
- **IV Wald:** \(\{E[Y\mid Z=1]-E[Y\mid Z=0]\}/\{E[D\mid Z=1]-E[D\mid Z=0]\}\). Requires relevance, exclusion and appropriate independence; monotonicity supports complier LATE.
- **Propensity:** \(e(X)=P(D=1\mid X)\), with conditional exchangeability, positivity and consistency.
- **AIPW ATE score:** \(m_1(X)-m_0(X)+D(Y-m_1(X))/e(X)-(1-D)(Y-m_0(X))/(1-e(X))\). Strong nuisance-fitting results do not fix unmeasured confounding.
- **Partially linear DML:** \(\hat\theta=\sum_i(D_i-\hat m_{-k(i)}(X_i))(Y_i-\hat\ell_{-k(i)}(X_i))/\sum_i(D_i-\hat m_{-k(i)}(X_i))^2\), with out-of-fold nuisances and a model-specific parameter. It is not automatically an ATE.

**Review:** [Appendix H](H_interference_marketplace_transfer.md), [Appendix I](I_quasi_experimental_alternatives.md), [Appendix J](J_propensity_scores.md), [Appendix K](K_double_debiased_ml.md).

## 7. Three indispensable distinctions

1. **ATE versus ATT versus LATE:** different target populations or compliance classes.
2. **MDE versus minimal worthwhile gain:** statistical detectability is not the same as financial justification.
3. **Model-based educational validation versus deployed policy evidence:** tested toy simulations cannot demonstrate safety or efficacy among real customers.

Complete the [seven interview scenarios](L_industry_interview_mastery.md) and [eight numerical checks](M_tested_implementation_employer_transfer.md) before describing these methods as mastered.

**Core references:** [Deng et al. (2013)](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf), [Morris et al. (2019)](https://doi.org/10.1002/sim.8086), [Rosenbaum and Rubin (1983)](https://doi.org/10.1093/biomet/70.1.41), [Chernozhukov et al. (2018)](https://doi.org/10.1111/ectj.12097). See the corresponding appendices for identification and failure cases.
