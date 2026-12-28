**Assumption:** English-primary B2B software testing terminology for enterprise engineering, QA, and procurement audiences; Checkmate QA's existing documentation, billing, and UI conventions are not supplied beyond the fact sheet.

## 1. Architecture, Escalation Check, and Naming Decision

**Portfolio architecture:** **Branded house** (`Checkmate QA` + plain functional modifier). This feature runs inside the core Checkmate QA platform for the same engineering/QA buyer and trust base, so it stays descriptive rather than becoming an endorsed sub-brand or coined mark.

**Reusable rule for future additions:** Name core Checkmate QA features as plain 2–3 word literal noun phrases (`Checkmate QA — [Literal Function]` on invoices and external summaries; `[Literal Function]` alone inside UI, docs, CLI, and API). Reserve coined or suggestive proper names only for separate product lines with a distinct buyer, budget, or contract.

**Escalation ladder (why a full rename is warranted):**
1. *Keep as-is:* Fails — enterprise buyers actively misread "Ghost Runs" as flaky or broken phantom failures.
2. *Keep + add descriptor (`Ghost Runs — Scheduled Smoke Tests`):* Fails — leaves `Ghost` in invoices, sales conversations, `--ghost`, and `/v1/ghost-runs`, where the misreading starts.
3. *Endorsed sub-brand:* Fails — unnecessary overhead for a built-in workflow sharing the same platform and buyer.
4. *Full rename:* **Warranted.** The legacy name triggers active misinterpretation of product reliability. Switching costs — updating docs, scripts, billing descriptions, and guiding 420 active accounts through parallel support — are lower than carrying a misleading label, provided legacy identifiers and invoice labels remain active across the full 6-month contractual notice window.

**Recommended canonical name:** **Background Smoke Tests**
- **Short UI / tight-space label:** **Background Smoke** (do *not* shorten to `Smoke Tests` or `Background`, which over-broaden the scope to blocking PR checks or unrelated async jobs).
- **Why it wins:** Plainly signals out-of-band, non-blocking execution and exact test type (`smoke tests`) with no spooky or failure-adjacent wording, pairs cleanly with Checkmate QA's factual enterprise tone, and maps directly to concise technical identifiers (`--background-smoke`, `/v1/background-smoke-tests`).
- **Honest watch-out:** "Background" alone does not communicate *scheduled*. Documentation and onboarding copy should carry the one-line qualifier *"scheduled, non-blocking smoke tests in headless containers."*

### Quick comparison of naming angles

| Candidate | Angle | Assessment |
| --- | --- | --- |
| **Background Smoke Tests** *(recommended)* | Execution posture + test type | Clear to buyers and engineers; concise CLI/API stem (`background-smoke`); watch-out noted above. |
| **Scheduled Smoke Tests** *(runner-up)* | Trigger + test type | Very clear on cadence, though it does not convey non-blocking behavior; keep as the fallback if buyer testing shows "scheduled" is prioritized over "non-blocking." |
| **Non-Blocking Smoke Tests** | PR impact + test type | Accurate, but clunky in UI, invoices, and CLI flags; leads with a negation. |
| **Headless Smoke Tests** | Runtime environment | Technically accurate, but weak differentiator if other CI tests also run headless; hides the non-blocking property. |
| **Silent Smoke Tests / Shadow Runs** *(cut)* | Metaphor / quietness | `Silent` risks implying silent failures; `Shadow` is often confused with traffic mirroring or hidden defects. |

*(If internal stakeholders split between `Background Smoke Tests` and `Scheduled Smoke Tests`, avoid welding them into a hybrid like "Scheduled Background Smoke Runs." Test each phrasing briefly with a handful of target buyers — hear it once and ask what they expect it to do — before freezing the final choice.)*

---

## 2. Canonical Legacy-to-New Alias Table

