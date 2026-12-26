# Synthetic economic sensitivity (exploratory)

This is arithmetic under the aggregate toy generator in `config/simulation.json`, not an observed experiment, forecast, deployment decision, or profit estimate. Run `python scripts/economic_sensitivity.py`; hand-calculated checks are in `tests/test_economic_sensitivity.py`. It does not change the frozen preregistration or decision rule.

Per enrolled customer, the model implies 4 attempts (1 + Poisson mean 3), 95% control completion, $10 per completion, and therefore $38 gross legitimate revenue. The risk mixture implies 0.034 expected fraud events and, at $100 mean loss, $3.40 expected fraud loss. A 20% loss reduction saves $0.68. This assumes the generator's independence and fixed mean severity; it is not a reconciliation to actual transactions.

| Scenario | Completion difference | Revenue difference | Loss saving | Revenue difference + loss saving |
|---|---:|---:|---:|---:|
| Configured treatment: completion 94.5% | -0.5 percentage points | -$0.20 | $0.68 | $0.48 |
| Hypothetical: 1.9% relative completion/revenue drop | -1.805 percentage points | -$0.722 | $0.68 | -$0.042 |

All dollar values are expected per enrolled customer. The hypothetical uses 0.95 × (1 - 0.019) = 0.93195 completion and is **not** the configured treatment. It illustrates that a loss reduction and point estimates inside the prespecified noninferiority margins do not by themselves establish positive economic value. The G1 completion and G2 legitimate revenue guardrails require their specified 95% lower confidence bounds to pass; this calculation has no uncertainty interval and does not establish passage. All other decision and QA gates still apply.

Revenue minus fraud loss is only a crude proxy: revenue may already reflect some loss, so subtraction can double-count; contribution costs, operating costs, timing, currencies, and other economic effects are omitted. It is not net revenue or profit. Any real economic estimand needs independently reconciled, mature event-level accounting and an explicit no-double-counting definition before use.
