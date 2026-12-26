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
