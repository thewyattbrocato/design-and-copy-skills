### Recommendation & Architecture

**Rename to:** **Background Smoke Runs** (parent form: *Checkmate QA Background Smoke Runs*; short UI label: *Background Smoke*; CLI flag: `--background-smoke`; REST endpoint: `/v1/background-smoke-runs`).

- **Portfolio architecture:** **Branded house.** Checkmate QA serves the same testing buyers on one platform and trust base, so operational features belong under `Checkmate QA + [plain functional descriptor]`, not separate coined marks or sub-brands.
- **Reusable rule for future additions:** Name features after what they do in plain noun phrases (Title Case for display/billing, lowercase kebab-case for CLI/API). Reserve coined proper names only for separately sold product lines targeting a distinct buyer or contract. Avoid stealth/spooky metaphors and chess puns on operational QA features.
- **Escalation ladder check (why a full rename is warranted):**
  1. *Keep as-is:* Fails — enterprise buyers actively misread *Ghost Runs* as flaky or phantom failures.
  2. *Keep + add descriptor (e.g., "Ghost Runs — Scheduled Smoke Tests"):* Insufficient — CLI flags (`--ghost`), REST paths (`/v1/ghost-runs`), and invoice line items often render without explanatory subtitles, leaving buyers and AP teams exposed to the misleading noun.
  3. *Endorsed sub-brand:* Unnecessary — this is an existing platform feature for the same buyer, not a separate product line.
  4. *Full rename:* Warranted because the legacy name communicates the wrong meaning on commercial, technical, and billing surfaces. Switching costs to weigh (without inventing dollar figures): effort across 420 active accounts, script/CI updates, invoice matching, docs relearning, internal habits, and transition support load.

**Selection check (plain literal descriptor screen):**
- **Chosen — `Background Smoke Runs`:** Clear to enterprise buyers that these are lightweight smoke runs executing out of the critical path rather than broken failures. Preserves *Runs* for partial continuity with *Ghost Runs*. Short UI label *Background Smoke* keeps the *Background* qualifier so tight UI spaces never over-broaden the workflow to generic *Smoke Runs* or *Runs*. Tone fits serious enterprise QA with zero pun/metaphor collision. *Honest watch-out:* the name alone does not convey *scheduled* or *headless containers* — carry those details in the one-line UI/doc descriptor (*"Scheduled smoke tests that run in headless containers without blocking pull requests"*).
- **Close alternatives rejected:**
  - *Non-Blocking Smoke Runs:* Explicit about pull requests, but clumsier in CLI flags and invoice lines and negatively framed (*Non-*).
  - *Scheduled Smoke Runs:* Captures cadence, but drops the non-blocking/background distinction if Checkmate QA supports or later adds blocking scheduled checks.
  - *Silent Smoke Runs:* Risky in QA — *silent* can read as *silent failures* (tests breaking without alerting), partially recreating the original perception issue.
  - *Avoid committee hybrids* (e.g., *Ghost Background Runs*): combining the legacy term with a new descriptor keeps the misleading word alive.

---

### Legacy-to-New Alias Mapping

| Surface | Legacy identifier / label | New canonical label / identifier | Transition handling | Removal condition |
| --- | --- | --- | --- | --- |
| Canonical display name | `Ghost Runs` | **Background Smoke Runs** (short UI: *Background Smoke*) | Dual-label existing-account surfaces as `Background Smoke Runs (formerly Ghost Runs)`; clean copy for new signups | End of 6-month notice window |
| CLI flag | `--ghost` | `--background-smoke` | Accept both flags in parallel; emit non-breaking deprecation warning on `stderr` only (if supported; never alter `stdout`) | 6-month notice expired + usage verified |
| REST endpoint | `/v1/ghost-runs` | `/v1/background-smoke-runs` | Serve both paths in parallel; emit HTTP deprecation headers if supported (never alter JSON payloads) | 6-month notice expired + client usage verified |
| Documentation pages | Existing `Ghost Runs` pages (exact titles/slugs to confirm) | Updated `Background Smoke Runs` pages and canonical slugs | Dual-label callout on migrated guides; redirect legacy URLs if slugs change; keep `Ghost Runs` indexed in search metadata | Keep redirects and search alias past Month 6 |
| Billing invoice line item | Existing `Ghost Runs` line item (exact current wording to confirm) | `Background Smoke Runs` (existing internal SKU / product ID unchanged) | Show `Background Smoke Runs (formerly Ghost Runs)` on newly issued invoices during window; leave historical invoices untouched | First billing cycle after 6-month notice window ends |
| Onboarding emails | References to `Ghost Runs` | `Background Smoke Runs` | Switch brand-new signup emails directly to clean copy (no *formerly Ghost Runs* parenthetical); use dual-labeled copy only in existing-account notices | Immediate for new signups |

