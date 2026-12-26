# Appendix H. Interference and Marketplace Transfer

**Evidence status:** Conceptual transfer material only. No marketplace experiment, Chicago Taxi causal analysis or network experiment is part of this repository.

## H.1 Why customer-level SUTVA can fail

Let \(Y_i(z_i,z_{-i})\) be customer \(i\)'s outcome under both their assignment \(z_i\) and other customers' assignments \(z_{-i}\). **Interference** means the outcome depends on \(z_{-i}\). For a fraud policy, displaced fraud attempts, shared households, merchant congestion or manual-review capacity can make one customer's challenge affect another customer's experience. Standard individual-level \(Y_i(z_i)\) suppresses this dependence and may target the wrong causal contrast.

Possible designs:

| Design | Assignment unit | Strength | Failure mode |
|---|---|---|---|
| Individual customer randomized | Customer | Efficient if interference negligible | Shared merchant capacity or fraud displacement |
| Cluster randomized | Merchant, region, account group | Can contain some within-cluster spillovers | Cross-cluster spillovers; few clusters |
| Switchback | Region/time block | Alternates policies in time-dependent systems | Carryover, temporal shocks, too few independent blocks |

For equal-size independent clusters with within-cluster correlation \(\rho\), \(DE\approx 1+(m-1)\rho\). This shortcut is not a universal variance correction for switchbacks with serial dependence, unequal clusters or shared regional shocks.

## H.2 Worked marketplace example

Imagine 20 dispatch regions, each with 100 rides per day, where a policy changes driver assignment. If a driver repositioned from treated region A now serves control region B, the control potential outcome is treatment-dependent. Randomizing *rides* does not protect the contrast from that spillover. Randomizing regions may reduce but not eliminate it. A switchback alternating by region-time blocks may help with stable interference neighborhoods, but washout periods and temporal confounders must be justified.

For a fraud experiment, an analogous test is whether challenged transactions shift to untreated merchants or other customer accounts. The research question changes from a *direct* customer effect to a policy or saturation effect.

## H.3 Assumptions, diagnostics and non-use

- Map actual interaction channels before choosing assignment units.
- Measure spillover exposures and check carryover across time blocks.
- Report the number of independent clusters or time blocks, not simply transactions.
- Examine cross-unit migration, calendar cycles, outages and common shocks.
- Do not interpret a null within-cluster effect as proof the policy has no system-wide effect.

**Interview failure case:** “We randomized 100,000 rides, so our sample size is 100,000.” If assignments share a few regions and time periods, effective information may be much lower.

**When not to use:** switchback merely for aesthetic sophistication when customer assignment and negligible interference are defensible. A proposed transportation example does not belong in the frozen fraud trial dataset.

**References:** [frozen design, customer independence assumption](../docs/preregistration.md); [DoorDash switchback discussion in project literature review](../docs/literature_review.md); Hudgens and Halloran (2008), *Journal of the American Statistical Association*, DOI https://doi.org/10.1198/016214508000000292.
