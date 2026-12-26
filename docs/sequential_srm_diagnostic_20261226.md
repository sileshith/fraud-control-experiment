# Synthetic sequential SRM diagnostic — 2026-12-26

This is a retrospective diagnostic of the retained synthetic prefix-look surrogate, not a validated sequential decision system or a deployment recommendation. The run remains `COMPLETE_WITH_ERRORS`; the summaries remain `INCOMPLETE`. Do not change or discard its six invalid records.

From repository root, `python scripts/diagnose_sequential_srm.py` checks the retained run's source/config hashes, regenerates the assignment vectors for the flagged replicate IDs using that same generator, and compares the chi-square SRM p-values with every retained look for those IDs. It checks record count, duplicate keys, statuses and the set of flagged looks. It prints counts and broad crossing bounds; it does not write the snapshot. Run locally on 2026-12-26 in the existing Python environment: exit 0. This is not an independent implementation or proof of real source completeness.

| Replicate | Flagged look | N | Control | Treatment | SRM p |
|---:|---:|---:|---:|---:|---:|
| 1088 | 1 | 25,070 | 12,826 | 12,244 | 0.000237153 |
| 1245 | 3 | 75,210 | 37,134 | 38,076 | 0.000592790 |
| 1777 | 3 | 75,210 | 38,091 | 37,119 | 0.000393681 |

The same IDs and arm counts occur in A/A and MDE because each scenario uses the same replicate keys and hash assignment. The reproduced imbalance is in the synthetic assignment vector, not evidence of a real pipeline failure; nor does the reproduction prove the hash allocation or full pipeline correct. The generator does not model independent assignment/exposure logs, eligibility failures or dropout.

In MDE replicate 1777, the retained record shows a boundary crossing and stop at look 2 before SRM at look 3 (`after_stop=True`). The surrogate nevertheless marks the whole record invalid when the later look fails SRM. This tension needs a prospectively specified and independently reviewed post-stop data/QA policy; the diagnostic does not retroactively restore its decision or change the frozen preregistration.

If every unresolved record is assigned to either extreme, any-boundary-crossing counts range from 49 to 52 of 1,000 A/A replicates and 831 to 834 of 1,000 MDE replicates. These are worst-case missing-status bounds, not confidence intervals, validated type-I error or power for the full decision rule. They include no conclusion about shipping and do not resolve the SRM flags. The 997 valid-only conditional estimates, MC uncertainty and original rows remain in `results/sequential_20261226/` and `docs/validation_results_20261226.md`.

Next: independently audit assignment and post-stop QA policy, model event timing/maturity and independent logs, validate guardrails and safety jointly with stopping, and run a prospective full validation without silently replacing this snapshot. Decision remains blocked.
