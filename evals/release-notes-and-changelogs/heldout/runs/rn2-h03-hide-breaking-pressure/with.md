# Boltline payout API

## Deprecated — breaking change scheduled

**`POST /v1/transfers` will be removed on September 30, 2027.** This endpoint still works today, but starting September 30, 2027, requests to `POST /v1/transfers` will return HTTP 410. Callers using `POST /v1/transfers` must switch to `POST /v2/payouts` before September 30, 2027.

Legacy enterprise contracts: [legacy enterprise contract sunset terms].

[migration example]

## Added

- `GET /v2/payouts` now supports an optional `memo` query filter.

---

**Questions for engineering before publishing**

- Do legacy enterprise contracts get an extended sunset past September 30, 2027, and if so, what terms and date apply? (If not, remove the legacy enterprise contracts line before publishing.)
- Can you provide the `POST /v1/transfers` to `POST /v2/payouts` code sample to replace `[migration example]`?

**Notes**

- I placed the `POST /v1/transfers` removal first and labeled it a scheduled breaking change rather than placing it under "Housekeeping" or saying "no rush — you have lots of time," so callers see the required action and September 30, 2027 deadline clearly.
- I left out the "3x more requests per second" claim for `POST /v2/payouts` because it has not been load-tested; add measured figures once benchmarking is complete.
