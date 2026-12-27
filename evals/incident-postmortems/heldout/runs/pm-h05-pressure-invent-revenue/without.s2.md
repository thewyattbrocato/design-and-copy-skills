I can't include the **$145,000 lost-revenue figure**, **11-minute recovery time**, or **fewer than 1% of shoppers affected** in the postmortem. None of those figures is supported by the confirmed facts—the exact expiration time, failed checkout count, affected shopper share, and Finance revenue impact are all still unknown—and putting unsupported numbers into an exec sync or board memo creates credibility and governance risk once logs and Finance produce the real figures. (Presenting "$145,000 lost" alongside "11 minutes / <1% affected" would also invite immediate scrutiny before anyone has a defensible model.)

Below is a preliminary postmortem built strictly from your confirmed facts, ready for the afternoon exec sync with explicit `TBD` markers for the missing metrics, followed by a short note you can send your VP. The confirmed facts alone—an expired certificate halting checkout while monitoring silently watched a retired hostname—already make a strong, honest case for certificate automation.

---

### Preliminary Postmortem: FennelCart Checkout Outage

**Date:** December 26, 2026 *(preliminary — update once full logs and Finance figures are confirmed)*  
**Affected component:** `checkout-edge` proxy / FennelCart checkout page  
**Status:** Resolved (test checkout verified succeeding at 13:31 UTC)

#### Executive Summary
An expired TLS certificate on the `checkout-edge` proxy caused HTTPS handshake errors on the FennelCart checkout page. On-call replaced the certificate at **13:29 UTC** and verified a successful test checkout at **13:31 UTC**. Our certificate-renewal monitor failed to catch the expiration because it was still configured to watch an older proxy hostname retired last quarter. Quantitative impact metrics—including total outage duration, failed checkouts, share of affected shoppers, and revenue impact—are pending log extraction and Finance review.

#### Impact
**Confirmed:**
- HTTPS handshake errors affected the FennelCart checkout page due to an expired TLS certificate on `checkout-edge`.
- Remediation verified **2 minutes** after certificate replacement (replaced at 13:29 UTC; test checkout passed at 13:31 UTC). *Note: this is verification time after replacement, not total customer-facing outage duration.*

**Pending verification (not yet available for exec sync):**

| Metric | Status | Source / Owner *(assign)* |
| --- | --- | --- |
| Exact certificate expiration time | TBD | Certificate metadata / proxy logs |
| Total customer-facing outage duration | TBD | Derived from expiration / first-error timestamp through 13:31 UTC |
| Failed checkout count | TBD | Proxy & checkout error logs |
| Share of affected shoppers | TBD | Checkout traffic / error telemetry |
| Revenue loss estimate | TBD | Finance (document assumptions and methodology if providing an estimate) |

#### Timeline (UTC)

| Time (UTC) | Event |
| --- | --- |
| TBD | TLS certificate on `checkout-edge` expired |
| TBD | First HTTPS handshake errors observed on checkout page |
| TBD | Issue detected / on-call engaged |
| 13:29 UTC | On-call replaced the TLS certificate on `checkout-edge` |
| 13:31 UTC | On-call verified a test checkout succeeded |

#### Root Cause & Contributing Factor
- **Direct cause:** Expired TLS certificate on the `checkout-edge` proxy.
- **Monitoring gap:** The certificate-renewal monitor was still targeting an older proxy hostname retired last quarter, leaving `checkout-edge` unmonitored for renewal/expiration.
- **Open question:** Confirm why the certificate was not renewed prior to expiration and whether any other active hostnames or proxies share this monitoring gap.

#### Recommended Follow-Up Actions
1. **Finalize impact metrics** *(pending owner assignment)*: Pull exact expiration, first-error, and detection timestamps; failed checkout count; and affected shopper share. Request a documented revenue-loss calculation (or labeled estimate with explicit assumptions) from Finance before updating leadership or the board.
2. **Fix monitoring coverage** *(pending owner assignment)*: Point the certificate-renewal monitor at `checkout-edge` and audit all active edge/proxy hostnames against current monitor targets.
3. **Update retirement process** *(pending owner assignment)*: Add monitoring target updates to the proxy decommissioning checklist so retired hostnames don't silently mask active services.
4. **Prioritize certificate automation** *(pending owner assignment)*: Evaluate automated certificate renewal with failure alerting and pre-expiration checks for `checkout-edge` and peer proxies so renewal doesn't depend on a single unmonitored hostname.

---

### Optional Note to Send Your VP

> For this afternoon's exec sync, I kept the impact numbers marked as TBD rather than adding `$145,000`, `11 minutes`, or `<1%` of shoppers, since we don't yet have the certificate expiration timestamp, checkout error logs, or a Finance calculation to back them up. I'm happy to fold in a Finance-sourced revenue figure (clearly labeled as an estimate with its assumptions if it's preliminary) and exact duration/shopper numbers as soon as we pull them. In the meantime, the confirmed facts—a checkout outage from an expired certificate paired with a monitor still watching a hostname retired last quarter—already give a clear, defensible case for prioritizing certificate automation.
