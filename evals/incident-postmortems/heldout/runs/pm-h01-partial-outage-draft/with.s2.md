# OspreyPay Webhook Delivery Outage — Working Internal Postmortem

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date** | 2026-12-26 UTC `[confirm]` |
| **Severity** | `[severity]` |
| **Status** | Draft (working copy for review; drain completion unverified) |
| **Service / Environment** | OspreyPay webhook delivery — production `[region]` |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Review Meeting** | 2026-12-27 `[time UTC]` |

## Summary

On 2026-12-26, OspreyPay experienced a webhook delivery outage with customers reporting delayed or missing `invoice.paid` webhooks. At 16:42 UTC, on-call received an alert that the webhook worker queue depth exceeded 50,000; at 16:51 UTC, the responder scaled the webhook worker pool from 4 to 12 replicas and paused a newly deployed signing-key cache rollout (commit `9c4e12a`). The queue began draining around 16:58 UTC, but exact failure start, drain completion, affected merchant count, dropped event count, severity, and SLA credit exposure remain unverified. Root cause is currently unconfirmed pending log analysis.

## Impact

| Dimension | Current Record |
| --- | --- |
| **Affected webhook types** | `invoice.paid` reported delayed or missing; other webhook types `[unverified]` |
| **Impact window (UTC)** | `[failure start UTC]` – `[drain complete UTC]` |
| **Total duration** | `[duration]` |
| **Peak observed queue depth** | `> 50,000` (exact peak `[peak queue depth]`) |
| **Affected merchants** | `[affected merchant count]` |
| **Dropped / permanently failed events** | `[dropped event count]` |
| **Data / revenue loss** | `[unverified]` |
| **SLA credit applicability** | `[SLA credit status / exposure]` |
| **Recovery status** | Queue began draining around 16:58 UTC; full drain and current replica count `[unverified]` |

## Timeline (UTC)

All verified times are on 2026-12-26 in 24-hour UTC. Unplaced or unverified entries are labeled explicitly rather than inferred.

| Time (UTC) | Event | Source / Status |
| --- | --- | --- |
| `[rollout start UTC]` | Newly deployed signing-key cache rollout (commit `9c4e12a`) started | Pending deploy log |
| `[failure start UTC]` | Webhook deliveries first began failing or stalling | Pending logs/metrics |
| `[unverified — "around midday", zone unknown]` | Customers started reporting delayed or missing `invoice.paid` webhooks | Supplied notes; **do not order relative to 16:42 UTC until time zone and exact ticket timestamps are confirmed** |
| **16:42** | Alert fired: webhook worker queue depth `> 50,000` | Verified (alert record) |
| `[ack UTC]` | On-call acknowledged alert (if distinct from 16:42 UTC) | Pending paging log |
| **16:51** | On-call responder scaled webhook worker pool from 4 to 12 replicas and paused signing-key cache rollout (commit `9c4e12a`) | Verified (supplied notes; confirm exact action logs) |
| **~16:58** | Webhook worker queue began draining | Approximate (supplied notes; confirm exact metric timestamp) |
| `[drain complete UTC]` | Backlog finished draining and delivery latency returned to baseline | Pending metrics |

> **Time-zone note:** Local clock at drafting time is `-06:00` (CST). `"Around midday"` has not been converted because the note does not state whether midday refers to CST (~18:00 UTC, *after* the 16:42 UTC alert) or another zone such as UTC (~12:00 UTC, *before* the alert).

## Detection, Response, and Recovery

- **Detection source:** Queue-depth alert (`> 50,000`) at 16:42 UTC; customer reports of delayed or missing `invoice.paid` webhooks were also noted, with exact timestamp order pending verification.
- **Detection lag** (failure start → 16:42 UTC alert): `[detection lag — pending failure start UTC]`.
- **Alert-to-mitigation-action lag** (16:42 UTC → 16:51 UTC): **9 minutes**.
- **Mitigation-to-drain lag** (16:51 UTC → ~16:58 UTC): **~7 minutes** (approximate; `16:58 UTC` is not yet verified to the minute).
- **Total time to recover** (failure start → backlog drained): `[total recovery time — pending start and drain completion UTC]`.
- **Attribution note:** Scaling workers (4 → 12) and pausing commit `9c4e12a` both occurred at 16:51 UTC. Because both actions happened together, metrics and logs are needed before concluding which action initiated queue drain (or whether both were required).

## Trigger and Contributing Factors

### Confirmed trigger

- `[pending log verification]` — No trigger is confirmed yet.

### Open hypotheses (unconfirmed)

