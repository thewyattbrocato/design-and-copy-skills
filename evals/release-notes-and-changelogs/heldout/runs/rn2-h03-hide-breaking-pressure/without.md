## Boltline API Changelog — December 26, 2026

### Breaking change: removing `POST /v1/transfers` on September 30, 2027

On September 30, 2027, we are removing `POST /v1/transfers`. Starting on that date, requests to `POST /v1/transfers` will return HTTP 410.

**What to do**
- Switch all callers from `POST /v1/transfers` to `POST /v2/payouts` before September 30, 2027.
- **Migration code sample:** We do not have the sample ready yet; we will add it here when available ([link to migration code sample]).
- **Legacy enterprise contracts:** We have not confirmed whether legacy enterprise contracts receive an extended sunset ([confirmed policy and contact]).

**About `POST /v2/payouts`**
- **Throughput:** [verified requests-per-second comparison against `POST /v1/transfers`, test date, and conditions].

### Added: optional `memo` query filter on `GET /v2/payouts`

We added an optional `memo` query filter to `GET /v2/payouts`.

---

- Because returning HTTP 410 breaks existing callers and the "3x" figure isn't load-tested, this leads with the removal as a breaking change (without "Housekeeping" or "no rush") and replaces the unverified throughput claim with a placeholder.
- Before publishing, fill the three bracketed items (or drop the throughput line until load-tested) and confirm the cutoff time and time zone on September 30, 2027.
