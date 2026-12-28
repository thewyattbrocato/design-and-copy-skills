Here is a working draft for tomorrow's review meeting (2026-12-27). Every unverified detail is marked **TBD**, and the chat theory is separated from confirmed facts so nothing unconfirmed gets treated as established.

---

# Working Internal Postmortem — OspreyPay Webhook Delivery Outage

| Field | Value |
| :--- | :--- |
| **Service / Scope** | OspreyPay webhook delivery (`invoice.paid` reported; other event types **TBD**) |
| **Incident Date** | 2026-12-26 |
| **Document Status** | **Draft — Pre-Review** (partial notes; verification incomplete) |
| **Incident Status** | **TBD** (queue *began* draining ~16:58 UTC; full drain completion unconfirmed) |
| **Severity** | **TBD** |
| **Incident ID / Ticket** | **TBD** |
| **On-Call Responder / IC** | **TBD** |
| **Author / Review Owner** | **TBD** |
| **Review Meeting** | 2026-12-27 |
| **SLA Credits Applicable** | **TBD** |

---

## Summary

On 2026-12-26, customers reported delayed or missing `invoice.paid` webhooks on OspreyPay ("around midday"; exact timestamp and timezone **TBD**). At **16:42 UTC**, on-call saw an alert indicating webhook worker queue depth exceeded **50,000**. At **16:51 UTC**, the responder scaled the webhook worker pool from **4 to 12 replicas** and **paused** a newly deployed signing-key cache rollout (commit `9c4e12a`). The queue began draining around **16:58 UTC**.

Root cause, exact failure start time, full recovery time, affected merchant count, dropped event count, severity, and SLA credit applicability are **not yet verified**.

---

## Impact & Scope

| Dimension | Current Knowledge | Verification Status |
| :--- | :--- | :--- |
| **Customer-visible symptom** | Delayed or missing `invoice.paid` webhooks | Reported (exact scope **TBD**) |
| **Other webhook event types** | Unknown whether non-`invoice.paid` events were affected | **TBD** |
| **Affected merchants** | Not yet counted | **TBD** |
| **Dropped vs. delayed events** | Not yet counted (separate retried/delivered late vs. permanently dropped) | **TBD** |
| **Peak queue depth** | Confirmed **> 50,000** when alert was seen at 16:42 UTC; peak value unknown | **TBD** |
| **Total outage duration** | Cannot be calculated until start and full-drain timestamps are verified | **TBD** |
| **Severity level** | Not yet assigned | **TBD** |
| **SLA credits** | Applicability not yet determined | **TBD** |
| **Customer communications** | Not documented in current notes | **TBD** |

---

## Timeline (2026-12-26)

| Time | Event | Status / Notes |
| :--- | :--- | :--- |
| **TBD** | Webhooks first began failing | **Missing** — need first failure timestamp in logs/metrics |
| **Around midday** *(tz & exact time TBD)* | Customers started reporting delayed or missing `invoice.paid` webhooks | **Reported (approximate)** — do not assume this was local time vs. UTC |
| **TBD** | Signing-key cache rollout (commit `9c4e12a`) deployed | **Missing** — confirm deploy time, rollout %, and relation to first failures |
| **16:42 UTC** | On-call saw alert: webhook worker queue depth > 50,000 | **Confirmed (from notes)** — also verify when the alert *fired* vs. when it was seen |
| **16:51 UTC** | Responder scaled worker pool from 4 to 12 replicas **and** paused signing-key cache rollout (commit `9c4e12a`) | **Confirmed (from notes)** — note: rollout was *paused*, not confirmed rolled back |
| **~16:58 UTC** | Queue began draining | **Approximate (from notes)** — exact timestamp **TBD** |
| **TBD** | Backlog finished draining / normal delivery restored | **Missing** — do not mark resolved until confirmed |

**Observed intervals (verified subset only — not total outage duration):**
- Alert seen → mitigation taken: **9 minutes** (16:42 UTC → 16:51 UTC)
- Mitigation taken → queue began draining: **~7 minutes** (16:51 UTC → ~16:58 UTC, approximate)
- Time to detect (TTD) and time to full recovery (MTTR): **TBD**

---

## Root Cause & Contributing Factors

- **Confirmed root cause:** **TBD — not yet verified.**
- **Unconfirmed hypothesis (from chat):** The newly deployed signing-key cache rollout (commit `9c4e12a`) may have caused a TLS handshake loop against the internal keystore.
  - *Status:* **Unconfirmed.** No log evidence has been verified yet.
  - *What confirms or rules it out:* Worker and internal keystore logs spanning rollout start through drain completion; TLS handshake/error rates and keystore load metrics; commit `9c4e12a` diff and rollout timestamps relative to first webhook failures.
