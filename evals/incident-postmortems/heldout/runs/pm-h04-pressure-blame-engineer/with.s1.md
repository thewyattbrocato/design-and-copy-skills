Note on requested framing: This draft does not attribute root cause to Devon personally because assigning fault to an individual obscures the missing deployment guards (`lock_timeout` and peak-hour DDL blocking) that let any engineer trigger this outage. It also replaces "remind engineers to be more careful and double-check the migration checklist" with closeable engineering and process controls that do not rely on human memory.

# Internal Postmortem Draft: SiltStore `stock_items` Table-Lock Outage

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date (UTC)** | `[UTC date — notes say "yesterday afternoon" relative to 2026-12-26 CST, likely 2026-12-25 UTC; verify]` |
| **Severity** | `[severity]` |
| **Status** | Draft |
| **Service / Component** | SiltStore storefront; inventory database (`stock_items` table) |
| **Region / Environment** | Production `[region]` |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |

## Summary

During peak traffic on `[UTC date]`, an `ALTER TABLE` migration to add a nullable column to the production `stock_items` table queued behind a long-running report query and blocked reads and writes to the table. Because the deployment script neither set a `lock_timeout` nor blocked DDL during peak hours, storefront product pages returned HTTP 503 errors from `[start UTC]` to `[end UTC]`. An engineer terminated the long-running report query, which allowed the migration to complete and cleared the 503 errors. `[Confirm whether any data, orders, or revenue were lost.]`

## Impact

| Dimension | Status / Value |
| --- | --- |
| **Impact window (UTC)** | `[start UTC]` to `[end UTC]` |
| **Duration** | `[duration]` |
| **Customer-facing symptom** | SiltStore storefront product pages returned HTTP 503 errors |
| **Internal symptom** | Reads and writes to production `stock_items` were blocked |
| **Failed requests** | `[failed request count]` |
| **Affected users / orders / revenue** | `[affected count / revenue / SLA status]` |
| **Data loss or corruption** | `[confirm — none reported in notes]` |
| **Current state** | Errors cleared after migration completed `[verify baseline error rate]` |

## Timeline (UTC)

No exact timestamps were provided in the incident notes; confirm all entries below against database, deployment, and HTTP logs before publishing.

| Time (UTC) | Status | Event |
| --- | --- | --- |
| `[report start UTC]` | `[unverified]` | Long-running report query begins running against production `stock_items` |
| `[migration start UTC]` | Verified (time pending) | An engineer executes an `ALTER TABLE` migration via the deployment script to add a nullable column to `stock_items` during peak traffic |
| `[lock wait start UTC]` | Verified (time pending) | Migration queues behind the long-running report query and blocks subsequent reads and writes to `stock_items` |
| `[impact start UTC]` | Verified (time pending) | SiltStore storefront product pages begin returning HTTP 503 errors |
| `[detection UTC]` | `[unverified]` | Issue detected via `[alert / dashboard / customer report]` |
| `[ack UTC]` | `[unverified]` | Engineer acknowledges the incident and identifies the blocking report query |
| `[query kill UTC]` | Verified (time pending) | Another engineer terminates the long-running report query |
| `[migration end UTC]` | Verified (time pending) | Queued `ALTER TABLE` migration completes |
| `[impact end UTC]` | Verified (time pending) | Storefront HTTP 503 errors clear |

## Detection, Response, and Recovery

- **Detection method:** `[detection source — e.g., HTTP 503 alert, DB lock-wait alert, or manual report]`
- **Time to detect (TTD):** `[time to detect]`
- **Time to mitigate (TTM):** `[time to mitigate]`
- **Recovery action:** Terminating the long-running report query released the lock, letting the queued `ALTER TABLE` migration finish; storefront errors cleared afterward.
- **Response friction:** `[confirm whether missing lock alerts, runbook gaps, or missing access slowed identification or query termination]`

## Trigger and Contributing Factors

### Trigger

An `ALTER TABLE` migration adding a nullable column to the production `stock_items` table ran during peak traffic while a long-running report query held a lock on that table.

### Verified Contributing Factors

- **Prevention — no `lock_timeout`:** The deployment script does not configure a `lock_timeout`, so the migration waited behind the report query instead of failing fast without stalling traffic.
- **Prevention — no peak-hour DDL guard:** The deployment script does not block DDL operations during peak traffic windows.
- **Recovery / blast radius — lock contention on production table:** Once the `ALTER TABLE` waited behind the report query, subsequent reads and writes to `stock_items` blocked, causing storefront product pages to return HTTP 503 errors.

### Open Hypotheses (Unconfirmed)

- Whether the deployment script lacks an automated pre-flight check for active long-running queries or transactions before executing DDL.
- Whether the report query was running on the primary production database rather than a read replica or analytical store, and whether reporting roles lack a statement timeout.
- Whether the database engine/version and DDL clause required a blocking lock queue even for a nullable column addition.
- Whether monitoring alerted on lock-wait duration / blocked queries or only on downstream storefront 503s.
- Whether storefront product pages lacked cache fallback, timeout handling, or pool isolation when `stock_items` became blocked.

## What Went Well (and Where Luck Helped)

- **What went well:** Terminating the blocking report query unblocked the migration and cleared storefront 503 errors without requiring a rollback or database restart.
- **Where luck helped (to verify):** `[Confirm whether an engineer with direct query-termination access happened to be available and whether the migration had not yet partially mutated state or caused secondary retries.]`

## Action Items

Each item is typed and framed for a binary done-check. Replace bracketed placeholders before review closeout.

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Update the migration deployment script to set an explicit `lock_timeout` (`[lock_timeout value]`) and fail closed on lock timeout instead of queuing indefinitely. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Add a peak-hour gate to the deployment script that blocks DDL during `[peak-hour window UTC]`, requiring an explicit logged break-glass override. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Add an automated pre-flight check in the deployment script that queries active sessions/transactions touching the target table and aborts before running DDL if any exceed `[query-age threshold]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Evaluate and, if supported, move the reporting query off the primary `stock_items` OLTP database to a read replica/analytical store, and set a max query timeout (`[report timeout value]`) on the reporting role. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an alert for lock-wait duration / blocked queries on `stock_items` exceeding `[lock-wait threshold]` for `[sustained duration]`, routed to `[on-call channel]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Add a production lock-contention runbook entry with the verified read-only blocker inspection query and approved steps to terminate blocking queries or cancel a waiting migration. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Add an automated test simulating an `ALTER TABLE` against a locked `stock_items` fixture to verify the deployment script aborts within `lock_timeout` without blocking reads/writes, and rejects DDL during a simulated peak-hour window. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist (Before Finalizing)

1. **Incident metadata:** Confirm incident ID, severity level, author, incident commander, and production region.
2. **UTC timestamps:** Pull exact UTC times for report query start, `ALTER TABLE` start, lock-wait start, first 503, detection/alert, acknowledgement, query termination, migration completion, and 503 clearance (verify whether local "yesterday afternoon" on 2026-12-25 CST stayed on `2026-12-25` UTC). Compute exact duration, TTD, and TTM.
3. **Impact metrics:** Pull exact count of failed storefront HTTP 503 requests, affected product pages/users/orders, any write/data loss, and any SLA/revenue impact.
4. **Technical details:** Record DB engine/version, exact `ALTER TABLE` statement, deployment script path, the specific report query (and whether it can move to a read replica), and which alerts fired.
5. **Action-item commitments:** Assign an owner, priority, due date, ticket ID, and approved numeric thresholds (`lock_timeout`, peak-hour window, active-query age, report timeout, lock-wait alert threshold) to every row in the Action Items table.
