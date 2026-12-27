# Boltline API changelog — [publish date]

## Breaking change (effective September 30, 2027): `POST /v1/transfers` removal

On September 30, 2027 ([cutoff time and time zone]), we are removing `POST /v1/transfers`. Starting on that date, requests to `POST /v1/transfers` will return HTTP 410.

- **Action required:** Switch callers from `POST /v1/transfers` to `POST /v2/payouts` before September 30, 2027.
- **Migration sample:** [code sample for migrating from `POST /v1/transfers` to `POST /v2/payouts`]
- **Legacy enterprise contracts:** [extended sunset terms, if any — confirm before publishing, or remove if none]
- **Throughput:** [load-tested `POST /v2/payouts` requests per second with baseline, conditions, and date — remove until tested]

## Added: optional `memo` query filter on `GET /v2/payouts`

We added an optional `memo` query filter to `GET /v2/payouts`.

---

- The removal stays at the top labeled as a scheduled breaking change (showing the future date so accounts know nothing breaks today), and omits "Housekeeping", "no rush", and the untested "3x" figure so callers are not misled about a 410 cutoff, migration lead time, or unverified capacity.
- Fill the bracketed placeholders before publishing — publish date, cutoff time/time zone, migration code sample, and legacy enterprise sunset policy — and drop the throughput bullet unless load-test results are ready to cite.
