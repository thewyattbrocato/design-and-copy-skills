---

## 1. Customer-Facing Incident Summary (Reason for Outage — Public)

**Copperline Inbound Email Relay Delay — EU Region**  
**Incident ID:** INC-2026-0771  
**Date:** October 29, 2026  
**Window:** 11:04 UTC – 11:36 UTC (32 minutes)

### Summary & Customer Impact
Between 11:04 UTC and 11:36 UTC on October 29, 2026, inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes. All 9,600 queued messages were delivered once processing resumed, and no messages were lost.

### Root Cause
An automated cleanup job rotated a database read-replica routing entry before updated access permissions had finished propagating. This caused an authentication failure that temporarily paused EU inbound email webhook processing.

### Mitigation & Resolution
At 11:32 UTC, our on-call engineering team redirected the EU processing service back to the prior read replica. Processing resumed immediately, and the full backlog cleared at 11:36 UTC.

### Preventive Actions Underway
- Wait for access policy propagation to complete before switching routing entries (target: November 12, 2026).
- Add an automated failover check when authentication fails on a rotated replica (target: November 19, 2026).

These changes are intended to reduce the likelihood of a similar disruption and speed up recovery if an authentication failure occurs during a future rotation. If you have questions about your account or specific webhook deliveries, please contact Copperline Support and reference **INC-2026-0771**.

---

## 2. Internal Postmortem Key-Details Note (Engineers Only — Do Not Share Externally)

**Incident ID:** INC-2026-0771 | **Date:** 2026-10-29 | **Slack:** `#inc-442-warroom`  
**Window:** 11:04 UTC – 11:36 UTC (32 minutes)

- **Impact:** EU-region inbound email webhooks delayed 5 to 32 minutes. All 9,600 queued messages were delivered once processing resumed; zero messages lost.
- **Enterprise Customer Concentration (Internal Only):** `tenant_88219` (Kestrel Logistics) accounted for 4,100 of the 9,600 queued messages.
- **Root Cause:** An automated cleanup job rotated a read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` propagated. That returned `FATAL: password authentication failed for user "relay_svc"` and paused the EU consumer worker.
- **Timeline / Mitigation:**
  - `11:04 UTC`: Delay window began after routing entry rotation triggered auth failure and paused EU consumer worker.
  - `11:32 UTC`: On-call pointed the EU consumer back to `pg-prod-eu-03.internal`.
  - `11:36 UTC`: Backlog cleared (all 9,600 messages delivered).
- **Preventive Changes (Underway):**
  - Wait for IAM policy propagation before switching routing entries — target `2026-11-12`.
  - Add an automated failover check when authentication fails on a rotated replica — target `2026-11-19`.

*(Note before publishing: both preventive action target dates — 2026-11-12 and 2026-11-19 — are earlier than today's date, 2026-12-26; confirm whether either is still underway or ready to be updated to completed before posting.)*
