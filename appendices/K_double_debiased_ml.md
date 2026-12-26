# Appendix K. Double/Debiased Machine Learning (DML)

**Evidence status:** Two-fold partially linear *educational check* exists in [mastery_checks.py](examples/mastery_checks.py). The project has no validated DML primary effect estimate and no DML-based ship decision.

## K.1 The partially linear model

For a continuous exposure \(D\) and pre-exposure features \(X\), consider

\[
Y=\theta_0D+g_0(X)+U,\quad E[U\mid X,D]=0,\qquad
D=m_0(X)+V,\quad E[V\mid X]=0.
\]

\(Y\) is matured customer loss in USD, \(D\) an exposure measure (units specified), \(\theta_0\) USD per unit of exposure, \(g_0(X)\) the nuisance outcome component and \(m_0(X)\) the nuisance conditional exposure. \(U,V\) are residuals. In a partially linear binary-treatment setting, the constant \(\theta_0\) imposes a form of additive-effect restriction. It should **not** automatically be called the heterogeneous-population ATE.

A suitable orthogonal moment, writing \(\ell_0(X)=E[Y\mid X]\), is

\[
E\big[(D-m_0(X))\{Y-\ell_0(X)-\theta(D-m_0(X))\}\big]=0.
\]

Estimate nuisances **out of fold**, then form residuals \(\tilde D_i=D_i-\hat m_{-k(i)}(X_i)\), \(\tilde Y_i=Y_i-\hat\ell_{-k(i)}(X_i)\). The DML coefficient solves

\[
\hat\theta=\frac{\sum_i\tilde D_i\tilde Y_i}{\sum_i\tilde D_i^2}.
\]

Orthogonality reduces *first-order* sensitivity to nuisance-estimation errors under suitable conditions. It does not make arbitrarily poor prediction, dependence, confounding or model misspecification harmless.

## K.2 Cross-fitting walkthrough

1. Define the estimand and identification assumptions first. For historical verification policies, conditional exchangeability and overlap are substantive, not algorithmic facts.
2. Partition **customers**, not their separate transactions, into folds. For any customer, train nuisance models on other folds only.
3. Fit exposure \(m(X)\) and outcome \(\ell(X)\), predict on held-out customers and assemble out-of-fold residuals.
4. Estimate \(\hat\theta\), use a justified orthogonal influence-function variance with cluster/time handling where appropriate, examine overlap and nuisance diagnostics.
5. Compare to a simple benchmark and preserve the original preregistered analysis independently.

**Synthetic check:** 1,600 independent records with a true partially linear slope \(-0.6\) and correlated exposure. The two-fold example returns approximately \(-0.604\), with a tolerance-based deterministic test. It is not a proof of a generally valid confidence interval.

## K.3 Important distinction from AIPW ATE

DML is an estimation architecture built around orthogonal scores, nuisance rates and cross-fitting. A partially linear residual slope targets its **model parameter**. An ATE under conditional exchangeability uses an **ATE-specific** orthogonal score such as the augmented weighting expression in [Appendix J](J_propensity_scores.md). Replacing OLS with a black-box learner is not enough.

**Failure case:** A fraud model trained with transactions from the same customer in both training and validation folds leaks customer history. A good prediction score does not repair the causal target.

**When not to use:** as an after-the-fact replacement for the frozen Welch/CUPED analysis or where no defensible treatment assignment assumptions exist.

**Reference:** Chernozhukov et al. (2018), *The Econometrics Journal* 21:C1–C68, DOI https://doi.org/10.1111/ectj.12097; [project literature review](../docs/literature_review.md); [tested example](examples/mastery_checks.py).
