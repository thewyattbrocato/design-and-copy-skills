## 1. Recommended Name & Identifier Mapping

**Recommended name: `Background Smoke Runs`**  
**Canonical one-line descriptor** (pair with the name on first mention in docs, onboarding emails, and invoices where space allows):  
> *Scheduled smoke tests that run silently in headless containers without blocking pull requests.*

**Why this wins:** "Ghost Runs" backfired because a spooky metaphor invites enterprise buyers to assume flaky, phantom, or dropped failures. `Background Smoke Runs` is literal, calm, and procurement-safe: it keeps `Runs` for structural continuity with the existing model, signals intentional out-of-band execution, and works naturally across UI, invoices, CLI flags, and REST paths—including ad-hoc CLI triggers where "scheduled" would read awkwardly.

| Surface | Legacy Identifier | Proposed Identifier | Notes |
| --- | --- | --- | --- |
| Product / UI / Docs / Emails | `Ghost Runs` | `Background Smoke Runs` | Include `(formerly Ghost Runs)` only during the 6-month transition window for findability. |
| CLI flag | `--ghost` | `--background-smoke` | Confirm no collision with existing CLI flags before finalizing. |
| REST endpoint | `/v1/ghost-runs` | `/v1/background-smoke-runs` | Proposed path; confirm namespace and versioning policy with Engineering (no API version date assumed). |
| Billing invoice line item | `Ghost Runs` | `Background Smoke Runs` | Use a dual label such as `Background Smoke Runs (formerly Ghost Runs)` during the transition window, subject to billing-system character limits and Finance/Legal review. |

---

## 2. Alternatives Evaluated & Names to Avoid

