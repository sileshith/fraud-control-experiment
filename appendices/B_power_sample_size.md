# Appendix B. Power and Sample Size

**Evidence status:** Analytical design implemented in [power table](../docs/power_table.md); examples in this appendix are educational approximations, not the project's calibrated sequential power.

## B.1 The approximation

For two independent equal-sized randomized groups with a continuous outcome and common variance,

\[
n_{\mathrm{arm}}\approx
\frac{2\left(z_{1-\alpha/2}+z_{1-\beta}\right)^2\sigma^2}{\delta^2}.
\]

\(n_{\mathrm{arm}}\) is enrolled **customers per arm**. \(\alpha\) is the nominal two-sided Type I error, \(1-\beta\) statistical power, \(\sigma\) customer-level outcome standard deviation (USD/customer), and \(\delta>0\) an absolute mean difference (USD/customer). \(z_p\) is the standard-normal \(p\)-quantile. With \(\alpha=.05\), power .80, the leading factor is about 15.70, often rounded to \(16\sigma^2/\delta^2\). This is not a universal requirement for ratios, delayed outcomes, unequal variances, dependent transactions, or group-sequential looks.

**Worked synthetic calculation:** \(\sigma=\$2\), target \(\delta=\$0.50\) per customer gives \(n_{\rm arm}=\lceil 2(1.95996+0.84162)^2(2)^2/(.5)^2\rceil=252\). This toy result is intentionally unrelated to the fraud project's heavy-tailed USD-loss variance. Run `python appendices/examples/mastery_checks.py` to verify the arithmetic.

![Educational normal-approximation sample size decreases as detectable absolute effect increases](assets/power_vs_effect_size.svg)

The chart uses the *toy* σ=$2 example above. It must not be read as the fraud experiment's rare-loss sample-size plan.

## B.2 Rare and skewed fraud losses

If \(Y=IA\), where \(I\sim{\rm Bernoulli}(p)\) indicates any fraud loss, \(A\) is positive severity with mean \(\mu_A\), and severity has coefficient of variation \(CV_A\), then

\[
E[Y]=p\mu_A,\qquad
CV_Y^2=\frac{1+CV_A^2}{p}-1.
\]

For \(p=.034\), \(CV_A=1.5\), \(CV_Y\approx9.73\). The project's [analytical table](../docs/power_table.md) sweeps incidence and severity because rare, zero-inflated losses drive enormous variance. Its baseline table gives 37,121 customers per arm for a 20% modeled reduction under selected assumptions and approximately 37,604 per arm as its three-look maximum. The [fixed-look simulation protocol](../docs/simulation_protocol.md) warns that the simulation's mixture severity and analytical CV assumptions do not align exactly.

## B.3 Dependency and delay

For equal-size clusters with mean size \(m\) and exchangeable intraclass correlation \(\rho\), the simplified design effect is \(DE=1+(m-1)\rho\). With \(m=4\), \(\rho=.10\), \(DE=1.30\). Variable cluster sizes, cross-cluster spillovers, time dependence and switchbacks need more careful methods. Treating 100 transactions from ten customers as 100 independent assignments exaggerates precision.

A maturity requirement changes *calendar duration*, not automatically \(n_{\rm arm}\). Here 30-day exposure plus 30-day label maturity means recently enrolled customers may be unavailable at a scheduled look.

## B.4 Interpretation, diagnostics and traps

1. Test whether the variance and event assumptions resemble the target population; report assumed versus observed quantities separately.
2. Distinguish **MDE** (detectability) from minimum acceptable business gain (value after fraud, friction and cost).
3. If the baseline mean is zero, a *relative* MDE is undefined.
4. Do not use this formula unchanged for binary completion ratios, clustered records, unequal allocation, or heavy tails without an appropriate variance.
5. Compare analytical approximations against [retained synthetic validation](../docs/validation_results_20261226.md), report Monte Carlo uncertainty, and keep sequential error calibration separate.

**Interview failure case:** “We need 1,000 transactions per arm” confuses transaction and customer units, assumes constant variance, and ignores label maturity. Correct answer starts with the estimand, customer-level variance, treatment allocation and analysis horizon.

**References:** [design table](../docs/power_table.md); Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.); [Morris, White and Crowther (2019)](https://doi.org/10.1002/sim.8086).
