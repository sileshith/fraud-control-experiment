# Master prompt checklist — 2026-12-26
Compared with the revised 483-line master prompt and `docs/handoff_20261226.md`. Status refers to an interim synthetic research release, not a production decision. The frozen preregistration and retained validation files are unchanged.

## Completed
- Audit, business estimand and frozen design are documented (`docs/00_project_audit_and_upgrade_plan.md`, `docs/preregistration.md`, `docs/analysis_plan_addendum.md`). Sources and applicability are recorded in `docs/literature_review.md`.
- Seeded aggregate simulator, fail-closed descriptive pipeline and fixed-look simulation evidence are retained. Eleven fixed-look scenarios have 1,000 replicates each and no estimator failures; see `docs/validation_results_20261226.md` for results and limitations.

## Partial
- Synthetic DGP uses nested occurrence and unchanged severity; it cannot express harmful primary effects under positive reduction. This is an assumption, not real efficacy. See `docs/synthetic_data.md`.
- Statistical validation: sequential surrogate has three SRM-invalid replicates per scenario, retained rather than silently excluded. Bootstrap coverage, joint guardrails and stopping/safety behavior remain unvalidated. The DGP coefficient of variation differs from the analytical power assumption.
- Data integrity: aggregate QA and a hand-calculated event fixture exist, but the simulator assumes eligibility and maturity. Assignment, actual exposure, event completeness and final-label reconciliation are not established (`docs/event_reconciliation_fixture.md`).
- Notebook/HTML, figures, 16-slide deck and static dashboard are synthetic interim artifacts. The dashboard verification and alert flows are local mock replay, not authentication, fraud classification or live messaging. Accessibility and browser/security/concurrency testing are incomplete.
- Tests, a local synthetic batch DAG and runbooks exist. Isolated Airflow CLI testing succeeded; no scheduler or deployment was tested. Direct dependency pins are not a transitive lock and a clean installation has not been certified.

## Missing
- Independently reconciled event-level adapter and exposure/label-maturity evidence; validated bootstrap, joint guardrail and sequential operating characteristics under the complete decision process; independent statistical and operational review.
- Full production engineering, security, monitoring and customer verification systems are outside this synthetic prototype. No real outcomes, savings or policy effect are established.

## Blocked and priorities
- Operational decision remains blocked. First investigate SRM/stop timing without suppressing invalid rows, then prospectively specify and freeze any revised validation design before running it. Validate jointly with safety and guardrails and retain all failures and Monte Carlo uncertainty.
- Next reconcile assignment, eligible events, exposure and mature labels against independent sources; then verify a clean reproducible environment and cross-artifact claims. Publication of a limited interim release does not clear these gates.
- GitHub destination and visibility are not configured locally. Publication requires the intended destination and the release checks; deployment is separately unauthorized.
