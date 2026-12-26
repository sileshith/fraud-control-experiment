# Appendix M. Tested Implementation and Employer Transfer

**Evidence status:** Educational test script has eight deterministic checks. Main project tests, simulation runs and report artifacts are distinct evidence sources. These checks do not certify production readiness or observational causal identification.

## M.1 Tested educational Python examples

From the repository root:

\`\`\`bash
python appendices/examples/mastery_checks.py
\`\`\`

The script uses fixed seeds and **synthetic inputs only**. It tests eight self-contained mathematical or computational behaviors:

| Check | Numerical target and interpretation | Evidence level |
|---|---|---|
| FWL residualization | Same treatment coefficient as full OLS within \(10^{-12}\) | Algebraic identity, synthetic |
| CUPED | Pretreatment covariance adjustment lowers toy outcome variance | Educational, not full experiment calibration |
| Ratio delta-method | Ratio of totals and customer-level SE well defined | Educational |
| Power formula | \(n_{\rm arm}=252\) for the stated toy assumptions | Arithmetic check |
| Monte Carlo uncertainty | 48/1,000 = 4.8%, MCSE ≈ 0.676 pp | Arithmetic check matching retained count |
| AIPW | Known-nuisance synthetic ATE close to \(-0.75\) USD/customer | Educational, not fitted observational evaluation |
| Partially linear DML | Two-fold out-of-fold estimate near known \(-0.6\) coefficient | Educational |
| Holm/BH | Both reject the first two of four toy hypotheses | Decision-rule arithmetic check |

The script validates numerical properties, not broad estimator inference or data provenance. Do **not** report these eight tests as additional preregistered experimental replicates. A fake-treatment or perfect known-truth simulation cannot establish lack of unmeasured confounding in real data.

## M.2 Small SQL pattern for event maturity (illustrative)

\`\`\`sql
-- Illustrative schema only: adapt names and timestamp semantics before use.
-- 30-day exposure followed by 30-day label maturity.
SELECT
    customer_id,
    assignment_arm,
    SUM(CASE WHEN chargeback_final_at <= :analysis_cutoff
             THEN fraud_loss_usd ELSE 0 END) AS matured_loss_usd
FROM eligible_customer_events
WHERE event_at >= enrolled_at
  AND event_at < enrolled_at + INTERVAL '30 day'
  AND enrolled_at + INTERVAL '60 day' <= :analysis_cutoff
GROUP BY customer_id, assignment_arm;
\`\`\`

**Caution:** This demonstration assumes final chargebacks and customer-level eligibility have already been independently reconciled. It does not handle unresolved labels, late corrections, deduplication or all database dialects. A real adapter must not quietly treat immature losses as zero.

## M.3 Employer translation matrix

| Research component | Practical employer question | Transfer validation needed |
|---|---|---|
| Customer randomization and ITT | Does a verification policy change risk per customer? | Assignment and eligibility logs, contamination |
| Matured loss and ratio guardrails | Are fraud gains worth revenue and completion costs? | Financial attribution, denominators, delays |
| SRM and fail-closed QA | Can we trust the comparison before action? | Independent ingestion and event audits |
| CUPED and power simulation | How much information is necessary for a decision? | New distribution, variance and prehistory |
| Corrected sequential follow-up | What happens under a staged decision policy? | Alpha calibration, joint harm, repeated-look inference |
| Dashboard/mock lifecycle | Can investigators review and annotate a synthetic alert? | Authentication, state durability, live security and concurrency |
| Separate causal-method references | When randomization is impossible, what assumptions change? | Identification design before modeling |

## M.4 Reproduction and integrity

- **Primary suite:** \`python -m unittest discover -s tests -v\`; latest user-reported local run: 29 tests discovered, 27 passed, 2 skipped (Airflow missing).
- **Synthetic demo:** \`make demo\`, subject to the repository's output collision safeguards and dependencies.
- **Notebook:** \`python scripts/build_report.py && python scripts/export_report_html.py\`; the generator must read **tracked** corrected results in [results](../results/stop_followup_corrected_20261226/).
- **Raw principal simulation:** should **not** be rerun solely to exercise educational examples. Preserve original failures and result provenance.
- **Limits:** a clean isolated macOS/Linux install, full Airflow scheduler, real operational application, external verification and production rollout have not been certified.

**Interview explanation:** “I built reproducible, customer-level synthetic experimentation with integrity gates, validated the specified generator under fixed-look and corrected stopping-rule simulations, and documented causal inference alternatives as independently labeled educational demonstrations.”

**References:** [implementation provenance](../docs/final_branch_audit_20261226.md), [synthetic run summary](../results/stop_followup_corrected_20261226/summary.json), [estimator tests](../tests/test_estimators.py), [original design](../docs/preregistration.md).