| Candidate | CLI / REST Fit | Buyer & Procurement Clarity | Trade-off |
| --- | --- | --- | --- |
| **`Background Smoke Runs`** *(Recommended)* | `--background-smoke` / `/v1/background-smoke-runs` | High — signals intentional, out-of-band smoke execution; removes flaky connotation. | Does not contain the words "scheduled" or "non-blocking" itself; solved by the canonical descriptor. |
| **`Non-Blocking Smoke Runs`** *(Runner-up #1)* | `--non-blocking-smoke` / `/v1/non-blocking-smoke-runs` | Very high — directly answers the PR-gating question. | Long CLI flag and endpoint slug; omits the scheduled/headless aspect. |
| **`Scheduled Smoke Tests`** *(Runner-up #2)* | `--scheduled-smoke` / `/v1/scheduled-smoke-tests` | High on invoices and sales pages — matches the fact sheet plainly. | Awkward for manual CLI runs and omits non-blocking behavior. |
| **`Advisory Smoke Runs`** | `--advisory-smoke` / `/v1/advisory-smoke-runs` | Moderate — clear to engineers familiar with advisory vs. blocking checks. | Less obvious to procurement/finance readers; can sound like static warnings rather than test runs. |

**Names to avoid:**
- **`Shadow Runs` / `Phantom Runs` / `Stealth Runs`:** Repeats the covert/broken-test connotation (`Shadow` also collides with shadow-traffic production mirroring).
- **`Silent Runs`:** Risks sounding like failures are hidden or swallowed.
- **`Headless Smoke Runs`:** Describes container mechanics rather than workflow behavior; normal CI runs may also be headless.
- **Chess metaphors (e.g., `Scout Runs`, `Pawn Runs`):** Forces enterprise buyers and procurement to translate brand jargon—the exact pattern that caused confusion here.

---

## 3. Surface-by-Surface Migration Plan

> **Important feasibility note:** No automated migration tools, codemods, or one-click converters are assumed in this plan. Every dual-support mechanism below is **proposed** and must be confirmed with Engineering, Docs, Finance, and Legal before issuing notice.

### CLI Flag (`--ghost` → `--background-smoke`)
- **During transition (proposed):** Accept both `--ghost` and `--background-smoke` with identical runtime behavior and exit codes.
- **Deprecation warning check:** Consider emitting a warning to `stderr` when `--ghost` is used **only after** Engineering confirms it will not break callers that parse `stderr` or treat warning output as CI failure.
- **Customer action:** Manual update of CI configs, scripts, Makefiles, and container commands using the documented before/after mapping.

### REST Endpoint (`/v1/ghost-runs` → `/v1/background-smoke-runs`)
- **During transition (proposed):** Serve `/v1/background-smoke-runs` alongside `/v1/ghost-runs` with identical request/response schemas, authentication, and rate limits. Avoid changing JSON payload field names unless separately versioned and noticed.
- **HTTP signaling (if supported):** Add standard deprecation headers (e.g., `Deprecation`) on `/v1/ghost-runs` once Engineering confirms client compatibility. Do **not** populate a `Sunset` date header until the formal notice date is issued and Legal/Engineering approve the exact end date.
- **Observability:** Log read-only call counts per account for `/v1/ghost-runs` vs. `/v1/background-smoke-runs` (if available) to guide outreach during the transition window.

### Documentation Pages
- **Inventory first:** Audit all doc pages, OpenAPI/API reference specs, CLI reference pages, tutorials, code blocks, screenshots, and alt text for `Ghost Runs`, `--ghost`, and `/v1/ghost-runs`.
- **Canonical update:** Move primary titles, headings, and examples to `Background Smoke Runs`, `--background-smoke`, and `/v1/background-smoke-runs`.
- **Findability:** Add redirects from legacy doc URLs (if supported by the docs platform), temporary `Renamed from Ghost Runs` callouts, and search synonyms for `Ghost Runs` so existing bookmarks and queries still land on the right page.
- **Migration reference page:** Publish one concise mapping page containing copy-pasteable before/after CLI and REST examples plus a clear statement of whether behavior/billing is unchanged *(confirm before publishing)*.

### Billing Invoice Line Item
- **Contract & PO review first:** Have Legal and Finance check whether existing order forms, MSAs, SKUs, or customer purchase orders explicitly reference `Ghost Runs`, since an unexpected label change can trigger accounts-payable holds or rejected invoices.
- **Transition label (proposed):** Display `Background Smoke Runs (formerly Ghost Runs)` on invoices throughout the 6-month window (exact format subject to billing-system character limits). Do not imply retroactive edits to past invoices.
- **Clarity for buyers:** Confirm with Product and Finance that this is a name-only change with unchanged pricing, packaging, and entitlements, and state that plainly on the notice and invoice memo if true.

### Onboarding Emails
- **Audit all sequences:** Review automated welcome emails, setup checklists, plain-text fallbacks, and links for hardcoded `Ghost Runs`, `--ghost`, or `/v1/ghost-runs` references.
- **Switch new signups:** Update onboarding emails to `Background Smoke Runs` plus the canonical descriptor at launch, linking directly to the new docs page. Add a short parenthetical `(formerly Ghost Runs)` only if new users might still encounter the legacy label on shared team scripts or invoices during rollout.

### 420 Active Accounts
- **Usage & contract audit:** Before sending notice, classify the 420 accounts by: (1) confirmed `--ghost` usage (if observable), (2) confirmed `/v1/ghost-runs` usage, (3) `Ghost Runs` invoice line item, (4) contract clauses governing notice delivery and naming, and (5) valid technical + billing contact addresses.
- **Formal notice delivery:** Satisfy the 6-month obligation through formal written notice to each account's contractually required contacts—not solely via changelog, blog post, or onboarding email.
- **Delivery tracking:** Log notice send date, delivery status, and bounces per account. **An account whose notice bounces or is delayed starts its own 6-month clock once validly delivered**, so track eligibility per account rather than assuming one global cutoff.
- **Support routing:** Route questions through existing account-management and support channels under each customer's existing contract terms (no new SLAs promised).

---

## 4. Phased Timeline (Relative to `T0` — Formal Notice Date)

Exact calendar dates are intentionally omitted until the notice date is set and Checkmate QA's API versioning policy is confirmed. **`T+6 months` is the earliest eligible deprecation date, not an automatic cutoff.**

| Phase | Window | Key Actions | Exit Gate |
| --- | --- | --- | --- |
| **0. Pre-Notice Readiness** | Before `T0` | Lock final name; verify CLI flag collision, API alias feasibility, billing line-item limits, and contract notice rules across all 420 accounts; ship `--background-smoke`, `/v1/background-smoke-runs`, doc redirects/mapping page, and updated onboarding templates; confirm dual-label invoice capability. | All replacement identifiers live in production and verified; contract review signed off by Legal & Finance; contact list audited. |
| **1. Notice Launch** | `T0` | Issue formal written notice to all 420 active accounts (technical + billing contacts per contract); resolve bounces immediately; publish Migration Mapping Reference and doc banners; flip onboarding emails to new name; apply dual invoice label on the first billing cycle on or after `T0` (per Finance/Legal). | Delivery logged per account; individual notice dates recorded for any delayed deliveries. |
| **2. Active Transition** | `T0` to `T+6 months` | Run periodic telemetry audits (suggested checkpoints: `T+2`, `T+4`, and `T+5` months) to identify accounts still calling legacy CLI/REST identifiers; send targeted reminders with the mapping doc to remaining users and billing contacts. | Updated list of remaining legacy callers and unacknowledged/bounced notices. |
| **3. Go / No-Go Gate** | `T+5` to `T+6 months` | Verify every affected account has completed the full 6-month window from its verified notice date; review remaining `--ghost` and `/v1/ghost-runs` traffic and any open customer exceptions with Legal, Finance, Engineering, and Account Management. | **Go:** zero contractual holds and remaining outliers explicitly resolved/approved. **Hold:** extend dual support for affected surfaces/accounts rather than risking breach or surprise breaks. |
| **4. Deprecation & Cleanup** | At or after `T+6 months` *(date TBD after Go decision & API policy check)* | Retire legacy invoice label (leaving `Background Smoke Runs`); deprecate/remove `--ghost` and `/v1/ghost-runs` per confirmed versioning policy (preferring clear error messages pointing to replacements over silent failures); remove temporary `"formerly Ghost Runs"` banners from primary docs/UI while keeping URL redirects/glossary mapping as long as helpful. | Zero dead doc links; invoice renders cleanly; legacy identifiers behave as announced. |

---

## 5. Draft Customer Notice Template (Fact-Only Skeleton)

Adapt with Legal, Finance, and Product before sending. Bracketed fields must be filled with verified facts—do not ship placeholders.

> **Subject:** Notice of feature rename: Ghost Runs is becoming Background Smoke Runs  
> **Notice date:** `[Notice Date — T0]`  
> **Earliest legacy deprecation date:** `[Earliest Date — 6 months from Notice Date, aligned to contract/API versioning policy]`
>
> We are renaming **Ghost Runs** to **Background Smoke Runs** to more accurately describe what the feature does: scheduled smoke tests that run silently in headless containers without blocking pull requests. `[Confirm and insert whether feature behavior, limits, and pricing remain unchanged.]`
>
> **What is changing**
> - Product / documentation name: `Ghost Runs` → `Background Smoke Runs`
> - CLI flag: `--ghost` → `--background-smoke`
> - REST endpoint: `/v1/ghost-runs` → `/v1/background-smoke-runs`
> - Billing invoice line item: `Ghost Runs` → `Background Smoke Runs` *(shown as `[exact transition label]` during the transition window)*
>
> **Transition window & action needed**  
> Per your transition notice window, legacy identifiers and invoice labels will remain active for at least 6 months from `[Notice Date]` (`[Earliest Deprecation Date]`). During this window, please:
> 1. Update CI scripts or automation referencing `--ghost` to `--background-smoke`.
> 2. Update API integrations calling `/v1/ghost-runs` to `/v1/background-smoke-runs`.
> 3. Share the updated invoice label with your accounts-payable or procurement team if needed for PO matching.
>
> Reference mapping and before/after examples: `[Migration Docs URL]`  
> Questions: contact `[existing account/support channel per your contract]`.

---

## 6. Ownership Matrix

| Function | Responsibilities |
| --- | --- |
| **Product** | Finalize name and descriptor; confirm behavior/scope parity; own Go/No-Go decision with stakeholders. |
| **Engineering (CLI & API)** | Verify flag/route collisions; implement dual flag and parallel endpoint parity (if feasible); confirm warning/header safety; track legacy usage telemetry. |
| **Documentation / Content** | Inventory all references (including OpenAPI specs, code blocks, images); publish canonical docs, redirects, search synonyms, and Migration Mapping Reference. |
| **Finance / Billing** | Confirm whether SKUs/pricing are unchanged; configure dual invoice label within system limits; monitor AP/PO rejections after rollout. |
| **Legal** | Verify 6-month notice triggers, delivery rules, and any contract/order-form wording referencing `Ghost Runs`; approve notice text and per-account deprecation eligibility. |
| **Lifecycle / Marketing** | Update all onboarding email templates, plain-text fallbacks, and links; avoid sending legacy terms to new accounts after `T0`. |
| **Account Management / Support** | Audit contacts for all 420 accounts; deliver and log formal notices; resolve bounces; handle targeted outreach to remaining legacy callers via existing channels. |

---

## 7. Key Risks & Mitigations

| Risk | Mitigation |
| --- | --- |
| **AP/procurement rejects renamed invoices** | Coordinate dual labeling (`Background Smoke Runs (formerly Ghost Runs)`) with Finance/Legal and notify billing contacts alongside technical contacts at `T0`. |
| **Bounced or misdirected notices weaken the 6-month clock** | Track notice delivery status per account; resend and re-anchor `T0` individually for any delayed account before considering deprecation. |
| **Deprecation warnings break strict CI logs** | Verify with Engineering before printing warnings to `stderr` for `--ghost`; document behavior explicitly in the mapping page. |
| **Hidden legacy references in docs, SDKs, or customer CI** | Run a full repo/content grep prior to `T0`; rely on URL redirects, search synonyms, and read-only endpoint telemetry before the Go/No-Go gate. |
| **Buyers mistake the rename for a new paid add-on or breaking change** | Confirm name-only status with Product/Finance and lead the notice, invoice memo, and doc banner with that clarification if accurate. |
| **Unconfirmed API versioning rules conflict with `T+6 months`** | Treat `T+6 months` strictly as the *earliest contractually eligible* date; align actual removal of `/v1/ghost-runs` with Engineering's API versioning policy. |

---

## 8. Open Decisions to Confirm Before `T0`

- [ ] Final sign-off on **`Background Smoke Runs`** (vs. `Non-Blocking Smoke Runs` or `Scheduled Smoke Tests`).
- [ ] Confirmation of whether feature behavior, API JSON schemas, SKUs, and pricing are strictly unchanged.
- [ ] Confirmation from Engineering that `--background-smoke` has no flag collisions, dual-flag/parallel-route support is feasible, and whether `stderr` warnings or HTTP deprecation headers are safe to emit.
- [ ] API versioning policy check: confirm whether `/v1/background-smoke-runs` can ship alongside `/v1/ghost-runs` or must wait for a scheduled API version (do not commit to a date until verified).
- [ ] Billing-system character limit check for the dual invoice line-item label.
- [ ] Legal review of all 420 active accounts' contracts for notice-delivery method (email vs. formal notice address), start-of-clock rules (sent vs. received vs. billing cycle), and explicit mentions of `Ghost Runs`.
- [ ] Baseline audit of how many of the 420 accounts actively invoke `--ghost`, `/v1/ghost-runs`, or appear on `Ghost Runs` invoice lines, plus verified delivery contacts for every account.