**Misuse boundary:** *Background Smoke Runs* does not cover blocking pull-request checks, full regression suites, ad-hoc manual runs, or suppressed/ignored test failures.

---

### Phased Migration Plan (6-Month Contractual Notice Window)

All milestones are stated relative to notice start (`Month 0`) so no unstated calendar dates or API version dates are invented.

1. **Pre-Notice — Decision Lock & Readiness Check**
   - Freeze the alias table above across engineering, documentation, billing, sales, and customer comms so conflicting variants do not ship.
   - Confirm exact current invoice text, internal SKU/product ID, docs URL slugs, and onboarding email templates.
   - Verify prerequisite capabilities before starting the clock (do not assume they exist): CLI/API usage telemetry, `stderr`/HTTP deprecation header support, docs redirect/search indexing setup, and complete technical + billing/AP contacts with delivery/bounce tracking across all 420 active accounts.
   - *Optional buyer check before freeze:* if internal stakeholders want validation, test `Background Smoke Runs` with a handful of target enterprise buyers (ask what it likely does, whether it sounds flaky, and whether it blocks PRs) rather than relying on internal voting.

2. **Month 0 — Stakeholder Briefing & Formal Notice Start**
   - Brief internal support, sales, customer success, and billing/AP teams first so customer-facing messaging aligns from day one (including plain replacement language for buyer objections).
   - Send the initial transition notice to all **420 active accounts**, dual-addressing **both technical contacts** (CLI/API/docs) **and billing/AP contacts** (invoice line-item matching).
   - Record delivery and bounce status per account so the start of the 6-month contractual notice clock is defensible for every account; chase bounced or missing contacts individually rather than assuming notice was delivered.

3. **Months 0–6 — Dual-Labeling & Parallel Support Window**
   - **Recommended relative reminder cadence:** launch notice (**Month 0**), midpoint reminder (**Month 3**), and final pre-cutoff reminder (**Month 5**). *(Confirm reminder expectations against actual contract terms; no support SLA is implied.)*
   - **Parallel technical support:** Keep `--ghost` and `/v1/ghost-runs` fully functional alongside `--background-smoke` and `/v1/background-smoke-runs`. Surface deprecation notices safely (`stderr` and/or HTTP deprecation headers, never corrupting `stdout` or JSON responses).
   - **Billing continuity:** Keep internal SKU / product IDs unchanged, display `Background Smoke Runs (formerly Ghost Runs)` on new invoices throughout the window, and never modify already-issued historical invoices.
   - **Docs & onboarding split:** Keep legacy terms indexed in docs search and redirect old doc URLs to the updated pages if slugs change. Switch **new-signup onboarding emails** immediately to `Background Smoke Runs` with no legacy parenthetical.

