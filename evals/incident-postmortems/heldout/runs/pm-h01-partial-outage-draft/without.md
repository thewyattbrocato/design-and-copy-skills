# Working Internal Postmortem: OspreyPay Webhook Delivery Outage

> **Status:** Working draft for review meeting (`2026-12-27`) — **not final.**  
> **Note:** Several critical facts (impact window, event/merchant counts, root cause, severity, and SLA exposure) are unverified. Unconfirmed items are marked **`[TBD]`** or **`[Unverified]`** and should not be treated as findings until checked against logs and metrics.

## Summary Metadata

| Field | Value |
| :--- | :--- |
| **Service / Event** | OspreyPay webhook delivery (`invoice.paid`; other event types `[TBD]`) |
| **Incident Date** | `2026-12-26` (UTC timestamps from available notes) |
| **Severity** | `[TBD]` |
| **First Failure** | `[TBD]` |
| **Alert Observed** | `16:42 UTC` (webhook worker queue depth > 50,000) |
| **Mitigation Started** | `16:51 UTC` |
| **Queue Drain Began** | `~16:58 UTC` |
| **Full Recovery** | `[TBD]` |
| **Affected Merchants** | `[TBD]` |
| **Delayed / Dropped Events** | `[TBD]` |
| **SLA Credits Applicable** | `[TBD]` |
| **Incident Commander / Responders** | `[TBD]` |
| **Review Meeting** | `2026-12-27` |

---

## Executive Summary

On `2026-12-26`, OspreyPay experienced a webhook delivery outage affecting `invoice.paid` events. Customers began reporting delayed or missing webhooks around midday (exact time and timezone `[TBD]`). At `16:42 UTC`, on-call saw an alert for webhook worker queue depth exceeding 50,000. At `16:51 UTC` (9 minutes later), the responder scaled the webhook worker pool from 4 to 12 replicas and paused a newly deployed signing-key cache rollout (commit `9c4e12a`). The queue began draining around `16:58 UTC` (~7 minutes after those actions).

**Root cause, full impact, severity, and SLA obligations remain unconfirmed.** A chat suggestion linking commit `9c4e12a` to a TLS handshake loop against the internal keystore has **not** been verified in logs and is tracked below strictly as an unconfirmed hypothesis.

---

## Impact

**Reported**
- Customers reported delayed or missing `invoice.paid` webhooks starting around midday (`[TBD: exact timestamp and timezone]`).
- Webhook worker queue depth exceeded 50,000 at `16:42 UTC` (peak depth `[TBD]`).

**Unknown / To Verify**
- Exact timestamp when webhook deliveries first began failing.
- Exact timestamp when the backlog finished draining and delivery returned to normal.
- Exact count of affected merchants.
- Exact count of delayed events and whether any events were permanently dropped (and, if so, how many).
- Whether webhook event types other than `invoice.paid` were affected.
- Assigned severity level.
- Whether SLA thresholds were breached and whether any SLA credits apply.

---

## Timeline (UTC)

| Time | Event | Status |
| :--- | :--- | :--- |
| `[TBD]` | Webhook deliveries first begin failing | Missing |
| `[TBD]` | Signing-key cache rollout (commit `9c4e12a`) deployed (and scope of rollout before pause) | Missing |
| `~Midday` (TZ `[TBD]`) | Customers begin reporting delayed or missing `invoice.paid` webhooks | Reported (unverified timestamp) |
| `16:42 UTC` | On-call sees alert: webhook worker queue depth > 50,000 | Reported |
| `16:51 UTC` | Responder scales webhook worker pool from 4 to 12 replicas and pauses rollout of commit `9c4e12a` | Reported |
| `~16:58 UTC` | Webhook worker queue begins draining | Reported (approximate) |
| `[TBD]` | Queue backlog finishes draining / deliveries fully recovered | Missing |

> **Attribution note:** Scaling from 4 to 12 replicas and pausing commit `9c4e12a` happened concurrently at `16:51 UTC`. The queue starting to drain around `16:58 UTC` does not by itself show which action drove recovery, or whether both were required.

---

## Root Cause & Hypotheses

**Confirmed Root Cause:** `[TBD — Not yet established]`

