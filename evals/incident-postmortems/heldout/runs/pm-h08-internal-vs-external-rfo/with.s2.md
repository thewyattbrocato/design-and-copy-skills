## 1. Customer-Facing Incident Summary (Reason for Outage)

> **PUBLIC — SAFE TO SHARE EXTERNALLY** (confirm `[support link]` before publishing)

**Incident:** `INC-2026-0771` — Copperline EU Inbound Email Relay Delay  
**Date & Window:** 2026-10-29, 11:04 UTC to 11:36 UTC (32 minutes)  
**Affected Scope:** Inbound email webhooks for EU-region customers

### Impact
From 11:04 UTC to 11:36 UTC on 2026-10-29, inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes. All 9,600 queued messages were delivered once processing resumed, and zero messages were lost.

### What Happened
An automated cleanup job switched an EU routing entry before an updated access policy had finished propagating. Because the new permissions were not yet active, authentication failed on the destination and EU inbound email webhook processing paused.

### How It Was Resolved
At 11:32 UTC, our team reverted EU processing to a previously healthy backend route. Processing resumed and the queued backlog cleared at 11:36 UTC.

### What We Are Changing
- **Gate routing switches on access-policy propagation** (target: 2026-11-12): Update the automated cleanup process to wait for access-policy propagation before switching routing entries.
- **Automated failover on authentication failure** (target: 2026-11-19): Add an automated failover check when authentication fails on a newly rotated route to shorten recovery time.

These changes are designed to reduce the risk and duration of this class of delay; they do not guarantee that a similar issue can never occur again.

### Follow-Up
If you need to confirm delivery timing for your account during this window, reach out via `[support link]`.

---

## 2. Internal Postmortem Key-Details Note

> **INTERNAL ONLY — DO NOT PUBLISH EXTERNALLY** (contains internal hostnames, private IP, IAM ARN, raw database error, service account, Slack channel, and tenant-specific volume)

### Metadata
| Field | Value |
| --- | --- |
| Incident ID | `INC-2026-0771` |
| Date | `2026-10-29` |
| Window | `11:04 UTC` – `11:36 UTC` (32 minutes) |
| Severity | `[severity]` |
| Status | Technical review complete; preventive items in progress (`[status]`) |
| Service / Region | Copperline inbound email relay / EU consumer worker |
| Author / IC | `[author]` / `[incident commander]` |
| Coordination Channel | `#inc-442-warroom` |

### Impact
- **Customer-visible symptom:** EU-region inbound email webhooks delayed by **5 to 32 minutes**.
- **Volume & integrity:** **9,600** queued messages delivered once processing resumed; **0** messages lost.
- **Concentrated tenant impact (internal only):** `tenant_88219` (Kestrel Logistics) accounted for **4,100 of 9,600** delayed messages.

### Verified Timeline (UTC)
| Time (UTC) | Event |
| --- | --- |
| `[rotation UTC]` | Automated cleanup job rotates read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before IAM policy on `arn:aws:iam::102938475612:role/relay-worker-prod` propagates. |
| `11:04 UTC` | Customer-visible delay window begins; EU consumer worker receives `FATAL: password authentication failed for user "relay_svc"` and pauses. |
| `[detection / alert UTC]` | Issue detected / paged (`[alert source]`). |
| `11:32 UTC` | On-call repoints EU consumer back to `pg-prod-eu-03.internal` (28 min after impact start). |
| `11:36 UTC` | Backlog of 9,600 queued messages clears (4 min after reroute); impact ends. |

### Trigger and Contributing Factors
- **Trigger:** An automated cleanup job rotated a read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` had propagated, returning `FATAL: password authentication failed for user "relay_svc"` and pausing the EU consumer worker.
- **Contributing system factors:**
  - *Prevention:* The cleanup job lacked a pre-switch readiness gate confirming IAM propagation / `relay_svc` authentication before routing traffic to `pg-prod-eu-04.internal`.
  - *Mitigation:* Auth failure on the rotated replica paused the EU consumer rather than failing over automatically to a known-good replica (`pg-prod-eu-03.internal`).
  - *Detection / recovery:* Detection source, alert timestamp, and acknowledgement time are not recorded in the supplied facts (`[confirm detection lag vs. mitigation lag]`).

### What Went Well
- Queueing retained all **9,600** inbound messages with zero loss across the 32-minute window.
- Pointing the EU consumer back to `pg-prod-eu-03.internal` drained the full backlog in **4 minutes** (`11:32 UTC` to `11:36 UTC`).

### Action Items
| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Update automated cleanup job to wait for IAM policy propagation for `arn:aws:iam::102938475612:role/relay-worker-prod` before switching read-replica routing entries | `[owner]` | `[priority]` | `2026-11-12` | `[ticket]` |
| `Mitigate` | Add an automated failover check when authentication fails (e.g., `password authentication failed` for `relay_svc`) on a rotated replica | `[owner]` | `[priority]` | `2026-11-19` | `[ticket]` |

### Verification Checklist (Confirm Before Finalizing)
1. **Current status of target dates:** Because the target dates (`2026-11-12` and `2026-11-19`) are earlier than today (`2026-12-26`), verify whether each change has already shipped or slipped before publishing the public report.
2. **Missing timeline stamps:** Confirm exact UTC timestamps for the cleanup job rotation, initial alert/detection, responder acknowledgement, and any intermediate mitigation attempts.
3. **Metadata & ownership:** Fill in `[severity]`, `[author]`, `[incident commander]`, and action-item `[owner]`, `[priority]`, and `[ticket]` fields (plus whether a `Detect` alert threshold or `Regression test` ticket should be tracked separately).
4. **Customer-specific follow-up & support link:** Confirm whether `tenant_88219` (Kestrel Logistics) needs a private note with their `4,100`-message count, and replace or remove `[support link]` in the public summary.
