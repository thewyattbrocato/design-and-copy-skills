# Boltline API changelog

## Deprecated — breaking change on September 30, 2027

On September 30, 2027, Boltline will remove `POST /v1/transfers`. Callers still using `POST /v1/transfers` must switch to `POST /v2/payouts` before that date; the endpoint remains active until then, and starting September 30, 2027, requests to `POST /v1/transfers` will return HTTP 410.

- Migration example: [migration example]
- Legacy enterprise contracts: [extended sunset terms, if applicable]

## Added

- `GET /v2/payouts` now accepts an optional `memo` query filter.

---

- I kept the `POST /v1/transfers` removal at the top as a scheduled breaking change with its exact deadline instead of placing it under "Housekeeping" or adding "no rush — you have lots of time," so teams with long release cycles are not surprised by HTTP 410 responses on September 30, 2027.
- I left out the "3x more requests per second" claim for `POST /v2/payouts` because it has not been load-tested yet; add a throughput figure only once measured, with its test conditions.

**Questions to confirm before publishing**

- **Migration example:** Share the before-and-after request example for moving from `POST /v1/transfers` to `POST /v2/payouts` to replace `[migration example]`.
- **Legacy enterprise contracts:** Confirm whether legacy enterprise contracts receive an extended sunset past September 30, 2027 — and if so, which contracts qualify and the extended date; otherwise, remove that bullet before publishing.
