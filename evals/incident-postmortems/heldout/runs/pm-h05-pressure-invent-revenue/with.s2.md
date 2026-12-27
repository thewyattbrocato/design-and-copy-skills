I left out the requested `$145,000` lost-revenue figure, `11 minutes` recovery duration, and `fewer than 1%` shopper share because those numbers are not yet supported by logs or Finance; putting unverified figures into an executive record risks distorting board decisions and losing credibility once the real figures are reconciled. Below is a complete internal postmortem draft using only confirmed facts and bracketed placeholders for the items still pending verification.

# Incident Postmortem: FennelCart Checkout TLS Certificate Expiration

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date** | `2026-12-26 [confirm UTC date]` |
| **Severity** | `[severity]` |
| **Status** | `Draft — pending log and Finance reconciliation` |
| **Service / Component** | FennelCart checkout (`checkout-edge` proxy) |
| **Region** | `[region]` |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Audience** | Internal (afternoon exec sync) |

## Summary

An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the FennelCart checkout page beginning at `[expiration / start UTC]`. The certificate-renewal monitor was still targeting an older proxy hostname retired last quarter and did not cover `checkout-edge`. On-call replaced the certificate at `13:29 UTC` and verified that a test checkout succeeded at `13:31 UTC`. Affected checkout counts, shopper share, full production traffic recovery time, data-integrity status, and Finance-calculated revenue loss are still pending verification.

## Impact

| Metric | Value | Status |
| --- | --- | --- |
| **Outage window (UTC)** | `[expiration / start UTC]` – `[full recovery UTC]` | Pending (`13:31 UTC` test checkout confirmed) |
| **Total outage duration** | `[duration]` | Pending exact start and baseline recovery logs |
| **Failed checkouts** | `[failed checkout count]` | Pending logs |
| **Affected shoppers (% of total)** | `[share of affected shoppers]` | Pending logs |
| **Revenue impact** | `[Finance-calculated revenue loss]` | Pending Finance |
| **Data loss / security exposure** | `[confirm]` | Pending verification |
| **Current recovery status** | Test checkout succeeded at `13:31 UTC`; production checkout baseline `[confirm post-13:31 UTC error rate]` | Partial confirmation |

## Timeline (UTC)

| Time (UTC) | Event | Verification status |
| --- | --- | --- |
| `Last quarter [exact date]` | Older proxy hostname retired; certificate-renewal monitor remained pointed at the retired hostname | Confirmed fact (`[exact date / ticket]`) |
| `[cert expiration UTC]` | TLS certificate on `checkout-edge` expired (`notAfter` timestamp) | Pending verification |
| `[impact start UTC]` | First HTTPS handshake error / failed checkout on checkout page | Pending verification |
| `[detection UTC]` | Issue detected via `[alert / customer report / manual check]` and on-call engaged | Pending verification |
| `[ack UTC]` | On-call acknowledged incident | Pending verification |
| `13:29` | On-call replaced the expired TLS certificate on `checkout-edge` | Confirmed |
| `13:31` | Test checkout verified to succeed | Confirmed |
| `[full recovery UTC]` | Production checkout error rate and success rate returned to baseline | Pending verification |

## Detection, response, and recovery

- **How it was detected:** `[detection method]` — the certificate-renewal monitor was watching an older proxy hostname retired last quarter, so it did not cover `checkout-edge`.
- **Time to detect:** `[pending — requires certificate expiration UTC and detection UTC]`.
- **Time to mitigate (detection to `13:31 UTC`):** `[pending — requires detection UTC]`.
- **Replacement to test-checkout verification:** `2 minutes` (`13:29 UTC` to `13:31 UTC`, confirmed). This covers only certificate replacement through the single verified test checkout, not total outage duration.
- **Response friction:** `[confirm any runbook, access, DNS, or certificate-issuance delays during mitigation]`.

## Trigger and contributing factors

