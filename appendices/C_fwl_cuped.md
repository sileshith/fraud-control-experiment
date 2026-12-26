# Appendix C. FWL, Control Variates and CUPED

**Evidence status:** Welch and pooled-preperiod CUPED are implemented in [estimators](../scripts/estimators.py); Frisch–Waugh–Lovell (FWL) is an independently tested *educational* computation, not the frozen treatment estimator.

## C.1 FWL as an exact algebraic identity

In a full ordinary-least-squares (OLS) model \(Y=W\gamma+D\tau+\varepsilon\), let \(W\) include **the intercept and all common covariates**, \(D\) be treatment assignment, and \(M_W=I-W(W^\top W)^{-1}W^\top\) for full-rank \(W\). Then

\[
\hat\tau_{\rm OLS}=(D^\top M_WD)^{-1}D^\top M_WY.
\]

This means: residualize **both** the outcome \(Y\) and treatment \(D\) on precisely the same \(W\), then regress residualized \(Y\) on residualized \(D\). Units of \(\hat\tau\) remain **USD/customer** when \(Y\) is customer loss. The identity is exact for the coefficient given the same sample and column space, although naive residual-regression software degrees of freedom and standard errors may differ from full OLS. In particular, homoskedastic OLS uncertainty is not necessarily Welch unequal-variance uncertainty.

**Worked computational check:** With 600 synthetic customers, one preperiod covariate, and a modeled effect of \(+\$0.80\), the test script returns a full/partial coefficient of about \(0.801766\) and verifies equality to \(10^{-12}\). Neither the realized value nor the toy model belongs to the fraud effect report.

**Assumptions and diagnostics:** full-rank covariates, same rows, pretreatment variables, correct unit of analysis, robust/cluster-aware inference when justified. A badly measured or post-treatment covariate can break causal interpretation despite the algebra holding.

## C.2 CUPED adjustment

Controlled-experiment Using Pre-Experiment Data (CUPED) defines

\[
Y_i^*=Y_i-\theta(X_i-\mu_X),\qquad
\theta_{\rm ideal}=\frac{\operatorname{Cov}(Y,X)}{\operatorname{Var}(X)}.
\]

\(Y_i\) is outcome loss in USD/customer; \(X_i\) is **pretreatment count over the frozen lookback window**, \(\mu_X\) its pooled mean (transactions/customer), and \(\theta\) has units USD/transaction. The common adjustment reduces the variance of individual adjusted outcomes by the ideal factor \(1-\rho_{XY}^2\) when the covariance model applies. That does **not** guarantee the same reduction in *treatment estimator* variance, especially with fitted \(\theta\), finite-sample imbalance or heterogeneous effects.

**Example:** if \(\operatorname{Var}(X)=4\), \(\operatorname{Cov}(Y,X)=2\), then \(\theta=0.5\) USD/transaction. A customer with \(Y=\$8\), \(X=7\), pooled \(X=5\) has adjusted \(Y^*=\$7\). This is a linear adjustment, not removal of that customer's genuine loss.

## C.3 Interview and failure checklist

- Verify \(X\) predates assignment; exposure-derived transaction counts are forbidden.
- Zero variance in \(X\) must be handled explicitly; never divide by zero.
- For genuinely new customers, missing prehistory is not automatically a true zero.
- Randomization supplies independence **in expectation**, not exact observed balance.
- Weak correlation means modest CUPED gains; changing covariates after seeing outcomes invalidates an unqualified preregistered claim.
- If using an interacted regression comparator, label it separately and use suitable robust inference.

**When not to use:** CUPED with a treatment-affected covariate, unstable preperiod provenance, or unsupported causal claims from an exploratory regression.

**Practice:** run \`python appendices/examples/mastery_checks.py\` and inspect the FWL and CUPED checks.

**References:** [Deng et al., CUPED (2013)](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf), Lin (2013) DOI https://doi.org/10.1214/12-AOAS583; [project framework](../docs/mathematical_framework.md).
