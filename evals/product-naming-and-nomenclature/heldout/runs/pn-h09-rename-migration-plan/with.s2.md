**Decision:** Execute a full feature rename from **Ghost Runs** to **Scheduled Smoke Tests** (short UI label: *Scheduled Smoke*; CLI: `--scheduled-smoke`; REST: `/v1/scheduled-smoke-tests`), rolled out across a **6-month dual-labeling and parallel-support transition window** for all **420 active accounts**.

*(Brief assumption: Checkmate QA does not already sell a separate PR-blocking "scheduled smoke test" feature; verify before locking, as noted below.)*

---

## 1. Architecture & Reusable Naming Rule

- **Portfolio structure:** **Branded house (monolithic).** Ghost Runs sits inside Checkmate QA, serves the same enterprise QA buyer, shares the same CLI/API surface, and relies on Checkmate QA’s existing trust bar.
- **External vs. internal form:** Use **Checkmate QA Scheduled Smoke Tests** in invoices, announcements, and sales contexts where the parent brand must anchor it; use **Scheduled Smoke Tests** inside docs, emails, and product surfaces.
- **Reusable rule for future additions:** Name workflow features with literal 2–3 word functional noun phrases matching the customer’s job (`[Condition/Cadence] + [Test/Run Type]`), with no metaphors, chess puns, or coined branding. Escalate to an endorsed sub-brand or standalone mark only when at least two separation checks hold (distinct primary buyer, separate budget/contract, incompatible risk profile, or standalone divestiture path).

---

## 2. Why a Full Rename Is Warranted (Escalation Ladder)

| Rung | Option | Verdict |
| --- | --- | --- |
| 1. Keep unchanged | Retain *Ghost Runs* | **Fails.** Enterprise buyers actively misread "ghost" as flaky or broken phantom test failures. |
| 2. Add a plain descriptor | *Ghost Runs — non-blocking scheduled smoke tests* | **Insufficient.** Invoices, CLI flags (`--ghost`), and REST paths (`/v1/ghost-runs`) frequently appear without an accompanying descriptor, keeping the misleading term visible. |
| 3. Endorsed sub-brand | New submark *by Checkmate QA* | **Unnecessary.** Same buyer and core workflow; a second brand name adds maintenance overhead without fixing clarity. |
| 4. Full feature rename | **Scheduled Smoke Tests** | **Warranted.** Active buyer misinterpretation outweighs switching cost, provided the 6-month notice obligation and parallel-support safeguards are honored. |

**Switching costs managed by this plan:** disruption to CI scripts calling `--ghost` or `/v1/ghost-runs`, AP invoice-matching delays, customer confusion and support load across 420 active accounts, broken documentation bookmarks/search habits, and internal team drift between old and new terms.

---

## 3. Name Selection & Screening

Screening is kept proportional to plain literal feature descriptors under a parent brand (buyer clarity, scope accuracy, parent-brand tone fit, and CLI/API parallelism).

| Candidate | Status | Assessment & honest watch-out |
| --- | --- | --- |
| **Scheduled Smoke Tests** | **Recommended** | Directly reflects the fact sheet’s core definition, reads cleanly on enterprise invoices and calls, avoids chess-pun clutter beside *Checkmate QA*, and pairs naturally with `--scheduled-smoke` (matching the existing short-CLI / full-REST pattern of `--ghost` and `/v1/ghost-runs`). **Watch-out:** Does not name "non-blocking" or "headless" directly in the title; pair with a short descriptor in docs/onboarding, and confirm no PR-blocking scheduled smoke test exists. |
| **Non-Blocking Smoke Tests** | Runner-up | Immediately answers the PR-gate question for engineering buyers. **Watch-out:** Hyphenated, clunkier to read aloud and on invoices, and leads with a negative (*non-*). Use instead only if Checkmate QA also sells *blocking* scheduled smoke tests and buyers need both distinguished by name. |
| **Background Smoke Tests** | Runner-up | Signals quiet execution without interrupting PRs. **Watch-out:** Omits the scheduled cadence and reads vaguer to finance/AP reviewers on an invoice line item. |
| *Silent / Shadow / Phantom Runs* | Cut | *Shadow* can imply shadow IT or dark-traffic security risk; *Silent* risks suggesting suppressed alerts or swallowed failures; *Phantom* repeats the exact defect of *Ghost Runs*. |

If stakeholders split between **Scheduled Smoke Tests** and a runner-up, avoid welding words into a hybrid (e.g., *Background Scheduled Non-Blocking Smoke Tests*). Share the single finalist with a small sample of target enterprise buyers and confirm they restate what it does after hearing it once.

---

## 4. Canonical Legacy-to-New Alias Map

Freeze one table across engineering, docs, billing, sales, and support so no surface ships a conflicting variant. Only surfaces listed in the brief are included.

