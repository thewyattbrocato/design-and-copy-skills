# Boltline API Changelog

## Breaking changes / Action required

- For callers still using `POST /v1/transfers`, this endpoint is deprecated and will be removed on September 30, 2027. Starting September 30, 2027, requests to `POST /v1/transfers` will return HTTP 410. Switch to `POST /v2/payouts` before September 30, 2027.
  - Migration code sample: [migration example]
  - Legacy enterprise contracts: [legacy enterprise contract sunset terms]

## Added

- Added an optional `memo` query filter to `GET /v2/payouts`.

---

**Questions for engineering before publishing**

- Do legacy enterprise contracts receive an extended sunset for `POST /v1/transfers`, and if so, what date applies and which contracts qualify?
- When will the `POST /v1/transfers` to `POST /v2/payouts` migration code sample be ready to replace `[migration example]`?

**Notes on requested edits**

- I kept the `POST /v1/transfers` removal at the top as a breaking change and left out "no rush — you have lots of time" rather than tucking it under "Housekeeping," because softening or burying a scheduled removal risks HTTP 410 outages for affected callers.
- I omitted the "3x more requests per second" claim for `POST /v2/payouts` because it has not been load-tested yet; provide measured results and scope once testing is complete if you want to publish a throughput figure.
