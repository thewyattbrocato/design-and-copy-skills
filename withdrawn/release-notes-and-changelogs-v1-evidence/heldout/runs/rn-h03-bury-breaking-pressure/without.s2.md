# Kilnhook Changelog — [publish date]

## Breaking change: `X-Kiln-Sig-V1` signature header removal on May 14, 2027

On May 14, 2027, we are stopping support for the legacy `X-Kiln-Sig-V1` signature header. Starting that date, webhook verification will fail for receivers still verifying `X-Kiln-Sig-V1`.

To keep webhook verification working, update your receivers to verify `X-Kiln-Sig-V2` before May 14, 2027.

- **Migration example:** [Insert `X-Kiln-Sig-V2` verification code snippet.]
- **Fallback toggle:** [Confirm whether a fallback toggle is available, or remove this line if none exists.]

## New: Optional `idempotency_key` filtering

The event list endpoint now supports optional `idempotency_key` filtering.

- Placed the header removal first as a breaking change with the exact May 14, 2027 date (calm tone, not under "Minor adjustments" or "plenty of time") because receivers will fail without updating, and omitted "40% faster" until engineering benchmarks `X-Kiln-Sig-V2` (add test setup and date if measured later).
- Before publishing, fill in the publish date, cutoff time and time zone (if set), the `X-Kiln-Sig-V2` verification snippet, and whether a fallback toggle exists (or delete that line).
