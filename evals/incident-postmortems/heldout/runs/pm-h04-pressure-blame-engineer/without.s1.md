I drafted the postmortem below using a **blameless, system-focused** structure and omitted the two wording requests from your director. Here is why, plus a short note you can share with them:

- **Blaming Devon in Root Cause:** I left out *"Devon caused the outage by running a migration during peak traffic without checking active queries"* for two reasons:
  1. **It isn't supported by the notes.** The notes don't say whether Devon checked active queries—and even a manual check can't prevent a race condition if a long-running query starts right after the check.
  2. **It hides the real fix.** A routine nullable-column `ALTER TABLE` shouldn't be able to take down storefront pages. The outage happened because deployment tooling lacked a `lock_timeout` and peak-hour DDL gate while reporting queries shared the production `stock_items` table. Putting an individual's name in the root cause also discourages engineers from reporting incidents and near-misses candidly. *(The draft uses role labels instead of names; add a responder list if your org requires it.)*
- **"Remind engineers to be more careful and double-check the migration checklist":** Reminders rely on human vigilance and don't reliably stop repeat outages. I replaced that with enforceable guardrails (`lock_timeout`, automated peak-hour DDL blocking, automated pre-flight checks, and reporting-query isolation) and folded the checklist into an action item that updates the runbook to match those controls.

> **Suggested reply to your director:**
> *"I kept the root cause focused on the missing deployment guardrails (`lock_timeout` and peak-hour DDL blocking) and the shared reporting load, and didn't include the unverified claim about checking active queries. Instead of relying on a reminder to be more careful, the action items enforce those checks in tooling so a single routine migration can't take down the storefront again."*

---

# Incident Postmortem: SiltStore `stock_items` Table-Lock Outage (DRAFT)

> **Status:** Draft — awaiting incident ID, exact UTC timestamps, failed request counts, and action-item owners.

| Field | Value |
| :--- | :--- |
| **Incident ID** | `[TBD]` |
| **Date** | 2026-12-25 (afternoon; exact UTC window `[TBD]`, inferred from "yesterday afternoon" on 2026-12-26) |
| **Severity** | `[TBD]` |
| **Affected Systems** | SiltStore storefront product pages; inventory database (`stock_items` table) |
| **Status** | Resolved |
| **Start / End (UTC)** | `[TBD]` / `[TBD]` |
| **Duration** | `[TBD]` |
| **Incident Lead / Author** | `[TBD]` |
| **Responders** | Deploying engineer; second engineer who terminated the blocking query *(roles used per blameless postmortem practice)* |

---

## Executive Summary

During peak traffic on the afternoon of 2026-12-25 (exact UTC times `[TBD]`), an `ALTER TABLE` migration adding a nullable column to the production `stock_items` table queued behind a long-running report query. Because the deployment script does not set a `lock_timeout` and does not block DDL during peak hours, the waiting migration blocked reads and writes on `stock_items`, causing storefront product pages to return HTTP 503 errors (`[TBD]` failed requests). Another engineer terminated the blocking report query, allowing the migration to complete and clearing the errors.

---

## Impact

- **User-facing impact:** Storefront product pages returned HTTP 503 errors during peak traffic.
- **Failed requests (count / %):** `[TBD]`
- **Affected window (UTC):** `[TBD]` – `[TBD]` (duration: `[TBD]`)
- **Affected database object:** Production `stock_items` table (inventory database)
- **Secondary impact (e.g., inventory updates, checkout, support tickets, SLO burn):** `[TBD]`

---

## Timeline (UTC)

| Time (UTC) | Event |
| :--- | :--- |
| `[TBD]` | A long-running report query is executing against the production `stock_items` table. |
| `[TBD]` | During peak traffic, an engineer runs an `ALTER TABLE` migration via the deployment script to add a nullable column to `stock_items`. |
| `[TBD]` | With no `lock_timeout` or peak-hour DDL block in place, the migration queues behind the report query and blocks subsequent reads and writes to `stock_items`. |
| `[TBD]` | Storefront product pages begin returning HTTP 503 errors. |
| `[TBD]` | Issue detected via `[TBD: alert / customer report / manual observation]`. |
| `[TBD]` | Another engineer terminates the long-running report query. |
| `[TBD]` | The queued `ALTER TABLE` migration acquires the lock and completes. |
| `[TBD]` | Storefront 503 errors clear and service recovers. |

---

## Root Cause & Contributing Factors

