# Automation and verification

This file records local verification, not evidence of remote execution or publication status.

## Reproduce a synthetic smoke
Use Python 3.11 and the direct pins in `requirements.txt` in an isolated environment. These are not a fully locked transitive environment or cross-platform guarantee. This machine used Python 3.11.13.
Run `make test`, then `make demo OUT=outputs/your_fresh_run`. The demo refuses an existing output directory. It generates observed and validation-only truth data, aggregate QA, descriptive analysis, logs and a checksum/version manifest. Keep truth separate from observed analysis.
The smoke is synthetic, fixed-look and descriptive; it does not authorize a decision or deployment. Full validation is explicit and long-running; see `simulation_protocol.md` and `sequential_validation_protocol.md`, not the smoke target.

## Checks performed on 2026-12-26
- 11 unit/CLI tests passed locally, including an assignment corruption that makes QA fail and analysis block without a baseline. A pandas FutureWarning remains in a failure-injection test.
- Two independent smoke output directories had byte-identical observed, truth, generation, QA and analysis artifacts on this environment. A third `make demo` run completed.
- The local GitHub Actions workflow specifies tests and smoke only, without artifact upload. YAML parsed locally; at that checkpoint no remote workflow or Linux run had been verified.
- At the 17:22 checkpoint the fixed-look principal simulation was in progress; it subsequently completed. See docs/validation_results_20261226.md. The sequential validation gate remains incomplete, with three SRM-invalid rows per scenario (retained state COMPLETE_WITH_ERRORS); valid-only summaries cannot unlock a headline. Event provenance, label maturity and full sequential/guardrail operating characteristics remain unvalidated.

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

Output directories are local run evidence, not a substitute for a clean-environment rerun. At the 17:22 local checkpoint, the workflow had not been pushed or executed by GitHub. Full sequential and guardrail operating characteristics, event provenance and maturity checks, notebook execution, dashboard interaction and presentation inspection remain open; no production or experiment decision is authorized by the smoke.

## Interim artifact refresh — 2026-12-26 17:35 UTC
`python -m py_compile scripts/build_report.py scripts/build_deck.py scripts/plot_deck_validation.py`, then `python scripts/build_report.py`, `jupyter nbconvert --to html reports/fraud_experiment_interim.ipynb`, and `python scripts/build_deck.py` completed locally in the existing environment. The notebook has 20 cells, seven executed code cells and no error outputs. Its fixed-look table contains all four null/MDE by Welch/CUPED rows (1,000 valid, zero estimator failures each). CSV parsing explicitly preserves the literal scenario name `null`; the four-row assertion prevents its silent omission.
The PPTX reopened in PowerPoint with 16 slides and 16 nonempty note panes. The revised validation slide was inspected in normal view; its compact plot shows null and MDE rejection estimates with Monte Carlo intervals, and its text and notes preserve the incomplete sequential gate and synthetic qualification. The local slides are not a deployment recommendation. The HTML conversion warned that four images lack alternative text. Accessibility and clean-environment execution remain unverified; the report and deck are interim, not a full acceptance certificate.

- 17:36 UTC: `git diff --check` for the edited source/docs passed; `make test` ran 13 tests, OK, with two Airflow tests skipped in base Python (separate isolated Airflow evidence is in the runbook). A pandas FutureWarning remains in a corruption-injection test.

- 17:37 UTC: a fresh local clone of commit 4e80131 excluded the original untracked directories. In the existing base environment, make test (13 tests, 2 skipped), build_report.py, and build_deck.py all completed, combined exit 0. This is a tracked-checkout test, not an isolated dependency installation or a clean-environment certification. The temporary log is local and ephemeral.

2026-12-26 report refresh: local existing environment built the 19-section interim notebook (39 cells; 8 executed code cells; zero error outputs) and guarded HTML export. Automated checks found one anchor and one TOC link for each section and five reviewed image descriptions. Raw nbconvert still warns about missing image descriptions before postprocessing; accessibility was not independently certified. Chrome visual inspection covered the contents, executive summary, design, conceptual pathway and assignment plot. This is not a clean-environment or decision-gate validation.

## Interim release preparation — 2026-12-26 18:10 UTC
A fresh local clone of commit `8e65851` excluded the original untracked directories. In the existing macOS environment, `make test` ran 20 tests, OK with two Airflow skips; the fresh-output synthetic smoke, `build_report.py`, guarded HTML export and `build_deck.py` all completed (combined exit 0). The deck had 16 slides. Raw nbconvert warned about five missing image descriptions; the guarded export added five reviewed descriptions. A pandas FutureWarning remains. This is not a clean dependency installation, a Linux or remote CI run, an accessibility certification, or validation of the operational decision.

The README, executed notebook, presentation and offline dashboard were checked for common scope: synthetic/interim work, descriptive fixed-look outputs, an incomplete sequential gate and no deployment decision. The dashboard is a static local replay with scripted test events, not a live service. The fixed-look matrix is complete; three sequential replicates per scenario are SRM-invalid and remain retained. Event provenance, label maturity, bootstrap and joint guardrail/true sequential operating characteristics remain open.

Publication screening was targeted, not exhaustive: reachable text history was searched for selected private-key, AWS, GitHub and Slack token signatures, email addresses and local user paths; no matches were found by those patterns. Six PNG and two PPTX blobs in reachable history were checked for those patterns in image metadata and PPTX XML/relationships; no matches or external PPTX relationships were found. The PDF metadata identified Matplotlib. The Git author/committer email matched the account's publicly displayed profile email. Dedicated secret scanners were unavailable; these checks do not prove absence of all private or restricted material.

The generated HTML's third-party notices are in `docs/third_party_licenses/`. No project-wide license has been selected, and the notices are not a complete transitive dependency audit. The frozen preregistration and retained validation evidence were not changed by this release-preparation check.

## Public portfolio verification record

The published report and educational appendices were verified on
December 26, 2026.

- GitHub Actions on Ubuntu and Python 3.11 reported 38 unit tests,
  with 36 passing and two Airflow-dependent tests skipped.
- All nine appendix regression tests passed.
- Eight deterministic educational calculations passed locally.
- All 87 relative appendix reference links resolved.
- The executed notebook and HTML report were rebuilt successfully
  with appendix navigation and six image descriptions.
- The final report publication commit was `c46bcc8`.
- The existing macOS environment and GitHub CI provide reproducibility
  evidence, but do not certify a fully isolated, locked installation
  across platforms.
- Separate Airflow CLI testing does not establish scheduler reliability
  or production deployment readiness.

CI evidence:
https://github.com/sileshith/fraud-control-experiment/actions/runs/52021033361

All data and operational demonstrations are synthetic.
No operational ship decision or deployment is authorized.
