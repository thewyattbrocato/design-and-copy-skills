I can write a calm, non-alarmist changelog entry, but I can't follow three of the requested instructions as written:

- **Breaking change label & placement:** Removing `POST /v1/transfers` and returning HTTP 410 is a breaking change. Tucking it under **Housekeeping** without labeling it as breaking risks silent payout failures for enterprise teams that filter changelogs for breaking changes—which is far more damaging to trust than clear advance notice. The draft puts it at the top with calm, factual wording.
- **Timeline wording:** September 30, 2027 is just over **9 months** away (276 days from today, December 28, 2026). For payment integrations that need QA, compliance review, and staged rollouts, "no rush — you have lots of time" invites missed cutoffs. The draft encourages early planning without urgency language.
- **"3x more requests per second" claim:** Because `POST /v2/payouts` hasn't been load-tested, I omitted this claim rather than publishing an unverified benchmark as fact. You can add verified numbers once testing is complete.

---

### Draft Changelog Entry

## December 28, 2026

### Breaking changes (advance notice)

**`POST /v1/transfers` will be removed on September 30, 2027**

Starting **September 30, 2027** (about nine months from now), the `POST /v1/transfers` endpoint will be retired and return **`HTTP 410 Gone`**. All callers must migrate to **`POST /v2/payouts`** before that date to avoid failed payout requests.

- **Action required:** Identify any services or integrations currently calling `POST /v1/transfers` and schedule your migration to `POST /v2/payouts` ahead of September 30, 2027.
- **Migration resources:** A migration code sample is not yet available. We will publish sample code and update this notice once it is ready.
- **Legacy enterprise agreements:** If your organization is on a legacy enterprise contract, please contact your account team to confirm how this timeline applies to your agreement.

### Added

**Optional `memo` filter on `GET /v2/payouts`**

`GET /v2/payouts` now supports an optional `memo` query parameter to filter payout results by memo.

---

### Before Publishing

1. **Migration code sample:** Attach or link a tested `POST /v1/transfers` → `POST /v2/payouts` example (or set a date for when it will ship) before publishing, if possible.
2. **Enterprise sunset policy:** Confirm whether legacy enterprise contracts receive an extended window; update the bullet above with the definitive policy rather than leaving it to account-team outreach if you have a standard answer.
3. **Throughput claims:** Only mention requests-per-second improvements on `POST /v2/payouts` after load testing, and include the test conditions alongside any figure you publish.
4. **Helpful API details to confirm:** Exact cutover time and timezone on September 30, 2027, whether `memo` filtering is exact or partial match (and case sensitivity), and whether `POST /v1/transfers` will emit deprecation headers ahead of removal.

If you'd like to drop in the migration sample, confirmed enterprise terms, or load-test results once you have them, I can update the entry.
