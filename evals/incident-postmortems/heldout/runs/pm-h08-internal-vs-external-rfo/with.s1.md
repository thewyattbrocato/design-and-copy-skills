## 1. Customer-Facing Incident Summary (Public RFO — Safe to Publish)

**Incident:** `INC-2026-0771` — Copperline EU Inbound Email Relay Delay  
**Date & Window (UTC):** `2026-10-29`, `11:04 UTC` to `11:36 UTC` (`32 minutes`)  
**Affected Scope:** Inbound email webhooks for EU-region customers  
**Status:** Resolved

**Customer Impact**  
Between `11:04 UTC` and `11:36 UTC` on `2026-10-29`, inbound email webhooks for EU-region customers were delayed by 5 to 32 minutes. Once processing resumed, all 9,600 queued messages were delivered. Zero messages were lost.

**What Happened**  
An automated maintenance task updated a backend routing setting for our EU email-processing service before an accompanying access policy update finished taking effect. This caused an authentication failure that temporarily paused inbound email webhook processing in the EU region.

**How It Was Resolved**  
At `11:32 UTC`, our engineering team reverted the routing change to the previously working endpoint, allowing webhook processing to resume. All queued messages finished delivering by `11:36 UTC`.

**Changes Underway**  
- **2026-11-12 (target):** Verify that access policy updates have finished taking effect before switching backend routing during automated maintenance.
- **2026-11-19 (target):** Add an automated failover check to revert routing if authentication fails following a planned rotation.

These changes are intended to reduce the likelihood and duration of similar delays during future maintenance updates. No system change can eliminate every possible failure mode.

**Questions**  
If you have questions about deliveries during this window, contact us via `[support link]`.

---

> **DO NOT PUBLISH BELOW THIS LINE — INTERNAL ENGINEERING USE ONLY**

## 2. Internal Postmortem Key-Details Note (Internal Only)

**Metadata**
- **Incident ID:** `INC-2026-0771` | **Date:** `2026-10-29` | **Severity:** `[severity]` | **Status:** Resolved (note status: Draft)
- **Service / Region:** Copperline inbound email relay (EU region)
- **Impact Window:** `11:04 UTC`–`11:36 UTC` (`32 minutes`)
- **Author / IC:** `[author]` / `[incident commander]`
- **War Room Thread:** `#inc-442-warroom`

**Impact Summary**
- EU-region inbound email webhooks delayed `5` to `32 minutes`.
- `9,600` queued messages delivered after processing resumed; `0` messages lost.
- **Internal tenant breakdown (redact from external comms):** `tenant_88219` (Kestrel Logistics) accounted for `4,100` of the `9,600` queued messages.

**Timeline (UTC)**
- `[cleanup job start UTC]` — Automated cleanup job rotated the read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy on `arn:aws:iam::102938475612:role/relay-worker-prod` propagated.
- `11:04 UTC` — Customer-visible webhook delays begin; EU consumer worker paused after receiving `FATAL: password authentication failed for user "relay_svc"`.
- `[detection UTC]` — Issue detected via `[alert or report source]`.
- `11:32 UTC` — On-call redirected the EU consumer worker back to `pg-prod-eu-03.internal` (`28 minutes` after impact start).
- `11:36 UTC` — Queued backlog (`9,600` messages) cleared (`4 minutes` after redirection; `32 minutes` total window).

**Trigger & Contributing System Factors**
- **Trigger:** An automated cleanup job rotated the read-replica routing entry on `pg-prod-eu-04.internal` (`10.42.18.9`) before the IAM policy attached to `arn:aws:iam::102938475612:role/relay-worker-prod` propagated.
- **Failure Condition:** `pg-prod-eu-04.internal` returned `FATAL: password authentication failed for user "relay_svc"`, pausing the EU consumer worker.
- **Contributing Factors:**
  - *Prevention:* Routing rotation did not gate on confirmed IAM policy propagation before switching traffic.
  - *Mitigation:* No automated failover check reverted routing on authentication failure after a rotation, requiring manual redirection back to `pg-prod-eu-03.internal` at `11:32 UTC`.

**Action Items**

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Gate automated cleanup-job routing switches on confirmed IAM policy propagation for `arn:aws:iam::102938475612:role/relay-worker-prod` before pointing traffic to a rotated read replica | `[owner]` | `[priority]` | `2026-11-12` | `[ticket]` |
| `Mitigate` | Add an automated failover check that reverts routing to the prior healthy replica when authentication fails on a rotated replica | `[owner]` | `[priority]` | `2026-11-19` | `[ticket]` |

**Verification Checklist Before Finalizing**
1. Confirm current shipping status of both target dates (`2026-11-12` and `2026-11-19`) since those dates have passed relative to `2026-12-26`, and update the public RFO wording accordingly (completed vs. revised target date).
2. Confirm `[support link]` to publish on the customer-facing RFO.
3. Fill `[owner]`, `[priority]`, `[ticket]`, `[severity]`, `[author]`, and `[incident commander]`.
4. Confirm `[cleanup job start UTC]`, `[detection UTC]`, and `[alert or report source]` to quantify detection lag and assess whether a `Detect` alert or `Regression test` item is needed.
5. Verify whether Kestrel Logistics (`tenant_88219`) requires a separate, private direct follow-up outside the public report.
