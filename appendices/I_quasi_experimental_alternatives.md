# Appendix I. Quasi-Experimental Alternatives

**Evidence status:** Four **background** designs for settings without feasible individual randomization. None was used to identify the frozen fraud trial's effect. They require distinct data and identification assumptions.

## I.1 Identification comparison

| Method | Estimand and key formula | Essential assumptions | Diagnostic and common failure |
|---|---|---|---|
| Difference-in-Differences (DiD) | \(\tau_{\rm DiD}=(\bar Y_{T,\mathrm{post}}-\bar Y_{T,\mathrm{pre}})-(\bar Y_{C,\mathrm{post}}-\bar Y_{C,\mathrm{pre}})\) | Untreated **parallel trends**, stable composition, no interference or anticipation | Preperiod patterns and placebo windows; passing a pretrend test does not prove parallel trends |
| Synthetic Control Method (SCM) | \(\hat Y_{1t}(0)=\sum_{j=2}^{J+1}w_jY_{jt}\), with \(w_j\ge0,\sum_jw_j=1\) in classical simplex SCM | Suitable unaffected donors and credible stability of treated-versus-donor relationship | Out-of-sample prefit, placebos, leave-one-donor-out; excellent in-sample fit does not prove causal validity |
| Regression Discontinuity (RDD) | Sharp cutoff local effect \(\tau(c)=\lim_{x\downarrow c}E[Y\mid X=x]-\lim_{x\uparrow c}E[Y\mid X=x]\) for treatment assigned to the high side | Continuity of potential outcome regressions at cutoff; no precise sorting | Bandwidth, covariate continuity, density/manipulation check; effect is **local** |
| Instrumental Variables (IV) | Wald estimand \(\tau_{\rm IV}=\{E[Y\mid Z=1]-E[Y\mid Z=0]\}/\{E[D\mid Z=1]-E[D\mid Z=0]\}\) | Relevance, independence, exclusion, plus monotonicity for complier LATE | First-stage strength, balance and credible exclusion story; a high F statistic is not proof |

**Symbols:** \(Y\) is outcome (USD/customer or another specified metric); \(T,C\) denote treated/comparison groups, pre/post denote calendar periods. \(Y_{jt}\) is donor \(j\)'s aggregate outcome in period \(t\). \(w_j\) are dimensionless donor weights. \(X\) is running variable, \(c\) cutoff. \(Z\) denotes an instrument and \(D\) realized treatment, with a nonzero first stage. Units of each effect follow \(Y\), except for the corresponding per-unit treatment scaling of IV.

## I.2 Fraud-relevant worked examples

**DiD:** challenged-region mean loss falls from $4 to $3, while comparison-region mean loss falls from $5 to $4.50. DiD = \((-1)-(-.50)=-\$0.50\) per customer. This equals a causal policy effect **only** under suitable untreated parallel trends and other identification assumptions. A common recession, shifting merchants or differential preperiod risk trends can invalidate it.

**SCM:** before a geographic rollout, weight three unaffected regions 0.5, 0.3 and 0.2 to match a candidate treated region on pretreatment loss dynamics. After rollout, compare observed treated aggregate with the **prespecified** weighted counterfactual. Validate postperiod placebo gaps, sensitivity to each donor and any shared marketing shocks. A donor weight near one is not itself a proof of failure; excluding a donor after seeing a pleasing result is problematic.

**RDD:** a verification cutoff at score percentile 98 may create local treated-versus-control exposure near the threshold. But the existing fraud design enrolls [90,98) and reserves higher-risk traffic for review, so the boundary can also change other policies. Without a credible one-policy discontinuity and no precise score manipulation, an RDD claim is not justified.

**IV:** a random encouragement to attempt verification would identify a complier effect only if the encouragement has no direct effect on fraud or friction aside from exposure. If encouragement itself creates customer abandonment, the exclusion restriction fails. A strong first stage does not fix that.

## I.3 Advanced warnings and selection of methods

- Conventional two-way fixed effects (TWFE) with staggered rollouts can combine heterogeneous treatment effects with problematic implicit comparisons or weights. Inspect cohort-time effects and modern staggered DiD estimators rather than assuming a single pooled coefficient is interpretable.
- SCM placebo rankings are not automatically exact randomized p-values. Interventions in treated or donor regions may violate stable counterfactual assumptions.
- RDD effects near a cutoff should not be generalized to the full medium-risk band without support.
- IV requires an argument for *exclusion*, not merely high predictive power for treatment.

**Interview prompt:** “Random assignment was disabled during an outage. Can we just run DiD?” First examine historical trends, policy spillovers, selection into rollout, instrumentation and whether an honest counterfactual exists. The answer may be *no defensible estimate*.

**When not to use:** choosing an observational identification strategy solely to recover a desired sign from a failed or blocked randomized analysis.

**Primary/foundational reading:** Abadie, Diamond and Hainmueller (2010), *JASA*, DOI https://doi.org/10.1198/jasa.2009.ap08746 (SCM); Imbens and Lemieux (2008), *Journal of Econometrics*, DOI https://doi.org/10.1016/j.jeconom.2007.05.001 (RDD); Callaway and Sant’Anna (2021), *Journal of Econometrics* 225:200–230, DOI https://doi.org/10.1016/j.jeconom.2020.12.001 (staggered DiD); Angrist, Imbens and Rubin (1996), *JASA* 91:444–455, DOI https://doi.org/10.2307/2291629 (IV and noncompliance); [project literature review](../docs/literature_review.md).
