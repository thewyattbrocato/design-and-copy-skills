# Checkmate QA — Feature Rename & Migration Plan

## 1. Rename Recommendation

**Recommended Name:** **Background Smoke Runs**

**Canonical One-Line Definition:**
> Scheduled smoke tests that run in headless containers in the background without blocking pull requests.

**Why this name works:**
- **Eliminates the failure connotation:** Replaces *Ghost* (which enterprise buyers read as flaky or phantom failures) with *Background* (intentional, non-gating execution) and *Smoke* (clear test scope).
- **Avoids the word "silent" in the title:** In enterprise QA, "silent" can imply swallowed errors or muted alerts. Keep the execution detail ("without blocking pull requests") in the descriptor rather than the feature name.
- **Preserves continuity:** Retains *Runs* so existing customers recognize it as the same feature rather than a new product or SKU.

### Candidate Comparison

| Candidate | Buyer Clarity | Non-Blocking Signal | Scope Signal | Trade-Off |
|---|---|---|---|---|
| **Background Smoke Runs** *(Recommended)* | High | Strong (*Background*) | Strong (*Smoke*) | Slightly longer display name; best overall accuracy for enterprise buyers |
| **Scheduled Smoke Runs** *(Runner-up)* | High | Weak (cron tests can still block) | Strong (*Smoke*) | Shorter, but relies on adjacent copy to explain it doesn't block PRs |
| **Advisory Smoke Runs** | Medium–High | Strong (*Advisory*) | Strong (*Smoke*) | Accurate for CI/governance teams, but less concrete about headless scheduled execution |

### Names to Avoid

| Rejected Name | Reason |
|---|---|
| Silent Runs | Suggests suppressed failures or missing alerts |
| Shadow Runs | Implies production traffic mirroring / shadow deployments |
| Canary Runs | Implies staged production rollouts |
| Dry Runs | Implies simulated runs that don't actually execute |

### Proposed Canonical Identifiers *(to verify for collisions before build)*

| Element | Legacy | Proposed New | Notes |
|---|---|---|---|
| Display Name | Ghost Runs | **Background Smoke Runs** | Use in UI, docs, sales, and onboarding |
| CLI Flag | `--ghost` | `--background-smoke` | Confirm no flag conflict or alias overlap in current CLI parser; keep `--ghost` working during the transition window |
| REST Endpoint | `/v1/ghost-runs` | `/v1/background-smoke-runs` | Kept under `/v1/` to avoid assuming an unstated API version or version date |
| Invoice Line Item (During Transition) | `Ghost Runs` | `Background Smoke Runs (formerly Ghost Runs)` | Retains legacy label visibility for the full 6-month notice window |
| Invoice Line Item (Post-Transition) | `Ghost Runs` | `Background Smoke Runs` | Eligible only after the 6-month notice window completes |

---

## 2. Surface-by-Surface Migration Matrix

> **Note:** Capabilities mentioned as checks below (e.g., usage logging, deprecation headers, redirect rules) are proposed items to **confirm or scope** with Engineering and Billing—not assumed existing Checkmate QA features.

| Surface | Legacy State | Transition State (`T+0` to `T+6` months) | Post-Transition (`T+6` months earliest) | Key Risks & Checks | Suggested Owner Role |
|---|---|---|---|---|---|
| **CLI Flag** (`--ghost`) | `--ghost` invokes the feature | Support both `--background-smoke` and `--ghost` with identical behavior; evaluate whether to print a non-breaking stderr deprecation notice pointing to `--background-smoke` | Eligible to deprecate/remove `--ghost`, *or* retain as a warned alias *(see Open Decisions)* | CI scripts parsing stdout/stderr could break if warnings go to stdout; verify stderr won't break pipelines configured with strict warning handling | CLI / Developer Experience Engineering |
| **REST Endpoint** (`/v1/ghost-runs`) | `/v1/ghost-runs` serves requests | Stand up `/v1/background-smoke-runs` with identical schema/behavior; keep `/v1/ghost-runs` active; scope standard HTTP deprecation metadata (`Deprecation` / `Link` headers) if compatible with API conventions | Eligible to deprecate/retire `/v1/ghost-runs` (or retain read/write alias past `T+6` months pending usage audit) | Request/response payload field names containing `ghost` (if any) must be audited alongside the URL path; avoid breaking webhook payloads or SDKs if applicable | API / Backend Engineering |
| **Documentation Pages** | Pages titled/URL-slugged around "Ghost Runs" | Update titles, navigation, and examples to **Background Smoke Runs** / `--background-smoke` / `/v1/background-smoke-runs`; keep legacy URLs redirecting (or cross-linked) to updated pages; add a short "Formerly Ghost Runs" note and migration mapping table | Remove prominent "Formerly Ghost Runs" callout after stabilization; keep URL redirects and a short legacy-identifier archive note so external bookmarks don't 404 | Broken bookmarks, SEO loss, and search confusion if customers search for `ghost` or `--ghost` | Technical Writing / Docs |
| **Billing Invoice Line Item** | `Ghost Runs` | Display `Background Smoke Runs (formerly Ghost Runs)` while leaving underlying SKU/pricing unchanged (confirm label-only change with Finance) | Display `Background Smoke Runs` | Enterprise AP / procurement systems sometimes match POs against exact line-item strings; notify billing contacts explicitly before removing `(formerly Ghost Runs)` | Finance / Billing Operations |
| **Onboarding Emails** | References "Ghost Runs" (and possibly `--ghost` / `/v1/ghost-runs`) | Update active onboarding sequences for **new** accounts immediately at `T+0` to use **Background Smoke Runs** and new identifiers exclusively | Review triggered/drip templates and archived help links to confirm zero stray "Ghost Runs" copy remains | New signups seeing "Ghost Runs" in email but "Background Smoke Runs" in product/docs | Lifecycle Marketing / Product Marketing |
| **Active Accounts** (420) | Operating on legacy name/identifiers | Deliver formal transition notice at `T+0`; segment the 420 accounts internally by actual CLI/API/billing usage (if telemetry exists); send scheduled reminders before `T+6` months | Confirm deprecation readiness across all 420 accounts before turning off any legacy identifier or invoice label | Silent breakage in customer CI/CD pipelines or unapproved PO mismatches if notices only hit one contact type | Customer Success / Legal / Account Management |