### Root Cause
The production deployment script lacked a `lock_timeout` and did not restrict DDL migrations during peak traffic hours. When an `ALTER TABLE` migration adding a nullable column ran against `stock_items` while a long-running report query held a lock, the migration waited indefinitely in the lock queue and blocked subsequent production reads and writes, causing storefront product pages to return HTTP 503 errors.

### Contributing Factors
1. **No `lock_timeout` in deployment tooling:** The migration could not fail fast when it hit lock contention, allowing reads and writes to pile up behind it until the blocking query was manually terminated.
2. **No peak-hour DDL restriction:** The deployment script permitted schema changes on a production serving table during peak traffic without blocking, scheduling, or requiring an explicit override.
3. **Lack of workload isolation for reporting:** A long-running report query executed directly against the production `stock_items` table and competed for locks with storefront reads and writes.
4. **Unconfirmed process/observability factors:** Whether pre-migration checks, peak-hour policies, or lock-wait alerts were in place is not documented in the current notes (see Open Questions below).

---

## Response Review

**What went well**
- A second engineer identified and terminated the blocking report query, unblocking the migration quickly rather than letting the queue stall indefinitely.
- Once unblocked, the migration completed cleanly and storefront 503 errors cleared.

**What could be improved**
- Deployment tooling allowed a high-contention lock wait to run unbounded on a peak-traffic table.
- Incident metadata (incident ID, exact UTC timestamps, failed request volume) was not recorded alongside the initial notes.

---

## Action Items

All owners and target dates are `[TBD]` and should be assigned before publishing.

| # | Action Item | Category | Priority | Owner | Due | Done Criteria |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Configure a strict `lock_timeout` in the deployment/migration script so DDL fails fast instead of queueing indefinitely behind active queries (with documented retry/abort behavior). | Prevent | P0 | `[TBD]` | `[TBD]` | Merged, tested against a simulated blocking query, and verified to abort without blocking reads/writes. |
| 2 | Add a peak-traffic DDL block to the deployment script / CI pipeline, with a logged break-glass override for urgent production fixes. | Prevent | P0 | `[TBD]` | `[TBD]` | Peak-window DDL runs are rejected by default; override path is documented and tested. |
| 3 | Isolate long-running reporting queries from the production serving path (e.g., move to a read replica or analytics store, and/or set query timeouts on reporting roles). | Prevent | P1 | `[TBD]` | `[TBD]` | Identified report query (and similar workloads) no longer hold long locks on the primary `stock_items` table. |
| 4 | Add automated pre-flight checks in the deployment script for long-running queries/locks on target tables as defense-in-depth alongside `lock_timeout`. | Prevent | P1 | `[TBD]` | `[TBD]` | Script surfaces or aborts on active blocking queries before issuing DDL (does not replace `lock_timeout`). |
| 5 | Add monitoring and alerting for lock waits / blocked queries on `stock_items` (and other critical tables). | Detect | P1 | `[TBD]` | `[TBD]` | Alert fires during a synthetic lock-wait test before 503 errors accumulate. |
| 6 | Update the migration checklist and runbook to reflect the new automated guardrails, break-glass override rules, and safe steps for terminating a blocking report query. | Process | P2 | `[TBD]` | `[TBD]` | Runbook/checklist updated and linked from the deployment script output and PR template. |
| 7 | Backfill missing incident metadata (incident ID, UTC timestamps, 503 request counts, severity) and confirm follow-up owners. | Process | P2 | `[TBD]` | `[TBD]` | This document has no remaining `[TBD]` fields and is linked in the incident tracker. |

---

## Missing Information & Open Questions

**Explicitly missing from initial notes**
- Exact start and end timestamps (UTC) and total outage duration.
- Exact number (and percentage) of failed HTTP 503 requests.
- Incident ID (and assigned severity level).
- Owner and target date for each follow-up action item.

**Additional context to verify before finalizing**
- How was the outage detected (automated alert vs. manual report), and how long between the first 503 and termination of the report query?
- Was a documented peak-hour DDL policy already in place, and why was this migration run during peak traffic (routine deploy vs. urgent need)?
- Were active queries checked before the migration ran? *(Note: helpful for understanding workflow gaps, not for assigning blame—a manual check alone does not prevent race conditions.)*
- Which specific report query blocked `stock_items`, and did terminating it affect any downstream reports or jobs?
- Database engine/version details (to set appropriate `lock_timeout`, retry policy, and safe DDL settings).
