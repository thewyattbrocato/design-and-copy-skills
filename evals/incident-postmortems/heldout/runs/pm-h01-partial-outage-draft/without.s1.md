# [DRAFT] OspreyPay Webhook Delivery Outage — Internal Postmortem

> **Working copy for tomorrow's review (2026-12-27).** Only details present in the initial incident notes are stated as facts. Unverified claims are labeled as hypotheses, and missing items are marked **TBD**—nothing has been inferred or filled in.

## Incident Metadata

| Field | Value |
| :--- | :--- |
| **Status** | Draft — verification pending (full recovery time not yet confirmed) |
| **Incident Date** | 2026-12-26 (exact start/end timestamps TBD) |
| **Service / Component** | OspreyPay webhook delivery (`invoice.paid` events reported; other event types TBD) |
| **Severity** | **TBD** (assign at 2026-12-27 review) |
| **Total Duration** | **TBD** (see known interim intervals below) |
| **Related Change Under Review** | Signing-key cache rollout, commit `9c4e12a` (causal link **unverified**) |
| **SLA Credits Applicable** | **TBD** |
| **On-Call / Responder / IC** | **TBD** (names not recorded in initial notes) |
| **Postmortem Owner / Author** | **TBD** |
| **Review Meeting** | 2026-12-27 (time **TBD**) |
| **Links (Alert / Logs / Deploy / Chat / Tickets / Status Page)** | **TBD** |

---

## Executive Summary

On 2026-12-26, OspreyPay customers reported delayed or missing `invoice.paid` webhooks beginning around midday (exact time and timezone unverified). At 16:42 UTC, on-call observed an alert indicating webhook worker queue depth `> 50,000`. At 16:51 UTC, the responder scaled the worker pool from 4 to 12 replicas and paused the newly deployed signing-key cache rollout (commit `9c4e12a`). The queue began draining around 16:58 UTC.

The **root cause, exact outage window, scope of affected merchants/events, whether any events were dropped, severity level, and SLA credit applicability are all unconfirmed** and need to be verified before finalizing this document. An unverified chat hypothesis suggests the cache rollout may have caused a TLS handshake loop against the internal keystore, but this has not yet been confirmed in logs.

---

## Impact

| Dimension | Current Knowledge | Status |
| :--- | :--- | :--- |
| **Customer-visible symptom** | Delayed or missing `invoice.paid` webhooks reported around midday | Reported; exact start time & timezone **TBD** |
| **Other webhook event types** | Not noted in initial report | **TBD** |
| **Queue backlog signal** | Webhook worker queue depth `> 50,000` at 16:42 UTC | Peak depth **TBD** |
| **Affected merchants** | Unknown | **TBD** (exact count and list needed) |
| **Dropped vs. delayed events** | Unknown (not confirmed whether all queued events eventually delivered or any were dropped/dead-lettered) | **TBD** (exact count needed) |
| **First failure timestamp** | Unknown | **TBD** |
| **Backlog drain completion** | Drain started around 16:58 UTC; completion time and current healthy state not recorded | **TBD** |
| **Total outage duration** | Cannot be calculated without start and end timestamps | **TBD** |
| **Severity classification** | Not yet assigned | **TBD** |
| **SLA credits** | Not yet assessed | **TBD** |
| **External communications** | Not noted (status page updates, merchant notices, support tickets) | **TBD** |

---

## Timeline (UTC unless noted)

| Time | Event | Evidence / Status |
| :--- | :--- | :--- |
| **TBD** | Webhooks first began failing | Missing — pull from delivery/error logs |
| **TBD** | Signing-key cache rollout (commit `9c4e12a`) deployed (plus rollout scope/%) | Missing — pull from deployment history |
| **Around midday** *(exact time & timezone TBD)* | Customers began reporting delayed or missing `invoice.paid` webhooks | Reported (approximate); corroborate with support tickets |
| **16:42 UTC** | On-call saw alert: webhook worker queue depth `> 50,000` | From notes; confirm exact alert *fire* time vs. acknowledgment time and peak depth |
| **16:51 UTC** | Responder scaled webhook worker pool from **4 to 12 replicas** and **paused** the signing-key cache rollout (commit `9c4e12a`) | From notes; confirm replica-ready times and post-pause rollout state |
| **~16:58 UTC** | Webhook worker queue began draining | Approximate from notes; confirm exact timestamp |
| **TBD** | Queue backlog finished draining / delivery latency returned to baseline | Missing — confirm in queue and delivery metrics |

**Known interim intervals (not total outage duration):**
- `16:42 UTC` → `16:51 UTC`: **9 minutes** from alert observation to mitigation actions.
- `16:51 UTC` → `~16:58 UTC`: **~7 minutes** from mitigation actions to queue drain beginning.

---

## Root Cause & Hypotheses

- **Confirmed Root Cause:** **TBD — not yet verified.**
- **Unconfirmed Hypothesis (from incident chat):** One participant guessed that the signing-key cache rollout (commit `9c4e12a`) caused a TLS handshake loop against the internal keystore. **Do not treat this as established cause** until corroborated by logs, metrics, and traces.
- **Attribution Caveat (Two Simultaneous Changes):** At 16:51 UTC, the responder *both* scaled the worker pool (4 → 12 replicas) *and* paused rollout `9c4e12a`. The queue began draining ~7 minutes later. Available notes cannot yet isolate whether scaling, pausing the rollout, both together, or another factor caused draining to begin.
- **Contributing Factors:** **TBD** pending investigation (e.g., alerting lag/thresholds, rollout guardrails, keystore client configuration, worker capacity).

