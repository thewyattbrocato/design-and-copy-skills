## Boltline API changelog

### Deprecated — breaking removal on September 30, 2027

- For callers using `POST /v1/transfers`, the endpoint is deprecated and will be removed on September 30, 2027. This is a breaking change: starting September 30, 2027, requests to `POST /v1/transfers` will return HTTP `410`. Switch to `POST /v2/payouts` before September 30, 2027.

  [migration example]

### Added

- Added an optional `memo` query filter to `GET /v2/payouts`.

---

- Kept the `POST /v1/transfers` removal at the top and labeled it a breaking change rather than placing it under "Housekeeping", and omitted "no rush — you have lots of time" because callers face a fixed HTTP `410` cutoff on September 30, 2027 and extended contract terms are unconfirmed.
- Omitted the "3x more requests per second" claim for `POST /v2/payouts` because it has not been load-tested; add it only once you have a measured figure with its test scope and date.

**Questions for engineering before publishing**

- **Legacy enterprise contracts:** Do any legacy enterprise contracts receive an extended sunset past September 30, 2027? If so, confirm which contracts qualify and their removal date so the scope line can be updated before publishing.
- **`[migration example]`:** Provide the before-and-after request/response snippet for moving from `POST /v1/transfers` to `POST /v2/payouts`, and note any payload or behavior changes callers must handle.
