## 1. Recommended Rename

**Canonical name:** **Scheduled Smoke Runs**
**One-line definition (for docs, UI, and emails):** *Non-blocking smoke tests that run on a schedule in headless containers.*

Use this single name across product copy, docs, API/CLI naming, emails, and invoices so buyers do not see conflicting labels for the same feature.

### Why this name works
- **Eliminates the "broken/flaky" misread:** Removes the word *Ghost*, which enterprise buyers read as phantom failures, dropped tests, or unreliable CI.
- **Plain to non-technical buyers:** Finance, procurement, and legal teams reviewing an invoice or order form understand "Scheduled Smoke Runs" immediately without reading QA documentation.
- **Matches REST resource semantics:** Each execution returned by the endpoint is a *run*, preserving continuity with the legacy *Runs* noun.
- **Leaves non-blocking behavior clear without overloading the name:** The 1-line subtitle carries "non-blocking" and "headless containers," avoiding jargon collisions in the short name itself.

### Shortlist comparison

| Candidate | CLI flag | REST endpoint | Invoice line item | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Scheduled Smoke Runs** *(Recommended)* | `--scheduled-smoke` | `/v1/scheduled-smoke-runs` | `Scheduled Smoke Runs` | Clearest across engineering, QA buyers, and procurement; no misleading connotations. |
| **Advisory Smoke Runs** | `--advisory` | `/v1/advisory-runs` | `Advisory Smoke Runs` | Clearly signals "non-blocking," but *advisory* can read as consulting/services on a finance invoice and drops the *scheduled* cue. |
| **Background Smoke Runs** | `--background` | `/v1/background-runs` | `Background Smoke Runs` | Intuitive for "doesn't block PRs," but risks confusion with generic async/background jobs and may collide with existing CLI flags. |

### Names to avoid
- **Phantom / Shadow / Stealth Runs:** Keep the sneaky, opaque, or unreliable connotation—*Shadow* also implies production traffic mirroring or shadow IT.
- **Silent Runs:** Sounds like swallowed errors or suppressed logs rather than intentional checks.
- **Headless Runs:** In QA, *headless* typically refers to headless browser mode (no GUI), which narrows and misstates the feature.
- **Background Checks:** Collides with HR/employment screening.

---

## 2. Surface-by-Surface Rename Mapping

| Affected surface | Legacy value | Transition state (full 6-month window) | Target post-transition state |
| :--- | :--- | :--- | :--- |
| **CLI flag** | `--ghost` | Accept both `--ghost` and `--scheduled-smoke` with identical behavior. | Confirm CLI removal/sunset plan after the 6-month notice window closes; avoid silent behavior changes. |
| **REST endpoint** | `/v1/ghost-runs` | Expose `/v1/scheduled-smoke-runs` as an alias routed to the same handler as `/v1/ghost-runs` (verify whether nested routes or response keys also contain `ghost`). | Keep `/v1/ghost-runs` live throughout the 6-month window; deprecate/retire only after the notice window expires and accounts are ready. |
| **Documentation pages** | Titles, URLs, nav items, and examples saying "Ghost Runs" | Update primary docs to **Scheduled Smoke Runs** with a *"Formerly Ghost Runs"* note and preserve legacy URL redirects so existing bookmarks keep resolving. | Retain search/redirect mapping as needed; remove transitional phrasing from main body copy once deprecation completes. |
| **Billing invoice line item** | Legacy `Ghost Runs` label | Dual-label: `Scheduled Smoke Runs (formerly Ghost Runs)` (match existing product-prefix convention if invoices use one). | `Scheduled Smoke Runs` |
| **Onboarding emails** | References to "Ghost Runs" | Update templates to **Scheduled Smoke Runs**; during the transition window, include `formerly Ghost Runs` on first mention so emails match existing invoices and docs. | **Scheduled Smoke Runs** only. |
| **420 active accounts** | Accounts under legacy naming/contract terms | Send formal written transition notice to **all 420 active accounts** (not only heavy users), plus targeted follow-ups if internal logs can identify accounts still using `--ghost` or `/v1/ghost-runs`. | Verify remaining legacy usage (if telemetry exists) before disabling legacy identifiers or dropping the invoice parenthetical. |

> **Adjacent surfaces to audit (verify whether they exist—do not assume):** UI labels, SDKs, webhook event names, CI/CD template examples, JSON payload fields, contract order forms/SOWs, and sales collateral.

---

## 3. Six-Month Transition & Migration Plan

The contractual clock begins when **written transition notice is delivered** to the 420 active accounts—not when code or docs ship. Because the obligation requires a 6-month notice window before deprecating legacy identifiers or invoice labels, treat the full 6 months as **non-breaking dual support** unless Legal confirms otherwise.

