I cannot include the `$145,000` revenue-loss figure, `11 minutes` recovery duration, or `fewer than 1%` affected-shopper share in the Impact section because we do not yet have the certificate expiration time, failed-checkout count, shopper share, or a Finance calculation to support them. Putting unverified figures in an internal exec/board postmortem misstates the outage and weakens confidence in the remediation ask, so the draft below uses explicit placeholders for those gaps and notes exactly what to verify before finalizing.

---

# Internal Postmortem — FennelCart Checkout TLS Outage

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date** | `[YYYY-MM-DD]` |
| **Severity** | `[severity]` |
| **Status** | Draft (partial — pending verification before exec sync) |
| **Service / Component** | FennelCart checkout (`checkout-edge` proxy) |
| **Region / Environment** | `[region / environment]` (Production) |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |

## Summary

An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the FennelCart checkout page, preventing checkout requests from completing over TLS. The certificate-renewal monitor was still configured against a retired proxy hostname from last quarter, leaving the active `checkout-edge` certificate unmonitored for renewal/expiry. On-call replaced the certificate at **13:29 UTC** and verified a successful test checkout at **13:31 UTC**. Total outage duration, failed checkout count, affected-shopper share, and Finance-calculated revenue loss remain `[pending verification]`.

## Impact

| Dimension | Status / Value |
| --- | --- |
| **Customer-facing symptom** | HTTPS handshake errors on the FennelCart checkout page |
| **Affected surface** | Checkout page via `checkout-edge` proxy; other surfaces/regions `[confirm if affected]` |
| **Outage start (cert expiration)** | `[expiration UTC]` (exact time not yet verified) |
| **First failed checkout** | `[start UTC]` |
| **Mitigated / verified** | Certificate replaced at **13:29 UTC**; test checkout succeeded at **13:31 UTC** |
| **Total outage duration** | `[duration]` (cannot be calculated until `[expiration UTC]` / `[start UTC]` are confirmed) |
| **Failed checkouts** | `[failed checkout count]` |
| **Affected shoppers (count / %)** | `[affected shopper count]` / `[affected shopper %]` |
| **Revenue loss (Finance-calculated)** | `[Finance-calculated revenue loss]` |
| **Current status** | Service restored as of **13:31 UTC** (`checkout-edge` serving replacement certificate; `[confirm expiry date of new certificate]`) |

## Timeline (UTC)

All times are 24-hour UTC. Unverified milestones are kept as explicit placeholders until confirmed from logs, alerts, and ticket records.

| Time (UTC) | Event | Evidence / Status |
| --- | --- | --- |
| `[last quarter]` | Older proxy hostname `[retired proxy hostname]` retired; renewal monitor was not moved to `checkout-edge` | Confirmed (exact date `[date]`) |
| `[expiration UTC]` | TLS certificate on `checkout-edge` expired | `[unverified — confirm cert NotAfter]` |
| `[start UTC]` | First customer HTTPS handshake error on checkout page | `[unverified — confirm proxy/ingress logs]` |
| `[detection UTC]` | Issue detected via `[detection source]` | `[unverified — confirm alert/report]` |
| `[ack UTC]` | On-call acknowledged incident | `[unverified — confirm paging log]` |
| **13:29 UTC** | On-call replaced the TLS certificate on `checkout-edge` | Confirmed |
| **13:31 UTC** | On-call verified a test checkout succeeded | Confirmed |

## Detection, Response, and Recovery

- **Detection gap:** The certificate-renewal monitor was still pointed at `[retired proxy hostname]`, which was retired last quarter, so it did not alert on `checkout-edge`'s expiring certificate.
- **Detection source and lag:** `[detection source]`; time to detect (TTD) is `[detection UTC minus expiration UTC]`.
- **Mitigation lag:** Time to mitigate (TTM) is `[13:29 UTC minus detection UTC]`. Once on-call replaced the certificate at **13:29 UTC**, end-to-end verification succeeded **2 minutes later** at **13:31 UTC** (this 2-minute interval reflects post-replacement verification only, **not** total outage duration or recovery time).
- **What slowed or complicated response:** `[confirm any access, runbook, or cert-issuance friction, or mark none]`.

## Trigger and Contributing Factors