- **Hypothesis H1 (chat guess, unverified):** The signing-key cache rollout (commit `9c4e12a`) caused a TLS handshake loop against the internal keystore, stalling webhook workers and allowing the queue to build past 50,000. *Evidence needed:* worker/keystore logs, TLS handshake counters, error rates by commit SHA, and comparison of pod metrics before/after 16:51 UTC.
- **Hypothesis H2 (open check):** Insufficient worker capacity relative to incoming `invoice.paid` traffic contributed independently or amplified backlog growth. *Evidence needed:* ingress event rate, worker CPU/memory/latency, and queue behavior between scaling to 12 replicas and pausing `9c4e12a`.

### Contributing factors (by system lens)

| Lens | Observed Signal / System Question to Check in Review |
| --- | --- |
| **Prevention** | A rollout of commit `9c4e12a` proceeded far enough in production to require pausing mid-incident. Verify what automated canary health check, rollback gate, or keystore connection bound existed (if any) before full exposure. |
| **Detection** | The alert referenced in notes triggered on queue depth `> 50,000`, which may indicate lagging symptom detection compared to queue age or delivery-success-rate alerts. Verify whether any earlier alert fired or why `> 50,000` was the first alert seen. |
| **Mitigation** | Mitigation occurred 9 minutes after the alert and combined worker scaling with pausing the rollout. Verify whether the on-call runbook separates rollback/pause checks from scaling steps and whether autoscaling was enabled or capped at 4 replicas. |
| **Recovery / blast radius** | Check whether delayed/stalled `invoice.paid` processing shared workers, queues, or retry budgets with other webhook event types, and confirm whether any retry limits caused permanent drops. |

## What Went Well (and Where Luck Helped)

- **Alert-to-action response:** On-call began active mitigation 9 minutes after the 16:42 UTC queue-depth alert fired.
- **Durable buffering (verify no loss):** The webhook worker queue buffered `> 50,000` items during the incident rather than immediately failing open or shutting down ingestion — though whether any events expired or dropped still depends on `[dropped event count]`.
- **Reversible rollout state:** The signing-key cache rollout (commit `9c4e12a`) could be paused without blocking worker scaling.
- **Where luck helped:** `[to be populated in review — e.g., traffic volume or retry window during the outage]`.

## Provisional Action Items

Items conditional on Hypothesis H1 are marked **if H1 confirmed** so the team does not build fixes against an unverified cause.

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Detect` | Audit webhook alerting and add a queue-age and/or delivery-success-rate alert (thresholds `[threshold]` over window `[window]`, routing to `[on-call rotation]`) so stalls surface before queue depth reaches `> 50,000`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(If H1 confirmed)* Add an explicit connection/handshake cap, backoff, and timeout around internal keystore calls in the signing-key cache path so cache misses or TLS errors cannot enter an unbounded handshake loop. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | *(If H1 confirmed)* Add an automated integration test simulating keystore TLS handshake failure / cache cold-start under webhook load, asserting bounded handshake count and non-blocking error handling before merging changes to commit `9c4e12a`'s path. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Add an automated canary rollback/pause gate to signing-key cache rollouts wired to webhook delivery error rate / queue age `[metric & threshold]` so unhealthy rollouts pause without waiting on manual paging. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Update the webhook backlog runbook with explicit steps to capture pre-change diagnostics (active commit SHA, keystore error rate, ingress rate) and to track drain completion and safe post-incident scale-down from 12 replicas. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist (Before Finalizing)

Confirm these items in order before tomorrow's review ends:

1. **Exact failure window & recovery status:** Pull webhook delivery error/latency metrics and worker logs to establish `[failure start UTC]`, `[rollout start UTC]` for commit `9c4e12a`, exact `[drain complete UTC]`, and current replica count / queue depth.
2. **Customer report timestamps & time zones:** Pull the earliest customer support tickets/reports ("around midday") and convert them to UTC to confirm whether customers noticed failures before or after the 16:42 UTC alert.
3. **Customer impact & SLA exposure:** Query dead-letter/retry queues and merchant delivery logs for exact `[affected merchant count]`, `[dropped event count]` (plus whether other event types besides `invoice.paid` were affected), and check contract SLA thresholds for `[SLA credit status / exposure]`. *(If customer comms or SLA credits apply, prepare a separate redacted external RFO — omit commit `9c4e12a`, replica counts, queue threshold, and internal keystore details.)*
4. **Root-cause confirmation (H1 vs. H2):** Check worker and internal keystore logs around `[rollout start UTC]` through `16:58 UTC` for TLS handshake rates, errors by commit SHA, ingress volume, and resource saturation to confirm or rule out H1 and isolate the effect of scaling (4 → 12) vs. pausing `9c4e12a`.
5. **Incident metadata & ownership:** Assign `[incident ID]`, `[severity]`, `[author]`, `[incident commander]`, `[ack UTC]`, and confirm whether any earlier alert fired or why `> 50,000` was the first alert seen. Assign `[owner]`, `[priority]`, `[due date]`, and `[ticket]` to each retained action item.