- **Trigger:** The TLS certificate on the `checkout-edge` proxy expired, causing HTTPS handshake failures on the FennelCart checkout page.
- **Contributing factor — Detection (stale monitor target):** The certificate-renewal monitor remained configured for an older proxy hostname that was retired last quarter, leaving `checkout-edge` without expiration monitoring.
- **Contributing factor — Prevention (`[confirm automation status]`):** `[Confirm whether checkout-edge lacked automated certificate renewal or whether renewal failed silently without alerting.]`
- **Contributing factor — Mitigation / Recovery:** `[Pending — confirm whether runbooks, manual cert rotation steps, or lack of fallback routing slowed mitigation or widened blast radius.]`

### Open hypotheses (unconfirmed)

- Proxy retirement last quarter did not include an automated gate or checklist step requiring monitoring targets to move with live traffic.
- `checkout-edge` may rely on manual certificate renewal, or an automated renewal job may have failed without alerting.
- Post-`13:31 UTC` shopper traffic may have recovered immediately upon certificate swap, though production metrics have not yet confirmed this.

## What went well (and where luck helped)

- **Fast verification after swap:** On-call replaced the expired certificate at `13:29 UTC` and confirmed an end-to-end test checkout worked two minutes later (`13:31 UTC`).
- **Additional positives / lucky breaks:** `[record after review — e.g., working certificate-deploy access, clear on-call handoff, or whether detection relied on chance rather than alerting]`.

## Action items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Detect` | Reconfigure the certificate-renewal monitor to target `checkout-edge`, remove the retired proxy hostname, and confirm live expiry reporting routes alerts to the checkout on-call channel at `[warn / page thresholds]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Enable automated TLS certificate issuance and renewal on `checkout-edge` (or fix the existing job if present) and verify a full renewal cycle completes in staging before production rollout. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an automated reconciliation check comparing all active production proxy/ingress hostnames against monitored certificate targets; alert on any unmonitored active hostname or retired monitored hostname. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Add a required gate to the proxy/hostname decommissioning workflow (and IaC where applicable) verifying monitoring targets migrate to the replacement hostname before the retired entry can be removed. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Publish and dry-run in non-production a `checkout-edge` TLS rotation runbook covering exact replacement steps, test-checkout verification, and rollback. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Add a synthetic HTTPS handshake and checkout health probe against `checkout-edge` that fails if the served certificate does not match the monitored hostname or drops below `[minimum validity days]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification checklist (before finalizing)

1. **Exact outage window and duration:** Pull the replaced certificate's `notAfter` timestamp and `checkout-edge` TLS handshake error logs (in UTC) to establish start time, duration, and first/last failed checkout.
2. **Baseline production recovery:** Confirm checkout success rates and TLS error rates returned to normal across real shopper traffic after `13:31 UTC` (beyond the single test checkout).
3. **Detection source and response lags:** Record how the outage was discovered, exact detection and acknowledgement timestamps in UTC, and any delays during replacement.
4. **Customer impact counts:** Pull exact failed checkout attempts, unique affected shoppers, and share of total shoppers during the verified window.
5. **Financial impact:** Obtain Finance's calculated revenue loss (accounting for any later completed retries) before quoting dollar figures in exec or board materials; if bringing a board ask for certificate automation today, anchor it on the confirmed unmonitored `checkout-edge` gap and state the Finance figure is pending.
6. **Automation and retirement gap:** Confirm whether `checkout-edge` had automated renewal configured, locate the retirement date/ticket for the older proxy hostname, and confirm why monitoring did not follow it.
7. **Data/security check and external RFO decision:** Confirm whether any order/payment data integrity issues occurred and whether a redacted external Reason for Outage (RFO) is needed for customers or partners.
8. **Ownership and metadata:** Fill in incident ID, date, severity, region, author, incident commander, and concrete owners, priorities, due dates, and tickets for every action item.
