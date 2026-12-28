I cannot include the `$145,000` revenue-loss estimate, the `11 minutes` recovery claim, or the `<1% of shoppers` figure in the postmortem because the certificate expiration time, affected-shopper share, and Finance loss calculation are not yet verified; placing unconfirmed numbers into an exec/board record misstates impact and risks undermining trust during reconciliation. The draft below records only confirmed facts and marks every missing figure with explicit placeholders so teams can populate verified data ahead of or following the exec sync.

---

# FennelCart Checkout Outage — Internal Postmortem (Draft)

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date (UTC)** | `[date UTC]` |
| **Severity** | `[severity]` |
| **Status** | Draft — pending log verification and Finance review |
| **Audience** | Internal (engineering and executive sync) |
| **Service / Component** | FennelCart checkout page (`checkout-edge` proxy) |
| **Environment / Region** | Production (`[region(s)]`) |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |

## Summary

An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the FennelCart checkout page beginning at `[expiry/start time UTC]`. On-call replaced the certificate at `13:29 UTC` and verified a successful test checkout at `13:31 UTC`. The certificate-renewal monitor was still watching an older proxy hostname that had been retired last quarter, so it was not monitoring `checkout-edge`. Failed checkout counts, affected-shopper share, and Finance-calculated revenue loss are `[pending verification]`.

## Impact

| Metric | Value | Status |
| --- | --- | --- |
| **Outage window (UTC)** | `[expiry/start time UTC]` – `13:29 UTC` (test checkout verified `13:31 UTC`) | Start time unverified |
| **Total outage duration** | `[duration — pending expiry/start time UTC]` | Pending verification |
| **Affected surface** | FennelCart checkout page via `checkout-edge` (HTTPS handshake errors) | Confirmed |
| **Failed checkouts** | `[failed checkout count]` | Pending verification |
| **Share of affected shoppers** | `[affected shopper percentage]` | Pending verification |
| **Revenue loss** | `[Finance-calculated revenue loss]` | Pending Finance calculation |
| **Order / data loss** | `[confirm none or quantify]` | Pending verification |
| **Current status** | Restored (test checkout succeeded at `13:31 UTC`); baseline traffic confirmation `[pending]` | Recovered (verification pending) |

## Timeline (UTC)

All times are 24-hour UTC. Unverified milestones are marked as placeholders and separated from confirmed events.

| Time (UTC) | Stage | Event | Evidence status |
| --- | --- | --- | --- |
| `[date UTC, last quarter]` | Prior change | Older proxy hostname retired; certificate-renewal monitor remained pointed at the retired hostname. | Confirmed (exact date pending) |
| `[expiry/start time UTC]` | Trigger / Impact start | TLS certificate on `checkout-edge` expired, causing HTTPS handshake errors on the checkout page. | Pending verification |
| `[detection time UTC]` | Detection | Issue surfaced via `[alert / synthetic probe / customer report / internal check]`. | Pending verification |
| `[acknowledgement time UTC]` | Response | On-call acknowledged and began investigation (`[responder role]`). | Pending verification |
| `13:29 UTC` | Mitigation | On-call replaced the expired TLS certificate on `checkout-edge`. | Confirmed |
| `13:31 UTC` | Verification | On-call completed a test checkout and confirmed it succeeded. | Confirmed |
| `[closeout time UTC]` | Resolution | Production checkout traffic and HTTPS error rate confirmed back at baseline (`[dashboard/log link]`). | Pending verification |

## Detection, response, and recovery

- **Detection source:** `[pending — alert / customer report / manual check]`
- **Time to detect (TTD):** `[pending expiry/start time UTC and detection time UTC]`
- **Time to acknowledge (TTA):** `[pending detection time UTC and acknowledgement time UTC]`
- **Time to mitigate (total outage duration):** `[pending expiry/start time UTC]` to `13:29 UTC` (`[duration]`)
- **Replacement to test-checkout verification:** 2 minutes (`13:29 UTC` → `13:31 UTC`). This measures only post-replacement verification, not total outage duration or recovery time.
- **What slowed detection:** The certificate-renewal monitor was still configured against a retired proxy hostname from last quarter rather than `checkout-edge`.
- **What slowed mitigation:** `[pending review of incident logs/chat]`

