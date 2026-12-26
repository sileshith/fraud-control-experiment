# Advanced Statistical and Causal Inference Mastery Reference

**Fraud-Control Experiment | Sileshi Temesgen Hirpa | December 2026**

This is an **educational reference collection** attached to a reproducible synthetic fraud-policy experiment. The 13 appendices follow the titles, concepts, notation and teaching standard of the recovered `SkyDive_Final_Continuation_Appendices_and_GitHub_Prompt.md`. They **do not** modify the frozen trial, replace its primary ITT estimator, establish observational causal identification, or authorize deployment.

## Navigate the 13 appendices

| Appendix | Topic and learning goal | Evidence status | Main exercise / diagnostic |
|---|---|---|---|
| [A](A_acronyms_causal_foundations.md) | Acronyms and Causal Foundations: identify population, estimand, units, missing counterfactual | Core ITT implemented; terms educational | Treatment assignment vs compliance; pp vs relative % |
| [B](B_power_sample_size.md) | Power and Sample Size: derive \(n\) and recognize approximation limits | Analytical design implemented | Verify \(n_{\mathrm{arm}}=252\) toy calculation |
| [C](C_fwl_cuped.md) | FWL, Control Variates and CUPED: exact residualization and pretreatment adjustment | CUPED implemented; FWL example educational | OLS-FWL numerical equality and variance reduction |
| [D](D_ratio_dependent_observations.md) | Ratio Metrics and Dependent Observations: choose ratio estimand and randomization unit | Guardrails implemented, repeated-look inference open | Ratio-of-totals delta SE |
| [E](E_integrity_multiple_testing.md) | Integrity and Multiple Testing: SRM, provenance, Holm/BH, joint gates | QA partially implemented | Four toy p-values, eight retained invalid runs |
| [F](F_sequential_monitoring.md) | Sequential Monitoring: preplanned looks and stopping | Corrected simulation completed; full joint calibration open | A/A and MDE crossing vs SHIP |
| [G](G_ademp_simulation_validation.md) | ADEMP and Simulation Validation: evaluate estimators with known truth | Fixed-look and corrected follow-up executed | Bias, coverage, MCSE and error denominators |
| [H](H_interference_marketplace_transfer.md) | Interference and Marketplace Transfer: appropriate assignment unit | Background only | Customer vs cluster vs switchback |
| [I](I_quasi_experimental_alternatives.md) | Quasi-Experimental Alternatives: DiD, SCM, RDD, IV | Background only | Parallel trends, prefit and exclusion assumptions |
| [J](J_propensity_scores.md) | Propensity Scores: matching, overlap, AIPW | Educational known-nuisance example | AIPW truth \(-0.75\), SMD/overlap |
| [K](K_double_debiased_ml.md) | Double/Debiased Machine Learning: orthogonality and cross-fitting | Educational partially linear example | Two-fold coefficient near \(-0.6\) |
| [L](L_industry_interview_mastery.md) | Industry Case and Interview Mastery: explain design and business decisions | Historical case and interview exercises | Netflix city/server case; seven fraud interview scenarios |
| [M](M_tested_implementation_employer_transfer.md) | Tested Implementation and Employer Transfer: reproduce and communicate work | Eight deterministic educational checks | Python checks, SQL sketch and employer matrix |

**Interpretation of status:** “Implemented” means the project contains relevant software, not that its real-world identification or production validity is established. “Educational” uses separate synthetic examples, not the retained fraud-control primary decision. “Background” is explanatory and has not been implemented as a causal evaluation of this project.

**[Formula and symbol atlas](FORMULA_AND_SYMBOL_ATLAS.md):** a consolidated, unit-annotated reference for ITT, Welch, FWL, CUPED, power, ratios, guardrails, sequential testing, ADEMP, DiD, SCM, RDD, IV, AIPW and DML.\n\n![Educational example: smaller detectable effects require more customers per arm](assets/power_vs_effect_size.svg)\n\nThis figure is a separate normal-approximation teaching example, not the fraud project's heavy-tailed power result.\n\n## Quick mathematical lookup

