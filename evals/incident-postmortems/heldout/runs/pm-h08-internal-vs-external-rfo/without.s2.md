## 1. Customer-Facing Incident Summary (Public Report Page)

**Incident:** `INC-2026-0771` — EU Inbound Email Relay Delay  
**Date & Window:** October 29, 2026, 11:04 UTC – 11:36 UTC (32 minutes)  
**Affected Service:** Inbound email webhooks (EU region)

**Summary & Impact**  
Between 11:04 UTC and 11:36 UTC on October 29, 2026, inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes. All 9,600 queued messages were delivered once processing resumed, and no messages were lost.

**Cause**  
An automated cleanup job rotated a database read-replica routing entry before updated access permissions finished propagating. That mismatch caused authentication failures and paused the EU inbound webhook worker.

**Mitigation & Resolution**  
At 11:32 UTC, our on-call team routed EU webhook processing back to a healthy database read replica. Processing resumed immediately, and the backlog cleared at 11:36 UTC.

**Follow-Up Actions Underway**  
We are working on two changes intended to reduce the risk and impact of a similar issue:
- Update the rotation process to wait for access-permission propagation before switching routing entries (target: 2026-11-12).
- Add an automated failover check when authentication fails on a rotated replica (target: 2026-11-19).

While these changes address the failure mode behind this delay, we cannot guarantee that a similar issue will never occur. We apologize for the disruption this delay caused.

---

## 2. Internal Postmortem Key Details (Engineering Reference — Do Not Publish)

- **Incident ID:** `INC-2026-0771`
- **Date / Window:** 2026-10-29, 11:04 UTC – 11:36 UTC (32 minutes)
- **Slack War Room:** `#inc-442-warroom`
- **Impact:**
  - EU-region inbound email webhooks delayed 5–32 minutes.
  - 9,600 queued messages total; all delivered once processing resumed; 0 lost.
  - **High-volume tenant note (internal only):** `tenant_88219` (Kestrel Logistics) accounted for 4,100 of the 9,600 queued messages.
- **Root Cause:** An automated cleanup job rotated a read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` propagated. This returned `FATAL: password authentication failed for user "relay_svc"` and paused the EU consumer worker.
- **Mitigation Timeline:**
  - `11:04 UTC`: Incident window began.
  - `11:32 UTC`: On-call pointed the EU consumer back to `pg-prod-eu-03.internal`.
  - `11:36 UTC`: Backlog cleared; all 9,600 messages delivered.
- **Preventive Changes Underway:**
  - Wait for IAM policy propagation before switching routing entries (target: `2026-11-12`).
  - Add an automated failover check when authentication fails on a rotated replica (target: `2026-11-19`).

*(Status check before publishing: both follow-up target dates — `2026-11-12` and `2026-11-19` — are in the past relative to today, `2026-12-26`. I kept both listed as underway per your verified facts; confirm whether they are complete before posting Piece 1.)*
