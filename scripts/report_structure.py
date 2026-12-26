"""Organize the interim report without changing its executed analyses."""

def structure(cells, markdown, code):
    if len(cells) != 20:
        raise ValueError("report cell layout changed; review structure mapping")
    c = cells
    for cell in c[2:]:
        if cell.cell_type == "markdown" and cell.source.startswith("## "):
            cell.source = "#" + cell.source
    c[0].source = '<a id="sec-1"></a>\n\n' + c[0].source
    titles = ["Project identity", "Contents", "Executive summary", "Introduction", "Focused literature review",
              "Problem and business question", "Hypotheses, estimand, metrics and rule", "Data provenance and generation",
              "Workflow and assignment", "Power and analysis plan", "Data and assignment checks", "Primary results",
              "Guardrails and tradeoffs", "Sensitivity and exploratory analyses", "Operational implementation",
              "Conclusions and recommendations", "Limitations and transfer", "References", "Appendices"]
    toc = '<a id="sec-2"></a>\n\n## 2. Contents\n\n' + '\n'.join(f'{i}. [{title}](#sec-{i})' for i, title in enumerate(titles, 1))
    def section(n, body):
        return markdown(f'<a id="sec-{n}"></a>\n\n## {n}. {titles[n-1]}\n\n{body}')
    result = [c[0], markdown(toc)]
    result += [section(3, "The decision is to gather more evidence, not ship. This local snapshot is synthetic and descriptive. The fixed-look validation is informative for the specified generator, but the sequential and event-level gates remain open; the uncertainty and limitations below prevent a deployment recommendation."), c[2]]
    result += [section(4, "A step-up verification policy may reduce exposed fraud while adding customer friction. The experiment compares policies, not classifiers: a predictive model's discrimination alone does not establish customer or financial impact. No observed customer outcome or operational benefit is reported here.")]
    result += [section(5, "The design uses customer-level randomization and intention-to-treat to preserve the assigned-policy contrast. Deng et al. motivate pre-experiment covariate adjustment; Fabijan et al. motivate investigating sample-ratio mismatch before interpreting outcomes. Lin describes regression adjustment, and Morris et al. frame simulation studies. Sources and scope are listed in section 18; none validates this implementation by itself.")]
    result += [section(6, "Among customers entering at the first eligible transaction, does the verification policy reduce 30-day matured fraud loss per enrolled customer without unacceptable completion or revenue deterioration? This is a tradeoff between security and legitimate-customer experience, not a claim that every flagged transaction is fraud.")]
    result += [section(7, "The primary contrast is treatment minus control mean matured loss per enrolled customer. The two-sided primary test requires a reduction for efficacy. Both prespecified non-inferiority guardrails must pass for ship; safety and sequential boundaries also apply. An invalid SRM blocks analysis. The frozen plan governs any future decision."), c[3]]
    result += [section(8, "The following run uses a seeded aggregate synthetic generator, not real customer records. The risk mixture, severity, treatment effect and friction parameters are assumptions, not calibrated evidence of a business effect. Validation-only potential outcomes are separated from observed analysis input."), c[5], c[6]]
    result += [section(9, "Assignment is stable by synthetic customer key, not transaction. The preregistered target includes every enrolled customer by assigned arm, including noncompliers. This aggregate demonstration starts with already-enrolled mature rows; it cannot verify real eligibility, exposure delivery or label timing."), c[4], code('_ = subprocess.run([sys.executable, "scripts/plot_causal_path.py"], check=True)\nfrom IPython.display import Image, display\ndisplay(Image(filename="reports/figures/causal_path.png"))'), markdown('**Conceptual pathway:** first eligible customer, random assignment, verification policy and completion/revenue or matured fraud loss. The dashed pre-period association is predictive, not necessarily causal.\n\nConceptual only, not an observed effect or exhaustive mechanism. Verification and completion are post-assignment; do not condition the ITT contrast on them.')]
    result += [section(10, "The frozen analytical table assumes 3.4% loss incidence, severity coefficient of variation 1.5, a 20% reduction, two-sided alpha 0.05 and 80% power. It gives about 37,121 per arm fixed-look and 37,604 per arm maximum under three looks. These are assumption-dependent approximations, not a stopping decision. Welch, customer bootstrap and pooled-preperiod CUPED are planned; bootstrap and the full sequential procedure remain unvalidated.")]
    result += [section(11, "The next display checks only the generated aggregate input. Passing is not evidence of complete event provenance, actual exposure or correct label maturity. The separate hand-calculated event fixture tests supplied-record logic but does not reconstruct this run."), c[7], c[8]]
    result += [section(12, "These fixed-look estimates and intervals are descriptive for a small synthetic demonstration. They are not a sequentially adjusted readout or evidence of an actual policy effect."), c[9], c[10]]
    result += [section(13, "Completion and revenue intervals illustrate possible tradeoffs against the frozen margins. They do not prove that the joint guardrail and safety procedure operates at the intended rates."), c[11], c[12]]
    result += [section(14, "The retained fixed-look simulation varies specified aspects of the generator. It is a sensitivity and method check under those assumptions, not a claim of heterogeneous treatment effects. Invalid sequential replicates remain visible rather than silently discarded."), c[13], c[14], c[15], c[16]]
    result += [section(15, "The offline browser prototype replays scripted synthetic events and a test-only verification lifecycle using local storage. The manual Airflow DAG runs a synthetic batch in an isolated local test. Neither authenticates customers, sends messages, classifies real fraud or implements production authorization. Runbooks and observed tests are in the repository.")]
    result += [section(16, "Gather more evidence. Preserve the frozen preregistration and inspect invalid runs; complete independent event reconciliation, label maturity, bootstrap and sequential/joint-guardrail validation before any real decision. A positive synthetic contrast is not permission to deploy.")]
    result += [section(17, "Results depend on the generator and execution environment. Event completeness, real session definitions, interference, delayed-label corrections and operational reliability are unresolved."), c[17]]
    result += [section(18, "The sources below support design choices, not this project's empirical validity."), c[18]]
    result += [section(19, "Rebuild from the repository root with `python scripts/build_report.py`; export with `python scripts/export_report_html.py`. The current snapshot used an existing local environment, not a verified clean installation. Figure data and the retained simulation snapshot permit inspection; detailed definitions and verification evidence are in `docs/`."), c[19]]
    return result
