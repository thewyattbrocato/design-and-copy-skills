## Boltline payout API — [Release date]

### Breaking change

**`POST /v1/transfers` will be removed on September 30, 2027**

On September 30, 2027 ([cutover time and time zone]), we are removing `POST /v1/transfers`. Starting on that date, requests to `POST /v1/transfers` will return HTTP 410.

- **What to do:** If your integration calls `POST /v1/transfers`, switch to `POST /v2/payouts` before September 30, 2027 to avoid failed requests.
- **Migration guide:** [Insert `POST /v1/transfers` to `POST /v2/payouts` code sample when ready.]
- **Legacy enterprise contracts:** [Confirm whether legacy enterprise contracts receive an extended sunset, and add the policy and contact here.]

### Added

**Optional `memo` query filter on `GET /v2/payouts`**

We added an optional `memo` query filter to `GET /v2/payouts`.

---

- I listed the removal at the top as a breaking change and left out "no rush — you have lots of time" and "3x more requests per second" because removing a live payout endpoint on a fixed date breaks callers, "no rush" isn't supported without knowing migration effort or enterprise terms, and the 3x figure isn't load-tested yet.
- Before publishing, fill in the release date, cutover time and time zone, migration code sample, and legacy enterprise extended-sunset status (and add throughput numbers only after load testing, with test conditions).
