# OspreyPay Webhook Delivery Outage — Working Internal Postmortem

> **Draft status:** Prepared from partial notes for tomorrow's review meeting. Bracketed items (`[...]`) are unverified and must be confirmed before finalizing. Do not circulate externally without splitting and redacting internal details (commit hashes, internal keystore references, queue internals).

| Field | Value |
| --- | --- |
| Incident ID | `[incident ID]` |
| Date | `2026-12-26` *(confirm UTC date of earliest customer report)* |
| Severity | `[severity]` |
| Status | `Draft — In review` |
| Service / Scope | OspreyPay webhook delivery (`invoice.paid`; `[confirm whether other event types were affected]`) |
| Environment / Region | Production / `[region]` |
| Author | `[author]` |
| Incident Commander | `[incident commander]` |
| Related Change | Signing-key cache rollout, commit `9c4e12a` *(deploy time `[deploy UTC]`; rollback vs. pause-only status `[unverified]`)* |

## Summary

OspreyPay experienced delayed and missing `invoice.paid` webhook deliveries on `2026-12-26`, with exact failure start and full recovery timestamps still unverified. At `16:42 UTC`, on-call received a queue-depth alert (`> 50,000`). At `16:51 UTC`, the responder scaled the webhook worker pool from 4 to 12 replicas and paused the newly deployed signing-key cache rollout (commit `9c4e12a`), and the queue began draining around `16:58 UTC`. Root cause, exact backlog drain completion, affected merchant count, dropped event count, severity, and SLA credit eligibility remain pending verification.

## Impact

| Metric | Value | Status |
| --- | --- | --- |
| Impact start | `[start UTC]` | Unverified |
| Queue drain start | `~16:58 UTC` | Approximate |
| Backlog drain complete | `[drain complete UTC]` | Unverified |
| Total duration | `[duration]` | Unverified (requires start & drain-complete UTC) |
| Peak queue depth | `> 50,000` (alert threshold; exact peak `[peak queue depth]`) | Alert threshold verified; peak unverified |
| Affected event types | `invoice.paid` (`[other event types, if any]`) | Partial |
| Affected merchants | `[affected merchant count]` | Unverified |
| Delayed events | `[delayed event count]` | Unverified |
| Dropped / permanently failed events | `[dropped event count]` | Unverified |
| Financial / data loss | `[confirm loss or "none"]` | Unverified |
| SLA credits | `[SLA credit eligibility / exposure]` | Unverified |
| Current recovery status | `[confirm backlog empty & normal latency]` | Unverified |

## Timeline (UTC)

| Time (UTC) | Event | Source / Status |
| --- | --- | --- |
| `Unplaced — [report UTC]` | Customers reported delayed or missing `invoice.paid` webhooks ("around midday" — timezone unspecified; see note below). | Customer reports *(unverified time & zone)* |
| `2026-12-26 [deploy UTC]` | Signing-key cache rollout (commit `9c4e12a`) deployed. | Unverified *(timestamp missing)* |
| `2026-12-26 [start UTC]` | Webhook deliveries first began failing or delaying. | Unverified *(timestamp missing)* |
| `2026-12-26 16:42 UTC` | On-call alert fired: webhook worker queue depth `> 50,000`. | Verified *(alert)* |
| `2026-12-26 [ack UTC]` | On-call acknowledged the alert. | Unverified *(timestamp missing)* |
| `2026-12-26 16:51 UTC` | Responder scaled webhook worker pool from `4` to `12` replicas and paused the commit `9c4e12a` rollout. | Verified *(incident notes)* |
| `2026-12-26 ~16:58 UTC` | Webhook queue began draining. | Approximate *(verify exact log timestamp)* |
| `2026-12-26 [drain complete UTC]` | Webhook backlog finished draining and delivery latency returned to baseline. | Unverified *(timestamp missing)* |

*Note on "around midday":* Unplaced until the reporting timezone is confirmed. Midday UTC (`~12:00 UTC`) precedes the `16:42 UTC` alert, whereas midday local time (`~12:00 CST` / `-06:00` = `~18:00 UTC`) follows `~16:58 UTC`. No chat hypotheses are placed in the verified timeline above.

## Detection, Response, and Recovery

- **Detection channels:** Automated queue-depth alert (`> 50,000`) at `16:42 UTC` and customer reports ("around midday," timezone unverified). Confirm which signal arrived first once report timestamps are normalized to UTC.
- **Time to detect (TTD):** `[start UTC → first detection UTC]` *(cannot compute yet)*.
- **Alert-to-mitigation-action lag:** **9 minutes** (`16:42 UTC` → `16:51 UTC`). Responder acknowledgement time is `[ack UTC]`.
- **Mitigation-action-to-drain-start lag:** **~7 minutes** (`16:51 UTC` → `~16:58 UTC`, approximate). **~16 minutes** from alert to drain start.
- **Total time to recovery (TTR):** `[start UTC → drain complete UTC]` *(cannot compute yet)*.
- **Attribution note:** Scaling workers (`4 → 12`) and pausing commit `9c4e12a` occurred together at `16:51 UTC`. Current notes do not isolate whether scaling, pausing the rollout, or both caused the drain starting around `16:58 UTC`.
- **What slowed response:** `[confirm alert sensitivity, ack latency, rollout visibility, and runbook clarity during review]`.

