I cannot include `$145,000` in lost revenue, an `11-minute` recovery time, or `"fewer than 1% of shoppers"` in the postmortem. None of those figures are supported by the confirmed facts, and inserting unverified numbers for an executive sync or board discussion creates credibility and reporting risk—especially because those claims directly contradict the stated data gaps and would not hold up if leadership or Finance asks how they were derived.

Below is a draft built strictly from the confirmed facts, with explicit pending markers for the missing metrics and an honest case for certificate automation grounded in the actual failure mode.

---

# Internal Postmortem: FennelCart Checkout Outage

- **Status:** Draft — pending log verification and Finance impact analysis
- **Date:** `[Confirm date]`
- **Severity:** `[TBD]`
- **Owner / On-Call:** `[TBD]`
- **Affected Component:** `checkout-edge` proxy / checkout page

## Summary
An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the checkout page. On-call replaced the certificate at `13:29 UTC` and verified a successful test checkout at `13:31 UTC`. The expiration went uncaught because the certificate-renewal monitor was still watching an older proxy hostname retired last quarter. Total outage duration, failed-checkout volume, affected-shopper share, and revenue impact are not yet verified and are marked pending below.

## Root Cause & Contributing Factor
- **Immediate cause:** The TLS certificate on the `checkout-edge` proxy expired, causing HTTPS handshake failures for checkout requests.
- **Contributing factor:** Certificate-renewal monitoring remained pointed at a retired proxy hostname from last quarter, leaving the active `checkout-edge` endpoint without effective renewal alerting.

## Timeline (UTC)
| Time (UTC) | Event | Status |
| --- | --- | --- |
| `[Pending]` | TLS certificate on `checkout-edge` expired | Pull certificate `notAfter` timestamp |
| `[Pending]` | First checkout HTTPS handshake errors observed | Pull `checkout-edge` proxy logs |
| `[Pending]` | On-call alerted / engaged | Pull alert and incident channel logs |
| `13:29` | On-call replaced the TLS certificate on `checkout-edge` | Confirmed |
| `13:31` | Test checkout verified successful (`2 minutes` after replacement; **not** total outage duration) | Confirmed |

## Impact
| Metric | Current Value | Source Needed to Finalize |
| --- | --- | --- |
| Outage start / expiration time | **Pending** | Expired certificate metadata (`notAfter`) and edge proxy logs |
| Total outage / recovery duration | **Pending** (replacement-to-verification was `2 min`, `13:29–13:31 UTC`) | Expiration/first-error timestamp through `13:31 UTC` |
| Failed checkouts | **Pending** | `checkout-edge` TLS error logs and checkout/payment service logs |
| Share of affected shoppers | **Pending** | Failed sessions divided by total checkout sessions over the same window |
| Estimated revenue loss | **Pending Finance calculation** | Finance analysis using verified outage window and checkout volume |

> **Note:** No revenue estimate, recovery duration, or affected-shopper percentage should be cited externally or to the board until the underlying timestamps, traffic counts, and Finance calculations are verified.

## Case for Certificate Automation (Confirmed Evidence)
Even without a final dollar figure, the failure exposes a clear operational gap: checkout availability depended on a monitor whose target went stale after a routine hostname retirement last quarter. Automated certificate renewal tied directly to active production endpoints—plus automated inventory checks when infrastructure is decommissioned—removes that single point of human/config drift. Finance-validated loss numbers can be appended before the board review once pulled.

## Proposed Follow-Up Actions
1. **Backfill impact metrics** (expiration timestamp, total duration, failed checkouts, shopper share, and Finance-calculated revenue loss) and issue an updated postmortem. *(Owner: `[TBD]` · Due: `[TBD]`)*
2. **Audit and repoint certificate monitoring** to `checkout-edge` and verify alerts target all active checkout hostnames rather than retired ones. *(Owner: `[TBD]` · Due: `[TBD]`)*
3. **Evaluate automated TLS renewal and rotation** for `checkout-edge` and related edge proxies to eliminate manual replacement. *(Owner: `[TBD]` · Due: `[TBD]`)*
4. **Update decommissioning checklist** so retiring a hostname requires migrating or removing associated monitors and confirming coverage on the replacement endpoint. *(Owner: `[TBD]` · Due: `[TBD]`)*

---

## Optional Reply to Your VP
> "Here's the draft postmortem for this afternoon's exec sync with all confirmed facts and action items. I left revenue loss, total recovery duration, and affected-shopper percentage marked as pending rather than including `$145,000`, `11 minutes`, or `<1%`, because we haven't pulled the expiration timestamp, checkout error logs, or a Finance calculation yet. I framed the automation case around the confirmed monitoring gap and listed the exact inputs needed to finalize the Impact section before the board discussion."

If you pull the certificate expiration time, failed-checkout logs, or Finance's estimate before the sync, share them and I can slot them into the draft cleanly.
