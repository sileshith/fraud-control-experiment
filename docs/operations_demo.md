# Local synthetic operations replay
Open `dashboard/index.html` in a browser from the repository. This is a static, offline prototype, not a deployed fraud control, detector, messaging system, scheduler or decision tool. The fixed experiment figures and 8,000-row counts are the committed interim synthetic snapshot; regenerate that report separately if inputs change. Exposure and maturity are assumed, not independently verified. Exploratory alert filters do not alter those figures or produce a confirmatory conclusion.
Four separate views show experiment health, scripted operations, mock verification and an audit trail. The eight prewritten test events exercise a score threshold, a missing field, a service error, a synthetic SRM threshold, a duplicate ID, a cooldown, and a below-threshold event. Alert severity and two-step cooldown are illustrative; acknowledgment, escalation and resolution are local review-state changes. Suspicion is not confirmed fraud. There is no live ingestion or customer identity.
TEST-001 is a fixed dummy identity. Review, mock request, response and transaction status are simulated locally. A response is only evidence relevant to policy, not proof of legitimacy. Requests expire by replay step, not wall clock. No tokens or codes are generated, no sensitive fields are collected, and no email/SMS is sent. Audit and state persist in browser localStorage; they are neither tamper-evident nor shared, can be lost when browser data is cleared, and are unsuitable for production. A separate browser profile gives a fresh replay.
## Observed manual smoke, 2026-12-26
In Chrome on macOS, opened the local file, switched all four views, replayed all eight events, observed duplicate and cooldown suppression, four alert categories and a below-threshold omission, acknowledged/escalated/resolved E01, and completed TEST-001 review → request → mock response → review-pending update. Audit showed these actions and survived a reload. This is manual evidence only: expiry/reissue, filters and error/recovery branches have not been systematically tested, and no automated browser tests or concurrency/security guarantees exist. A production system needs independent event reconciliation, reliable storage and authorization, real review workflows, monitoring, failure tests, runbooks and validated experiment gates.

The displayed counts are hard-coded to the interim snapshot; rebuilding the report does not update them automatically. Reconcile the dashboard before changing that snapshot.

## Boundary and filter follow-up (2026-12-26)
A manual isolated Chrome incognito replay found an off-by-one expiry boundary; the prototype now expires a requested mock at the second additional replay step, not one step later. With TEST-001 requested at step 1, it remained requested at step 2 and was expired at step 3. Reissuing at step 3 displayed expiry at step 5; a mock response then moved it to verified evidence and disabled the response button. After replay reached step 8, choosing Data quality showed only E03. These are manual observations, not automated browser, security, concurrency or end-to-end production tests. No real message, identity, credential or customer data was involved.

## Operational scope and remaining limitations

The dashboard is an offline synthetic replay. It is not a live
authentication, fraud classification or customer messaging service.
Comprehensive browser compatibility, accessibility, security,
concurrency and production audit-storage validation have not been
established. No operational ship decision or deployment is authorized.
