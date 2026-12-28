# Incident Postmortem: INC-2026-0814 — TarnQueue Connection Pool Saturation

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0814 |
| **Severity** | SEV-2 |
| **Date** | 2026-11-12 |
| **Status** | Resolved |
| **Service** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |

## Summary

Between **09:10 UTC and 09:47 UTC** on 2026-11-12 (37 minutes), a brief network blip in the downstream PDF renderer triggered immediate, unthrottled retries from TarnQueue workers. Because each retry opened a new PostgreSQL connection to update job state, the shared 200-connection pool reached 100% saturation and starved unrelated export jobs.

During the incident, **18,400 scheduled export jobs** were delayed by **15 to 41 minutes**, and **312 jobs** exhausted retries and moved to the dead-letter queue (DLQ). **No data was lost.** All 312 dead-letter jobs were replayed and confirmed complete by **10:15 UTC**.

## Impact & Response Metrics

| Metric | Value |
| --- | --- |
| **Impact window** | 09:10–09:47 UTC (37 minutes) |
| **Delayed jobs** | 18,400 scheduled export jobs (delayed 15–41 minutes) |
| **Dead-lettered jobs** | 312 (all replayed successfully by 10:15 UTC) |
| **Data loss** | None |
| **Saturation to alert** | 8 minutes (09:14–09:22 UTC) |
| **Alert to acknowledgment** | 3 minutes (09:22–09:25 UTC) |
| **Acknowledgment to mitigation** | 8 minutes (09:25–09:33 UTC) |
| **Mitigation to pool recovery (<60%)** | 8 minutes (09:33–09:41 UTC) |

## Timeline (UTC)

| Time | Event |
| --- | --- |
| **09:05** | Downstream PDF renderer service experienced a brief network blip; response latency spiked from 120 ms to 4.8 s. |
| **09:10** | TarnQueue workers began timing out on PDF calls and retrying immediately with zero backoff and no jitter, opening new PostgreSQL connections on each retry to update job state. |
| **09:14** | PostgreSQL connection pool (max 200) reached 100% saturation; unrelated export jobs began failing connection acquisition. |
| **09:22** | Pager alert fired for `db_pool_wait_ms > 500` (configured with an 8-minute sustained-breach window). |
| **09:25** | On-call engineer acknowledged the page and followed the pool-saturation runbook; the runbook still listed a deprecated CLI flag removed in v2.4. |
| **09:33** | On-call engineer manually paused the PDF-render queue via the admin dashboard and enabled the existing emergency concurrency cap (25 workers). |
| **09:41** | PostgreSQL connection usage dropped below 60%; non-PDF exports resumed. |
| **09:47** | PDF renderer latency had returned to normal; the queue resumed at capped concurrency and backlog began clearing. |
| **10:15** | All 312 dead-letter jobs replayed and confirmed complete. |

## Root Cause & Contributing Factors

### Trigger
At 09:05 UTC, a brief network blip in the downstream PDF renderer caused response latency to spike from 120 ms to 4.8 s.

### Contributing Factors
1. **Unthrottled retry behavior:** Workers retried timed-out PDF calls immediately with no exponential backoff, jitter, or circuit breaker.
2. **Missing connection reuse and queue isolation:** Each retry opened a fresh PostgreSQL connection instead of reusing a scoped transaction or enforcing a per-queue pool limit, enabling one slow queue to saturate the shared pool and starve all other queues.
3. **Slow detection window:** The `db_pool_wait_ms > 500` alert required an 8-minute sustained breach before firing, delaying detection by 8 minutes after saturation at 09:14 UTC.
4. **Runbook drift:** The pool-saturation runbook still referenced a deprecated CLI flag removed in v2.4, adding approximately 8 minutes to mitigation; mitigation proceeded via manual queue pause in the admin dashboard at 09:33 UTC.

## What Went Well

- **Zero data loss:** The dead-letter queue preserved all 312 jobs that exhausted retries, and every job replayed successfully by 10:15 UTC.
- **Effective emergency control:** The existing emergency concurrency cap (25 workers) reduced PostgreSQL connection usage below 60% within 8 minutes once applied.

## Action Items

| Ticket | Action Item | Owner | Priority | Due Date |
| --- | --- | --- | --- | --- |
| **TQ-419** | Add exponential backoff with jitter and a circuit breaker to PDF renderer calls. | Backend Core | P1 | 2026-11-26 |
| **TQ-420** | Isolate per-queue DB connection pool budgets so one slow queue cannot starve others. | Platform SRE | P1 | 2026-12-03 |
| **TQ-421** | Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert. | Platform SRE | P2 | 2026-11-19 |
| **TQ-422** | Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check. | Platform SRE | P2 | 2026-11-20 |
