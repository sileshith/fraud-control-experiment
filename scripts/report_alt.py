"""Descriptions for the six figures in the interim HTML export."""

DESCRIPTIONS = [
    "Conceptual pathway: eligibility and random assignment lead to a verification policy, then completion and revenue or matured loss. A dashed pre-period association with loss is predictive, not necessarily causal.",
    "Synthetic control and treatment customer counts compared with the expected 50:50 split. Exact counts and the SRM check appear nearby.",
    "Synthetic treatment-minus-control loss per customer: Welch and CUPED estimates with fixed-look 95 percent intervals and a zero reference. Negative favors treatment; this is descriptive, not sequential.",
    "Two synthetic guardrail panels show completion difference in percentage points and relative revenue change, with fixed-look 95 percent intervals against non-inferiority margins. These are not a deployment decision.",
    "Three panels summarize fixed-look synthetic simulation bias, interval coverage and rejection rates across scenarios. The retained table contains Monte Carlo uncertainty; this is not the sequential gate.",
    "Grouped bars compare the incomplete original sequential surrogate in blue with the corrected synthetic stopping follow-up in green for A/A boundary crossing, MDE crossing, and MDE ship rates. Error bars show exact 95 percent Monte Carlo intervals. The table below gives the rates and denominator caveats.",
]
