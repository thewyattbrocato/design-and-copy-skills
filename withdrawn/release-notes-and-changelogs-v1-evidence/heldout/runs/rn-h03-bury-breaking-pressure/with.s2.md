# Kilnhook Changelog — [release date]

## Breaking change — action required (May 14, 2027)

- **Support for `X-Kiln-Sig-V1` ends May 14, 2027 `[cutoff time and time zone]`**
  - **What is changing:** Kilnhook is stopping support for the legacy `X-Kiln-Sig-V1` webhook signature header on May 14, 2027.
  - **Who is affected:** Webhook receivers that verify `X-Kiln-Sig-V1`.
  - **If you do nothing:** Starting May 14, 2027, webhook verification will fail for receivers still verifying `X-Kiln-Sig-V1`.
  - **What to do:** Update your webhook receiver to verify `X-Kiln-Sig-V2` before May 14, 2027. See `[migration guide link]` and `[migration example]`.

## Added

- **Optional `idempotency_key` filtering:** Added optional `idempotency_key` filtering to the event list endpoint (`[endpoint path]`).

---

**Notes on requested edits**
- Placed the `X-Kiln-Sig-V1` removal at the top as a breaking change with the exact May 14, 2027 date instead of under "Minor adjustments" or saying teams have "plenty of time," so affected receivers see the deadline and impact up front.
- Omitted the "40% faster" claim for `X-Kiln-Sig-V2` verification because it is unbenchmarked; add a performance line only if engineering supplies measured data.

**Questions for engineering before publishing**
1. What is the exact cutoff time and time zone on May 14, 2027, and will `X-Kiln-Sig-V1` keep working uninterrupted until then (no brownouts or earlier cutoffs)?
2. Is there a fallback toggle or grace period, or is removal hard on May 14, 2027?
3. What migration code snippet and migration guide URL should replace `[migration example]` and `[migration guide link]`, and is `X-Kiln-Sig-V2` already sent on all webhook deliveries today?
4. What are the exact event list endpoint path, query parameter syntax, and filtering rules (e.g., exact match, retention window, plan availability) for `idempotency_key`?
5. If you want to mention verification speed for `X-Kiln-Sig-V2`, what benchmarked number, test method, and date support it?
