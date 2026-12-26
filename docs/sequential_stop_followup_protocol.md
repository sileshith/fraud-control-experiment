# Prospective stop/QA follow-up (synthetic surrogate)

This follow-up is specified before its principal run. It does not alter the frozen preregistration or replace the retained 2026-12-26 surrogate. That run has three SRM-invalid replicates per scenario and post-stop ambiguity. This is a narrower debugging and operating-characteristics study, not independent event reconciliation, a validated real-data procedure, or permission to deploy.

## Design

Use the committed aggregate DGP and configuration, customer-level hash allocation, planned looks and boundaries. Run 1,000 fresh replicate IDs 3000–3999 per scenario: AA sets zero loss reduction and equal completion; MDE uses the configured reduction and friction; HARM uses the configured reduction but lowers treatment completion probability by five percentage points from control. The same replicate IDs across scenarios are paired; report each scenario separately. A three-replicate pilot at IDs 9000–9002 is for implementation debugging only, not acceptance.

At each planned look, run SRM before outcomes. If p < 0.001, record SRM_INVALID as a non-action outcome and stop that replicate. Otherwise calculate CUPED, completion and revenue guardrails and use the existing surrogate classifier. Stop at the first decision; do not process post-stop looks. Retain all look rows, terminal outcomes and exceptions. Never replace invalid or failed replicates. Count requested replicates in the unconditional denominator; report SRM_INVALID and ERROR separately and conditional diagnostics explicitly labeled.

For AA and HARM, report the unconditional simulated SHIP rate and exact binomial 95% Monte Carlo interval. The pre-run screen is at most 0.064 in each, allowing about two Monte Carlo standard errors around 5% with 1,000 replicates. Report MDE SHIP and primary boundary crossing rates with intervals, without a post-hoc power claim. The run is incomplete if any requested replicate is missing or an estimator/runtime error occurs; SRM_INVALID is a recorded non-action, not an estimator success. A passing screen is evidence only for these simulated conditions, not proof of general Type I control or guardrail validity.

## Remaining boundaries

The aggregate DGP assumes all rows eligible and mature and does not model event-level exposure, delayed labels, severity changes or real customers. Fixed-look guardrail intervals are not adjusted for repeated looks. Bootstrap coverage, full lag and joint decision validation, independent reconciliation and external statistical review remain required. No operational gate is changed by this study.