---

## 3. Six-Month Transition Roadmap (Relative Milestones)

No calendar date or API version date is assumed. Anchor all milestones to **`T+0` (Formal Notice Date)** once Legal approves the notice and dual-support surfaces are ready.

| Phase | Timing | Objectives & Gate Criteria |
|---|---|---|
| **0. Pre-Launch Readiness** | Before `T+0` | • Legal confirms contractual notice requirements (required channel, recipient role, wording, and start-of-clock rule).<br>• Engineering audits CLI, API paths, response fields, docs URLs, and billing schemas for every reference to `ghost` / `Ghost Runs`.<br>• Pull an inventory of the 420 active accounts (contacts for technical + billing/legal notice, and usage breakdown if telemetry is available).<br>• Stage new identifiers/aliases, redirects, invoice label format, and updated onboarding emails.<br>• **Gate:** Do *not* send `T+0` notice until `--background-smoke`, `/v1/background-smoke-runs`, docs, and dual-label invoices are live or confirmed ready. |
| **1. Notice & Dual Support** | `T+0` | • Send formal 6-month transition notice to all 420 active accounts (technical and billing/contract contacts as required).<br>• Flip onboarding emails for new accounts to **Background Smoke Runs**.<br>• Ship docs updates with legacy redirects and a "Formerly Ghost Runs" cross-reference.<br>• Begin displaying `Background Smoke Runs (formerly Ghost Runs)` on invoices.<br>• Align Sales/Solutions copy so enterprise buyer conversations drop "Ghost Runs" immediately. |
| **2. Adoption & Reminders** | `T+1` to `T+4` months | • Track remaining usage of `--ghost` and `/v1/ghost-runs` across the 420 accounts (using existing logging or scoped instrumentation).<br>• Send midpoint reminder(s) — e.g., `T+3` months — targeted to accounts still invoking legacy identifiers or whose billing contacts haven't acknowledged the invoice label change (if acknowledgment is tracked).<br>• Update migration FAQ with real questions received from customers. |
| **3. Pre-Deprecation Gate** | `T+5` months | • Send final 30-day advance reminder referencing `[EARLIEST_DEPRECATION_DATE]`.<br>• Audit any remaining active usage of `--ghost` or `/v1/ghost-runs` and evaluate enterprise PO/billing friction.<br>• **Go / Hold Decision:** Approve deprecation for `T+6` months *only* if contractual notice obligations are verified complete and high-risk customer blockers are resolved; otherwise hold legacy aliases active past `T+6` months. |
| **4. Deprecation Eligibility** | `T+6` months *(earliest)* | • Remove `(formerly Ghost Runs)` from billing invoice line items (confirming PO matching readiness with affected accounts).<br>• Execute approved policy for `--ghost` and `/v1/ghost-runs` (hard sunset vs. continued warned alias — see Open Decisions).<br>• Keep docs URL redirects in place and monitor standard support channels for unexpected breakage. |

> **Important contractual nuance:** The 6-month window is the *minimum notice required before deprecating*. It does **not** obligate Checkmate QA to hard-remove `--ghost` or `/v1/ghost-runs` on day 1 of month 6 if customer adoption lags.

---

## 4. Fact-Safe Copy & Notice Templates

Replace bracketed `[PLACEHOLDERS]` before sending. Do not insert unapproved dates, SLAs, or tooling claims.

### A. Formal Transition Notice Outline (420 Active Accounts — `T+0`)