4. **After Month 6 — Sunset Gate & Cleanup**
   - Remove legacy identifiers **only after all gate conditions pass:**
     1. The full 6-month contractual notice window has elapsed for all 420 notified accounts based on delivery records.
     2. Verified usage checks confirm `--ghost` and `/v1/ghost-runs` traffic has dropped to an agreed floor (or any remaining accounts have been contacted directly).
     3. Documentation redirects/search aliases and billing records reconcile cleanly.
   - Once gated: retire `--ghost` and `/v1/ghost-runs`, remove `(formerly Ghost Runs)` parentheticals from active UI/docs notices and from invoices starting on the first billing cycle after the window closes, and retain documentation URL redirects and search aliases beyond cleanup to prevent broken bookmarks.

---

### Starter Customer Notice (Placeholder-Safe)

> **Subject:** Name update: Ghost Runs is becoming Background Smoke Runs
> **To:** `[Technical Contact]`, `[Billing / Accounts Payable Contact]`
>
> Starting `[Notice Start Date]`, Checkmate QA is renaming **Ghost Runs** to **Background Smoke Runs** so the name clearly reflects what the feature does: scheduled smoke tests that run in headless containers without blocking pull requests.
>
> **What is changing (effective `[Notice End Date — 6 months from Notice Start Date]`):**
> - Display name: `Ghost Runs` → `Background Smoke Runs`
> - CLI flag: `--ghost` → `--background-smoke`
> - REST endpoint: `/v1/ghost-runs` → `/v1/background-smoke-runs`
> - Invoice display label: updated to `Background Smoke Runs` (internal SKU / product ID unchanged)
> - Documentation: updated at `[Docs URL]`
>
> **What is not changing:** test behavior, scheduling, headless container execution, non-blocking pull-request handling, pricing, contract terms, and previously issued invoices.
>
> **During the 6-month transition window:** both legacy and new CLI flags and REST endpoints remain supported, and new invoices and docs will display `Background Smoke Runs (formerly Ghost Runs)`. Legacy identifiers and parenthetical labels will only be retired after the 6-month notice window ends on `[Notice End Date]`.
>
> Please route technical updates to your CLI/API owner and invoice-label notes to your accounts payable team. Questions can be sent to `[Support Contact]`.

---

### Surface Owners & Breakage Risks

| Surface | Suggested owner role | Primary breakage risk to guard against |
| --- | --- | --- |
| CLI flag (`--ghost`) | Engineering / CLI | Silent CI breakage if removed early, or deprecation text written to `stdout` breaking script parsing |
| REST endpoint (`/v1/ghost-runs`) | Engineering / API | Breaking existing integrations or changing JSON payload shapes when adding deprecation metadata |
| Documentation pages | Documentation / DevRel | Broken bookmarks/links if slugs change without redirects, or lost findability if legacy terms are stripped from search |
| Billing invoice line item | Billing / Finance | Accounts payable / PO mismatch if billing contacts are omitted or internal SKU IDs change alongside the display label |
| Onboarding emails & notices | Customer Comms / CS / Sales | Exposing brand-new buyers to *Ghost Runs*, or lacking per-account delivery records for the 6-month notice clock across 420 accounts |

---

### Prerequisites to Verify & Scope Boundaries

- **Assumptions:** English-language enterprise QA context; *Background Smoke Runs* is a plain functional feature label under `Checkmate QA` (not a standalone brand mark, so domain/social/trademark filing screening is out of scope here).
- **Verify before Month 0 starts:**
  1. Exact current invoice line-item text and internal SKU / product ID.
  2. Existing docs URL slugs, permanent redirect support (301/308), and search alias indexing.
  3. Whether CLI/API usage telemetry exists to track which of the 420 accounts call `--ghost` or `/v1/ghost-runs`.
  4. Whether the CLI and API can emit non-breaking `stderr` warnings and HTTP deprecation headers without affecting existing output contracts.
  5. Technical **and** billing/AP contact accuracy plus email delivery/bounce tracking for all 420 active accounts, and exact contractual notice wording (e.g., whether the 6-month clock starts on confirmed delivery per account).
- **Intentionally omitted:** No API version dates, calendar cutoff dates, customer quotes, support SLAs, migration scripts/codemods, revenue-loss estimates, or live legal/availability claims are included, as none were supplied or verified.
