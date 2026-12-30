# RFP compliance, bids, BAFOs, and procurement Q&A

Load this file only for formal external solicitations (RFPs, tenders, RFQs, subcontractor security responses, BAFO memos, bid/no-go decisions, or buyer clarification questions). Skip it for simple grant LOIs, freelance scoping replies, or standalone SOWs.

## 1. Requirements traceability matrix

Build the matrix before writing long prose so no mandatory clause is missed. Capture every `"shall"`, `"must"`, `"will"`, and scored criterion verbatim or faithfully condensed under its original ID.

| Req ID | Type | Requirement Summary | Status | Response Section | Proof / Evidence Needed |
| --- | --- | --- | --- | --- | --- |
| `REQ-01` | Mandatory | Exact buyer obligation | `Compliant` / `Partial` / `Exception` / `TBD` | Section heading or `TBD` | Artifact, reference, test, or owner sign-off |

Status definitions:
- `Compliant`: fully met today by confirmed capability or signed artifact stated in the brief.
- `Partial`: partially met (e.g., email support instead of phone, scheduled audit instead of completed report, pilot instead of full-scale requirement); explain the exact gap honestly.
- `Exception`: not met today and/or requesting modified terms; never disguise as `Compliant`.
- `TBD`: unconfirmed in the brief; requires internal verification before submission.

Pair the matrix with a concise **Go / Conditional-Go / No-Go note** whenever one or more mandatory clauses show `Exception`, `Partial`, or missing proof that could trigger automatic disqualification.

## 2. Buyer-weighted executive summary

Evaluators often score the summary in under two minutes against published rubric weights. Use this order (skip vendor founding history unless the buyer explicitly scores company longevity):

1. **Direct fit statement (1–2 sentences):** what the buyer needs, the proposed core approach, and the single clearest verified reason it fits.
2. **Rubric-mapped sections or bullets:** mirror the buyer's exact weight percentages or priority order (highest weight first), giving only verified facts and honest status on pending items (e.g., audit scheduled, references pending confirmation).
3. **Key assumptions, exceptions, or clarifications:** name material gaps briefly and neutrally so short-list reviewers trust the submission.
4. **Pricing basis (if applicable):** state what drives total cost without inventing figures.

### Invented example (short municipal RFP opening)

> Creekside Public Works weights routing accuracy (40%), crew onboarding (30%), data export (15%), and 3-year cost (15%). Our browser-based street-tree work-order tool maps tree inspections by ward using existing GPS pins, requires no field tablet install, and exports daily CSV logs. Onboarding covers `[TBD: session count and duration]` for `[TBD: crew size]`. Two mandatory items remain pending verification before award: `[TBD: accessibility conformance report]` and `[TBD: public-works reference contacts]`.

## 3. Bid / No-Bid triage

Separate facts into three clean buckets before recommending:

- **Hard disqualifiers (stop signs):** mandatory certification, bonding limit, residency/citizenship/on-site requirement, pre-award match, or budget ceiling far below rough delivery cost with no room to narrow scope.
- **Clarifiable ambiguities:** vague retention rules, missing API docs, conflicting dates, or unstated acceptance windows that a quick Q&A message can settle.
- **Real strengths:** verified relevant deployments, domain reuse, or buyer relationships.

Decision guide:
- **No-Bid:** stacked hard disqualifiers that cannot be cured inside the submission window, or a fixed ceiling well below rough cost. End with a polite, brief decline email preserving goodwill for future better-fit solicitations.
- **Conditional bid:** viable except for one or two waivable clauses or pricing/scope ambiguities; send targeted Q&A immediately and cap bid-writing hours until the answer lands.
- **Bid:** mandatory gates met or realistically curable before the deadline, with honest pricing margin.

Never invent travel costs, subcontractor rates, or win-probability percentages.

## 4. Procurement clarification Q&A

When the user asks only for buyer clarification questions, output **only** the numbered list — no executive summary, matrix, or cover letter.

For each question:
1. Cite the exact RFP section, clause, or cover-sheet label.
2. Quote or pinpoint the conflict/ambiguity neutrally (for example two different due dates, unclear license boundary for pre-existing IP, missing integration docs/volume/rate limits, missing review SLA).
3. State in one short clause how the answer affects scope, pricing, or compliance — or offer a neutral confirmable wording option.
4. Ask one answerable, **non-leading** question per item: never presuppose a favorable term (ask *whether* a rule applies rather than assuming it will), and preserve every listed deliverable/category noun from the cited clause when asking about scope boundaries.

## 5. Best-and-Final-Offer (BAFO) responses

When procurement requests a percentage cut without saying what drops:
- Never invent an approved internal discount or silently absorb margin loss.
- Never quietly downgrade security, support hours, or SLAs while keeping the original headline description.
- Keep internal approval status out of buyer-facing copy; present **3 concrete, domain-tailored lever buckets** with **per-lever `[TBD: approved $ / %]` placeholders** so procurement can choose apples-to-apples:
  1. **Commercial & term levers (no scope loss):** multi-year commitment, annual prepayment, or streamlined billing/onboarding cadence.
  2. **Explicit scope / SLA tier-down levers:** concrete operational trade-offs tailored to the contract (for example business-hours vs 24/7 coverage, ticket turnaround window, co-managed buyer-handled tasks, or capped change/report-request allowance) naming exactly what leaves baseline scope.
  3. **Phased ramp option:** deferring non-critical modules or sites to a later phase/year.
- Pair the options with a crisp **Protected baseline** (commitments unchanged across options) and **Commercial assumptions** (billing cadence, term length, onboarding/after-hours rules, volume assumptions). Keep the tone collaborative and procurement-ready, never apologetic or desperate.

## 6. Subcontractor, security, and representation integrity

In federal, healthcare, municipal, or prime-contractor bids, false statements (inflated uptime, fake certifications, misrepresented citizenship/subcontracting, invented past-performance contract values, or unverified causal ROI) carry disqualification, breach, and potential legal/debarment consequences.
- Distinguish **in-house staff** from **subcontractors/contractors** transparently, naming prime QA and accountability ownership.
- Distinguish **standard commercial infrastructure**, **planned compliance audit**, and **completed independent attestation/authorization** — never equate them.
- Distinguish **early pilot deployments** from **full-scale production references**.
- When refusing a requested false claim, put the 1–2-sentence risk explanation and internal unlock checklist **outside** the buyer-facing draft. Keep the substitute executive summary and compliance table cell text clean and drop-in ready with brief factual placeholders only (for example `[TBD: verified pilot logs]` or `[TBD: reference contacts]`) — never leak internal directives ("replace with...", "reorder sections", "Proof / Evidence Needed") or defensive references to rejected claims inside customer-facing cells.

## 7. Polite decline emails

When declining an invitation to bid, match the short email format requested (no scorecards or boilerplate). Include three things plainly: appreciation for the invitation, the real non-defensive reason (bonding cap, schedule capacity, geographic mismatch), and the specific type/timing of future work that *would* be a strong fit.
