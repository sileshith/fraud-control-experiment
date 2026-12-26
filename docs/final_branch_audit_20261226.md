# Final branch audit — 2026-12-26

## Scope and evidence

Reviewed the remote continuation branch against `main`, README, report-generation and HTML-export scripts, stopping-rule code, and the user's reported local test and simulation outputs. This is a source-level and evidence review, **not** a clean-clone execution or independent rerun.

- Branch is 16 commits ahead of `main` and zero commits behind at the time of review; 17 paths differ.
- The user confirmed 28 unit tests run (26 passed, 2 skipped because Airflow was unavailable in that environment), a passing synthetic demo, and an executed notebook/HTML export with six figures.
- The corrected principal run was reported locally as COMPLETE: 3,000 requested, 2,992 valid, 8 SRM-invalid, zero runtime errors. A/A crossing 4.80%; MDE crossing 83.50%; MDE SHIP 83.10%; HARM SHIP 0%; HARM classification 100%. These are synthetic, scenario-specific results.
- The old sequential surrogate remains INCOMPLETE and uses valid-only denominators. The corrected run uses all requested replicates.
- The PowerPoint, executed notebook, HTML and comparison SVG are tracked on the continuation branch.

## Publication blocker: corrected results are not retained in the repository

The notebook generator reads `validation/stop_followup_corrected_20261226/summary.json` only if present. This directory was reported as **untracked** on the user's Mac and is not among the 17 paths changed from `main`. Thus a fresh clone can execute the notebook without corrected evidence and show the historical-only chart, despite the published notebook containing a completed chart from the user's local run. The README's standalone SVG is static and not regenerated from a tracked summary.

**Required before merge:** Publish the validated `summary.json` and `run_state.json` to a stable, tracked results directory, together with hashes/provenance and a short scope note. Do not publish large raw simulations by default. Change the report generator to read the tracked result, fail clearly when the required evidence is absent, and verify a clean-clone build reproduces the corrected chart. Review the exact Monte Carlo intervals against the source JSON. Do not fabricate missing intervals or claim independent reproduction.

## Additional review findings

1. `scripts/build_report.py` still contains an older decision paragraph saying the sequential surrogate ended incomplete. Distinguish the **historical** incomplete surrogate from the **corrected** completed synthetic follow-up in the generated report.
2. The README correctly preserves the deployment limitation. Do not remove unresolved scientific requirements to make the project appear finished.
3. Local modified `reports/figures/*.svg`, `presentations/fraud_interim_walkthrough.pptx`, and untracked `data/`, `outputs/`, `validation/` were reported. Inspect before any commit, cleanup or reset. The `~$` PowerPoint lock file must not be committed.
4. The 28-test local report is evidence of one environment, not a passing current GitHub CI run. No clean-clone execution or full environment reproduction was observed during this audit.
5. The HARM scenario's 100% classification is a narrowly constructed stress test, not proof of universal harm detection or calibrated real-world safety.

## Merge gate

**HOLD for evidence reproducibility**, not for failed research. Preserve `main`. After tracking corrected summary/provenance, rerun the notebook/HTML build and tests from a clean checkout, check chart consistency, review the original PowerPoint's local modifications, and verify the final branch diff. Only then request explicit approval for the merge.

## Follow-up, 2026-12-26

The user committed and pushed the corrected `summary.json` and `run_state.json` at `results/stop_followup_corrected_20261226/` (commit `8c57937`). Direct GitHub inspection confirmed 3,000 COMPLETE requested runs, eight SRM-invalid and zero errors, with preserved exact binomial Monte Carlo intervals and the original simulation commit and input hashes in `run_state.json`. The report generator was subsequently updated to require the **tracked** summary and provenance, and the README now links to those files. This addresses the missing-evidence path in the source code. Clean-clone execution, fresh HTML regeneration, and local tests **have not yet been rerun after the generator change**; those verification gates remain open before a merge into `main`.

## Advanced mastery reference integration, December 2026

Recovered the exact thirteen appendix titles and specifications from the prior `SkyDive_Final_Continuation_Appendices_and_GitHub_Prompt.md`. Published linked `appendices/A_*.md` through `M_*.md`, the formula-and-symbol atlas, annotated index, original power/MDE educational SVG, and a terminal-ready autonomous review prompt. Added `appendices/examples/mastery_checks.py`, `tests/test_mastery_reference.py` and `appendices/run_mastery_audit.sh`. Integrated the appendix index into README, persistent notebook generator, executed notebook Section 19 and published HTML narrative. The additions are educational and do not change the frozen preregistration or the simulation results.

**Verified CI:** [GitHub Actions run 52020839476](https://github.com/sileshith/fraud-control-experiment/actions/runs/52020839476) on Ubuntu/Python 3.11 completed successfully, discovering **38 tests**, with **36 passing and two Airflow-dependent skips**. All nine newly added appendix-reference tests passed. CI also completed the configured synthetic smoke task. This is a CI run at commit `1e9ea9c`; later appendix reference/formatting updates are text-only and may not have independent CI evidence at the time of writing. An equivalent eight-check educational script draft was executed separately in the analysis environment and passed. The 13 appendices' relative links (87 link occurrences checked against the remote Git tree at commit `1e9ea9c`) resolved at audit time. A fresh notebook/HTML build after the Section 19 link update has not yet been independently executed, and a full isolated clean-platform reproducibility audit remains an explicit separate gate.

**No deployment conclusion:** Matching, AIPW and DML are clearly labeled separate educational examples; DiD, SCM, RDD, IV and marketplace interference examples remain background only. Simulation and live-policy validation must not be conflated. `main` remains unchanged pending explicit merge approval.