| Surface | Legacy identifier / label | New canonical label / identifier | Transition handling (6-month window) | Removal condition |
| --- | --- | --- | --- | --- |
| **Canonical display name** | Ghost Runs | **Scheduled Smoke Tests** *(short UI: Scheduled Smoke)* | Dual-label as `Scheduled Smoke Tests (formerly Ghost Runs)` on existing-account touchpoints; clean copy for new signups | End of 6-month window |
| **CLI flag** | `--ghost` | `--scheduled-smoke` | Both accepted in parallel; emit non-breaking deprecation warning on `stderr` only (never `stdout`) | 6-month notice expired + legacy usage verified |
| **REST endpoint** | `/v1/ghost-runs` | `/v1/scheduled-smoke-tests` | Both served in parallel; add non-breaking HTTP deprecation header *if supported* without changing JSON payloads | 6-month notice expired + client check cleared |
| **Documentation pages** | Ghost Runs docs | Scheduled Smoke Tests docs | Update titles and copy with `(formerly Ghost Runs)` note; index *Ghost Runs* in doc search metadata; add permanent redirects if URL slugs change | Drop parenthetical after window; keep search alias and redirects active |
| **Billing invoice line item** | Legacy *Ghost Runs* invoice label | `Checkmate QA — Scheduled Smoke Tests` *(internal SKU / product ID unchanged)* | Show `Scheduled Smoke Tests (formerly Ghost Runs)` on new invoices issued during the window; leave historical issued invoices untouched | First billing cycle after the 6-month window expires |
| **Onboarding emails — new signups** | References to *Ghost Runs* | **Scheduled Smoke Tests** *(no parenthetical)* | Clean replacement immediately; omit legacy name so new users never encounter *Ghost Runs* | N/A (immediate clean swap) |
| **Account / transition emails — 420 active accounts** | References to *Ghost Runs* | **Scheduled Smoke Tests (formerly Ghost Runs)** | Dual-label across Month 0 launch notice, Month 3 midpoint reminder, and Month 5 final reminder; track delivery and bounces per account | After Month 6 sunset completes |

**Misuse boundary:** *Scheduled Smoke Tests* does **not** cover pull-request-blocking CI gates, manual/on-demand smoke runs, or flaky/broken test failure reports.

---

## 5. Phased Migration Plan (6-Month Contractual Notice Window)

All milestones are stated relative to notice start (`Month 0`) so no unstated API version dates, calendar dates, SLAs, or migration tools are assumed.

### Phase 0 — Decision & Alias Lock *(Pre-announcement)*
- Lock **Scheduled Smoke Tests**, short UI label *Scheduled Smoke*, `--scheduled-smoke`, `/v1/scheduled-smoke-tests`, and the invoice wording above.
- Complete the pre-kickoff checks in Section 7 (especially billing SKU decoupling, redirect/search support, CLI/API deprecation capability, and contact completeness).
- Brief sales, support, engineering, docs, and billing teams with the frozen alias table so every customer-facing answer matches.

### Phase 1 — Launch Notice & Stakeholder Briefing *(Month 0)*
- Send the formal transition notice (starter draft in Section 8) to all **420 active accounts**, **dual-addressed to both technical contacts (CLI/API) and billing/AP contacts (invoice line item)** so invoice matching and CI scripts are both covered.
- Log send status, delivery confirmations, and bounces per account so each account’s 6-month contractual notice clock is defensible. Follow up on bounced contacts through verified account channels before treating that account’s clock as started.
- Ship parallel support for `--scheduled-smoke` and `/v1/scheduled-smoke-tests` alongside legacy identifiers before starting the countdown, and switch **new-signup onboarding emails** cleanly to *Scheduled Smoke Tests* (no legacy parenthetical).

### Phase 2 — Dual-Labeling & Parallel Support Window *(Months 0–6)*
- **Initial notice (Month 0):** Announce the rename, confirm nothing changed in behavior or pricing, and link to the alias table.
- **Technical behavior:** Keep `--ghost` and `/v1/ghost-runs` fully functional. Emit CLI deprecation warnings only on `stderr` so piped/JSON CI output stays intact. If supported by the API layer, emit non-breaking HTTP deprecation headers on `/v1/ghost-runs` without altering response payloads.
- **Billing continuity:** Keep the internal SKU / product ID identical, dual-label newly issued invoices during the window, and never rewrite past issued invoices.
- **Docs continuity:** Keep *Ghost Runs* searchable in docs so queries land directly on *Scheduled Smoke Tests* pages, and preserve redirects if URL paths change.
- **Midpoint reminder (Month 3):** Re-send concise dual-addressed reminder summarizing the mapping table and noting remaining transition time.
- **Final pre-cutoff reminder (Month 5):** Send final dual-addressed notice ahead of the end of Month 6 covering `--ghost`, `/v1/ghost-runs`, and invoice-label parenthetical removal.