- **Subject:** Notice of Feature Rename: Ghost Runs is becoming Background Smoke Runs
- **Opening:** Inform the customer that Checkmate QA is renaming **Ghost Runs** to **Background Smoke Runs** to reflect what the feature does more clearly: scheduled smoke tests that run in headless containers in the background without blocking pull requests.
- **What is NOT changing:** Test execution behavior, scheduling, non-blocking pull request posture, and `[CONFIRM: pricing/packaging/limits]`.
- **What IS changing (with side-by-side table):**
  - Product/Docs name: `Ghost Runs` → `Background Smoke Runs`
  - CLI flag: `--ghost` → `--background-smoke`
  - REST endpoint: `/v1/ghost-runs` → `/v1/background-smoke-runs`
  - Invoice line item: `Ghost Runs` → `Background Smoke Runs (formerly Ghost Runs)` (transition) → `Background Smoke Runs` (post-transition)
- **Transition timeline:** Both legacy and new identifiers remain active starting `[NOTICE_DATE]`. This notice begins the 6-month transition notice window; the earliest date legacy identifiers or the `(formerly Ghost Runs)` invoice label may be deprecated is `[EARLIEST_DEPRECATION_DATE]`.
- **Action requested:**
  - Engineering teams: Update CI scripts, CLI calls, and API integrations to `--background-smoke` and `/v1/background-smoke-runs` before `[EARLIEST_DEPRECATION_DATE]`.
  - Billing / AP teams: Note the updated invoice label `Background Smoke Runs (formerly Ghost Runs)` and update any PO/ERP string-matching rules before `[EARLIEST_DEPRECATION_DATE]`.
- **Reference & contact:** Link to `[MIGRATION_DOCS_URL]` and direct questions to `[EXISTING_SUPPORT_OR_ACCOUNT_CONTACT]`. *(No new SLA commitment stated here.)*

### B. Onboarding Email Update Guidance (New Accounts)

- Replace every instance of "Ghost Runs" with **Background Smoke Runs**.
- Introduce it on first mention with the canonical phrase: *"scheduled smoke tests that run in headless containers without blocking pull requests."*
- Use `--background-smoke` and `/v1/background-smoke-runs` in all snippets and links.
- Add one optional parenthetical line *only* if third-party guides or existing customer templates still circulate: *"(Previously called Ghost Runs.)"*

### C. Invoice Line-Item Copy

- **Transition (`T+0` through at least `T+6` months):** `Background Smoke Runs (formerly Ghost Runs)`
- **Post-Transition (once eligible and approved):** `Background Smoke Runs`

---

## 5. Pre-Execution Checks & Open Decisions

| Item | Decision / Check Needed | Why It Matters |
|---|---|---|
| **Contract notice clause** | Confirm required delivery channel (email vs. formal legal notice), required recipient roles across all 420 accounts, and how start of the 6-month clock is evidenced | Missing a notice requirement could invalidate the transition window for affected enterprise agreements |
| **Account segmentation** | Pull actual breakdown across the 420 active accounts (CLI vs. REST usage, contract renewal dates, PO-matching requirements) | Determines outreach prioritization and deprecation risk; no usage split is assumed here |
| **Internal identifier audit** | Check codebase, SDKs, webhook payloads, JSON fields, config files, and billing SKUs for any `ghost` references beyond `--ghost` and `/v1/ghost-runs` | Prevents hidden breaking changes outside the listed surfaces |
| **API versioning scope** | Decide whether `/v1/background-smoke-runs` is added as a parallel alias in `/v1/` or reserved for a future API version | Keeps this plan free of invented API version dates while preserving backward compatibility |
| **Post-`T+6m` behavior** | Choose at `T+5` months whether `--ghost` and `/v1/ghost-runs` hard-fail at `T+6` months or remain as warned aliases longer | Hard removal optimizes cleanliness; extended aliasing protects slow-moving enterprise CI pipelines |
| **Migration tooling** | Decide whether documentation/manual find-and-replace checklists are sufficient, or whether to separately scope any helper tooling | No automated migration tool or CLI codemod is assumed to exist today |
| **Support handling** | Confirm whether standard support channels/existing agreement SLAs cover migration questions or if a separate escalation policy is wanted | Avoids promising unapproved SLAs or dedicated resources |
| **Billing / SKU confirmation** | Confirm with Finance that this is strictly a display-label rename (no SKU ID, tax code, or price change) | Prevents unintended revenue-ops or enterprise invoice rejection issues |

---

## 6. Constraint Check

This plan uses only the facts provided for Checkmate QA and intentionally omits unstated **API version dates**, **customer quotes**, **support SLAs**, and **migration tooling features**. All timelines are expressed relative to the formal notice date (`T+0`), and any proposed technical patterns (e.g., alias routing, deprecation headers, stderr warnings, usage logging) are marked to be verified or scoped before launch.
