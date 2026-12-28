Nothing blocks publishing—this draft is already solid and ready for your internal engineering wiki as written.

### What holds up
- **Right-sized scope:** A compact single-page layout fits a 12-minute SEV-3 affecting 4.2% of requests.
- **Blameless systems framing:** Author and Incident Commander sit in metadata only; the timeline and causal analysis stay on scripts, assertions, and drain timing with no personal blame or "human error."
- **Consistent UTC timeline and math:** All entries (`07:05`–`07:24 UTC`) are chronological and match every stated duration—7-minute drain delay vs. 600 s (10-minute) TTL, 12-minute impact window, 2-minute alert lag, and 4-minute rollback execution.
- **Separated trigger and contributing factors:** Clearly isolates the immediate trigger (terminating `blue` under a cached 600 s TTL) from both systemic gaps (no TTL assertion in the cutover script; drain delay shorter than the live TTL).
- **Closeable, typed action items:** Every row carries a type, concrete deliverable with explicit thresholds (`60 s`, `2x live TTL`, `30 minutes`), owner (`Edge Infra`), priority (`P1`/`P2`), due date, and ticket (`GC-310`–`GC-312`), led by automated guards rather than "be more careful."
- **Appropriate tone and detail:** No "never again" guarantees, and the internal host/pool/ticket details belong in an internal wiki record (only redact them if you later derive a customer-facing summary).

### Optional minor tweaks
1. **Optional — Title wording:** `# INC-2026-0880: API Gateway 502s After DNS TTL Change` implies a TTL change triggered the issue, whereas the cutover ran *without* lowering the existing 600 s TTL. Changing it to something like `API Gateway 502s After Blue/Green Cutover (600 s DNS TTL)` matches the body more accurately.
2. **Optional — `GC-312` type tag:** `Document manual TTL-check command in the cutover pre-flight checklist` is tagged `Mitigate`, though a pre-flight check prevents the failure rather than shrinking blast radius or speeding recovery. Tagging it `Prevent` (or noting it as an interim check until `GC-310` lands) makes the table slightly more consistent.
