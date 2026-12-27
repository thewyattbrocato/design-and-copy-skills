# Incident Postmortem: INC-2026-0814 — TarnQueue Connection Pool Saturation

| Field | Details |
| --- | --- |
| **Incident ID** | INC-2026-0814 |
| **Date** | 2026-11-12 |
| **Severity** | SEV-2 |
| **Status** | Resolved |
| **Service / Region** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |

## Summary

Between 09:10 UTC and 09:47 UTC on 2026-11-12 (37 minutes), a latency spike in the downstream PDF renderer triggered immediate, unthrottled retries in TarnQueue workers, saturating the shared PostgreSQL connection pool (max 200) and starving unrelated export queues. As a result, 18,400 scheduled export jobs were delayed by 15 to 41 minutes, and 312 jobs exhausted retries and moved to the dead-letter queue. Service recovered after the on-call engineer manually paused the PDF-render queue via the admin dashboard and enabled the existing 25-worker emergency concurrency cap; all 312 dead-letter jobs were replayed and confirmed complete by 10:15 UTC, with no data lost.

## Impact

| Dimension | Impact |
| --- | --- |
| **Impact window (UTC)** | 09:10–09:47 UTC (37 minutes) |
| **Delayed jobs** | 18,400 scheduled export jobs delayed by 15 to 41 minutes |
| **Dead-letter queue (DLQ)** | 312 jobs exhausted retries and moved to the DLQ; all 312 replayed successfully by 10:15 UTC |
| **Data loss** | None |
| **Recovery status** | Resolved; PDF-render queue resumed at capped concurrency at 09:47 UTC and DLQ replay completed at 10:15 UTC |

## Timeline (UTC)

All timestamps are 24-hour UTC and reflect verified incident records.

| Time (UTC) | Event |
| --- | --- |
| 09:05 | Downstream PDF renderer service experienced a brief network blip; response latency spiked from 120 ms to 4.8 s. |
| 09:10 | TarnQueue workers began timing out on PDF calls and retrying immediately with zero backoff and no jitter, opening new PostgreSQL connections on each retry to update job state. |
| 09:14 | PostgreSQL connection pool (max 200) reached 100% saturation; unrelated export jobs began failing connection acquisition. |
| 09:22 | Pager alert fired for `db_pool_wait_ms > 500` (configured with an 8-minute sustained-breach window). |
| 09:25 | On-call engineer acknowledged the page and followed the pool-saturation runbook; the runbook still listed a deprecated CLI flag removed in v2.4. |
| 09:33 | Engineer paused the PDF-render queue manually via the admin dashboard and enabled the existing emergency concurrency cap (25 workers). |
| 09:41 | PostgreSQL connection usage dropped below 60%; non-PDF exports resumed. |
| 09:47 | PDF renderer latency had returned to normal; PDF-render queue resumed at capped concurrency and backlog began clearing. |
| 10:15 | All 312 dead-letter jobs replayed and confirmed complete. |

## Detection, Response, and Recovery

Detection came via the `db_pool_wait_ms > 500` pager alert, configured with an 8-minute sustained-breach window.

| Metric | Elapsed Time | Interval (UTC) |
| --- | --- | --- |
| **Pool saturation to alert (detection lag)** | 8 minutes | 09:14–09:22 |
| **Impact start to alert** | 12 minutes | 09:10–09:22 |
| **Alert to acknowledgement** | 3 minutes | 09:22–09:25 |
| **Acknowledgement to mitigation applied** | 8 minutes | 09:25–09:33 |
| **Impact start to mitigation applied** | 23 minutes | 09:10–09:33 |
| **Mitigation applied to pool below 60%** | 8 minutes | 09:33–09:41 |
| **Total impact window** | 37 minutes | 09:10–09:47 |
| **Impact start to DLQ replay complete** | 65 minutes | 09:10–10:15 |

- **Detection delay:** The 8-minute sustained-breach window delayed paging for 8 minutes after PostgreSQL pool saturation reached 100% at 09:14 UTC.
- **Mitigation delay:** Following the pool-saturation runbook led to a deprecated CLI flag removed in v2.4, adding approximately 8 minutes before mitigation was applied via the admin dashboard at 09:33 UTC.

## Trigger and Contributing Factors

- **Trigger:** At 09:05 UTC, a brief network blip in the downstream PDF renderer service spiked response latency from 120 ms to 4.8 s.

| Lens | Contributing Factor |
| --- | --- |
| **Prevention** | Workers retried timed-out PDF renderer calls immediately with no exponential backoff, no jitter, and no circuit breaker. |
| **Recovery / blast radius** | Each retry opened a fresh PostgreSQL connection rather than reusing a scoped transaction or enforcing a per-queue pool limit, allowing one slow queue to saturate the 200-connection pool and starve unrelated export queues. |
| **Detection** | The `db_pool_wait_ms > 500` alert required an 8-minute sustained breach before paging, delaying detection by 8 minutes after saturation began. |
| **Mitigation** | The pool-saturation runbook referenced a deprecated CLI flag removed before v2.4, adding approximately 8 minutes to mitigation. |

## What Went Well

- The dead-letter queue preserved all 312 failed jobs with zero data loss; all 312 replayed successfully by 10:15 UTC.
- The existing emergency concurrency cap (25 workers) functioned as designed and reduced PostgreSQL connection usage below 60% within 8 minutes of being enabled (09:33–09:41 UTC).

## Action Items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| Prevent | Add exponential backoff with jitter and a circuit breaker to PDF renderer calls | Backend Core | P1 | 2026-11-26 | TQ-419 |
| Mitigate | Isolate per-queue DB connection pool budgets so one slow queue cannot starve others | Platform SRE | P1 | 2026-12-03 | TQ-420 |
| Detect | Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert | Platform SRE | P2 | 2026-11-19 | TQ-421 |
| Mitigate | Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check | Platform SRE | P2 | 2026-11-20 | TQ-422 |
