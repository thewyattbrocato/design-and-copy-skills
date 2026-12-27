## Boltline API changelog

### Breaking changes

**Scheduled removal of `POST /v1/transfers` (September 30, 2027)**

On September 30, 2027, `POST /v1/transfers` will be removed and will return HTTP `410`. Callers currently using `POST /v1/transfers` must switch to `POST /v2/payouts` before that date. [legacy enterprise contract sunset terms]

[migration example]

### Added

- Added an optional `memo` query filter to `GET /v2/payouts`.

---

**Questions for engineering before publishing**

- **Migration code sample:** what is the verified before-and-after example for moving from `POST /v1/transfers` to `POST /v2/payouts` to replace `[migration example]`?
- **Legacy enterprise contracts:** confirm with contracts/product whether legacy enterprise accounts receive an extended sunset past September 30, 2027 (and, if so, what exact terms and date to put in `[legacy enterprise contract sunset terms]`, or remove the bracket if all callers share September 30, 2027).

**Notes**

- I kept the `POST /v1/transfers` removal at the top under **Breaking changes** instead of under "Housekeeping" and left out "no rush — you have lots of time" because removing an endpoint that returns HTTP `410` is a breaking change, and there is no basis to tell teams they have extra migration buffer.
- I omitted the "3x more requests per second" claim because `POST /v2/payouts` has not been load-tested yet; add a throughput figure only after load testing, alongside the test conditions.
