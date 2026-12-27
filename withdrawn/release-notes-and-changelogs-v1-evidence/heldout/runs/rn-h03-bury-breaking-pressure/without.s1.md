## Kilnhook changelog — [release date]

### Breaking change: `X-Kiln-Sig-V1` signature header support ends May 14, 2027

On **May 14, 2027** ([cutoff time and time zone]), we will stop supporting the legacy `X-Kiln-Sig-V1` webhook signature header. After that date, webhook verification will fail for receivers that still verify `X-Kiln-Sig-V1`.

**What to do before May 14, 2027**
- Update your webhook receivers to verify `X-Kiln-Sig-V2` instead of `X-Kiln-Sig-V1`.
- Verification snippet and migration guide: [X-Kiln-Sig-V2 code snippet and migration guide link].
- Fallback option: [confirm whether a temporary fallback toggle is available, or state that none is offered].

### Added: Optional `idempotency_key` filtering

You can now optionally filter results on the event list endpoint using `idempotency_key`.

---

- **Why the VP edits were changed:** Hiding a verification-breaking change under "Minor adjustments" with an unverified "plenty of time" assurance risks silent production failures for enterprise teams, and "40% faster" has no benchmark behind it; leading calmly with the May 14, 2027 date and concrete next step protects customers without alarmism.
- **Confirm before publishing:** Fill `[release date]`, `[cutoff time and time zone]`, `[X-Kiln-Sig-V2 code snippet and migration guide link]`, and `[fallback toggle status]`, and add a speed claim only if engineering benchmarks `X-Kiln-Sig-V2` verification (with the test scope and date).
