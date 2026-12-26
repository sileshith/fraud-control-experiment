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

## Local verification record
Working directory: repository root. Environment: macOS, Python 3.11.13 in the existing base environment; direct dependency versions are recorded by the smoke manifest, not a transitive lock.

| UTC date | Command or check | Result and evidence | Duration |
|---|---|---|---|
| 2026-12-26 17:22:39 | `make test` | Exit 0, 11 tests OK; `outputs/verification_20261226/tests.log` (local, untracked). Includes corrupted-assignment QA/analysis fail-closed test. | 5.12 s wall, 3.479 s reported by unittest |
| 2026-12-26 | `bash scripts/run_demo.sh outputs/automation_smoke_20261226` | Exit 0; synthetic aggregate QA PASS and analysis DESCRIPTIVE, both `decision_allowed=false`. Manifest and generated files in output directory. | 5 s observed |
| 2026-12-26 | Same command with `outputs/automation_repeat_20261226` | Exit 0. Observed, truth, generation, QA JSON/Markdown and analysis JSON/Markdown matched the first run byte-for-byte. | Not recorded |
| 2026-12-26 | `make demo OUT=outputs/make_smoke_20261226` | Exit 0, descriptive synthetic artifacts; local output directory and manifest. | Not recorded |
| 2026-12-26 17:22 | Parse `.github/workflows/tests.yml` with local PyYAML and assert job timeout 15 | Parsed locally; this is not an Actions or Linux execution. | Not recorded |

Output directories are local run evidence, not a substitute for a clean-environment rerun. The workflow has not been pushed or executed by GitHub. Full sequential and guardrail operating characteristics, event provenance and maturity checks, notebook execution, dashboard interaction and presentation inspection remain open; no production or experiment decision is authorized by the smoke.

## Interim artifact refresh — 2026-12-26 17:35 UTC
`python -m py_compile scripts/build_report.py scripts/build_deck.py scripts/plot_deck_validation.py`, then `python scripts/build_report.py`, `jupyter nbconvert --to html reports/fraud_experiment_interim.ipynb`, and `python scripts/build_deck.py` completed locally in the existing environment. The notebook has 20 cells, seven executed code cells and no error outputs. Its fixed-look table contains all four null/MDE by Welch/CUPED rows (1,000 valid, zero estimator failures each). CSV parsing explicitly preserves the literal scenario name `null`; the four-row assertion prevents its silent omission.
The PPTX reopened in PowerPoint with 16 slides and 16 nonempty note panes. The revised validation slide was inspected in normal view; its compact plot shows null and MDE rejection estimates with Monte Carlo intervals, and its text and notes preserve the incomplete sequential gate and synthetic qualification. The local slides are not a deployment recommendation. The HTML conversion warned that four images lack alternative text. Accessibility and clean-environment execution remain unverified; the report and deck are interim, not a full acceptance certificate.

- 17:36 UTC: `git diff --check` for the edited source/docs passed; `make test` ran 13 tests, OK, with two Airflow tests skipped in base Python (separate isolated Airflow evidence is in the runbook). A pandas FutureWarning remains in a corruption-injection test.

- 17:37 UTC: a fresh local clone of commit 4e80131 excluded the original untracked directories. In the existing base environment, make test (13 tests, 2 skipped), build_report.py, and build_deck.py all completed, combined exit 0. This is a tracked-checkout test, not an isolated dependency installation or a clean-environment certification. The temporary log is local and ephemeral.

2026-12-26 report refresh: local existing environment built the 19-section interim notebook (39 cells; 8 executed code cells; zero error outputs) and guarded HTML export. Automated checks found one anchor and one TOC link for each section and five reviewed image descriptions. Raw nbconvert still warns about missing image descriptions before postprocessing; accessibility was not independently certified. Chrome visual inspection covered the contents, executive summary, design, conceptual pathway and assignment plot. This is not a clean-environment or decision-gate validation.