| Surface | Legacy identifier / label | New canonical label / identifier | Transition handling | Removal condition |
| --- | --- | --- | --- | --- |
| **Canonical display name** | Ghost Runs | **Background Smoke Tests** *(short UI: `Background Smoke`)* | Dual-label existing-account surfaces as `Background Smoke Tests (formerly Ghost Runs)` | After 6-month notice window expires and sunset gate passes |
| **CLI flag** | `--ghost` | `--background-smoke` | Accept both; emit a non-breaking deprecation warning on `stderr` only (never alter `stdout` or structured output) | Full 6-month notice expired for notified accounts + usage verified |
| **REST endpoint** | `/v1/ghost-runs` | `/v1/background-smoke-tests` | Serve both in parallel on `/v1/` with identical behavior; add HTTP deprecation headers *if supported*, never alter JSON payloads | Full 6-month notice expired for notified accounts + traffic verified |
| **Documentation pages** | Pages referencing `Ghost Runs`, `--ghost`, `/v1/ghost-runs` | Updated pages titled `Background Smoke Tests` with new identifiers | Dual-label transition callouts on guides; keep legacy terms indexed in docs search; keep legacy doc URLs redirecting to updated pages | Remove transition callouts after sunset; keep doc URL redirects active beyond cleanup |
| **Billing invoice line item** | Ghost Runs *(legacy invoice label)* | `Checkmate QA — Background Smoke Tests` *(SKU / internal product ID unchanged)* | Render `Checkmate QA — Background Smoke Tests (formerly Ghost Runs)` on new invoices; leave already-issued historical invoices untouched | First billing cycle after the 6-month notice window expires |
| **Onboarding emails** | References to `Ghost Runs` | `Background Smoke Tests` (qualified as scheduled, non-blocking smoke tests in headless containers) | **New signups:** clean copy with zero `(formerly Ghost Runs)` reference. **Existing 420 accounts:** use the transition notice stream below | Effective at transition launch for new signups |

**Misuse boundary:** *Background Smoke Tests* covers **only** scheduled smoke tests executed silently in headless containers without blocking pull requests. It does not refer to blocking PR checks, full regression suites, ad-hoc manual runs, or flaky-test handling.

---

## 3. Phased Migration Plan (6-Month Contractual Notice Window)

All milestones below are relative to `[Notice Start]` (Month 0) so no unstated calendar dates or API version dates are introduced.

### Phase 1 — Decision & Canonical Alias Lock *(before Month 0)*
- Freeze the table above across engineering, docs, billing, sales, and support so no team ships a competing label.
- Confirm technical readiness items listed in Section 4 before starting the contractual clock.
- Prepare updated docs pages, parallel `--background-smoke` and `/v1/background-smoke-tests` handlers, updated new-signup onboarding emails, and the invoice display-label mapping (preserving internal SKU/product IDs).

### Phase 2 — Pre-Announcement & Notice Start *(Month 0)*
- Brief internal support, sales, and billing teams ahead of customer outreach using the canonical table and misuse boundary.
- Send the formal 6-month transition notice to all **420 active accounts**, **dual-addressing both technical contacts and billing/accounts-payable contacts** so CLI/API updates and invoice matching do not stall.
- Track message delivery and bounces per account so the start of each account's 6-month contractual notice period is defensible.
- Publish the legacy-to-new mapping table in documentation and switch new-signup onboarding emails to clean `Background Smoke Tests` copy.

### Phase 3 — Dual-Labeling & Parallel Support Window *(Months 0–6)*
- **Staged customer reminders:**
  1. **Month 0:** Initial transition notice (all 420 active accounts; technical + billing/AP contacts).
  2. **Month 3:** Midpoint reminder summarizing remaining transition time and highlighting accounts still using legacy identifiers (if account-level telemetry exists).
  3. **Month 5 (final pre-cutoff reminder):** Final reminder ahead of the end of Month 6 before legacy identifiers and invoice parentheticals retire.
- **Parallel identifiers:** Keep `--ghost` and `/v1/ghost-runs` functionally identical alongside `--background-smoke` and `/v1/background-smoke-tests`. Emit CLI deprecation notices on `stderr` only, and use non-breaking HTTP deprecation headers on `/v1/ghost-runs` if supported — never modify `stdout` or JSON response bodies.
- **Billing continuity:** Display `Checkmate QA — Background Smoke Tests (formerly Ghost Runs)` on invoices issued during the window; keep SKU/internal IDs unchanged and leave prior invoices untouched.
- **Documentation continuity:** Keep legacy terms searchable and existing doc URLs redirecting so bookmarks and searches for `Ghost Runs` land directly on `Background Smoke Tests`.

