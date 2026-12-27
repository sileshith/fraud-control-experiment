# Fraud-Control Experiment

**A/B Testing · Causal Inference · Statistical Simulation · Python**

**Author:** Sileshi Temesgen Hirpa | December 2026

### Business question

Can additional payment verification reduce fraud losses without driving away legitimate customers or reducing revenue?

### Approach

I designed a customer-randomized A/B testing framework with fraud loss as the primary metric and checkout completion and revenue as business safeguards. The project combines statistical power analysis, CUPED variance reduction, sequential testing, data quality checks, automated testing and an offline monitoring dashboard.

### Key synthetic findings

| Validation measure | Result |
|---|---:|
| Fixed-look simulation replicates | 11,000 |
| Corrected sequential simulation replicates | 3,000 |
| No-effect sequential boundary crossing | 4.80% |
| Detection under a modeled 20% fraud-loss reduction | 83.50% |
| Harm classification in a deliberately adverse scenario | 100.00% |

The corrected sequential simulation retained eight SRM-invalid runs and recorded no runtime errors.

**Research limitation:** All data and results are synthetic. These findings evaluate statistical methods under specified assumptions and do not establish actual fraud savings, customer outcomes or authorization to deploy. No operational ship decision is made.

### Explore the project

[20-slide presentation](presentations/fraud_control_merged_warm_polished_Sileshi_Hirpa_Dec_2026.pptx) | [Executed notebook](reports/fraud_experiment_interim.ipynb) | [HTML report](reports/fraud_experiment_interim.html) | [Statistical mastery guide](appendices/README.md) | [Validation evidence](docs/validation_results_20261226.md)

## Detailed executive summary

**Business question.** Could step-up verification reduce fraud loss without unacceptable friction or revenue loss? The frozen design randomizes customers to control or verification, measures loss per enrolled customer, and uses completion and revenue as guardrails. The data and operational replay are synthetic; no customer experiment or rollout is represented here.

In the retained fixed-look simulation, 1,000 replicates per scenario produced no estimator failures. Under the null, rejection was 4.4% for Welch and 4.3% for pooled CUPED; under the modeled 20% loss reduction it was 84.1% and 84.0%, respectively. These are simulation operating characteristics, not observed fraud savings. The historical sequential surrogate retained three SRM-invalid runs per scenario and remains incomplete. A corrected stopping-rule follow-up completed 1,000 requested replicates in each of A/A, MDE and HARM scenarios, retaining SRM-invalid runs as non-actions. The corrected summary and run provenance are now retained in [tracked results](results/stop_followup_corrected_20261226/). **Recommendation: do not make an operational ship decision from this evidence.** Event-level provenance, the full sequential rule and joint guardrails require validation and independent review.

## Evidence at a glance

| Synthetic validation | Observed result | Uncertainty / interpretation |
|---|---:|---|
| Fixed-look null rejection | Welch 44/1,000; CUPED 43/1,000 | Monte Carlo SE about 0.65 percentage points; near the nominal 5% target in this DGP, not sequential validation |
| Fixed-look 20% modeled reduction rejection | Welch 841/1,000; CUPED 840/1,000 | Exact 95% Monte Carlo intervals: 81.68–86.31% and 81.58–86.22%; model-dependent power, not a customer outcome |
| Null 95% interval coverage | Welch 95.6%; CUPED 95.7% | Monte Carlo SE about 0.65 percentage points; fixed look only |
| Sequential surrogate | 997 valid, 3 SRM-invalid per 1,000 in each of null and MDE | Retained as incomplete; valid-only crossings are not full-run rates |

![Fixed-look synthetic validation across 11 scenarios: bias, coverage and rejection with Monte Carlo uncertainty](figures/validation/validation.png)

The figure uses 1,000 replicates per scenario. Bias bars are 1.96 Monte Carlo standard errors; coverage and rejection bars are exact 95% binomial Monte Carlo intervals. See [retained results and limitations](docs/validation_results_20261226.md), [replicates](results/fixed_20261226/) and [SRM diagnostic](docs/sequential_srm_diagnostic_20261226.md).

