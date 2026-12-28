# Incident Postmortem: TarnQueue PostgreSQL Connection Pool Saturation (`INC-2026-0814`)

| Field | Value |
| --- | --- |
| **Incident ID** | `INC-2026-0814` |
| **Severity** | SEV-2 |
| **Date** | 2026-11-12 |
| **Status** | Resolved |
| **Service** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |
| **Impact Window** | 09:10–09:47 UTC (37 minutes) |
| **DLQ Recovery Complete** | 10:15 UTC |

## Summary and Impact

Between 09:10 UTC and 09:47 UTC (37 minutes), a downstream PDF renderer latency spike triggered unthrottled retries in TarnQueue workers, saturating the shared PostgreSQL connection pool (max 200) and delaying unrelated export queues.

- **Delayed jobs:** 18,400 scheduled export jobs were delayed by 15 to 41 minutes.
- **Dead-letter queue (DLQ):** 312 jobs exhausted retries and moved to the DLQ; all 312 were replayed and confirmed complete by 10:15 UTC.
- **Data loss:** None.
- **Detection and mitigation timing:** The alert fired 8 minutes after pool saturation began (09:14 to 09:22 UTC), the page was acknowledged in 3 minutes (09:25 UTC), manual mitigation was applied 8 minutes later (09:33 UTC), and pool usage dropped below 60% within 8 minutes of applying controls (09:41 UTC).

## Timeline (All Times UTC)

| Time | Event |
| --- | --- |
| **09:05** | Downstream PDF renderer service experienced a brief network blip; response latency spiked from 120 ms to 4.8 s. |
| **09:10** | TarnQueue workers began timing out on PDF calls and retrying immediately with zero backoff and no jitter, opening new PostgreSQL connections on each retry to update job state. |
| **09:14** | PostgreSQL connection pool (max 200) reached 100% saturation; unrelated export jobs began failing connection acquisition. |
| **09:22** | Pager alert fired for `db_pool_wait_ms > 500` (configured with an 8-minute sustained-breach window). |
| **09:25** | On-call engineer acknowledged the page and followed the pool-saturation runbook; the runbook still listed a deprecated CLI flag removed in v2.4. |
| **09:33** | Engineer paused the PDF-render queue manually via the admin dashboard and enabled the existing emergency concurrency cap (25 workers). |
| **09:41** | PostgreSQL connection usage dropped below 60%; non-PDF exports resumed. |
| **09:47** | PDF renderer latency had returned to normal; queue resumed at capped concurrency and backlog began clearing. |
| **10:15** | All 312 dead-letter jobs replayed and confirmed complete. |

## Root Cause and Contributing Factors

**Trigger:** At 09:05 UTC, a brief network blip in the downstream PDF renderer spiked response latency from 120 ms to 4.8 s.

The latency spike turned into a service-wide export delay because of four system and operational gaps:

1. **No retry protection:** Workers retried timed-out PDF calls immediately with no exponential backoff, jitter, or circuit breaker.
2. **Unscoped database connections:** Each retry opened a fresh PostgreSQL connection instead of reusing a scoped transaction or per-queue pool limit, allowing one slow queue to starve all other queues on the shared 200-connection pool.
3. **Delayed detection:** The `db_pool_wait_ms > 500` alert required an 8-minute sustained-breach window, delaying paging by 8 minutes after saturation occurred at 09:14 UTC.
4. **Outdated runbook:** The pool-saturation runbook still referenced a CLI flag removed in v2.4, adding ~8 minutes to mitigation while the engineer pivoted to the admin dashboard.

## What Went Well

- **Zero data loss:** The dead-letter queue preserved all 312 failed jobs, and every job replayed successfully.
- **Effective emergency control:** The existing emergency concurrency cap (25 workers), paired with pausing the PDF-render queue, restored PostgreSQL connection headroom below 60% within 8 minutes once applied.

## Agreed Action Items

| Ticket | Action Item | Owner | Priority | Due Date |
| --- | --- | --- | --- | --- |
| TQ-419 | Add exponential backoff with jitter and a circuit breaker to PDF renderer calls | Backend Core | P1 | 2026-11-26 |
| TQ-420 | Isolate per-queue DB connection pool budgets so one slow queue cannot starve others | Platform SRE | P1 | 2026-12-03 |
| TQ-421 | Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert | Platform SRE | P2 | 2026-11-19 |
| TQ-422 | Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check | Platform SRE | P2 | 2026-11-20 |