| Concept | Formula | Units / diagnostic |
|---|---|---|
| ITT | \(\tau=E[Y(1)-Y(0)]\) | USD per enrolled customer; negative favors challenge policy |
| Welch SE | \(\sqrt{s_1^2/n_1+s_0^2/n_0}\) | USD/customer, for independent customers |
| Power | \(n_{\rm arm}\approx2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2/\delta^2\) | Customers per arm |
| CUPED | \(Y^*=Y-\theta(X-\mu_X)\) | USD/customer, with pretreatment \(X\) |
| FWL | \((D^\top M_WD)^{-1}D^\top M_WY\) | Same OLS partial coefficient |
| Ratio | \(r=\bar Y/\bar X\) | USD per attempt or specified denominator |
| Ratio SE | \(\sqrt{s^2_{Y-rX}/(n\bar X^2)}\) | Ratio units, independent customer aggregates |
| MCSE | \(\sqrt{\hat p(1-\hat p)/R}\) | Probability scale |
| Propensity | \(e(X)=P(D=1\mid X)\) | Unitless, inspect positivity |
| AIPW | \(m_1-m_0+D(Y-m_1)/e-(1-D)(Y-m_0)/(1-e)\) | USD/customer, under causal assumptions |
| Partially linear DML | \(\sum \tilde D_i\tilde Y_i/\sum\tilde D_i^2\) | USD per exposure unit, not automatically ATE |
| DiD | \(\Delta Y_T-\Delta Y_C\) | Outcome units, needs parallel untreated trends |

## Practical mastery sequence

1. **Explain the trial** (A, B, C, D). State the customer-level ITT, units, missing counterfactual, sampling unit, power assumptions and why pretreatment adjustment may or may not help.
2. **Audit the evidence** (E, F, G). Explain SRM invalidity, stopping-rule look progression, Monte Carlo uncertainty, ADEMP and why simulated power is not measured fraud reduction.
3. **Choose another design only when warranted** (H, I, J, K). State the identification assumptions *before* choosing matching, DiD, SCM, RDD, IV or DML.
4. **Communicate professionally** (L, M). Work the interview cases and run the tested educational script with a clear distinction between implemented work and proposed extensions.

## Reproduce educational calculations

```bash
cd ~/Desktop/ASU/projects/fraud-control-experiment
bash appendices/run_mastery_audit.sh
```

For calculations alone, run `python appendices/examples/mastery_checks.py`. The audit wrapper also runs nine appendix regression/navigation tests and checks relative Markdown links.

The script requires NumPy and verifies eight deterministic synthetic computations. An equivalent draft was exercised in a Python environment. Run the published script and audit wrapper in the project's environment to establish evidence for this revision. The script never accesses transactions, accounts or other customer records.

The original project checks remain separate:

```bash
python -m unittest discover -s tests -v
python scripts/build_report.py
python scripts/export_report_html.py
```

A [GitHub Actions run on Ubuntu/Python 3.11](https://github.com/sileshith/fraud-control-experiment/actions/runs/52020839476) reported **38 unit tests, 36 passing and 2 Airflow-dependent skips**, including nine new appendix-reference tests. These are not interchangeable with the eight educational calculations, whose results are checked by those tests. The notebook and HTML read a tracked corrected sequential summary. Do not rerun the expensive principal simulation simply to read these appendices.

## References and scientific boundaries

- [Frozen preregistration](../docs/preregistration.md), [mathematical framework](../docs/mathematical_framework.md), [ADEMP simulation protocol](../docs/simulation_protocol.md), [corrected sequential results](../results/stop_followup_corrected_20261226/summary.json), [final branch audit](../docs/final_branch_audit_20261226.md).
- Morris, White and Crowther (2019), *Statistics in Medicine* 38:2074–2102, https://doi.org/10.1002/sim.8086.
- Rosenbaum and Rubin (1983), *Biometrika* 70:41–55, https://doi.org/10.1093/biomet/70.1.41.
- Chernozhukov et al. (2018), *The Econometrics Journal* 21:C1–C68, https://doi.org/10.1111/ectj.12097.
- Netflix TechBlog, McFarland, Pow and Glick (2018), https://netflixtechblog.com/quasi-experimentation-at-netflix-566b57d2e362.

**Important:** These references justify learning about the methods. Their existence does not establish that each method has been fitted, calibrated or validated on the fraud-control dataset. No live deployment decision is supported.