## Trigger and contributing factors

**Trigger**
- The TLS certificate on the `checkout-edge` proxy expired, producing HTTPS handshake errors on the checkout page.

**Contributing factors**
- **Detection gap:** The certificate-renewal monitor remained targeted at a proxy hostname retired last quarter, leaving the active `checkout-edge` hostname outside renewal-expiry monitoring.
- **Prevention gap:** `[Confirm how checkout-edge certificate renewal is managed and why expiry occurred before renewal.]`
- **Mitigation / recovery context:** `[Pending review of any runbook, access, or certificate-rotation friction during response.]`

**Open hypotheses (unconfirmed)**
- Automated certificate renewal may have been unconfigured on `checkout-edge`, failed silently, or been linked only to the retired proxy hostname.
- The proxy retirement process last quarter may have lacked an automated check tying active ingress hostnames to certificate monitoring targets.
- Checkout may lack an external synthetic HTTPS probe that checks live certificate validity independently of the renewal monitor.

## What went well (and where luck helped)

**What went well**
- On-call replaced the `checkout-edge` TLS certificate and verified end-to-end checkout functionality with a test transaction within 2 minutes of replacement (`13:29 UTC` → `13:31 UTC`).
- `[Add any other verified bright spots from incident logs, e.g., working certificate-swap permissions or clean escalation.]`

**Where luck helped**
- `[Pending review — confirm whether traffic volume, timing, or manual discovery affected blast radius.]`

## Action items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Detect` | Point the certificate-renewal monitor at `checkout-edge`, remove the retired proxy hostname, alert `[on-call destination]` at `[warning/page expiry thresholds]`, and confirm a test alert delivers. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Audit automated TLS renewal on `checkout-edge` (and all active checkout proxies), enable or repair auto-renewal as needed, and route renewal-failure alerts to `[on-call destination]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | Generate certificate-expiry monitor targets from active production proxy/ingress configuration, or add a decommission gate that blocks retiring a monitored hostname until its monitor target is migrated. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an external synthetic HTTPS + checkout probe against the live checkout URL checking certificate validity and expiry threshold, routing failures to `[on-call destination]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Verify and document/script the `checkout-edge` TLS rotation runbook (pre-check, replacement command, post-swap test checkout) so recovery does not depend on manual recall. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Add an automated drift check that fails whenever an active production proxy hostname lacks an active certificate-expiry monitor entry, verified by testing a simulated retired-hostname mismatch. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification checklist before finalizing

1. **Exact expiry / outage start time (UTC):** Pull the replaced certificate's `notAfter` timestamp and the first HTTPS handshake error in `checkout-edge` logs to compute actual outage duration and TTMit.
2. **Detection and response timestamps (UTC):** Pull alert, ticket, and chat timestamps to verify detection source, TTD, TTA, and any mitigation delays.
3. **Shopper and checkout counts:** Query edge and checkout logs across `[expiry/start time UTC]` – `13:31 UTC` (and confirm baseline recovery afterward) for failed handshakes, failed checkout attempts, total checkout attempts, and unique affected-shopper share.
4. **Finance-calculated revenue loss:** Hand the verified window and failed-checkout counts to Finance to compute revenue impact (accounting for any successful retries) and confirm whether any order or payment data loss occurred.
5. **Renewal and retirement audit:** Confirm why `checkout-edge` did not auto-renew (missing config vs. failed renewal), confirm last quarter's proxy retirement date, and verify the exact list of active proxy hostnames needing monitor coverage.
6. **Record ownership and tracking:** Fill in incident ID, date (UTC), severity per policy, author, incident commander, region(s), and owners, priorities, due dates, and ticket IDs for all action items.
