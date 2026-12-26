# Appendix F. Sequential Monitoring and Stopping Rules

**Evidence status:** Corrected synthetic **stopping-loop behavior** was evaluated across 3,000 requested replicates. A complete independent assessment of repeated-look guardrail calibration, realistic label timing and production error control has not been established.

## F.1 Why repeated looks change inference

A conventional fixed-horizon two-sided test reports a \(p\)-value for one planned analysis. Looking repeatedly and stopping whenever a conventional \(p<.05\) can inflate false-positive probability. Group-sequential analysis chooses joint boundaries or alpha spending in advance, with information time defined according to mature **customers**, not transaction events or calendar dates.

The frozen project's three scheduled looks use O'Brien–Fleming-type boundaries:

| Look | Matured customers total | Approximate information fraction | Absolute critical \(z\) |
|---|---:|---:|---:|
| 1 | 25,070 | 1/3 | 3.710 |
| 2 | 50,140 | 2/3 | 2.511 |
| 3 | 75,210 | 1 | 1.993 |

Numbers and boundaries are from the [prospective power table](../docs/power_table.md). At each look, \(z=\hat\tau/\widehat{\mathrm{SE}}(\hat\tau)\), where \(\hat\tau\) is treatment minus control matured loss in USD/customer. A negative crossing is directionally favorable; **SHIP still additionally requires the modeled completion and revenue guardrails**. Safety handling and SRM invalidation are separate rules. A crossing does not necessarily imply an operational action.

## F.2 Corrected simulation evidence

The [tracked corrected summary](../results/stop_followup_corrected_20261226/summary.json) is based on 1,000 requested runs in each scenario, with eight SRM-invalid outcomes retained as non-actions:

| Scenario | Crossing | SHIP | HARM classification | Limit |
|---|---:|---:|---:|---|
| A/A no effect | 48/1,000 = 4.80% | 23/1,000 = 2.30% | 0 | Null scenario |
| MDE modeled 20% reduction | 835/1,000 = 83.50% | 831/1,000 = 83.10% | 0 | One generator specification |
| HARM adverse completion | 29/1,000 = 2.90% | 0 | 1,000/1,000 = 100% | Deliberate, strong adverse scenario |

For A/A crossings, \(\mathrm{MCSE}=\sqrt{.048(1-.048)/1000}\approx0.00676\), or 0.676 percentage points. The retained exact 95% Monte Carlo interval is approximately **3.56% to 6.31%**. This describes numerical uncertainty in the simulated crossing probability, **not** uncertainty about a real fraud effect.

The historical [original surrogate](../results/sequential_20261226/summary.json) was INCOMPLETE and used 997 *valid-only* replicates per scenario. A first follow-up was superseded after a misplaced \`break\` stopped a run at the first look without a decision. The corrected script evaluates subsequent looks when needed, with regression tests for proper stop behavior.

## F.3 Distinctions and pitfalls

- A descriptive dashboard may update continuously without becoming a formal statistical look. Only prespecified mature analyses use group-sequential boundaries.
- A fixed-look 95% CI at an early stopped look is not automatically sequentially adjusted.
- An emergency operational stop can be justified by severe safety events and need not be recast as a prespecified hypothesis rejection.
- “Always-valid” confidence sequences and mSPRT are separate background approaches, not replacements for the frozen boundary specification.
- Delayed fraud labels and differential maturity create systematic biases that a low \(p\)-value cannot repair.

**Interview case:** “A promising crossing occurs at look 1, but G1's lower confidence bound is below -2 pp.” Explain that the formal efficacy boundary alone is insufficient for SHIP; review the joint decision and integrity requirements and preserve the failed gate.

**When not to use:** ad hoc peeking with fixed-look p-values, or carrying nominal simulated rates to a population with different loss incidence, fraud timing or interference structure.

**References:** O'Brien and Fleming (1979), *Biometrics* 35, 549–556, DOI https://doi.org/10.2307/2530245; [prospective stopping follow-up protocol](../docs/sequential_stop_followup_protocol.md); [implementation](../scripts/validate_stop_followup.py).
