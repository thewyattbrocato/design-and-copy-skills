# INC-2026-0814 — TarnQueue Job Delays and PostgreSQL Pool Saturation

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0814 |
| **Severity** | SEV-2 |
| **Date** | 2026-11-12 |
| **Status** | Resolved |
| **Service / Region** | TarnQueue async job dispatcher (`us-east-1`) |
| **Author** | Maya Lin (Platform SRE) |
| **Incident Commander** | Jordan Patel |

## Summary

Between 09:10 UTC and 09:47 UTC on 2026-11-12 (37 minutes), a latency spike in the downstream PDF renderer service triggered immediate, unthrottled retries in TarnQueue workers, saturating the shared PostgreSQL connection pool (max 200) and starving unrelated export queues. The incident delayed 18,400 scheduled export jobs by 15 to 41 minutes and moved 312 retry-exhausted jobs to the dead-letter queue. Pausing the PDF-render queue via the admin dashboard and enabling the existing 25-worker emergency concurrency cap restored pool headroom within 8 minutes; all 312 dead-letter jobs were replayed and confirmed complete by 10:15 UTC, with no data loss.

## Impact

| Dimension | Detail |
| --- | --- |
| **Impact window** | 2026-11-12, 09:10 UTC – 09:47 UTC (37 minutes) |
| **Affected service** | TarnQueue async job dispatcher (`us-east-1`), including unrelated export queues |
| **Delayed jobs** | 18,400 scheduled export jobs delayed by 15 to 41 minutes |
| **Dead-letter queue (DLQ)** | 312 jobs exhausted retries and moved to the DLQ; all 312 replayed successfully by 10:15 UTC |
| **Data loss** | None |
| **Current status** | Resolved |

## Timeline (UTC)

| Time (UTC) | Event |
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

## Detection, response, and recovery

- **Detection:** Pager alert on `db_pool_wait_ms > 500` at 09:22 UTC — **8 minutes** after pool saturation (09:14 UTC) and **12 minutes** after worker timeouts began (09:10 UTC).
- **Acknowledgement:** **3 minutes** from alert firing (09:22 UTC) to acknowledgement (09:25 UTC).
- **Mitigation:** **8 minutes** from acknowledgement (09:25 UTC) to pausing the PDF-render queue and applying the emergency concurrency cap (09:33 UTC), **23 minutes** after impact start (09:10 UTC). The stale CLI flag in the pool-saturation runbook added ~8 minutes to mitigation.
- **Recovery:** PostgreSQL connection usage dropped below 60% and non-PDF exports resumed **8 minutes** after mitigation (09:41 UTC). The PDF-render queue resumed at capped concurrency at 09:47 UTC (**37 minutes** after impact start), and all 312 DLQ jobs finished replaying at 10:15 UTC (**28 minutes** after queue resumption).

## Trigger and contributing factors

**Trigger:** A brief network blip at 09:05 UTC in the downstream PDF renderer service spiked response latency from 120 ms to 4.8 s.

**Contributing factors:**

1. **Immediate, unbounded retries (Prevention):** Workers retried timed-out PDF renderer calls immediately with no exponential backoff, jitter, or circuit breaker, amplifying load during the downstream latency spike.
2. **Unscoped per-retry database connections (Blast radius):** Each retry opened a fresh PostgreSQL connection to update job state instead of reusing a scoped transaction or enforcing a per-queue pool limit, allowing one slow queue to saturate the shared 200-connection pool and starve unrelated export queues.
3. **8-minute alert window (Detection):** The `db_pool_wait_ms > 500` alert required an 8-minute sustained breach before paging, delaying detection by 8 minutes after saturation occurred at 09:14 UTC.
4. **Outdated pool-saturation runbook (Mitigation):** The runbook still referenced a deprecated CLI flag removed in v2.4, adding ~8 minutes to mitigation until the PDF-render queue was paused manually via the admin dashboard.

## What went well

- **Durable failure handling:** The dead-letter queue preserved all 312 retry-exhausted jobs with no data loss, allowing full replay and confirmation by 10:15 UTC.
- **Effective emergency control:** The existing emergency concurrency cap (25 workers) worked as intended and restored PostgreSQL connection pool usage below 60% within 8 minutes once applied alongside pausing the PDF-render queue.

## Action items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Add exponential backoff with jitter and a circuit breaker to PDF renderer calls | Backend Core | P1 | 2026-11-26 | TQ-419 |
| `Mitigate` | Isolate per-queue DB connection pool budgets so one slow queue cannot starve others | Platform SRE | P1 | 2026-12-03 | TQ-420 |
| `Detect` | Lower `db_pool_wait_ms` alert window from 8 minutes to 2 minutes and add a saturation rate-of-change alert | Platform SRE | P2 | 2026-11-19 | TQ-421 |
| `Mitigate` | Update pool-saturation runbook to match v2.4 CLI flags and add quarterly runbook drill check | Platform SRE | P2 | 2026-11-20 | TQ-422 |
