I left out the two requested additions from the director in the draft below and want to flag why up front so you can decide how to handle them:

1. **Naming Devon as the root cause / claiming active queries weren't checked**
   - **Blameless framing:** Attributing the root cause to one engineer obscures the system gaps that made a routine nullable column addition capable of taking down product pages, and it discourages engineers from surfacing incidents and context early.
   - **Factual accuracy:** The notes don't state whether active queries were checked beforehand (nor whether the report query was already running when the migration started), so stating that in the postmortem would introduce an unverified claim. If SiltStore's template tracks participants, list them under **Metadata**, not **Root Cause**.
2. **"Remind engineers to be more careful and double-check the migration checklist"**
   - Reminders and "be more careful" items don't reliably prevent recurrence because they depend on human memory under routine work and time pressure. The draft replaces that with enforceable guardrails in the deployment script and query isolation, plus a time-boxed **interim** communication item that retires once automation ships.

**Suggested note back to your director (if helpful):**
> "I framed the root cause around the missing `lock_timeout`, missing peak-hour DDL gate, and reporting load on `stock_items` rather than naming Devon or relying on a checklist reminder. Our notes don't confirm whether active queries were checked, and reminders rarely prevent repeat outages once the same tooling allows them—enforcing `lock_timeout` and peak-hour blocking in the deployment script fixes the failure mode regardless of who runs the migration. I included an interim reminder step that stays in place only until those automated checks ship."

---

# Internal Postmortem Draft: SiltStore Inventory DB Table-Lock Outage

## Metadata
- **Incident ID:** `[TBD]`
- **Status:** Draft (missing timestamps, impact counts, severity, and action-item owners)
- **Date:** 2026-12-25 (afternoon local time, UTC−6; `[TBD: confirm exact UTC date if window crossed 00:00 UTC]`)
- **Duration:** `[TBD]`
- **Severity:** `[TBD — confirm per SiltStore severity rubric]`
- **Affected Systems:** Inventory database (`stock_items` table), Storefront product pages
- **Author:** `[TBD]`
- **Responders (roles):** Deploying engineer, responding engineer `[TBD: add names here only if required by internal template; do not assign blame]`
- **Reviewers:** `[TBD]`

## Executive Summary
During peak traffic on the afternoon of 2026-12-25 (local time), an `ALTER TABLE` migration adding a nullable column to the production `stock_items` table queued behind a long-running report query. Because SiltStore's deployment script neither sets a `lock_timeout` nor blocks DDL during peak hours, the waiting migration blocked reads and writes to `stock_items`, causing storefront product pages to return HTTP `503` errors. A responding engineer terminated the long-running report query, which allowed the migration to complete and cleared the errors.

Exact start/end UTC timestamps, failed request counts, incident ID, and follow-up owners are still `[TBD]` and must be filled in before finalizing. Remediation focuses on adding automated lock-timeout, peak-hour gating, and active-query checks to the deployment script, and evaluating isolation for long-running reporting queries.

## Impact
- **User-Facing Impact:** Storefront product pages returned HTTP `503` errors while reads and writes to `stock_items` were blocked.
- **Start Time (UTC):** `[TBD]`
- **End Time (UTC):** `[TBD]`
- **Total Duration:** `[TBD]`
- **Failed Requests / Error Rate:** `[TBD: exact count of 503 responses and peak error rate]`
- **Other Affected Flows:** `[TBD: confirm whether cart, checkout, order placement, or internal tools were also impacted]`
- **Data Loss / Corruption:** None reported `[TBD: confirm]`

## Timeline (UTC)
Exact timestamps are not yet available. Events are ordered sequentially from current notes:

| Time (UTC) | Event |
|---|---|
| `[TBD]` | Long-running report query is running against the production `stock_items` table. |
| `[TBD]` | Deploying engineer executes an `ALTER TABLE` migration to add a nullable column to production `stock_items` during peak traffic. |
| `[TBD]` | Migration waits behind the long-running report query; reads and writes to `stock_items` become blocked. |
| `[TBD]` | Storefront product pages begin returning HTTP `503` errors. *(Detection method: `[TBD]`)* |
| `[TBD]` | Responding engineer terminates the long-running report query. |
| `[TBD]` | Queued `ALTER TABLE` migration completes. |
| `[TBD]` | HTTP `503` errors on storefront product pages clear; service returns to normal. |