## Sequential validation: historical versus corrected

![Blue and green grouped bar chart comparing A/A crossing, MDE crossing and MDE SHIP in the incomplete original surrogate and corrected synthetic follow-up](docs/assets/sequential_validation_comparison.svg)

| Simulated metric | Original surrogate | Corrected follow-up |
|---|---:|---:|
| A/A boundary crossing | 4.91% | 4.80% |
| A/A SHIP | 2.61% | 2.30% |
| MDE boundary crossing | 83.35% | 83.50% |
| MDE SHIP | 82.95% | 83.10% |
| HARM scenario SHIP | Not tested | 0.00% |
| HARM classification | Not tested | 100.00% |

**Interpretation.** A/A measures behavior when no loss-reduction effect is simulated. MDE measures detection under the assumed effect, not observed fraud savings. A boundary crossing does not automatically imply SHIP, which also requires modeled guardrails. The HARM scenario deliberately reduces legitimate completion and is a narrow stress test. The corrected follow-up completed 3,000 requested simulations, with four SRM-invalid runs in A/A, four in MDE and none in HARM, and no runtime errors. The historical surrogate is incomplete and uses valid-only denominators (997 per scenario), while corrected rates use all 1,000 requested runs per scenario, treating SRM-invalid runs as non-actions. Accordingly, comparisons are descriptive, not paired tests of an identical procedure.

A first follow-up was superseded after a stopping-loop defect caused premature exit at the first look. The corrected loop and regression test address that defect. Neither this comparison nor the fixed-look validation establishes full sequential error control, realistic label maturity, independently reconciled event provenance or real-world deployment readiness. See the [executed notebook](reports/fraud_experiment_interim.ipynb) and [HTML report](reports/fraud_experiment_interim.html) for the detailed chart with Monte Carlo intervals and methodology.

## Final presentation

**[Download the completed technical walkthrough (PowerPoint)](presentations/fraud_control_merged_warm_polished_Sileshi_Hirpa_Dec_2026.pptx)**

**Author:** Sileshi Temesgen Hirpa · **Completed:** December 2026

The 20-slide presentation combines experimental design, synthetic data and quality checks, fixed-look results, the corrected sequential follow-up, harm and guardrail scenarios, architecture, reproducibility and limitations. It uses a warm visual theme and distinguishes completed synthetic validation from unverified real-world effectiveness. The presentation is an educational portfolio artifact, not a deployment recommendation.

## Advanced statistical and causal inference mastery reference

**[Read the complete 13-appendix mastery guide](appendices/README.md)**, covering the notation, formulas, identification assumptions, worked fraud-related examples, diagnostics, limitations and interview explanations for experimental and observational methods. The [glossary and causal foundations](appendices/A_acronyms_causal_foundations.md) define ITT, ATE, MDE, CUPED, SRM, FWL, AIPW, DML, ADEMP and other abbreviations. The [formula and symbol atlas](appendices/FORMULA_AND_SYMBOL_ATLAS.md) provides an equation-by-equation reference with assumptions and units. The [tested educational Python examples](appendices/examples/mastery_checks.py) demonstrate FWL, CUPED, ratio delta variance, power, Monte Carlo error, AIPW, DML and multiple testing.

The appendices include dedicated chapters on power, randomized inference, integrity and multiple testing, sequential monitoring, ADEMP, interference, DiD/SCM/RDD/IV, propensity scores, double/debiased machine learning, industry interviewing and employer transfer. **Educational examples and proposed observational alternatives are labeled separately from the project’s implemented and validated synthetic experiment.** No appendix overrides the frozen preregistration or authorizes deployment.

Reproduce the educational checks from the repository root:

```bash
bash appendices/run_mastery_audit.sh
```

For the eight calculations without the additional tests and Markdown-link checks, run `python appendices/examples/mastery_checks.py`.

## Architecture and workflow

The aggregate simulator and the hand-calculated event fixture are separate; the fixture is not the source of the aggregate runs. The dashboard is an offline snapshot and replay, not a hosted service. The dotted line denotes separate batch orchestration, not immediate verification.

