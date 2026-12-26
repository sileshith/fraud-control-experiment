# Appendix E. Integrity and Multiple Testing

**Evidence status:** Customer assignment, SRM checks, aggregate QA and event fixture are implemented in [QA and event modules](../docs/event_reconciliation_fixture.md). Full real-world provenance, multiple-look joint guardrail error control and live maturity assurance are not established.

## E.1 What can invalidate an experiment?

The analytic sequence starts with: **first eligible event → immutable customer assignment → exposure record → attempts and outcomes → complete 30-day exposure → another 30 days for fraud labels → mature customer-level analysis**. Failure to reconcile any link can invalidate a causal interpretation, even if the confidence interval looks favorable. Compare independent logs, deduplicate customers and events, check missing and late corrections, and verify cutoffs by arm before interpreting treatment effects.

**Sample Ratio Mismatch (SRM).** Under a genuine 50/50 assignment with \(N\) independent customers, the treatment count is approximately \(\mathrm{Binomial}(N,0.5)\). A goodness-of-fit test flags unexpected imbalance. For example, 600 treatment and 400 control from 1,000 customers is inconsistent with a routine 50/50 split. SRM indicates an integrity concern requiring investigation. It does not pinpoint whether assignment, logging, eligibility or filtering was defective. A non-significant SRM does not prove data integrity.

The [corrected stopping-rule simulation](../results/stop_followup_corrected_20261226/summary.json) retained four SRM-invalid runs in A/A and four in MDE, with none in HARM. Across 3,000 requested runs, eight invalid cases are retained and treated as non-actions. This handling belongs to the dated follow-up protocol and must not be silently changed after inspecting outcomes.

## E.2 Families of hypotheses

For \(m\) true nulls tested independently at level \(\alpha\), the chance of at least one false rejection is \(1-(1-\alpha)^m\); independence and the all-null condition are essential here. Bonferroni tests each at \(\alpha/m\). Holm step-down orders \(p_{(1)}\le\cdots\le p_{(m)}\), checking \(p_{(j)}\le\alpha/(m-j+1)\) in order until failure; it controls **family-wise error rate (FWER)** under broad dependence. Benjamini–Hochberg (BH) controls **false discovery rate (FDR)** under appropriate independence or dependence assumptions by finding the largest \(k\) with \(p_{(k)}\le kq/m\) and rejecting ranks \(1,\dots,k\). BH is generally not a substitute for prespecified safety guardrails.

**Worked example:** four educational \(p\)-values \((.003,.012,.041,.30)\) at threshold .05. Both Holm and BH at \(q=.05\) reject the first two and not the last two. The [tested examples](examples/mastery_checks.py) verify that calculation. Rejecting an exploratory subgroup result does not guarantee a safe rollout.

**Joint guardrails:** the frozen [preregistration](../docs/preregistration.md) requires efficacy and *both* completion and revenue non-inferiority conditions. Under the stated intersection-union logic, each guardrail tests its own adverse null at a prespecified one-sided level; this is different from conducting unlimited post hoc comparisons and selecting the best.

## E.3 Interview explanation and failure modes

**Question:** “The overall experiment looks promising, but an SRM alert appeared after a release. Should we ship?”  
**Answer:** No. Freeze the readout, inspect the assignment roster, entry criteria, event delivery, duplicate/missing events and label cutoffs, document root causes and decision impact, and preserve invalid runs.

**Do not:** repair an SRM by dropping rows until it passes, label an invalid readout successful, count immature chargebacks as zeros, or adjust multiple-testing rules after looking at the most favorable analysis.

**Diagnostics:** report requested, valid, invalid and error denominators separately. For a simulation rate \(k/R\), report uncertainty over the correct \(R\), not over only conveniently valid replicates unless explicitly labeled conditional.

**References:** [Fabijan et al., SRM research](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/); Holm (1979) DOI https://doi.org/10.2307/4615733; Benjamini and Hochberg (1995) DOI https://doi.org/10.1111/j.2517-6161.1995.tb02031.x; [project QA](../docs/quality_assurance.md).