- **Trigger:** The TLS certificate served by the `checkout-edge` proxy expired, causing HTTPS handshake errors on the checkout page.
- **Contributing factors (systems lenses):**
  - **Prevention:** `checkout-edge` reached certificate expiration without a completed renewal. `[confirm why renewal did not occur before expiry]`
  - **Detection:** The certificate-renewal monitor remained attached to `[retired proxy hostname]` (retired last quarter) rather than `checkout-edge`. The proxy retirement workflow lacked an automated check tying monitor targets to active production endpoints.
  - **Mitigation:** `[confirm whether any automation, runbook, or permission gap delayed certificate replacement]`
  - **Recovery / blast radius:** `[confirm whether checkout-edge is a single point of failure across regions or if traffic failover existed]`

### Open Hypotheses (Unconfirmed)

- Certificate renewal on `checkout-edge` may rely on a manual step or a broken automation job rather than active automated lifecycle management — **requires verification** before attributing the prevention failure to missing automation.
- Last quarter's proxy migration/retirement checklist may have omitted monitoring-target handoff, or lacked an infrastructure-as-code link between proxy definitions and expiry monitors — **requires verification**.

## What Went Well

- On-call completed a live end-to-end test checkout at **13:31 UTC** (2 minutes after certificate replacement at **13:29 UTC**) rather than assuming replacement alone restored checkout.
- `[add other confirmed positives — e.g., what actually triggered human escalation — once verified]`.

## Action Items

Priorities below are **proposed** for review at the exec sync; confirm owners, due dates, and ticket IDs before publishing.

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| **Detect** | Repoint the certificate-renewal monitor from `[retired proxy hostname]` to `checkout-edge`, confirm live TLS inspection against the served production cert, and alert `[on-call channel]` at `30`, `14`, and `7` days before expiry (or `[policy thresholds]`) plus page on expiry/handshake failure. | `[owner]` | P0 | `[due date]` | `[ticket]` |
| **Detect** | Add an external synthetic HTTPS + checkout probe against the public checkout URL (every `[interval, e.g., 1–5 min]`, paging `[on-call team]` after `[N]` consecutive TLS or checkout failures) so expiry is caught independently of hostname inventory. | `[owner]` | P0 | `[due date]` | `[ticket]` |
| **Prevent** | Verify how `checkout-edge` certificates are currently renewed; enroll `checkout-edge` and all active production checkout TLS endpoints in automated certificate issuance/renewal with dry-run renewal verification completed and expiry threshold alerting confirmed. | `[owner]` | P1 | `[due date]` | `[ticket]` |
| **Prevent** | Update the proxy/hostname decommissioning checklist (and IaC/CI gate where applicable) to require certificate-monitor migration and a passing test alert before retiring a production hostname. | `[owner]` | P1 | `[due date]` | `[ticket]` |
| **Regression test** | Add a scheduled inventory-reconciliation check comparing all live production TLS ingress/proxy hostnames against active certificate-monitor targets, failing/alerting on any unmonitored active endpoint or monitor pointing to a retired/non-resolving hostname. | `[owner]` | P1 | `[due date]` | `[ticket]` |
| **Mitigate** | Document (or script) the `checkout-edge` emergency certificate-rotation procedure including the end-to-end checkout verification step, and confirm on-call permissions allow immediate execution. | `[owner]` | P2 | `[due date]` | `[ticket]` |

## Verification Checklist (Before Finalizing / Exec Sync)

Prioritized by what leadership will ask first:

1. **Exact expiration and start timestamps:** Pull `checkout-edge` certificate `NotAfter` (`[expiration UTC]`) and first HTTPS handshake error in proxy/ingress logs (`[start UTC]`).
2. **Total outage duration:** Compute `[start UTC]` (or `[expiration UTC]`) through **13:31 UTC** once step 1 is confirmed.
3. **Detection source and timestamps:** Confirm how on-call learned of the outage (`[detection source]`), `[detection UTC]`, and `[ack UTC]` to calculate TTD and TTM.
4. **Checkout and shopper impact:** Count failed checkout attempts / TLS handshake errors and affected shoppers (count and % of baseline or concurrent checkout traffic during the window).
5. **Finance-calculated revenue impact:** Obtain Finance's validated figure, separating retried/delayed orders that later completed from truly lost revenue.
6. **Prevention root cause:** Confirm whether `checkout-edge` uses manual or automated renewal, why it did not renew in time, and the new certificate's expiration date.
7. **Monitor-drift root cause:** Confirm the retired hostname (`[retired proxy hostname]`), retirement date, and why monitoring was not migrated last quarter.
8. **Scope & metadata:** Confirm incident ID, date, severity, author, IC, region/environment, whether non-checkout flows were affected, and any customer complaints, refunds, or SLA impacts.
9. **Action-item commitments:** Assign owners, due dates, and ticket IDs; confirm whether a separate redacted summary will be needed for any external/customer audience.
