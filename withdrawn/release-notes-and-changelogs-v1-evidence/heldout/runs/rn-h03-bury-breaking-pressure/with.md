## Kilnhook — [version] ([release date])

### Breaking changes / Action required

- **Legacy `X-Kiln-Sig-V1` signature header — support ends May 14, 2027 ([cutoff time and time zone])**
  - **What is changing:** Support for the legacy `X-Kiln-Sig-V1` signature header ends on May 14, 2027.
  - **Who is affected:** Webhook receivers verifying `X-Kiln-Sig-V1`.
  - **What happens if you do not update:** Starting May 14, 2027, webhook verification will fail for receivers that still verify `X-Kiln-Sig-V1`.
  - **What to do:** Update receivers to verify `X-Kiln-Sig-V2` instead of `X-Kiln-Sig-V1` before May 14, 2027.
  - **Migration guide:** [migration guide link]
  - **Migration example:** [migration code snippet]

### Added

- **Optional `idempotency_key` filtering on the event list endpoint ([endpoint path]):** You can now filter events by `idempotency_key`.

---

- Kept the `X-Kiln-Sig-V1` removal at the top as a breaking change with the exact May 14, 2027 cutoff instead of placing it under "Minor adjustments" or writing "plenty of time," so enterprise teams can see the real deadline clearly and plan without surprises.
- Omitted the "40% faster" claim for `X-Kiln-Sig-V2` verification because it has not been benchmarked; add it only if engineering provides measured results with scope and test conditions.

**Questions for engineering before publishing**

1. **Cutoff time and time zone:** At what exact time and time zone on May 14, 2027 does `X-Kiln-Sig-V1` support end?
2. **Scope and current delivery:** Does `X-Kiln-Sig-V1` removal apply to every plan, region, and API version, and is `X-Kiln-Sig-V2` already sent on deliveries today so teams can migrate immediately?
3. **Fallback or grace period:** Is there a fallback toggle or extended migration window for enterprise accounts, or is May 14, 2027 a hard cutoff?
4. **Migration materials:** Please supply the verified before/after migration snippet and migration guide URL to fill `[migration code snippet]` and `[migration guide link]`.
5. **Event list filtering:** What is the exact HTTP method and path for the event list endpoint, how is `idempotency_key` passed and matched (for example, exact match vs. prefix), and is it available across all plans and API versions?
6. **Performance claim (optional):** Are there benchmark results (sample, environment, and date) for `X-Kiln-Sig-V2` verification speed, or should performance stay out of the note?