## Trigger and Contributing Factors

- **Confirmed trigger:** **Unconfirmed** pending log, metric, and deploy correlation.

### Open hypotheses (unconfirmed)

- **H1 (chat theory — unconfirmed):** The signing-key cache rollout (commit `9c4e12a`) triggered a TLS handshake loop against the internal keystore, stalling or saturating webhook workers and driving the queue backlog.
  - *To confirm or refute:* Compare worker error logs, internal keystore TLS handshake rates/errors, commit `9c4e12a` diff, and latency/error rates between pods running `9c4e12a` and prior-revision pods.
- **H2 (baseline alternative to rule out):** Inbound webhook volume exceeded the 4-replica pool capacity or an unrelated downstream dependency stalled independently of `9c4e12a`.
  - *To confirm or refute:* Check webhook enqueue rate, worker CPU/memory saturation, and per-revision failure rates before and during the window.

### Systemic lenses to verify in review

- **Prevention:** `[confirm whether pre-deploy or canary checks exercise signing-key cache refresh and internal keystore failure paths]`.
- **Detection:** The verified alert fired at queue depth `> 50,000`. `[confirm whether lower queue-depth, oldest-message-age, or delivery-failure-rate alerts exist]`.
- **Mitigation:** Mitigation required manual scaling (`4 → 12`) and a manual rollout pause. `[confirm whether pausing 9c4e12a left pods on the new revision or triggered rollback, and whether worker autoscaling is configured]`.
- **Recovery / blast radius:** `[confirm whether invoice.paid shares queues/workers with other event types, whether events hit retry exhaustion, and whether manual replay is required]`.

## What Went Well (and Where Luck Helped)

- **Clear backlog alert:** Monitoring fired when queue depth crossed `50,000` (`16:42 UTC`), giving on-call an actionable signal.
- **Prompt containment action:** Responder scaled worker capacity (`4 → 12`) and paused the active rollout (`9c4e12a`) within **9 minutes** of the alert (`16:51 UTC`).
- **Queue buffering:** The queue retained `> 50,000` events and began draining (`~16:58 UTC`) rather than failing closed immediately `[verify whether any events were dropped or expired]`.
- **Where luck helped / verify before relying on it:** `[confirm whether 3× manual scaling helped recovery or masked load on the internal keystore; do not assume scaling workers is always safe until keystore connection/rate limits are verified]`.

## Action Items

Items marked *pending log confirmation* should be finalized, kept, or replaced once the root cause is verified in tomorrow's review.

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Detect` | Add an earlier webhook-backlog alert (queue depth `< 50,000` and/or oldest-message age / delivery-failure rate, exact threshold `[threshold / window]`) routed to `[alert destination]` so stalls surface before large backlogs form. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add a dashboard/query reporting per-event-type delivery lag, distinct affected merchant count, and permanently dropped event count for `invoice.paid` (and `[other event types]`). | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Configure automatic rollout pause/rollback for webhook workers and signing-key cache deployments when queue depth or delivery failure rate exceeds `[threshold]` for `[duration]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Add or update webhook worker autoscaling bounds (min/max replicas and downstream keystore connection/rate ceiling once verified) so scaling above 4 replicas does not wait on manual intervention and cannot overload dependencies. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *Pending log confirmation of `9c4e12a`:* Add timeout, bounded retry/backoff, and circuit-breaking around signing-key cache → internal keystore requests if H1 is confirmed; otherwise implement the guard matching the verified cause. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | *Pending log confirmation of `9c4e12a`:* Add an automated integration/canary test reproducing the verified failure mode (e.g., keystore TLS/refresh failure) asserting retry rate and queue depth stay within `[threshold]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist Before Finalizing

**Priority 1 — Impact, severity, and SLA**
- [ ] Exact UTC timestamp webhooks first began failing or delaying (`[start UTC]`), plus exact UTC timestamp and timezone of the earliest customer report ("around midday").
- [ ] Exact UTC timestamp the backlog finished draining (`[drain complete UTC]`), peak queue depth, and confirmation that delivery latency is back to baseline.
- [ ] Exact count of affected merchants, delayed events, and permanently dropped events; confirm whether event types beyond `invoice.paid` were affected.
- [ ] Assigned severity level (`[severity]`), any financial/data loss, and whether SLA credits apply.

**Priority 2 — Root cause and mitigation isolation**
- [ ] Deploy timestamp of commit `9c4e12a` and current cluster state (paused with mixed versions vs. fully rolled back).
- [ ] Worker logs, internal keystore TLS handshake logs/metrics, `9c4e12a` diff, and enqueue-rate graphs to confirm or refute H1 and H2.
- [ ] Exact alert acknowledgement time (`[ack UTC]`), which `16:51 UTC` action drove the drain (scaling vs. rollout pause vs. both), and whether any dropped events require backfill/replay.

**Priority 3 — Ownership and external comms**
- [ ] Fill in incident ID, author, incident commander, and action-item owners, priorities, due dates, and tickets.
- [ ] Decide whether an external Reason for Outage (RFO) is required for affected merchants; if yes, draft a separate redacted summary (no internal keystore details, commit hashes, or other customers' data).