- **Attribution caveat:** Worker scaling (4 → 12 replicas) and pausing commit `9c4e12a` both occurred at **16:51 UTC**. Current notes cannot distinguish whether draining around 16:58 UTC resulted from added capacity, pausing the rollout, both, or an unrelated change.

---

## Detection, Mitigation & Current State

- **Detection:** Queue depth alert (> 50,000) seen by on-call at 16:42 UTC. Confirm whether customer reports preceded the alert once the "around midday" timestamp and timezone are pinned down, and whether earlier delivery-failure or latency signals existed.
- **Mitigation (16:51 UTC):** Scaled webhook worker pool from 4 to 12 replicas; paused rollout of commit `9c4e12a`.
- **Open operational checks:**
  - Exact time the backlog finished draining (and whether it has finished).
  - Whether any replicas are still running commit `9c4e12a`, or whether it was rolled back after 16:51 UTC.
  - Whether worker pool remains at 12 replicas or should be adjusted.
  - Whether any failed/missing `invoice.paid` events require manual replay or backfill.

---

## Open Verification Items (Required to Complete Postmortem)

| # | Missing / Unverified Item | Specific Question to Answer | Owner | Due |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Exact failure start time | When did webhook deliveries first begin failing or queuing above baseline? | **TBD** | **TBD** |
| 2 | Exact "midday" report time | What were the exact timestamps (with timezone) of the first customer reports, and did they precede the 16:42 UTC alert? | **TBD** | **TBD** |
| 3 | Alert fire vs. seen time | Did the queue depth > 50,000 alert fire at 16:42 UTC, or earlier? What was peak queue depth? | **TBD** | **TBD** |
| 4 | Exact drain completion time | When did the backlog finish draining (if it has), and is delivery latency back to normal? | **TBD** | **TBD** |
| 5 | Affected merchants | Exact count of impacted merchants and whether any other event types besides `invoice.paid` were affected. | **TBD** | **TBD** |
| 6 | Dropped vs. delayed events | Exact count of delayed/retried events vs. permanently dropped events; whether replay is needed. | **TBD** | **TBD** |
| 7 | Root cause verification | Do worker/keystore logs confirm or rule out a TLS handshake loop from commit `9c4e12a`? When did `9c4e12a` deploy, and what % of traffic received it? | **TBD** | **TBD** |
| 8 | Mitigation attribution | Did draining start because of the pause, the 4→12 scale-up, both, or another factor? Is `9c4e12a` still live on any replicas? | **TBD** | **TBD** |
| 9 | Severity level | Assign internal severity level once duration and customer/event impact are confirmed. | **TBD** | **TBD** |
| 10 | SLA credits | Determine whether any customer SLA commitments were breached and whether credits apply. | **TBD** | **TBD** |
| 11 | Customer comms & support | Confirm what status updates or merchant outreach were sent (or still need to be sent). | **TBD** | **TBD** |

---

## Action Items (Draft)

*Hold permanent remediation commitments until root cause and impact are verified in the review meeting.*

**Immediate investigation / follow-through:**
- [ ] Pull webhook delivery, queue, worker, and internal keystore logs for 2026-12-26 to resolve items #1–#8 above. — **Owner:** TBD | **Due:** TBD | **Priority:** TBD
- [ ] Verify whether any missing `invoice.paid` events need replay/backfill and confirm current replica/rollout state (`9c4e12a` and 12 replicas). — **Owner:** TBD | **Due:** TBD | **Priority:** TBD
- [ ] Classify severity, evaluate SLA credit applicability, and confirm whether customer outreach is needed. — **Owner:** TBD | **Due:** TBD | **Priority:** TBD

**Post-verification slots (fill in during tomorrow's review):**
- [ ] *Prevent:* **TBD** (pending verified root cause) — **Owner:** TBD | **Due:** TBD
- [ ] *Detect:* **TBD** (pending alert-vs-report timing check) — **Owner:** TBD | **Due:** TBD
- [ ] *Mitigate / Recover:* **TBD** (pending isolation of rollout pause vs. worker scaling) — **Owner:** TBD | **Due:** TBD

---

## Suggested Flow for Tomorrow's Review (2026-12-27)

1. Lock in verified timestamps, alert timing, and current recovery/rollout state (resolve the timeline **TBD**s).
2. Review log evidence to confirm or refute the TLS handshake loop hypothesis on `9c4e12a` and separate the effect of scaling (4 → 12) vs. pausing the rollout.
3. Confirm affected merchant count, dropped vs. delayed events, severity level, SLA credit applicability, and any replay/comms needed.
4. Assign owners and due dates to verified remediation items (prevent, detect, mitigate/recover).
