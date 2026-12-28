# OspreyPay Webhook Delivery Outage — Working Internal Postmortem

| Field | Value |
| --- | --- |
| Incident ID | `[incident ID]` |
| Date (UTC) | 2026-12-26 *(verify date of earliest failure once UTC start is confirmed)* |
| Severity | `[severity]` |
| Status | Draft — In review (prepared for 2026-12-27 review meeting) |
| Service / Region | OspreyPay webhook delivery (`invoice.paid`) / `[region / environment]` |
| Author | `[author]` |
| Incident Commander | `[incident commander]` |
| Related Commit | `9c4e12a` (signing-key cache rollout; role unconfirmed) |

## Summary

OspreyPay experienced a webhook delivery outage affecting `invoice.paid` webhooks on 2026-12-26, with customer reports beginning "around midday" (exact time and timezone unverified). On-call saw an alert for webhook worker queue depth `> 50,000` at 16:42 UTC, scaled the worker pool from 4 to 12 replicas and paused the newly deployed signing-key cache rollout (`9c4e12a`) at 16:51 UTC, and observed the queue beginning to drain around 16:58 UTC. Exact failure start time, backlog drain completion time, affected merchant count, dropped event count, severity, and SLA credit applicability are pending verification. The root cause has not yet been confirmed in logs.

## Impact

| Metric | Status / Value |
| --- | --- |
| Impact window (UTC) | `[failure start UTC]` to `[backlog drained UTC]` |
| Total duration | `[duration]` |
| Affected event types | `invoice.paid` confirmed reported; `[other event types affected?]` |
| Affected merchants | `[affected merchant count]` |
| Delayed events | `[delayed event count]` (peak observed queue depth alert threshold: `> 50,000`) |
| Permanently dropped / expired events | `[dropped event count]` |
| Data / financial loss | `[unverified — pending dropped event count]` |
| SLA credit applicability | `[SLA credit status]` |
| Current recovery status | Queue began draining ~16:58 UTC; `[backlog fully drained? / DLQ status]` |

## Timeline (UTC)

All verified entries use 24-hour UTC. Unconfirmed times and hypotheses are kept outside verified claims and flagged explicitly.

| Time (UTC) | Event | Evidence status |
| --- | --- | --- |
| `[deploy UTC]` | Signing-key cache rollout (commit `9c4e12a`) deployed. | Missing |
| `[failure start UTC]` | `invoice.paid` webhooks first began failing or queuing. | Missing |
| `[first customer report UTC]` | Customers started reporting delayed or missing `invoice.paid` webhooks (notes say "around midday"; timezone not stated and not converted). | Unverified |
| `[alert fired UTC]` | Webhook worker queue depth `> 50,000` alert fired (if earlier than 16:42 UTC). | Missing |
| 16:42 UTC | On-call saw alert: webhook worker queue depth `> 50,000`. | Confirmed |
| `[ack UTC]` | Alert acknowledged (if distinct from 16:42 UTC). | Missing |
| 16:51 UTC | Responder scaled webhook worker pool from 4 to 12 replicas and paused rollout of commit `9c4e12a`. | Confirmed |
| ~16:58 UTC | Webhook worker queue began draining. | Approximate (needs exact metric timestamp) |
| `[backlog drained UTC]` | Backlog finished draining and delivery latency returned to baseline. | Missing |

*Note on chat theory:* An engineer hypothesized in chat that `9c4e12a` caused a TLS handshake loop against the internal keystore. Because this is unverified in logs, it is tracked under **Open hypotheses (unconfirmed)** below rather than in the event log.

## Detection, Response, and Recovery

- **How detected:** Alert seen at 16:42 UTC (`webhook worker queue depth > 50,000`); customer reports of delayed or missing `invoice.paid` webhooks were noted "around midday" (verify whether customer reports arrived before the alert fired).
- **Time to detect (failure start → alert):** `[TTD — pending failure start UTC and alert fired UTC]`
- **Alert seen → mitigation actions (16:42 UTC → 16:51 UTC):** 9 minutes
- **Mitigation actions → drain started (16:51 UTC → ~16:58 UTC):** ~7 minutes *(approximate)*
- **Time to full recovery (mitigation → backlog drained):** `[TTR — pending backlog drained UTC]`
- **Attribution ambiguity:** Worker scaling (`4` → `12` replicas) and pausing rollout `9c4e12a` both occurred at 16:51 UTC, so current notes cannot establish whether one change or the combination caused the queue to begin draining.
- **What slowed detection or response:** `[unverified — confirm alert evaluation window/threshold lag, whether scaling was manual, and whether rollout rollback vs. pause was blocked]`

## Trigger and Contributing Factors

- **Trigger:** `[unconfirmed — pending log verification]`

