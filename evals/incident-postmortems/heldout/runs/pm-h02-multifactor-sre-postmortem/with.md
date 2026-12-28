# Incident Postmortem: INC-2026-0814 — TarnQueue PostgreSQL Connection Pool Saturation

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0814 |
| **Date** | 2026-11-12 |
| **Severity** | SEV-2 |
| **Status** | Resolved |
| **Service / Region** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |

## Summary

Between `09:10 UTC` and `09:47 UTC` on `2026-11-12` (37 minutes), a latency spike in the downstream PDF renderer caused TarnQueue workers to time out and retry immediately with zero backoff or jitter, opening a new PostgreSQL connection on each retry. The shared 200-connection pool reached 100% saturation at `09:14 UTC`, causing 18,400 scheduled export jobs (including unrelated non-PDF exports) to be delayed by 15 to 41 minutes and 312 jobs to exhaust retries into the dead-letter queue (DLQ). Mitigation succeeded after manually pausing the PDF-render queue via the admin dashboard and enabling the existing 25-worker emergency concurrency cap. All 312 DLQ jobs were replayed successfully by `10:15 UTC`, and no data was lost.

## Impact

- **Impact window:** `2026-11-12`, `09:10–09:47 UTC` (37 minutes)
- **Delayed jobs:** 18,400 scheduled export jobs delayed by 15 to 41 minutes
- **Dead-letter queue:** 312 jobs exhausted retries and moved to the DLQ; all 312 replayed and confirmed complete by `10:15 UTC`
- **Cross-queue impact:** Unrelated non-PDF export jobs failed PostgreSQL connection acquisition while the shared pool (max 200) was saturated
- **Data loss:** None
- **Current status:** Resolved

## Timeline (UTC)

All timestamps are verified events in 24-hour UTC on `2026-11-12`.

| Time (UTC) | Event |
| --- | --- |
| `09:05` | Downstream PDF renderer service experienced a brief network blip; response latency spiked from 120 ms to 4.8 s. |
| `09:10` | TarnQueue workers began timing out on PDF calls and retrying immediately with zero backoff and no jitter, opening new PostgreSQL connections on each retry to update job state. |
| `09:14` | PostgreSQL connection pool (max 200) reached 100% saturation; unrelated export jobs began failing connection acquisition. |
| `09:22` | Pager alert fired for `db_pool_wait_ms > 500` (configured with an 8-minute sustained-breach window). |
| `09:25` | On-call engineer acknowledged the page and followed the pool-saturation runbook; the runbook still listed a deprecated CLI flag removed in v2.4. |
| `09:33` | Engineer manually paused the PDF-render queue via the admin dashboard and enabled the existing emergency concurrency cap (25 workers). |
| `09:41` | PostgreSQL connection usage dropped below 60%; non-PDF exports resumed. |
| `09:47` | PDF renderer latency had returned to normal; queue resumed at capped concurrency and backlog began clearing. |
| `10:15` | All 312 dead-letter jobs replayed and confirmed complete. |

## Detection, Response, and Recovery

- **Detection method:** Automated pager alert on `db_pool_wait_ms > 500` (8-minute sustained-breach window).
- **Time to detect:** 8 minutes after pool saturation (`09:14` → `09:22 UTC`); 12 minutes after worker timeouts began (`09:10` → `09:22 UTC`).
- **Time to acknowledge:** 3 minutes (`09:22` → `09:25 UTC`).
- **Time to mitigate:** 8 minutes from acknowledgement (`09:25` → `09:33 UTC`) and 23 minutes from impact start (`09:10` → `09:33 UTC`). Mitigation was slowed by ~8 minutes because the pool-saturation runbook referenced a deprecated CLI flag removed in v2.4, requiring responders to pause the queue and cap concurrency manually via the admin dashboard.
- **Time to recover pool headroom:** 8 minutes after mitigation (`09:33` → `09:41 UTC`), when PostgreSQL connection usage dropped below 60% and non-PDF exports resumed.
- **Time to clear active degradation:** 37 minutes (`09:10` → `09:47 UTC`), when PDF renderer latency normalized and the queue resumed at capped concurrency.
- **Time to full replay completion:** 65 minutes from impact start (`09:10` → `10:15 UTC`), when all 312 DLQ jobs were confirmed complete.

## Trigger and Contributing Factors

- **Trigger:** At `09:05 UTC`, the downstream PDF renderer service experienced a brief network blip that spiked response latency from 120 ms to 4.8 s.

Contributing systemic factors allowed that brief downstream blip to escalate into a cross-queue outage and prolong recovery:

1. **Unthrottled retries (Prevention):** Workers retried timed-out PDF renderer calls immediately with no exponential backoff, jitter, or circuit breaker.
2. **Unisolated connection handling (Blast radius / Recovery):** Each retry opened a fresh PostgreSQL connection to update job state instead of reusing a scoped transaction or pool limit, allowing one slow queue to exhaust the 200-connection pool and starve all other queues.
3. **Delayed alert window (Detection):** The `db_pool_wait_ms > 500` alert required an 8-minute sustained breach, delaying detection by 8 minutes after saturation began.
4. **Stale runbook (Mitigation):** The pool-saturation runbook still listed a deprecated CLI flag removed in v2.4, adding ~8 minutes to mitigation before responders switched to manual admin dashboard controls.

## What Went Well

- **Zero data loss:** The dead-letter queue preserved all 312 jobs that exhausted retries, enabling complete replay by `10:15 UTC`.
- **Effective emergency control:** The existing emergency concurrency cap (25 workers) was ready to use and restored PostgreSQL connection usage below 60% within 8 minutes once applied.
- **Prompt acknowledgement:** The on-call engineer acknowledged the alert within 3 minutes (`09:22` → `09:25 UTC`) and pivoted to the admin dashboard when the documented CLI flag was unavailable.

## Action Items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Add exponential backoff with jitter and a circuit breaker to PDF renderer calls | Backend Core | P1 | 2026-11-26 | TQ-419 |
| `Mitigate` | Isolate per-queue DB connection pool budgets so one slow queue cannot starve others | Platform SRE | P1 | 2026-12-03 | TQ-420 |
| `Detect` | Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert | Platform SRE | P2 | 2026-11-19 | TQ-421 |
| `Mitigate` | Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check | Platform SRE | P2 | 2026-11-20 | TQ-422 |
