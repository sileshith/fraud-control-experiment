# Synthetic validation snapshot — 2026-12-26
This is simulation evidence, not an experiment result, deployment recommendation, or validation of the full decision rule. The frozen preregistration remains unchanged. Decision allowed: **false**.
## Fixed-look principal matrix
At input commit `61874d5` the prospective `docs/simulation_protocol.md` and committed configuration generated 1,000 independent replicates for each of 11 scenarios. The local run completed in about 1,884 seconds; the retained state, metadata, replicates and summary are in `results/fixed_20261226/`. Welch and pooled-preperiod CUPED both had 1,000 valid estimates and zero estimator failures in each scenario. Estimates target population mean loss per enrolled customer, treatment minus control. Fixed-look tests are two-sided and not sequentially adjusted.
In the synthetic null, rejection was 44/1,000 (Welch) and 43/1,000 (CUPED); 95% interval coverage was 95.6% and 95.7%, respectively. Under the synthetic 20% reduction scenario, rejection was 841/1,000 for Welch (exact 95% Monte Carlo interval 81.68%–86.31%) and 840/1,000 for CUPED (81.58%–86.22%); coverage was 96.2% and 96.4%. These estimates are subject to Monte Carlo error and depend on the assumed DGP, not observed fraud. The analytical power table's unconditional CV assumption is not matched: the simulator's 1.5 CV is for positive severity. This is not direct calibration of that table.
![Synthetic fixed-look validation: bias, coverage and rejection with Monte Carlo uncertainty](../figures/validation/validation.png)
Figure: all 11 scenarios, R=1,000 per scenario. Bias bars are ±1.96 Monte Carlo standard errors; coverage and rejection bars are exact 95% binomial Monte Carlo intervals. `figures/validation/summary.csv` contains plotted values; the manifest hashes source state and summary. Rebuild with `python scripts/render_validation.py results/fixed_20261226 NEW_OUTPUT_DIR` in the documented environment. The source path in the original manifest records where this figure was first built.
## Sequential surrogate: incomplete
The independent surrogate attempted 1,000 null and 1,000 MDE replicates. Each scenario has 997 valid and three `SRM_INVALID` records (IDs 1088, 1245, 1777). It ended `COMPLETE_WITH_ERRORS`; the summaries remain `INCOMPLETE`. Among valid records only, any-boundary crossing was 49/997 under null and 831/997 under MDE. These conditional figures must not be silently treated as full-run rates; one invalid MDE record had crossed before a later invalid look. Preserve and investigate the fail-closed records in `results/sequential_20261226/`. This prefix-look surrogate lacks the actual event/maturity pipeline and cannot establish the full preregistered stopping and guardrail operating characteristics.
## Outstanding gates
Bootstrap coverage, guardrail operating characteristics and the full sequential rule have not been validated. Event-level eligibility, timing, maturity, assignment-roster reconciliation and real-data provenance are not established. Synthetic aggregate QA and the toy classifier cannot replace these gates. The simulator assumes eligible, mature rows; no headline, shipping or hold decision follows from this snapshot.

See the [retained SRM diagnostic](sequential_srm_diagnostic_20261226.md) for reproduced counts, post-stop ambiguity and crossing bounds; the gate remains blocked.

## Corrected sequential follow-up and interpretation

The historical sequential surrogate remains incomplete and reports
valid-only denominators. An initial follow-up was superseded after a
control-flow defect caused premature exit at the first look when no
stopping decision had been reached.

The corrected follow-up completed 3,000 requested synthetic runs,
retaining eight sample-ratio-mismatch invalid runs and zero runtime
errors. Invalid runs are treated as non-actions under the documented
follow-up protocol.

The tracked summary and run provenance are available in
[corrected sequential results](../results/stop_followup_corrected_20261226/).
The report generator requires the retained corrected evidence.

The HARM scenario is a deliberately constructed stress test.
Its classification results do not establish universal harm detection.

Bootstrap coverage, full repeated-look joint guardrail calibration,
independent event-level provenance, exposure reconciliation and
realistic label maturity remain unestablished.

These findings describe synthetic operating characteristics only.
No observed customer effect, real fraud savings, operational ship
decision or deployment authorization is established.