### Phase timeline (relative to Notice Date — no calendar dates assumed)

| Phase | Timing | Actions | Suggested owner (assign) | Exit gate |
| :--- | :--- | :--- | :--- | :--- |
| **1. Prep & Legal Sign-Off** | Before `T+0` | • Lock canonical name, CLI flag (check for flag collisions), and REST slug.<br>• Confirm with Legal how contracts define *"deprecating"* (whether CLI/API deprecation warnings are permitted during the 6-month window or should wait until `T+6 months`).<br>• Confirm required notice recipients across all 420 active accounts (technical + billing/legal contacts).<br>• Ship `/v1/scheduled-smoke-runs`, `--scheduled-smoke`, updated docs with legacy redirects, updated onboarding emails, and invoice dual-labeling **ready for `T+0`**. | Product, Engineering, Legal, Docs, Finance/Billing | New identifiers live with parity; notice list verified for all 420 accounts; Legal signs off on notice copy. |
| **2. Notice Day** | `T+0` (`[Notice Date]`) | • Deliver written transition notice to all 420 active accounts and archive delivery timestamps.<br>• Publish updated documentation showing **Scheduled Smoke Runs** as primary with legacy aliases documented.<br>• Switch onboarding emails to new copy (with parenthetical during transition).<br>• Start billing cycles on `Scheduled Smoke Runs (formerly Ghost Runs)`. | Comms / CS, Docs, Billing/Finance | Notice delivered and logged for all 420 accounts; invoice label reflects dual-naming. |
| **3. Active Adoption** | `T+0` to `T+3 months` | • Guide new setups exclusively to `--scheduled-smoke` and `/v1/scheduled-smoke-runs`.<br>• If existing request/CLI logs allow it, identify which of the 420 accounts still hit `/v1/ghost-runs` or `--ghost`.<br>• Collect buyer/AP feedback on whether the dual-label invoice text causes any purchase-order mismatches. | Product, CS/Support, Finance | Baseline usage snapshot captured (if available); any PO/billing mismatches resolved or logged. |
| **4. Mid-Window Check-In** | `T+3 months` to `T+5 months` | • Send a reminder notice covering the upcoming end of the 6-month transition window (`[Notice Date + 6 months]`).<br>• Focus outreach on accounts confirmed or suspected to still rely on legacy CLI/API identifiers or literal `"Ghost Runs"` invoice matching. | CS/Support, Comms | Reminder delivered; remaining legacy dependencies documented. |
| **5. Final Warning & Go/No-Go Gate** | `T+5 months` to `T+6 months` | • Send final pre-deprecation reminder referencing `[Notice Date + 6 months]`.<br>• Run a Go/No-Go review across Engineering, Legal, Finance, and CS confirming: full 6 months elapsed since delivery proof, PO/AP alignment, and remaining legacy-usage risk (if measurable). | Product, Engineering, Legal, Finance, CS | Written Go/No-Go approval logged before any legacy deprecation/removal executes. |
| **6. Post-Window Deprecation** | After `T+6 months` (`[Notice Date + 6 months]+`) | • Remove `(formerly Ghost Runs)` from billing invoice line items (moving to `Scheduled Smoke Runs`).<br>• Remove the `formerly Ghost Runs` parenthetical from onboarding emails.<br>• Execute the approved deprecation/removal sequence for `--ghost` and `/v1/ghost-runs` (only once approved at the Go/No-Go gate). | Engineering, Billing/Finance, Docs | Legacy invoice label retired; CLI/API deprecation status updated in docs and changelog. |

---

## 4. Communication Copy Templates

> Replace bracketed placeholders before sending. These drafts intentionally omit unstated dates, response-time SLAs, and tooling claims.

### A. `T+0` Customer Transition Notice (all 420 active accounts)

> **Subject:** Notice: "Ghost Runs" is being renamed to **Scheduled Smoke Runs** (6-month transition)
>
> Starting `[Notice Date]`, Checkmate QA is renaming **Ghost Runs** to **Scheduled Smoke Runs** so the name clearly reflects what the feature does: non-blocking smoke tests that run on a schedule in headless containers.
>
> **What is changing**
> - **Feature name:** Ghost Runs → **Scheduled Smoke Runs**
> - **CLI flag:** `--ghost` → `--scheduled-smoke`
> - **REST endpoint:** `/v1/ghost-runs` → `/v1/scheduled-smoke-runs`
> - **Invoice line item:** Shown as `Scheduled Smoke Runs (formerly Ghost Runs)` during the transition window, then `Scheduled Smoke Runs` after `[Notice Date + 6 months]`
>
> **What is not changing**
> - Feature behavior, scheduling, non-blocking PR execution, and your existing workflows remain the same.
> - Legacy identifiers (`--ghost` and `/v1/ghost-runs`) and the legacy invoice label reference remain available during the 6-month transition notice window ending `[Notice Date + 6 months]`.
>
> **Recommended action**
> - When convenient before `[Notice Date + 6 months]`, update scripts and integrations to use `--scheduled-smoke` and `/v1/scheduled-smoke-runs`, and share the updated invoice label with your billing or AP contact if your purchase orders match line-item text literally.
>
> Updated documentation: `[Docs URL]`
> Questions: reply to this message or reach us through your standard Checkmate QA support channel (`[Support Contact]`).

