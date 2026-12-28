I did not name Devon as the root cause or add a "remind engineers to be more careful" action item: attributing the outage to an individual stops the analysis before addressing the missing deployment guards, and reminders cannot be verified as closed or prevent the same lock queue from recurring. The draft below frames the root cause around those system gaps and replaces the reminder with closeable engineering controls.

---

# Internal Postmortem — SiltStore `stock_items` Table-Lock Outage (Draft)

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date** | `2026-12-25` *(inferred from "yesterday afternoon" relative to `2026-12-26 21:58 UTC-6`; confirm exact UTC date from logs)* |
| **Severity** | `[severity]` |
| **Status** | `Draft` |
| **Service / System** | SiltStore inventory database (`stock_items` table); storefront product pages |
| **Environment / Region** | Production `[region]` |
| **Author** | `[author]` |
| **Incident commander** | `[incident commander]` |

## Summary

During peak traffic on `[start UTC]` (date/time pending verification), an `ALTER TABLE` migration adding a nullable column to SiltStore's production `stock_items` table queued behind a long-running report query. Because the deployment script neither sets a `lock_timeout` nor blocks DDL during peak hours, the waiting migration blocked reads and writes to `stock_items`, and storefront product pages returned HTTP `503` errors. An engineer terminated the report query, allowing the migration to complete; storefront errors cleared afterward at `[end UTC]`. Request failure counts, data integrity status, and revenue impact remain `[unverified]`.

## Impact

- **Outage window (UTC):** `[start UTC]` to `[end UTC]` (duration: `[duration]`)
- **Affected systems:** Production `stock_items` table (reads and writes blocked) and storefront product pages (HTTP `503` errors)
- **Failed requests / users:** `[failed request count]`, `[peak error rate]`, `[affected user count]`
- **Other endpoints / background jobs:** `[unverified — confirm whether checkout, cart, or write jobs were affected]`
- **Data loss / revenue impact:** `[unverified — confirm before finalizing]`
- **Current status:** Errors cleared after the migration completed; confirm no lingering backlog or stale state (`[unverified]`).

## Timeline (UTC)

All timestamps require log verification and conversion to 24-hour UTC. Event order reflects the supplied notes only.

| Time (UTC) | Event | Status |
| --- | --- | --- |
| `[T0 UTC]` | Long-running report query already executing against the production inventory database (`[query start UTC]`). | Confirmed (time missing) |
| `[T1 UTC]` | An `ALTER TABLE` migration to add a nullable column on `stock_items` was executed via the deployment script during peak traffic. | Confirmed (time missing) |
| `[T2 UTC]` | The migration queued behind the report query and blocked reads and writes on `stock_items`. | Confirmed (time missing) |
| `[T3 UTC]` | Storefront product pages began returning HTTP `503` errors. | Confirmed (time missing) |
| `[T4 UTC]` | Issue detected via `[alert / manual check / customer report]` and acknowledged by `[responder role]`. | Pending verification |
| `[T5 UTC]` | Another engineer terminated the long-running report query. | Confirmed (time missing) |
| `[T6 UTC]` | The `ALTER TABLE` migration completed. | Confirmed (time missing) |
| `[T7 UTC]` | Storefront HTTP `503` errors cleared; `[confirm backlog/health checks]`. | Confirmed (time missing) |

## Detection, response, and recovery

- **How detected:** `[detection method — alert, customer report, or manual check]`
- **Time to detect (TTD):** `[TTD — pending timestamps]`
- **Time to mitigate (TTM):** `[TTM — pending timestamps]`
- **Mitigation that worked:** Terminating the blocking report query released the lock, letting the queued `ALTER TABLE` finish and clearing storefront `503` errors.
- **What slowed response:** `[unverified — confirm whether lock-wait alerts, query-visibility tooling, or runbooks existed]`

## Trigger and contributing factors (root cause analysis)

### Trigger

An `ALTER TABLE` migration adding a nullable column to the production `stock_items` table ran during peak traffic while a long-running report query was executing against the table.