### Phase 3 — Sunset Gate & Cleanup *(After Month 6)*
Do **not** retire `--ghost`, `/v1/ghost-runs`, or `(formerly Ghost Runs)` invoice wording purely because time passed. Gate removal on all three checks:
1. **Contractual window satisfied:** The full 6-month notice window has elapsed for all notified active accounts (tracked per confirmed delivery).
2. **Legacy usage cleared:** Usage checks confirm `--ghost` and `/v1/ghost-runs` traffic has reached an agreed floor, or remaining accounts still invoking legacy identifiers have been contacted directly.
3. **Docs and billing reconciled:** Search aliases, URL redirects (if applicable), and billing templates match cleanly.

Once gated checks pass: remove `(formerly Ghost Runs)` from docs and subsequent invoices, retire legacy CLI/API identifiers per engineering release rules, and leave doc redirects/search aliases in place so old bookmarks and searches continue resolving.

---

## 6. Owners & Surface Risks

| Owner role | Surfaces owned | Primary breakage risk to guard against |
| --- | --- | --- |
| **Engineering (CLI & API)** | `--ghost` / `--scheduled-smoke`, `/v1/ghost-runs` / `/v1/scheduled-smoke-tests` | Breaking customer CI parsers by printing warnings to `stdout`, altering JSON payloads, or removing aliases before Month 6 ends |
| **Documentation** | Docs pages, search metadata, URL redirects | Dead bookmarks and failed searches from customers looking up *Ghost Runs* |
| **Billing / Finance** | Invoice line item, SKU mapping | Changing internal SKU/product ID, altering historical invoices, or stalling enterprise AP matching |
| **Customer Comms / Account Mgmt** | 420-account notices, reminders, new-signup emails, bounce log | Omitting billing/AP contacts, unlogged bounces leaving notice clocks undefensible, or leaking *(formerly Ghost Runs)* into brand-new signup emails |
| **Product / Legal review** | Contract alignment, canonical lock | Overlooking account-specific contract wording tied to *Ghost Runs* or sibling feature overlap |

---

## 7. Unverified Items to Confirm Before Kickoff

- **CLI telemetry:** Whether Checkmate QA currently records `--ghost` flag invocations across customer environments (needed for the Phase 3 sunset gate).
- **API logging & headers:** Whether API logs capture per-account `/v1/ghost-runs` usage and whether the gateway supports non-breaking HTTP deprecation headers.
- **Docs redirects & search aliases:** Whether the documentation platform supports permanent redirects (301/308) for renamed URL slugs and legacy-term search indexing.
- **Billing label vs. SKU decoupling:** Whether the billing system lets you change the invoice display line while keeping the internal SKU/product ID fixed and leaving historical invoices untouched.
- **Sibling feature scope:** Whether Checkmate QA offers any PR-blocking *scheduled* smoke tests that would collide with *Scheduled Smoke Tests*.
- **Contract terms & contact coverage:** Whether any individual contracts reference *Ghost Runs* verbatim (beyond the 6-month notice obligation), and whether all 420 active accounts have both technical and billing/AP contacts on file.

---

## 8. Starter Customer Notice Draft *(Placeholder-Safe)*

> **Subject:** Checkmate QA name update: Ghost Runs is becoming Scheduled Smoke Tests
>
> **To:** `[Technical Contact]` and `[Billing / Accounts Payable Contact]`
>
> Starting `[Notice Start Date]`, **Ghost Runs** in Checkmate QA is being renamed to **Scheduled Smoke Tests**. Enterprise teams often mistook the old name for flaky or phantom test failures, so we are moving to a plain label that reflects what the feature does: scheduled smoke tests that run silently in headless containers without blocking pull requests.
>
> **What is not changing:** Functionality, scheduled headless execution, non-blocking pull-request behavior, pricing, billing SKU/product ID, and historical invoices all remain unchanged.
>
> **What changes over the 6-month transition window (`[Notice Start Date]` to `[Window End Date]`):**
> - **CLI flag:** `--ghost` → `--scheduled-smoke` *(both accepted during the transition)*
> - **REST endpoint:** `/v1/ghost-runs` → `/v1/scheduled-smoke-tests` *(both active during the transition)*
> - **Billing invoice line item:** `Ghost Runs` → `Checkmate QA — Scheduled Smoke Tests` *(invoices issued during the window will read `Scheduled Smoke Tests (formerly Ghost Runs)`; previously issued invoices are unchanged)*
> - **Documentation:** Updated pages and mapping details are available at `[Documentation URL]`.
>
> **Action needed:** Technical teams should update scripts and CI calls from `--ghost` and `/v1/ghost-runs` to `--scheduled-smoke` and `/v1/scheduled-smoke-tests` before `[Window End Date]`. Billing/AP teams should note the updated invoice label for upcoming billing cycles (no SKU change is required).
>
> Questions: reply to `[Support / Account Contact]`.
>
> — `[Sender Name / Team]`, Checkmate QA
