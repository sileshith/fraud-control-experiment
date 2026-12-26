# Automation and verification

The repo is local only. No remote run, upload, push or publication has been performed.

## Reproduce a synthetic smoke
Use Python 3.11 and the direct pins in `requirements.txt` in an isolated environment. These are not a fully locked transitive environment or cross-platform guarantee. This machine used Python 3.11.13.
Run `make test`, then `make demo OUT=outputs/your_fresh_run`. The demo refuses an existing output directory. It generates observed and validation-only truth data, aggregate QA, descriptive analysis, logs and a checksum/version manifest. Keep truth separate from observed analysis.
The smoke is synthetic, fixed-look and descriptive; it does not authorize a decision or deployment. Full validation is explicit and long-running; see `simulation_protocol.md` and `sequential_validation_protocol.md`, not the smoke target.

## Checks performed on 2026-12-26
- 11 unit/CLI tests passed locally, including an assignment corruption that makes QA fail and analysis block without a baseline. A pandas FutureWarning remains in a failure-injection test.
- Two independent smoke output directories had byte-identical observed, truth, generation, QA and analysis artifacts on this environment. A third `make demo` run completed.
- The local GitHub Actions workflow specifies tests and smoke only, without artifact upload. YAML parsed locally; the workflow and Linux environment have not been run or verified remotely.
- Fixed-look principal simulation remains in progress. The sequential surrogate ended INCOMPLETE because six rows were SRM-invalid; valid-only summaries cannot unlock a headline. Event provenance, label maturity and full sequential/guardrail operating characteristics remain unvalidated.

Do not treat this automation as live-data QA or a production approval.
