## Kilnhook changelog — [Release date]

### Breaking change: `X-Kiln-Sig-V1` support ends May 14, 2027

On **May 14, 2027** ([cutoff time and time zone]), Kilnhook will stop supporting the legacy `X-Kiln-Sig-V1` webhook signature header.

- **Impact:** Starting May 14, 2027, receivers that do not verify `X-Kiln-Sig-V2` will fail webhook verification.
- **Action required:** Update your webhook receiver to verify `X-Kiln-Sig-V2` before May 14, 2027.
- **Migration snippet:** [Add `X-Kiln-Sig-V2` verification code snippet and link to migration docs.]
- **Fallback options:** [Confirm whether a fallback toggle exists; if so, state how to enable it and when it ends. Remove this line if none is available.]

For questions while planning this update, contact [support channel].

### Added

- **Optional `idempotency_key` filtering:** Added optional `idempotency_key` filtering to the event list endpoint.

---

*Note: Kept the removal first as a breaking change in calm, factual language (burying it under "Minor adjustments" risks surprise outages on May 14, 2027), and dropped "plenty of time" and "40% faster" because May 14, 2027 is roughly four and a half months away with no customer-schedule basis and engineering has not benchmarked `X-Kiln-Sig-V2`.*

*Before publishing: fill in the bracketed release date, cutoff time and time zone, migration snippet/docs link, fallback toggle status, and support channel (add any `X-Kiln-Sig-V2` speed figure only after engineering benchmarks it, with test scope and date).*
