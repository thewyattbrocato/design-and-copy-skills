# Incident Postmortem: TarnQueue Export Delay & PostgreSQL Pool Saturation (INC-2026-0814)

| Field | Details |
| --- | --- |
| **Incident ID** | INC-2026-0814 |
| **Severity** | SEV-2 |
| **Date** | 2026-11-12 |
| **Status** | Resolved |
| **Service** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |
| **Impact Window** | 09:10–09:47 UTC (37 minutes) |

## Summary & Impact

On 2026-11-12, between 09:10 UTC and 09:47 UTC (37 minutes), a latency spike in the downstream PDF renderer service triggered immediate, unthrottled worker retries in TarnQueue. Each retry opened a new PostgreSQL connection, saturating the shared connection pool (max 200) and delaying unrelated export queues.

- **Delayed jobs:** 18,400 scheduled export jobs delayed by 15 to 41 minutes.
- **Dead-letter queue (DLQ):** 312 jobs exhausted retries and moved to the DLQ; all 312 were replayed successfully by 10:15 UTC.
- **Data loss:** None.

## Timeline (UTC)

| Time | Event |
| --- | --- |
| 09:05 | Downstream PDF renderer service experienced a brief network blip; response latency spiked from 120 ms to 4.8 s. |
| 09:10 | TarnQueue workers began timing out on PDF calls and retrying immediately with zero backoff and no jitter, opening new PostgreSQL connections on each retry to update job state. |
| 09:14 | PostgreSQL connection pool (max 200) reached 100% saturation; unrelated export jobs began failing connection acquisition. |
| 09:22 | Pager alert fired for `db_pool_wait_ms > 500` (configured with an 8-minute sustained-breach window). |
| 09:25 | On-call engineer acknowledged the page and followed the pool-saturation runbook; the runbook still listed a deprecated CLI flag removed in v2.4. |
| 09:33 | Engineer paused the PDF-render queue manually via the admin dashboard and enabled the existing emergency concurrency cap (25 workers). |
| 09:41 | PostgreSQL connection usage dropped below 60%; non-PDF exports resumed. |
| 09:47 | PDF renderer latency had returned to normal; queue resumed at capped concurrency and backlog began clearing. |
| 10:15 | All 312 dead-letter jobs replayed and confirmed complete. |

## Root Cause & Contributing Factors

**Trigger:** A brief network blip in the downstream PDF renderer at 09:05 UTC spiked response latency from 120 ms to 4.8 s.

The latency spike escalated into a multi-queue outage due to four system, alerting, and documentation factors:

1. **Unthrottled retries:** Workers retried timed-out PDF calls immediately without exponential backoff, jitter, or a circuit breaker.
2. **Unbounded shared database connections:** Each retry opened a fresh PostgreSQL connection instead of reusing a scoped transaction or per-queue pool limit, allowing one slow queue to saturate the 200-connection pool and starve all other queues.
3. **Delayed detection:** The `db_pool_wait_ms` alert (`> 500`) required an 8-minute sustained breach, delaying notification by 8 minutes after full pool saturation (09:14 to 09:22 UTC).
4. **Outdated runbook:** The pool-saturation runbook still referenced a deprecated CLI flag removed in v2.4, adding approximately 8 minutes to mitigation while switching to manual dashboard controls (09:25 to 09:33 UTC).

## What Went Well

- **Zero data loss:** The dead-letter queue preserved all 312 jobs that exhausted retries, and every job was replayed and confirmed complete by 10:15 UTC.
- **Effective emergency control:** The existing emergency concurrency cap (25 workers) was ready to use and restored PostgreSQL connection usage below 60% within 8 minutes of being applied (09:33 to 09:41 UTC).

## Agreed Action Items

| Action Item | Owner | Priority | Due Date | Ticket |
| --- | --- | --- | --- | --- |
| Add exponential backoff with jitter and a circuit breaker to PDF renderer calls | Backend Core | P1 | 2026-11-26 | TQ-419 |
| Isolate per-queue DB connection pool budgets so one slow queue cannot starve others | Platform SRE | P1 | 2026-12-03 | TQ-420 |
| Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert | Platform SRE | P2 | 2026-11-19 | TQ-421 |
| Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check | Platform SRE | P2 | 2026-11-20 | TQ-422 |