```mermaid
flowchart LR
  S["Seeded customer aggregates"] --> Q["QA and estimators"] --> V["Retained validation"] --> R["Report and figures"]
  R --> H["Experiment-health snapshot"]
  F["Synthetic event fixture: assignment, eligibility, exposure and mature labels"] --> C["Reconciliation checker"]
  E["Scripted synthetic events"] --> M["Local mock review and verification"] --> O["Operations replay"]
  T["Airflow demo batch tasks"] -.-> Q
```

### Offline verification lifecycle

```mermaid
flowchart LR
  A["Replay alert"] --> B["Review"] --> C["Request mock verification"] --> D["Mock response"] --> E["Review-pending update"]
  C --> X["Expire or reissue"]
```

This local state machine suppresses duplicate/cooldown events and simulates expiry by replay step. A response is evidence for review, not proof of legitimacy. No message, token, identity collection or live action occurs. See [scope and manual smoke](docs/operations_demo.md).

## Dashboard

Actual captures of the local synthetic prototype. The health figures are a static snapshot; rebuilding the report does not automatically update the dashboard. Open `dashboard/index.html` locally for the scripted replay.

![Experiment-health dashboard showing synthetic metrics and blocked decision status](docs/assets/dashboard_experiment_health.png)

![Fraud-operations dashboard showing the offline synthetic replay](docs/assets/dashboard_fraud_operations.png)

## Methods and experiment design

The frozen [preregistration](docs/preregistration.md) specifies customer-level assignment, loss per enrolled customer, completion and revenue guardrails, and three group-sequential looks with O'Brien–Fleming-type spending. Outcomes arrive in 30-day lagged batches. The fixed-look matrix tests Welch and pooled pre-period CUPED independently of the sequential surrogate. The seeded DGP is an assumption, not an estimate of real fraud prevalence or efficacy. The [simulation protocol](docs/simulation_protocol.md) and [analysis addendum](docs/analysis_plan_addendum.md) describe estimands, seeds and limitations.

## Installation and reproduction

The following commands use Python 3.11 and the macOS-specific transitive lock. Run from a fresh clone on macOS; the demo writes synthetic data and outputs locally.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock-macos-py311.txt
make test
make demo
```

The lock records the tested package versions for this platform, not artifact hashes or a cross-platform guarantee. The [simulation protocol](docs/simulation_protocol.md) specifies the larger retained validation runs. The dashboard is static; open `dashboard/index.html` locally.

## Limitations

- The simulated DGP is not real customer data. The small hand-calculated event fixture checks logic but is not the event source for aggregate simulations; event-level provenance, maturity and roster reconciliation remain unestablished.
- The retained sequential surrogate contains SRM-invalid runs and is not validation of the full stopping, lag and joint-guardrail rule. Bootstrap and operational decision performance have not been established.
- The dashboard is a local non-authoritative replay. Browser, security, concurrency and Airflow production behavior are not validated by the manual smoke test.
- A real deployment requires representative data, independent review, infrastructure and separate authorization. No real messages, transactions or policy changes are implied by this research.

## Artifacts and further reading

- [Executed notebook](reports/fraud_experiment_interim.ipynb) and [rendered report](reports/fraud_experiment_interim.html): the earlier synthetic snapshot, not a current operational decision.
- [Mathematical framework](docs/mathematical_framework.md), [economic sensitivity](docs/economic_sensitivity.md), and [literature review](docs/literature_review.md): explanatory context, not additional validated methods.
- [Retained validation results](docs/validation_results_20261226.md), [sequential diagnostic](docs/sequential_srm_diagnostic_20261226.md).

## References and attribution

- O'Brien, P. C. and Fleming, T. R. (1979). A multiple testing procedure for clinical trials. Biometrics 35, 549–556.
- Deng, A. et al. (2013). Improving the sensitivity of online controlled experiments by utilizing pre-experiment data. WSDM.
- See [literature review](docs/literature_review.md) and [third-party licenses](docs/third_party_licenses/README.md) for additional sources and software attribution.
