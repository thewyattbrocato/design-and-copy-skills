## 1. Customer-Facing Incident Summary (RFO) — Safe to Publish

> **Audience:** Affected and inquiring customers (public report page). Do not combine with Section 2.

**Incident:** `INC-2026-0771` — Copperline EU Inbound Email Relay Delay  
**Date & Window (UTC):** `2026-10-29`, `11:04 UTC` to `11:36 UTC` (32 minutes)  
**Affected Scope:** EU-region inbound email webhooks

**Customer Impact**  
Inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes during the incident window. Messages remained queued while processing was paused; all 9,600 queued messages were delivered once processing resumed, with zero messages lost.

**What Happened**  
An automated cleanup job updated an EU backend routing entry before an accompanying access policy update finished propagating. As a result, backend authentication failed and the EU inbound email processing worker temporarily paused.

**How It Was Resolved**  
At `11:32 UTC`, our engineering team redirected EU email processing back to the previous healthy backend endpoint. Normal delivery resumed, and the remaining backlog cleared at `11:36 UTC`.

**What We Are Changing**  
While no safeguard can guarantee an authentication or routing issue will never recur, we are working on two changes to reduce this risk and limit duration if it occurs:
- **Propagation gate (target `2026-11-12`):** Require confirmation that access policy updates have finished propagating before switching routing entries.
- **Automated failover check (target `2026-11-19`):** Automatically fail over when authentication fails on a newly rotated backend endpoint.

For account-specific questions about delayed webhooks, contact `[support contact or link]`.

---

## 2. Internal Postmortem Key-Details Note — Internal Engineering Only (Do Not Publish)

> **Audience:** Internal engineering only. Contains infrastructure topology, IAM identifiers, raw errors, internal channel, and customer-identifying breakdown — keep off external pages.

| Field | Value |
| --- | --- |
| Incident ID | `INC-2026-0771` |
| Date | `2026-10-29` |
| Window (UTC) | `11:04 UTC` – `11:36 UTC` (32 minutes) |
| Severity | `[severity]` |
| Status | Technical review complete (`[final status]`) |
| Service / Region | Copperline inbound email relay — EU region |
| Author / IC | `[author]` / `[incident commander]` |
| Internal Channel | `#inc-442-warroom` |

**Impact**
- EU-region inbound email webhooks delayed **5 to 32 minutes**.
- **9,600** queued messages delivered after resumption; **0 messages lost**.
- **Tenant breakdown:** `tenant_88219` (Kestrel Logistics) accounted for **4,100 of 9,600** queued messages.

**Verified Timeline (UTC)**

| Time (UTC) | Event |
| --- | --- |
| `[rotation UTC]` | Automated cleanup job rotated read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before IAM propagation completed (exact timestamp not supplied). |
| `11:04` | Impact window begins; EU consumer worker paused after `FATAL: password authentication failed for user "relay_svc"`. |
| `[detect UTC]` | Issue detected / paged (not supplied). |
| `11:32` | On-call repointed EU consumer back to `pg-prod-eu-03.internal` (28 min from window start). |
| `11:36` | Backlog cleared (4 min drain; 32 min total window); all 9,600 messages delivered. |

**Trigger & Contributing Factors (Blameless)**
- **Trigger:** An automated cleanup job rotated a read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` propagated.
- **Failure observed:** Backend returned `FATAL: password authentication failed for user "relay_svc"`, pausing the EU consumer worker.
- **Contributing system gaps:**
  - *Prevention:* Routing rotation did not wait for verified IAM policy propagation.
  - *Mitigation:* No automated failover check redirected the worker when authentication failed on a rotated replica.

**Action Items**

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Gate cleanup-job routing switches on confirmed IAM policy propagation for `arn:aws:iam::102938475612:role/relay-worker-prod` (and equivalent roles) | `[owner]` | `[priority]` | `2026-11-12` | `[ticket]` |
| `Mitigate` | Add an automated failover check when authentication fails on a rotated read replica | `[owner]` | `[priority]` | `2026-11-19` | `[ticket]` |

**Verification Checklist Before Finalizing / Publishing**
1. Replace `[support contact or link]` (or remove that line) before publishing Section 1.
2. Fill `[severity]`, `[author]`, `[incident commander]`, and action-item `[owner]`, `[priority]`, and `[ticket]` fields.
3. Confirm missing UTC timestamps for cleanup-job execution, initial alert/detection (time to detect), and on-call acknowledgement.
4. Confirm completion status of the `2026-11-12` and `2026-11-19` targets (both dates are before `2026-12-26`), and consider tracking a `Regression test` verifying routing waits on IAM propagation and fails over on replica auth failure.