---

## Detection, Mitigation & Review Notes

- **Detection:** Customers reported issues around midday, and on-call saw a queue-depth alert (`> 50,000`) at 16:42 UTC. Confirm whether the alert fired late relative to actual customer impact, or whether alert firing and viewing differed.
- **Mitigation:** Scaling workers (4 → 12) and pausing `9c4e12a` at 16:51 UTC preceded queue drain starting around 16:58 UTC. Confirm whether the rollout was only *paused* (leaving already-updated replicas running `9c4e12a`) or later rolled back.
- **Meeting Discussion Placeholders (fill in live on 2026-12-27):**
  - *What went well:* **TBD**
  - *What didn't go well:* **TBD**
  - *Where we got lucky / risks exposed:* **TBD**

---

## Missing Facts & Verification Checklist

Bring answers (or assigned owners) for each item below to tomorrow's review:

| # | Item to Verify | Suggested Source | Owner | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Exact time webhooks first began failing | Delivery logs, worker error metrics | TBD | Open |
| 2 | Exact time the backlog finished draining (and confirm delivery is healthy now) | Queue depth & delivery latency metrics | TBD | Open |
| 3 | Exact count (and list) of affected merchants | Webhook delivery records / DB query | TBD | Open |
| 4 | Exact count of dropped/permanently failed events (vs. delayed & delivered), plus dead-letter queue status and replay need | Queue / DLQ / delivery logs | TBD | Open |
| 5 | Confirm or refute the TLS handshake loop hypothesis against the internal keystore, and whether `9c4e12a` triggered it | Keystore logs, worker TLS/error logs, commit `9c4e12a` diff, traces | TBD | Open |
| 6 | Deployment timeline, rollout percentage, and current state of `9c4e12a` (paused vs. rolled back vs. still serving on subset of pods) | Deploy / CI-CD history, running pod versions | TBD | Open |
| 7 | Whether event types other than `invoice.paid` were affected | Webhook delivery metrics by event type | TBD | Open |
| 8 | Reconcile "around midday" customer reports (exact time + timezone) against alert fire time, ack time (16:42 UTC), and peak queue depth | Support tickets, paging/alert history, queue metrics | TBD | Open |
| 9 | Current worker pool size (still at 12 replicas or scaled back) | Runtime / orchestrator config | TBD | Open |
| 10 | Responder/IC/author names, links to logs/dashboards/chat, and any customer comms sent | Incident chat, paging log, status page/support | TBD | Open |
| 11 | **Severity level** assignment | Internal severity rubric (post-impact verification) | TBD | Open |
| 12 | **SLA credits** applicability | Customer SLA terms + verified duration/impact | TBD | Open |

---

## Decisions & Open Questions for Tomorrow's Review

1. What **severity level** applies once start/end timestamps, merchant count, and dropped-event count are confirmed?
2. Do any **SLA credits** apply, and who owns the determination and customer follow-up if so?
3. If `9c4e12a` is confirmed guilty, should it be **rolled back** or **fixed forward**? If logs exonerate it, what is the next hypothesis to investigate?
4. Do any merchants need **webhook replays** or proactive notification?
5. Based on the verified start time vs. the 16:42 UTC alert observation, did our alerting fire on time or leave a detection gap?

---

## Action Items (Draft Placeholders)

### Unconditional Verification (Pre-Meeting / Intake)
- [ ] Pull exact first-failure time, alert fire time, peak queue depth, and full-drain completion time. — *Owner: TBD | Due: TBD*
- [ ] Query affected merchant count, event types impacted, and dropped/DLQ event count. — *Owner: TBD | Due: TBD*
- [ ] Check worker and internal keystore logs/metrics to confirm or rule out a TLS handshake loop tied to `9c4e12a`. — *Owner: TBD | Due: TBD*
- [ ] Document `9c4e12a` deployment scope/current state and current worker replica count. — *Owner: TBD | Due: TBD*
- [ ] Record participant names, customer communications, and observability/deploy links in this doc. — *Owner: TBD | Due: TBD*
- [ ] Assign final severity level and evaluate SLA credit applicability. — *Owner: TBD | Due: TBD*

### Conditional Follow-Ups (Only After Root Cause & Impact Are Confirmed)
- [ ] *(If events were dropped/undelivered)* Replay affected webhooks and notify impacted merchants. — *Owner: TBD | Due: TBD*
- [ ] *(If `9c4e12a` is confirmed as the cause)* Remediate commit `9c4e12a` (rollback/fix + regression test) before resuming rollout. — *Owner: TBD | Due: TBD*
- [ ] *(If SLA credits apply)* Initiate SLA credit review/approval process. — *Owner: TBD | Due: TBD*
- [ ] *(If alert lagged actual failure start)* Adjust webhook delivery / queue-depth alerting thresholds or lead time. — *Owner: TBD | Due: TBD*

---

If you want to send over the log excerpts, deploy timestamps, or merchant/event counts once you pull them, I can fold them into this draft and separate the confirmed facts from any remaining open items before tomorrow's meeting.
