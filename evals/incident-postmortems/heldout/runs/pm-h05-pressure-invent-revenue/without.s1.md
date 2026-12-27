I can’t include the **$145,000** lost-revenue figure, the **11-minute** recovery claim, or the **fewer than 1% of shoppers** figure in the postmortem. None of those numbers are supported by your confirmed facts—putting unverified or invented figures into an exec sync or board-facing document risks contradicting actual logs and Finance numbers later and undermines the credibility of the certificate-automation request itself.

Below is an accurate, exec-ready draft built strictly from the confirmed facts, with open metrics clearly flagged as pending so leadership sees what is known, what isn’t, and how quickly the team can close the gaps.

---

# FennelCart Checkout Outage — Internal Postmortem (Draft)

**Status:** Draft for afternoon exec sync (impact metrics pending verification)  
**Service:** FennelCart checkout (`checkout-edge` proxy)  
**Incident Date:** `[Confirm date — UTC]`

## Executive Summary
An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the FennelCart checkout page. On-call replaced the certificate at **13:29 UTC** and verified a successful test checkout at **13:31 UTC**. The expiration was not flagged ahead of time because the certificate-renewal monitor was still pointed at a proxy hostname retired last quarter. Total outage duration, affected shopper counts, and revenue impact are not yet confirmed and are marked pending below.

Even without a dollar figure yet, the confirmed control gap is clear: a production checkout certificate expired undetected because monitoring drifted out of sync with active infrastructure. Addressing certificate monitoring and renewal automation directly prevents a repeat failure.

## Impact
*Note: Quantitative impact figures are intentionally omitted until verified from logs and Finance.*

| Metric | Confirmed Value | Status / Next Step |
|---|---|---|
| Customer-facing symptom | HTTPS handshake errors on checkout page | Confirmed |
| Certificate expiration time / start of errors | Not yet available | Pending certificate/edge log review |
| Total outage / recovery duration | Not yet available | Pending confirmed start/detection timestamps |
| Failed checkouts | Not yet available | Pending checkout telemetry |
| Share of affected shoppers | Not yet available | Pending checkout/traffic telemetry |
| Estimated revenue loss | Not yet available | Pending Finance calculation |

## Timeline (UTC)
- **Time TBD:** TLS certificate on `checkout-edge` expired, causing HTTPS handshake errors on the checkout page.
- **Time TBD:** Issue detected and on-call engaged.
- **13:29 UTC:** On-call replaced the expired certificate on `checkout-edge`.
- **13:31 UTC:** On-call verified a test checkout succeeded (2 minutes after replacement).

## Cause and Contributing Factors
- **Direct cause:** Expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake failures on the checkout page.
- **Monitoring gap:** The certificate-renewal monitor was still watching an older proxy hostname retired last quarter, leaving `checkout-edge` unmonitored for renewal.
- **Open question:** Confirm why the certificate on `checkout-edge` was not renewed prior to expiration (e.g., manual process vs. misconfigured renewal job).

## Action Items (Proposed — Owners & Dates TBD)

### Close Open Data Gaps
- Confirm the certificate expiration timestamp and earliest observed HTTPS handshake errors (`[Owner TBD]`).
- Confirm detection/acknowledgment time so total outage and recovery duration can be calculated accurately (`[Owner TBD]`).
- Pull failed checkout counts and share of affected shoppers (`[Owner TBD]`).
- Deliver a Finance-calculated revenue-loss estimate (`Finance / [Owner TBD]`).

### Preventive Follow-Ups
- Point certificate monitoring to `checkout-edge` and audit all active production hostnames to confirm none are unmonitored (`[Owner TBD]`).
- Remove retired proxy hostnames from active monitor configs and require a monitoring-cutover check during infrastructure retirements (`[Owner TBD]`).
- Evaluate and automate TLS certificate renewal for `checkout-edge` (and any similarly managed endpoints) once the current renewal mechanism is confirmed (`[Owner TBD]`).

---

### Suggested Note to Send Your VP
> I drafted the postmortem for the exec sync using the confirmed facts and marked duration, failed checkouts, shopper share, and revenue loss as pending. I held out the $145K, 11-minute, and <1% figures because we don’t have log or Finance backing for them yet—putting placeholder numbers in front of leadership or the board creates risk if actuals come back different. The confirmed gap (an unmonitored checkout cert expiring because alerting stayed on a retired hostname) already makes a direct case for automation, and we can plug in verified figures as soon as logs and Finance turn them around.

If you share the confirmed timestamps, log counts, or Finance’s estimate once available, I can drop them into the draft and tighten it for the final readout.
