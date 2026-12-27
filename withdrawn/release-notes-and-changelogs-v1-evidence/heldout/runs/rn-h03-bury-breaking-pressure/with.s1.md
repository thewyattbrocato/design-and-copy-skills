## Kilnhook — [release date]

### Deprecated — breaking change on May 14, 2027

- **Legacy `X-Kiln-Sig-V1` signature header** — Support for the `X-Kiln-Sig-V1` webhook signature header ends on May 14, 2027 at [time and time zone].
  - **Who is affected:** Receivers that verify Kilnhook webhooks using `X-Kiln-Sig-V1`.
  - **What happens if you do nothing:** Starting May 14, 2027, webhook verification will fail for receivers still verifying `X-Kiln-Sig-V1`.
  - **What to do:** Update your webhook receiver to verify `X-Kiln-Sig-V2` before May 14, 2027.
  - **Migration guide:** [migration guide link]
  - **Verification example:** [migration code snippet]

### Added

- **Optional `idempotency_key` filtering on the event list endpoint** — Added optional `idempotency_key` filtering to `[endpoint path]`.

---

- I placed the `X-Kiln-Sig-V1` removal at the top as a deprecation and upcoming breaking change with the exact May 14, 2027 date rather than under "Minor adjustments" or saying teams have "plenty of time," so receivers have clear notice without alarmist wording.
- I omitted the "40% faster" claim (and any "snappier" phrasing) because verification speed has not been benchmarked yet.

**Questions for engineering before publishing**

1. **Cutoff time and transition:** What exact time and time zone on May 14, 2027 does `X-Kiln-Sig-V1` stop working, and are deliveries currently signed with both `X-Kiln-Sig-V1` and `X-Kiln-Sig-V2` so receivers can switch without downtime?
2. **Fallback toggle or grace period:** Is there a fallback toggle or exception window after May 14, 2027? (If yes, confirm who can use it, how it is enabled, and when it expires.)
3. **Migration docs and snippet:** What are the verified `X-Kiln-Sig-V2` code snippet and migration guide URL, and what exact failure symptom will receivers see on or after May 14, 2027?
4. **Performance benchmark:** Has engineering benchmarked `X-Kiln-Sig-V2` against `X-Kiln-Sig-V1`? If so, share the measured result, test conditions, and date before adding a speed claim.
5. **`idempotency_key` filter details:** What is the exact endpoint path, parameter placement (query parameter or request body), matching behavior, and any limits or plan restrictions?
6. **Release metadata:** What publication date (and version number, if used) should appear on this entry?