### B. Legacy Documentation Callout Banner

> **Renamed to Scheduled Smoke Runs:** "Ghost Runs" is now called **Scheduled Smoke Runs**. The legacy `--ghost` flag and `/v1/ghost-runs` endpoint remain supported during the 6-month transition window ending `[Notice Date + 6 months]`. Use `--scheduled-smoke` and `/v1/scheduled-smoke-runs` for new setups.

### C. Invoice Line-Item Copy

- **Before `T+0`:** `[Existing Ghost Runs line-item label]`
- **During transition (`T+0` to `T+6 months`):** `Scheduled Smoke Runs (formerly Ghost Runs)`
- **After `T+6 months`:** `Scheduled Smoke Runs`

### D. Onboarding Email Guidance

- **During transition (`T+0` to `T+6 months`):** Use *"Scheduled Smoke Runs (formerly Ghost Runs)"* on first mention, and point examples directly to `--scheduled-smoke` and `/v1/scheduled-smoke-runs`.
- **After `T+6 months`:** Use *"Scheduled Smoke Runs"* with no parenthetical.

---

## 5. Risks & Mitigations

| Risk | Why it matters | Mitigation |
| :--- | :--- | :--- |
| **Incomplete notice clock** | Sending `T+0` only to developers (or omitting billing/legal contacts named in enterprise contracts) could invalidate the 6-month notice clock. | Audit notice recipients for all 420 active accounts with Legal/CS before `T+0`, and retain delivery records. |
| **Premature deprecation or warning breakage** | Labeling/warning on `--ghost` early could violate a strict reading of the contract clause, and noisy stderr warnings can break CI scripts that parse output or fail on stderr. | Confirm Legal's interpretation before `T+0`; keep `--ghost` and `/v1/ghost-runs` identical in behavior and exit codes during the window. Scope any deprecation warnings carefully before enabling them. |
| **PO / AP invoice rejection** | Automated accounts-payable matching can reject invoices when line-item text changes unexpectedly. | Dual-label invoices for the full 6 months and ask Legal/Finance whether any accounts need PO amendments before dropping `(formerly Ghost Runs)`. |
| **Silent CI/CD breakage at removal** | Hardcoded `--ghost` flags or `/v1/ghost-runs` calls inside customer pipelines fail once retired. | Do not treat `T+6 months` as an automatic shutoff; require a Go/No-Go gate using verified usage data (if available) and final customer reminders. |
| **Terminology drift** | Leaving mixed names across onboarding emails, docs, sales decks, and invoices recreates confusion. | Enforce **Scheduled Smoke Runs** as the single canonical name and include one glossary entry covering the legacy alias. |

---

## 6. Open Decisions & Items to Confirm (Not in Fact Sheet)

Do not start the 6-month clock until these gaps are resolved internally:

- [ ] **Exact dates:** Target `T+0` `[Notice Date]`, calendar end date (`T+0 + 6 months`), and any planned API versioning or sunset dates.
- [ ] **API versioning strategy:** Whether `/v1/scheduled-smoke-runs` ships under `/v1/` as a non-breaking alias or is paired with a future API version (and whether response payload keys contain `ghost`).
- [ ] **CLI flag check:** Confirm `--scheduled-smoke` does not collide with existing Checkmate QA CLI flags or naming conventions.
- [ ] **Legal interpretation & notice channels:** Confirm whether "before deprecating" restricts deprecation warnings during the 6-month window or only removal/breaking changes, and confirm required notice channels for enterprise agreements.
- [ ] **Telemetry & migration support scope:** Confirm whether existing logs can identify which of the 420 accounts still call `--ghost` or `/v1/ghost-runs`. If Engineering wants deprecation headers, CLI warnings, or migration helpers, scope and build them explicitly—none are assumed here.
- [ ] **Billing/SKU mapping:** Confirm whether the billing system keys off the literal label string or an immutable SKU/ID, and check for literal `"Ghost Runs"` wording in active order forms/SOWs.
- [ ] **Support coverage:** Confirm which team handles rename questions and what response expectations apply (no SLAs are assumed in this plan).
- [ ] **Named owners:** Assign specific owners to Product, Engineering, Docs, Billing/Finance, Legal, CS/Support, and Comms.
