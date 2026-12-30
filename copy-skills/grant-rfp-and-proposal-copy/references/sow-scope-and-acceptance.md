# Statements of work, scope boundaries, and acceptance

Load this file only when drafting, choosing a contract structure for, or auditing a client Statement of Work (SOW), fixed-fee vs Time-and-Materials (T&M) vs phased proposal, deliverable acceptance criteria, or change-control clause. Skip it for pure grant narratives, procurement Q&A lists, or short discovery-call reply emails.

## 1. Choosing the right commercial structure

Select the structure that fits requirements clarity — never promise a fixed fee over an unknown legacy system just to win approval:

| Structure | Best when | Main risk to name |
| --- | --- | --- |
| **Fixed-Fee Build** | Deliverables, inputs, page/feature counts, and integrations are documented and frozen. | Unseen legacy debt or buyer-side churn turns profit into disputes and change orders. |
| **T&M with Not-to-Exceed (NTE) Cap** | Exploratory work where effort shifts with discovery, and the buyer accepts time-based billing with an approval cap. | Open-ended budget anxiety if the buyer expects a fixed final outcome; requires regular burn checkpoints. |
| **Paid phased discovery + fixed-build option** | Requirements, legacy schemas, exception workflows, or multi-site variations are undocumented or unsettled. | Slight extra calendar step up front — mitigated by giving the buyer a clear walk-away exit gate owning Phase 1 artifacts. |

When recommending phased discovery, define the **Phase 1 acceptance deliverable** concretely: current-state schema/system map, reconciled workflow/edge-case rules, multi-site/variant inventory, prioritized risks, and a bounded fixed-fee quote + spec for Phase 2 — plus an explicit decision gate where the buyer can proceed, adjust scope, or stop while retaining the Phase 1 deliverables.

## 2. Four-bucket scope boundary

Every full SOW or project proposal separates responsibilities cleanly into four distinct sections so hidden work never slips in silently:

1. **In scope:** numbered, concrete deliverables with quantities/counts (or `[TBD: count]`), formats, environments, and named inclusions.
2. **Excluded / out of scope:** adjacent work clients commonly assume is free (for example content rewrites, historical archive/data migration, redesign beyond layout parity, third-party license fees, legacy hardware, ongoing maintenance after handoff, custom integrations not listed).
3. **Assumptions:** conditions the fee and schedule depend on (frozen content before build, working API docs/credentials, single consolidated client feedback voice, baseline browser/device targets, unchanged regulatory rules).
4. **Client obligations and dependencies:** what the buyer must supply and by when (domain/hosting/admin access, brand assets, approved copy, legacy exports, subject-matter reviewer availability, third-party sign-offs), plus the honest note that delayed client inputs shift the schedule day-for-day.

For common digital migration projects, verify explicit yes/no boundary decisions for URL redirects, form/inquiry routing, analytics/tag transfer, accessibility verification scope, content freeze date, staging review, and legacy system decommissioning.

## 3. Observable acceptance criteria and review SLA

Replace subjective adjectives ("modern", "seamless", "fast", "best-in-class", "production-ready") with checks both sides can verify objectively:

- **Artifact & format:** exact deliverable handed over (URL on staging, repository branch, shared doc, exported schema).
- **Verification check:** pass/fail condition tied to the agreed spec (e.g., all listed pages render without broken links, redirect map matches approved list, forms route to `[TBD: destination inbox]`, automated/manual check list completed).
- **Review window (SLA):** exact business days from delivery (`[TBD: N business days]`, e.g. 5 business days as a starting point) for consolidated written feedback from one designated approver.
- **Included revision rounds:** exact count tied to the agreed brief/spec (`[TBD: N rounds]`), distinguishing *defect fixes against agreed spec* from *new direction or extra features*.
- **Deemed acceptance / escalation:** plain wording stating what happens if feedback does not arrive inside the review window (treated as accepted so schedule stays on track, or schedule pauses pending written sign-off).

## 4. Written change-control wording

Include concise, non-adversarial change-order mechanics so scope shifts are handled cleanly instead of argued at invoicing:
- Trigger: any request outside `In Scope`, extra pages/items, new research, revised brief direction, missing client prerequisites that add rework, or additional revision rounds beyond the included cap.
- Process: provider documents scope, fee impact (`[TBD: fixed add-on or hourly rate]`), and schedule impact in a short written change order.
- Gate: **no out-of-scope work starts** until both parties sign/approve in writing.

## 5. Placeholders and legal boundary

- Mark every unconfirmed commercial fact cleanly (`[TBD: total fixed fee]`, `[TBD: start / launch date]`, `[TBD: scope count]`, `[TBD: domain/hosting owner]`, `[TBD: payment schedule]`, `[TBD: review SLA business days]`). Never invent dollar totals, calendar dates, hosting uptime guarantees, or warranties.
- Keep one plain reminder line on full SOW drafts that payment terms, IP ownership/licensing, liability caps, termination, and indemnity wording should be confirmed with qualified legal counsel or the company's master services agreement (MSA) before signing.

## 6. Already-solid small SOW clauses & warm discovery replies

- **Already-solid short clause:** if a 1-paragraph clause from a small fixed-scope SOW already names the deliverable/format, review SLA, deemed-acceptance rule, revision cap tied to the brief, and bilateral written change order, affirm it plainly and leave it almost untouched. Suggest at most 1–2 genuinely minor practical checks (for example confirming the client noticed deemed acceptance or checking how final invoice timing lines up) without inventing defects or expanding it into a full enterprise SOW.
- **Warm referral asking for a rough price with zero scope details:** write only a short, friendly reply proposing a brief scoping call (for example 20–30 minutes). Address `[Name]` and thank `[Referrer]` if introduced, name 2–3 key alignment points warmly (goals, flows/scope, timeline) without an intake form, lower scheduling friction with `[TBD: two time slots]` or `[scheduling link]`, and close with `[Your Name]` — never dump a formal SOW, change-order clauses, or invented ballpark prices.

### Invented example (observable deliverable acceptance line)

> **Deliverable 2 — Staging site migration:** One deployed staging build containing `[TBD: exact page count]` approved pages matching the content freeze. Accepted when (a) every listed URL renders at desktop and mobile breakpoints with zero broken internal links, (b) the contact form delivers a test submission to `[TBD: inbox]`, and (c) redirect rules in the approved CSV return HTTP `301` responses. Client has `[TBD: 5 business days]` from delivery to send one consolidated defect list; items outside the agreed brief route through Section 4 (Change Control).
