"""Build a synthetic-only interim walkthrough from committed project artifacts."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parents[1]
import subprocess, sys
subprocess.run([sys.executable, str(ROOT / 'scripts/plot_deck_validation.py')], check=True)
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
ORANGE = RGBColor(180, 76, 42)
INK = RGBColor(35, 48, 53)
BG = RGBColor(250, 247, 242)
MUTED = RGBColor(90, 105, 108)

def box(slide, x, y, w, h, text, size, color=INK, bold=False):
    sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(.03)
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = 'Aptos'
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return sh

def slide(title, body, note, figure=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = BG
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(.11))
    bar.fill.solid(); bar.fill.fore_color.rgb = ORANGE; bar.line.fill.background()
    box(s, .65, .38, 12, .65, title, 28, ORANGE, True)
    if figure:
        box(s, .72, 1.25, 3.45, 4.9, body, 19)
        s.shapes.add_picture(str(ROOT / figure), Inches(4.35), Inches(1.45), width=Inches(8.2))
    else:
        box(s, .85, 1.45, 11.55, 4.75, body, 23)
    box(s, .72, 6.96, 11.8, .28, f'SYNTHETIC • INTERIM • NO DEPLOYMENT DECISION    |    {len(prs.slides):02}', 10, MUTED)
    s.notes_slide.notes_text_frame.text = note
    return s
slide('Fraud-control experiment', 'Technical walkthrough\n\nInterim synthetic implementation\nDecision: BLOCKED pending validation', 'This is a synthetic demonstration, not a measured production result. The preregistration is frozen; no rollout recommendation is made.')
slide('The decision', 'Can additional verification reduce fraud loss without unacceptable customer or revenue harm?\n\nRandomization estimates the policy effect; guardrails constrain the tradeoff.', 'Fraud controls can create friction for legitimate customers. This project evaluates a policy, not the accuracy of a fraud classifier.')
slide('Data and assumptions', '8,000 synthetic enrolled customers\n\nObserved outcomes and validation-only paired truth are separate.\nEligibility and label maturity are assumed, not independently reconstructed.', 'The data are generated locally from a committed simulation configuration. This is not transaction-level event provenance or evidence of a deployed process.')
slide('Causal design', 'Eligible customer → randomized assignment → assigned policy\n\nAssignment may affect verification, completion and loss.\nAnalyze all enrolled customers by assignment: intention to treat.', 'The customer is the randomization and analysis unit. Post-treatment verification and completion are not used to redefine the ITT population.')
slide('Metrics and hypotheses', 'Primary: fraud loss per enrolled customer, treatment minus control\n\nG1: completion non-inferiority margin −2 percentage points\nG2: relative revenue non-inferiority margin −2%', 'Negative loss differences favor treatment. Guardrails have their own uncertainty and are not inferred from the primary endpoint alone. See the preregistration and addendum.')
slide('Power and assignment', '50/50 SHA-based customer allocation\n\nThe existing analytical power table is assumption-dependent, not empirical validation.\nThree planned looks use O’Brien–Fleming-type boundaries.', 'The analytical table assumes a baseline loss, coefficient of variation and reduction. Sequential operating characteristics and guardrail behavior require separate validation.')
slide('Experiment workflow', 'First eligible score band [90, 98)\n→ assign once at customer level\n→ 30-day exposure window\n→ 30-day label maturity\n→ QA before analysis', 'The current generator starts from an already eligible, mature aggregate row. It does not yet implement or reconcile the event pipeline shown here.')
slide('Integrity checks', 'Synthetic aggregate QA checks schema, assignment hash, SRM and pre-period balance.\n\nIt does not reconcile an independent roster or event history.', 'The snapshot has 3,997 treatment and 4,003 control customers. Aggregate QA passes, but decision_allowed remains false.', 'reports/figures/assignment.png')
slide('Primary results', 'Fixed-look intervals from the executed synthetic snapshot.\n\nThese are descriptive, not the preregistered sequential decision.', 'Welch and pooled-preperiod CUPED estimates are treatment minus control. Confidence intervals are fixed-look and unadjusted for sequential monitoring.', 'reports/figures/effects.png')
slide('Customer and revenue guardrails', 'Completion and relative revenue differences include fixed-look 95% intervals and NI margins.\n\nThey illustrate uncertainty, not deployment eligibility.', 'The displayed intervals are synthetic and not validated for the full sequential guardrail decision. Relative revenue uses a denominator from the control arm.', 'reports/figures/guardrails.png')
slide('Validation status', 'Fixed-look: 11 scenarios × 1,000; 0 estimator failures\nNull rejection: 4.4% Welch / 4.3% CUPED\nMDE rejection: 84.1% / 84.0%\nSequential: 3 SRM-invalid per scenario\nFull decision gate remains blocked', 'Synthetic fixed-look snapshot completed locally on 2026-12-26. Rates are Monte Carlo estimates under a simplified DGP; its CV differs from the frozen design assumption. The figure includes uncertainty. Six sequential rows were SRM-invalid; the original run remains incomplete and no invalid replicates were removed to claim validation. Full event, maturity and guardrail operating characteristics are not established. Sources: results/ and docs/validation_results_20261226.md.', 'figures/validation/deck_rejection.png')
slide('Architecture and automation', 'Synthetic generator → aggregate QA → descriptive analysis → notebook\nLocal tests and fresh-output smoke pipeline\nManual Airflow DAG test succeeded locally\nBatch only; no scheduler, server or low-latency authorization deployed', 'Airflow 2.10.5 was tested in an isolated local environment using an SQLite metadata database and airflow dags test. Output passed aggregate QA with decision_allowed=false. Missing configuration and output collision tests passed. No scheduler or production deployment was tested. See docs/airflow_batch_runbook.md.')
slide('Operations prototype', 'Four local views: experiment health, operations, verification and data/system health.\n\nEight scripted events demonstrate distinct alert types and local review states.', 'The browser prototype is offline and synthetic. Its snapshot counts are static. Browser localStorage is not an authorized, durable or tamper-evident production audit system.')
slide('Verification and alert workflow', 'Suspicious event → review → mock request → mock response → review-pending update\n\nAcknowledge, escalate, resolve; retain a local demo trail.\nSuspicion is not confirmed fraud.', 'Only TEST-001 is used. There is no email, SMS, token or sensitive input. A successful mock response is evidence relevant to policy, not proof of legitimacy.')
slide('Recommendation and conditions', 'Do not ship or declare a winner from this snapshot.\n\nComplete event-level reconciliation, maturity checks, sequential and guardrail validation, independent review, failure testing and operational acceptance.', 'The current blockers are substantive. A favorable-looking fixed-look interval cannot override failed or incomplete QA or validation.')
slide('References and reproducibility', 'Frozen preregistration and analysis addendum\nDeng et al. (2013), CUPED; Fabijan et al. (2019), SRM\nLin (2013), regression adjustment; Morris et al. (2019), simulation design\n\nSee docs/literature_review.md and reports/fraud_experiment_interim.html for links, scope and limitations.', 'Source URLs and verification scope are recorded in the literature review. Rebuild instructions and environment limitations are in README and docs/automation_and_verification.md.')
out = ROOT / 'presentations' / 'fraud_interim_walkthrough.pptx'
prs.save(out)
print('Saved', out, 'slides', len(prs.slides))
