# Synthetic data contract and DGP

These files contain only simulated customers, not calibrated payment data. The committed configuration was frozen before this example was generated. The 8,000-customer demonstration is not the 75,210-customer planned maximum and must not be used as a headline experiment decision. Fixed-look simulation results are retained in [validation results](validation_results_20261226.md); the sequential surrogate and operational decision remain blocked.

Each row is treated as an already-enrolled, eligible, fully mature customer and retains assignment for analysis. This aggregate DGP does not generate scores, first eligible events, timestamps, label delays, missingness, interference, or operational treatment compliance. The preregistered 30-day exposure and 30-day maturity windows are assumptions here, not tested event-pipeline logic. Real data would require the unresolved extraction and timing decisions in the addendum.

Independently seeded baseline and outcome streams use SeedSequence with the replicate index. A latent high-risk class has probability 0.3, with Poisson pre-count means 40 versus 20, and fraud occurrence probabilities 0.0666667 versus 0.02. This yields population occurrence probability 0.034. Positive control severity is lognormal with mean $100 and conditional CV 1.5. The shared uniform makes treatment occurrence a nested subset of control occurrence, with probability multiplied by 0.8; severity is unchanged for events positive under both arms. For positive reduction, individual modeled loss cannot increase. This monotone synthetic mechanism cannot represent harmful primary effects or all plausible effect heterogeneity; it is not evidence of real efficacy. Thus the population ITT on loss is exactly -0.2 * 0.034 * $100 = -$0.68 per customer under this model, not an empirical effect. Finite-sample truth is the mean of paired potential-outcome differences and need not equal the expectation.

Synthetic customer IDs incorporate the replicate index. The fixed salt plus ID is SHA-256 hashed; integer digest modulo 1000 below 500 assigns treatment. Attempts are 1 + Poisson(3); control and treatment completions have probabilities 0.95 and 0.945, coupled using binomial thinning. Revenue is $10 per completion. These are proxies, not causal claims about production. The latter parameters create guardrail variation but no event-level denominators or economic validation.

## Observed schema
One row per synthetic customer: `customer_id` unique synthetic key; `assignment` 0 control / 1 treatment; `pre_count` preperiod count proxy; `attempts` 30-day legitimate-attempt count proxy; `completed` completed attempts under assigned arm; `revenue` assigned-arm revenue dollars; `loss` assigned-arm fraud loss dollars including zeros. Only these fields belong to ordinary analysis.

## Validation only
The separate truth CSV contains `customer_id`, `loss0`, `loss1`, `completed0`, `completed1`, `revenue0`, and `revenue1`: paired potential outcomes, never covariates for ordinary analysis. The separate metadata JSON records the configuration and SHA-256, n, replicate, exact population and finite-sample loss ATE. Truth must not be joined into the analysis dataset. Reproducibility depends on the recorded Python/NumPy environment as well as configuration.

To generate a fresh copy without overwriting paths:
```sh
d=$(mktemp -d)
python scripts/simulate.py --observed "$d/observed.csv" --truth "$d/truth.csv" --metadata "$d/metadata.json"
python -m unittest discover -s tests -v
```

The simulator refuses to overwrite any output and requires three distinct paths. Unit tests check same-config reproducibility, assigned-potential consistency, valid bounds, deterministic hash assignment and the null loss case; these are not the required repeated-run statistical calibration.
