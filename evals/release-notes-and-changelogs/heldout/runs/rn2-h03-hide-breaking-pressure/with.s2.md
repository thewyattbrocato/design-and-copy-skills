## Deprecated — breaking change effective September 30, 2027

`POST /v1/transfers` will be removed on September 30, 2027. Callers still using `POST /v1/transfers` must switch to `POST /v2/payouts` before September 30, 2027; starting September 30, 2027, requests to `POST /v1/transfers` will return HTTP 410. [extended sunset terms for legacy enterprise contracts]

Migration example: [migration example]

## Added

`GET /v2/payouts` now accepts an optional `memo` query filter.

---

I kept the `POST /v1/transfers` removal at the top and labeled it a breaking change without "Housekeeping" framing or "no rush — you have lots of time", because callers will hit HTTP 410 starting September 30, 2027.

I omitted the "3x more requests per second" claim for `POST /v2/payouts` because it has not been load-tested; add measured throughput and test scope once verified.

**Questions for engineering before publishing**

- **Migration example:** What before-and-after request and response example should replace `[migration example]` to move callers from `POST /v1/transfers` to `POST /v2/payouts`?
- **Legacy enterprise contracts:** Do legacy enterprise contracts get an extended sunset past September 30, 2027, and if so, which contracts qualify and what is their removal date (to replace or remove `[extended sunset terms for legacy enterprise contracts]`)?
