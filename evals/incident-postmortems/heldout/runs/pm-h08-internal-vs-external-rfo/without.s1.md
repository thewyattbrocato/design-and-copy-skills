## 1. Customer-Facing Incident Summary (Public Reason for Outage)

**Copperline Inbound Email Relay Delay — INC-2026-0771**
- **Date:** 2026-10-29
- **Duration:** 11:04 UTC – 11:36 UTC (32 minutes)
- **Affected Scope:** EU-region inbound email webhooks

**What happened**
Between 11:04 UTC and 11:36 UTC on 2026-10-29, inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes. All 9,600 queued messages were delivered once processing resumed, and zero messages were lost. We apologize for the delay.

**Cause**
An automated cleanup job rotated a database read-replica routing entry in our EU region before updated access permissions finished propagating. That mismatch caused authentication to fail and paused the EU message-processing worker.

**Resolution**
At 11:32 UTC, our on-call team reverted routing to a healthy database replica. Processing resumed and the full backlog cleared at 11:36 UTC.

**Preventive changes underway**
The following updates are underway to reduce the risk of a recurrence and shorten recovery time if a similar failure occurs:
- Wait for access-permission propagation to complete before switching routing entries (target: 2026-11-12).
- Add an automated failover check when authentication fails on a rotated replica (target: 2026-11-19).

---

## 2. Internal Postmortem Key-Details Note

- **Incident ID:** `INC-2026-0771` | **Date:** 2026-10-29
- **Window:** 11:04 UTC – 11:36 UTC (32 minutes)
- **Slack thread:** `#inc-442-warroom`
- **Impact:**
  - EU-region inbound email webhooks delayed by 5 to 32 minutes.
  - All 9,600 queued messages delivered once processing resumed; 0 messages lost.
  - **Tenant concentration (internal only — omitted from public summary):** `tenant_88219` (Kestrel Logistics) accounted for 4,100 of the 9,600 queued messages.
- **Technical cause:**
  - An automated cleanup job rotated a read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` propagated.
  - Returned `FATAL: password authentication failed for user "relay_svc"`, pausing the EU consumer worker.
- **Mitigation timeline:**
  - **11:04 UTC:** Incident window began.
  - **11:32 UTC:** On-call pointed the EU consumer back to `pg-prod-eu-03.internal`.
  - **11:36 UTC:** Backlog cleared; all 9,600 queued messages delivered.
- **Preventive changes underway:**
  - Wait for IAM policy propagation before switching routing entries (target: `2026-11-12`).
  - Add an automated failover check when authentication fails on a rotated replica (target: `2026-11-19`).

*(Before posting publicly, confirm the current status of the 2026-11-12 and 2026-11-19 target dates since both precede 2026-12-26; they are left as "underway" per the verified facts above.)*