### Contributing factors (by system lens)

- **Prevention:** `[unverified]` — verify the rollout path for commit `9c4e12a` (progressive canary vs. full deploy, automated halt gates, and keystore TLS test coverage) once logs determine whether it contributed.
- **Detection:** Current notes show only a static queue-depth alert (`> 50,000`) seen at 16:42 UTC. Confirm whether customer reports preceded that alert; if so, alert threshold/window or lack of a delivery-latency/error-rate signal allowed customer-visible delays before on-call was notified.
- **Mitigation:** Scaling workers (`4` → `12` replicas) and pausing `9c4e12a` were executed simultaneously at 16:51 UTC, making post-incident isolation harder. Confirm whether `9c4e12a` was left paused vs. rolled back and whether worker autoscaling exists or required manual intervention.
- **Recovery / blast radius:** `[unverified]` — confirm whether queue buildup affected only `invoice.paid` or all webhook event types, and verify whether any events exceeded retry limits or were dropped.

### Open hypotheses (unconfirmed)

- **H1 — Signing-key cache rollout caused a TLS handshake loop against the internal keystore (chat hypothesis, unverified):**
  - *Status:* Not yet checked in logs.
  - *Evidence needed:* Internal keystore TLS handshake logs/metrics and webhook worker error logs around `[deploy UTC]`, 16:42 UTC, and 16:51–16:58 UTC.
- **H2 — Worker capacity exhaustion or unrelated slowdown resolved by scaling `4` → `12` replicas (alternative to rule out):**
  - *Status:* Unverified; cannot be excluded while both actions share the 16:51 UTC timestamp.
  - *Evidence needed:* Inbound `invoice.paid` event rate, queue-depth slope before and after 16:51 UTC, and per-replica saturation/latency metrics.

## What Went Well

- Queue-depth alerting surfaced a `> 50,000` backlog to on-call at 16:42 UTC.
- Within 9 minutes of seeing the alert, the responder applied two reversible mitigations (scaling `4` → `12` replicas and pausing `9c4e12a`), and the queue began draining roughly 7 minutes later.
- Queueing retained pending webhook work while workers fell behind *(verify dropped/expired event count before concluding no events were lost)*.

## Action Items

*Provisional drafts for tomorrow's review meeting. Assign owners, priorities, due dates, and tickets after verification; items marked conditional on `H1` should be updated once log evidence is in.*

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| Detect | Add an alert on `invoice.paid` webhook delivery latency/error rate (and evaluate a queue-depth threshold below `50,000` plus rate-of-change trigger); lock exact metric, threshold, window, and paging route after confirming `[failure start UTC]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| Mitigate | Update the webhook outage runbook with separate steps/commands to pause or roll back active rollouts independently of worker scaling, recording separate UTC timestamps for each change. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| Prevent | Gate re-enablement of commit `9c4e12a` (signing-key cache) behind a progressive canary with automated halt/rollback on queue-depth growth or keystore error spikes (thresholds: `[thresholds]`), after log review confirms or rules out `H1`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| Prevent | Review webhook worker pool sizing and autoscaling rules against peak backlog (`> 50,000`) and document whether scaling `4` → `12` can be automated or requires manual intervention. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| Regression test | *(Conditional on `H1` being confirmed)* Add an automated test simulating internal keystore TLS failures/retries against the signing-key cache to verify bounded backoff with no tight handshake loop. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist (Before Finalizing)

1. **Failure start time (UTC):** Pull webhook delivery error/latency metrics and earliest customer report timestamp (confirm timezone of "around midday") to calculate outage duration and detection lag.
2. **Backlog drain completion (UTC):** Record exact time queue depth and delivery latency returned to baseline, plus any remaining DLQ or retry backlog.
3. **Merchant & event impact:** Count unique affected merchants, total delayed `invoice.paid` events, any dropped/expired events, and whether non-`invoice.paid` event types were affected.
4. **Severity & SLA credits:** Assign severity per OspreyPay's severity policy using items 1–3; confirm with support/legal/account teams whether SLA credits apply and whether a separate, redacted external RFO is required (do not share this internal draft externally).
5. **Log verification (`H1` vs. `H2`):** Check webhook worker logs, internal keystore TLS handshake logs/metrics, inbound event rate, and `[deploy UTC]` of `9c4e12a` (plus whether it remains paused or has since been rolled back).
6. **Alert & action timestamps (UTC):** Confirm exact alert-fired time, acknowledgment time, and exact times of worker scaling vs. rollout pause if they differed slightly around 16:51 UTC.
7. **Ownership & metadata:** Fill in `[incident ID]`, `[region / environment]`, `[author]`, `[incident commander]`, and assign `[owner]`, `[priority]`, `[due date]`, and `[ticket]` for each action item.