### Phase 4 — Sunset Gate & Cleanup *(after End of Month 6)*
Retire `--ghost`, `/v1/ghost-runs`, and `(formerly Ghost Runs)` parentheticals **only after every gate below clears**:
1. The full 6-month contractual notice window has elapsed based on tracked notice delivery (any account with a delayed or bounced notice is re-notified and cleared separately).
2. Verified usage checks confirm calls to `--ghost` and `/v1/ghost-runs` have dropped to an agreed floor — or remaining active callers have been contacted directly.
3. Billing line items switch to `Checkmate QA — Background Smoke Tests` on the first billing cycle after Month 6; documentation reconciles cleanly with no dangling references outside redirect/search metadata.
4. Keep legacy documentation URL redirects active beyond UI and identifier cleanup so old bookmarks continue to resolve.

---

## 4. Owners, Breakage Risks, and Pre-Launch Checks

| Role / Owner | Surface(s) owned | Primary breakage risk to guard against |
| --- | --- | --- |
| **Product / Leadership** | Canonical alias table, sunset gate sign-off | Label drift across teams or premature removal before all 420 accounts clear Month 6 |
| **Engineering** | `--ghost` → `--background-smoke`, `/v1/ghost-runs` → `/v1/background-smoke-tests` | Breaking customer CI scripts or API parsers via removed aliases or warnings injected into `stdout`/JSON |
| **Documentation** | Docs pages, search aliases, URL redirects | Broken external bookmarks or customers unable to find renamed guides by searching `Ghost Runs` |
| **Billing / Finance** | Invoice line item label, internal SKU continuity | Changing the SKU/product ID or altering historical invoices, stalling enterprise AP matching |
| **Customer Comms / Support** | Notices to 420 accounts, new-signup onboarding emails | Missing billing/AP contacts, unlogged email bounces, or leaking `(formerly Ghost Runs)` to brand-new signups |

**Unconfirmed capabilities to verify before Month 0** *(do not assume shipped)*:
- Per-account usage telemetry for `--ghost` and `/v1/ghost-runs` (needed to verify sunset readiness and target reminders).
- Support for non-breaking HTTP deprecation headers on `/v1/` endpoints.
- URL redirect rules and legacy-term search indexing in the documentation platform.
- Delivery/bounce logging for contractual notices sent to all 420 active accounts.
- Verified separation of technical *and* billing/AP contacts across all 420 account records.

---

## 5. Starter Customer Notice Draft *(placeholder-safe)*

> **Subject:** Upcoming name change in Checkmate QA: Ghost Runs → Background Smoke Tests
>
> Hello `[Customer Name / Team]`,
>
> On `[Notice Start Date]`, Checkmate QA is renaming **Ghost Runs** to **Background Smoke Tests** to describe the feature more accurately: scheduled smoke tests that run silently in headless containers without blocking pull requests.
>
> **What is not changing:**
> - Feature behavior, scheduling, headless execution, and non-blocking PR behavior remain identical.
> - Pricing, your billing SKU/internal product ID, existing test history, and previously issued invoices are unchanged.
>
> **6-month transition window (`[Notice Start Date]` through `[End of 6-Month Notice Window]`):**
> Both legacy and new identifiers remain active and functionally identical throughout this period:
> - **Display name:** Ghost Runs → **Background Smoke Tests** *(shown as `Background Smoke Tests (formerly Ghost Runs)` during the transition)*
> - **CLI flag:** `--ghost` → `--background-smoke`
> - **REST endpoint:** `/v1/ghost-runs` → `/v1/background-smoke-tests`
> - **Invoice line item:** `Checkmate QA — Background Smoke Tests (formerly Ghost Runs)` during the window; `Checkmate QA — Background Smoke Tests` on the first billing cycle after `[End of 6-Month Notice Window]`
>
> Please forward this note to both your engineering/QA owners (for CLI and API updates) and your billing/AP team (for invoice matching). We will send a midpoint reminder on `[Midpoint Reminder Date]` and a final reminder before `[End of 6-Month Notice Window]`.
>
> Full mapping and updated guides: `[Documentation Link]`
> Questions: `[Support Contact]`
>
> Thank you,
> The Checkmate QA Team