### Contributing factors (verified)

- **Prevention — no `lock_timeout` in the deployment script:** The script did not configure a `lock_timeout`, allowing a blocked DDL statement to wait indefinitely in the lock queue instead of failing fast.
- **Prevention — no peak-hour DDL gate:** The deployment script did not prevent DDL migrations from running during peak traffic hours.
- **Prevention — no automated pre-flight check for active queries:** Avoiding lock contention relied on manual checks rather than an automated check in the deployment script before issuing `ALTER TABLE`.
- **Recovery / blast radius — lock queue blocked storefront reads and writes:** Because `stock_items` reads and writes queued behind the waiting `ALTER TABLE`, lock contention propagated directly to storefront product pages as HTTP `503` errors.
- **Detection — unverified:** `[confirm whether alerts existed for lock waits, blocked DDL, or storefront 503 spikes, and when they fired]`
- **Mitigation — unverified:** `[confirm whether responders had documented steps or tooling to inspect and cancel blocking queries]`

### Open hypotheses (unconfirmed)

- **Reporting query placement / timeouts:** Whether the report query ran against the primary inventory database without a read replica or query timeout, or whether it ran unusually long relative to normal behavior.
- **Storefront isolation / fallback:** Whether blocked `stock_items` reads exhausted storefront request capacity or lacked cached/degraded fallback behavior, turning table contention into `503` responses.
- **Secondary effects:** Whether terminating the report query impacted any downstream reporting job, or whether other tables/services experienced degraded performance during the window.

## What went well

- **Direct mitigation restored service:** Terminating the blocking report query unblocked the migration and cleared storefront `503` errors without needing a manual rollback (`[confirm whether any side effects occurred]`).
- **Response and luck factors:** `[unverified — confirm what kept blast radius limited, e.g., alerting speed or traffic patterns, during the review meeting]`

## Action items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Update the migration deployment script to set an agreed bounded `lock_timeout` (`[timeout threshold]`) on every DDL run so blocked migrations fail fast instead of queueing behind active queries. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Add an automated peak-traffic gate to the deployment script that blocks DDL migrations during the configured peak window (`[peak start–end UTC]`) unless an explicit override is supplied. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Add an automated pre-flight check to the deployment script that inspects active queries on the target table and aborts before `ALTER TABLE` if any query exceeds `[max query age threshold]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add or update alerting for blocked DDL / table lock waits and storefront HTTP `503` spikes with defined thresholds, evaluation window, and paging destination (`[thresholds and route]`). | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Add a short procedure to the inventory DB runbook showing how to inspect lock waits and cancel either a queued DDL statement or a blocking report query. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Audit long-running report queries hitting the production inventory primary and record a decision (query timeout limit or read-replica routing) for any query exceeding `[duration threshold]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Add an automated CI/staging test confirming the deployment script applies `lock_timeout`, aborts when a concurrent query holds a conflicting lock, and rejects DDL during the configured peak window without an override. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification checklist (before finalizing)

1. Confirm exact UTC date and 24-hour UTC timestamps for report query start, migration start, `503` start, detection/acknowledgement, report query termination, migration completion, and `503` clearance; calculate outage duration, TTD, and TTM.
2. Assign the incident ID, severity level, author, and incident commander.
3. Pull exact HTTP `503` request count, peak error rate, affected customer/page-view count, and confirm whether checkout/writes, data integrity, or revenue were affected.
4. Record how the outage was detected (alert vs. manual check vs. customer report) and note any alert gaps or delays.
5. Verify why the report query ran during peak traffic, whether it targeted the primary DB with no timeout, and whether terminating it affected any downstream report consumers.
6. Confirm exact migration details (database engine/version, exact DDL statement) and agree on the `lock_timeout`, peak-hour UTC window, and pre-flight query-age thresholds to encode in the deployment script.
7. Confirm post-recovery health (no lingering errors, queued writes, or stale `stock_items` state).
8. Assign an owner, priority, due date, and ticket to every row in the action items table.