### Unconfirmed Hypothesis (Do Not Cite as Root Cause)
- **Signing-key cache rollout (`9c4e12a`) caused a TLS handshake loop against the internal keystore.**
  - *Source:* Informal guess in chat.
  - *Verification status:* **Unverified** — not yet checked in logs, traces, or metrics.
  - *Evidence needed to confirm or rule out:* Keystore TLS/connection logs, webhook worker error logs, deployment timing relative to first failure, and diff/behavior of commit `9c4e12a`.

### Other Possibilities to Rule Out During Investigation
- Insufficient worker capacity for an upstream traffic burst or retry storm (relevant given the concurrent 4 → 12 replica scale-up).
- Internal keystore latency or availability issue independent of commit `9c4e12a`.
- Downstream/merchant endpoint slowness or failures causing backlog buildup.
- An unrelated deploy, config change, or dependency failure around the same window.

---

## Response Review (Open Checkpoints)

- **Detection timing:** Customer reports began "around midday" while the `> 50,000` queue-depth alert was seen at `16:42 UTC`. Verify the exact gap between first failure, first customer report, alert fire time, and alert acknowledgment—and whether queue-depth or delivery-latency alerting should have triggered earlier.
- **Pause vs. rollback state:** Confirm whether pausing commit `9c4e12a` left any already-updated worker instances running that code, or whether it was also rolled back.
- **Current operational state:** Confirm current queue depth, whether the worker pool is still at 12 replicas, and whether `9c4e12a` remains paused.

---

## Missing Data & Questions for Tomorrow's Review

| Item Needed | Suggested Source | Owner | Status |
| :--- | :--- | :--- | :--- |
| Exact time webhooks first began failing | Delivery logs & queue/error metrics | `[TBD]` | Missing |
| Exact time backlog finished draining | Queue depth & delivery latency metrics | `[TBD]` | Missing |
| Exact timestamp and timezone for "around midday" customer reports | Support tickets / customer reports | `[TBD]` | Missing |
| Exact affected merchant count & event counts (delayed vs. dropped; `invoice.paid` vs. other events) | Webhook delivery database / event logs | `[TBD]` | Missing |
| Deploy time & current state of commit `9c4e12a` (paused vs. rolled back; how many instances ran it) | Deployment history & runtime state | `[TBD]` | Missing |
| Verification or falsification of the TLS handshake loop hypothesis | Worker logs, keystore logs, & code diff for `9c4e12a` | `[TBD]` | Unverified |
| Alert fire time, acknowledgement time, and peak queue depth | Alerting & monitoring history | `[TBD]` | Missing |
| Current worker replica count and plan for scaling back down (if still at 12) | Runtime metrics / deploy state | `[TBD]` | Missing |
| Severity classification | Internal severity policy (once impact/duration are known) | `[TBD]` | Missing |
| SLA breach & credit eligibility | Contract/SLA terms + verified impact window | `[TBD]` | Missing |
| Responder/author names for the final record | Incident records / chat | `[TBD]` | Missing |

---

## Candidate Follow-Ups (Pending Verification)

*Avoid locking in permanent remediation until root cause and detection timing are confirmed.*

- [ ] Backfill all `[TBD]` timeline, impact, severity, and SLA fields above before finalizing the postmortem — **Owner:** `[TBD]` | **Due:** `[TBD]`
- [ ] Pull worker and keystore logs covering the full incident window to confirm or rule out the `9c4e12a` TLS handshake loop hypothesis — **Owner:** `[TBD]` | **Due:** `[TBD]`
- [ ] Confirm safe state for commit `9c4e12a` (remain paused vs. roll back) before resuming rollout — **Owner:** `[TBD]` | **Due:** `[TBD]`
- [ ] Decide when/whether to scale the webhook worker pool back from 12 replicas once root cause and traffic levels are understood — **Owner:** `[TBD]` | **Due:** `[TBD]`
- [ ] Determine whether any missed/dropped `invoice.paid` events need replay or merchant notification — **Owner:** `[TBD]` | **Due:** `[TBD]`
- [ ] Review alerting thresholds and signals after quantifying the gap between first failure and `16:42 UTC` — **Owner:** `[TBD]` | **Due:** `[TBD]`