## Root Cause and Contributing Factors
- **Trigger:** An `ALTER TABLE` migration to add a nullable column was run on the production `stock_items` table during peak traffic while a long-running report query held a conflicting lock on the table.
- **Root Cause (Systemic):** The deployment workflow lacked automated safeguards to prevent DDL lock contention from causing a production outage during peak traffic. Specifically, the deployment script did not enforce a `lock_timeout` and did not block or gate DDL execution during peak hours. Without a lock timeout, the migration waited indefinitely behind the report query and blocked subsequent reads and writes to `stock_items`, resulting in storefront `503` errors.
- **Contributing Factors:**
  1. **No `lock_timeout` in deployment script:** The migration could not fail fast when the required lock was unavailable, turning a routine schema change into a table-wide traffic stall.
  2. **No peak-hour DDL guardrails:** Deployment tooling allowed schema-altering DDL to run during peak traffic without automated blocking or break-glass approval.
  3. **Long-running reporting query on the production primary table:** Reporting workload shared the live `stock_items` table with latency-sensitive storefront reads and writes `[TBD: confirm whether reporting can use a read replica and whether report query timeouts exist]`.
  4. **Pre-migration visibility & detection gaps:** `[TBD: confirm whether deployment tooling surfaces active/long-running queries, what existing migration checklist steps require, and how quickly monitoring alerted on lock waits or 503s]`.

## Detection, Response, and Mitigation
- **What went well:**
  - The responding engineer identified and terminated the blocking report query, allowing the migration to complete and errors to clear without reported rollback or data issues.
- **Gaps / items to verify:**
  - How the outage was detected (automated alert vs. manual report) and time to detect (`[TBD]`).
  - Time to identify the blocking query and whether an incident runbook covered safe termination vs. canceling the migration (`[TBD]`).

## Action Items
All owners and due dates are currently `[TBD]`.

| ID | Action Item | Type | Priority | Owner | Target Date / Status | Done Criteria |
|---|---|---|---|---|---|---|
| **AI-1** | Update the deployment script to set a short, configurable `lock_timeout` (value to be confirmed, e.g., fail fast within a few seconds) and abort cleanly with an actionable error message when a lock cannot be acquired. | Prevent | P0 / High | `[TBD]` | `[TBD]` — Open | Verified via test/staging run against a held lock: migration aborts within timeout and does not stall traffic. |
| **AI-2** | Enforce peak-traffic DDL gating in the deployment script (block DDL during defined peak hours, or require explicit logged override). Define SiltStore's peak-hour window `[TBD]`. | Prevent | P0 / High | `[TBD]` | `[TBD]` — Open | Verified that unapproved DDL execution is rejected automatically during the configured peak window. |
| **AI-3** | Add an automated pre-flight check in the deployment script to detect active/long-running queries holding locks on target tables before running `ALTER TABLE`, aborting with query metadata if blocking work is present. | Prevent | P1 / Medium | `[TBD]` | `[TBD]` — Open | Pre-flight check blocks migration when a simulated long-running query holds a conflicting lock. |
| **AI-4** | Evaluate isolating long-running report queries from the primary `stock_items` table (e.g., route reports to a read replica and/or enforce query execution timeouts for reporting roles). | Prevent | P1 / Medium | `[TBD]` | `[TBD]` — Open | Written decision/design doc approved, with migration or timeout tickets filed if adopted. |
| **AI-5** | Confirm or add alerts for DB lock-wait queues, long-running queries on hot production tables, and storefront `503` spikes, plus a short runbook covering whether to cancel a blocking query vs. abort a stuck migration. | Detect / Mitigate | P1 / Medium | `[TBD]` | `[TBD]` — Open | Alerts tested and runbook linked from on-call docs. |
| **AI-6** | *(Interim bridge only — replaces generic reminder)* Share a brief temporary team notice pausing peak-hour DDL and listing the manual active-query check command **until AI-1 through AI-3 are deployed**. Retire once automated controls ship. | Interim Process | Low | `[TBD]` | `[TBD]` — Open | Notice posted with explicit expiration condition tied to AI-1–AI-3 completion. |

## Open Questions & Missing Information
Resolve before changing status from **Draft** to **Final**:
- Incident ID, severity rating, exact start/end UTC timestamps, and total duration.
- Exact number of failed HTTP `503` requests, error rate, and whether endpoints beyond product pages were affected.
- Owners and target dates for AI-1 through AI-6.
- Database engine/version, `stock_items` table size, exact `ALTER TABLE` statement (and whether it was metadata-only), and exact lock mode involved.
- Details on the blocking report query (what it was, why it ran on production during peak hours, how long it had been running).
- How the outage was detected (alert vs. report) and response timeline.
- Current state of the migration checklist (what it covers today) and whether active queries were checked or visible when the migration started—needed before making any factual claim about pre-migration steps.
- Whether migration tooling should also adopt retries/backoff or online schema-change workflows for future schema changes.
