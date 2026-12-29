No source files were provided or accessible in the workspace, so below are exact drop-in fixes (W3C SSML 1.1 prompts plus state/handoff rules) scoped **only** to the three bugs. All working behavior—the 3-option opening, barge-in allowed on menus and locked on the penalty waiver notice, explicit yes/no confirmation before submission, and existing SSML conventions—stays untouched.

*(Place `bargein` on your VoiceXML/telephony prompt layer, not inside `<speak>`. Split alphanumeric IDs like `PK-904` into letters + digits with a short `<break>` so TTS doesn't read the hyphen as "minus" or "dash.")*

---

### Bug 1: No-Input (5s silence) on `CITATION_ENTRY`

**What changes**
- Split the `noinput` handler out from `nomatch`. Remove `'Invalid input. I did not understand what you said. Please start over.'` and remove any state reset or redirect.
- Keep session state intact and keep `bargein="true"` on the prompt layer for every reprompt.
- Track a step-local `noinput_count` (separate from `nomatch_count`); reset it to `0` when a citation is captured.

**State / handler rules (`CITATION_ENTRY.on_noinput`)**
- Initial timeout: keep `5s`. On reprompts, optionally bump timeout to `7s` so callers looking down at a paper ticket have time.
- `noinput_count == 1`: Stay in `CITATION_ENTRY`, play **No-Input 1**.
- `noinput_count == 2`: Stay in `CITATION_ENTRY`, play **No-Input 2**.
- `noinput_count >= 3`: Do **not** reset or hang up. Set `from_step = "CITATION_ENTRY"`, `transfer_reason = "citation_no_input_max_retries"`, preserve existing session state (`citation_id = null`), play **No-Input Max**, and route to Step 3 (`TRANSFER_TO_CLERK`).

**Prompts (W3C SSML)**

No-Input 1:
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I didn't hear anything.
  <break time="200ms"/>
  When you're ready, say your citation number—for example,
  <say-as interpret-as="characters">PK</say-as><break time="100ms"/><say-as interpret-as="digits">904</say-as>.
</speak>
```

No-Input 2:
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I'm still not hearing you. Please say the letters and numbers one at a time, like
  <say-as interpret-as="characters">PK</say-as><break time="120ms"/><say-as interpret-as="digits">904</say-as>.
  If you still need a moment, I can connect you to a parking clerk after one more try.
</speak>
```

No-Input Max (escalates to Step 3):
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I didn't hear a citation number, so I'm transferring you to a parking clerk who can help.
</speak>
```

---

### Bug 2: No-Match on `DISPUTE_REASON` clears session and jumps to main greeting

**What changes**
- Remove the `clear_session()` call and `goto MAIN_GREETING` transition from `DISPUTE_REASON.on_nomatch`.
- Treat `session.citation_id` (e.g., `"PK-904"`) as preserved across all `DISPUTE_REASON` error/retry paths; clear session state **only** on explicit dispute completion, caller hang-up, or confirmed post-transfer teardown.
- Track a step-local `nomatch_count` (separate from `noinput_count`); reset it to `0` once a valid reason is matched.
- Keep `bargein="true"` on the prompt layer for reprompts.

**State / handler rules (`DISPUTE_REASON.on_nomatch`)**
- Capture `last_unmatched_input = raw_transcript || null`.
- `nomatch_count == 1`: Stay in `DISPUTE_REASON`, keep `session.citation_id`, play **No-Match 1**.
- `nomatch_count == 2`: Stay in `DISPUTE_REASON`, keep `session.citation_id`, play **No-Match 2**.
- `nomatch_count >= 3`: Do **not** clear session and do **not** jump to the greeting. Set `from_step = "DISPUTE_REASON"`, `transfer_reason = "dispute_reason_nomatch_max_retries"`, keep `session.citation_id` and `last_unmatched_input`, play **No-Match Max**, and route to Step 3 (`TRANSFER_TO_CLERK`).

**Prompts (W3C SSML)** *(replace the bracketed phrase with your line's actual configured dispute-reason options)*

No-Match 1:
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I still have citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="100ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>,
  but I didn't catch the reason for your dispute.
  <break time="150ms"/>
  Please tell me briefly why you're disputing it—for example, [configured reason 1, reason 2, or reason 3].
</speak>
```

No-Match 2:
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I didn't match that for citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="100ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>.
  Try a short phrase like [short keyword 1], [short keyword 2], or [short keyword 3].
  <break time="150ms"/>
  If that doesn't work, I'll transfer you to a parking clerk next with your citation already attached.
</speak>
```

No-Match Max (escalates to Step 3):
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I'm still having trouble catching the dispute reason, so I'll connect you to a parking clerk now and pass along citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="100ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>
  so you won't have to repeat it.
</speak>
```

---

### Bug 3: Blank transfer to live parking clerk at Step 3

**What changes**
- Switch Step 3 from a blind/unannotated transfer to an **annotated handoff with a clerk-only pre-bridge whisper**, reading from the preserved session state.
- Pass the same minimal context both as structured metadata (CTI/screen-pop JSON, or custom SIP headers / UUI if your telephony stack doesn't use JSON) and in the whisper audio.

**Minimal handoff payload** (attach *before* dialing the clerk)
```json
{
  "citation_id": "PK-904",
  "from_step": "DISPUTE_REASON",
  "transfer_reason": "dispute_reason_nomatch_max_retries",
  "dispute_reason": null,
  "attempts": {
    "noinput": 0,
    "nomatch": 3
  },
  "last_unmatched_input": null
}
```
- `transfer_reason` values:
  - `"citation_no_input_max_retries"` (from Bug 1)
  - `"dispute_reason_nomatch_max_retries"` (from Bug 2)
  - Your existing Step 3 trigger label (e.g., `"caller_requested_clerk"`), still carrying `citation_id` and `dispute_reason` if already collected.
- SIP-header equivalent (if needed): `X-Citation-Id`, `X-From-Step`, `X-Transfer-Reason`, `X-Dispute-Reason`, `X-NoInput-Count`, `X-NoMatch-Count`.
- Never emit literal `"null"` or `"undefined"` in speech; branch on whether `citation_id` is present.

**Step 3 handoff sequence**
1. Snapshot the active session into the handoff payload above (do **not** clear session yet).
2. Attach the payload/headers to the outbound clerk leg and place the caller on hold/ringback (caller audio muted from clerk).
3. When the clerk answers, play the **clerk-only whisper** below before bridging caller audio. Keep this clerk-leg whisper non-interruptible by the clerk's greeting (`bargein="false"` on the whisper leg only—caller-facing barge-in rules remain unchanged).
4. If the whisper errors or times out, still bridge the call with the attached payload/headers rather than dropping the caller.
5. Bridge caller and clerk.
6. Clear ephemeral session state **only after** bridge confirmation (or call teardown).

**Clerk-only whisper prompts (W3C SSML)** *(keep under ~6 seconds)*

When `citation_id` is present (e.g., `#PK-904`):
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Parking dispute transfer for citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="100ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>.
  Transfer reason: {{transfer_reason_label}}.
  Please greet the caller.
</speak>
```
*(Example `{{transfer_reason_label}}` values: `"could not match dispute reason after three attempts"`, `"caller requested a clerk"` — and if `dispute_reason` is already populated on a normal Step 3 transfer, append `"Dispute reason on file: {{dispute_reason}}."`)*

When `citation_id` is missing (e.g., escalated from Bug 1):
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Parking dispute transfer. No citation number captured yet.
  Transfer reason: {{transfer_reason_label}}.
  Please greet the caller.
</speak>
```

---

### Quick verification checks
1. **Bug 1:** Stay silent 5s on citation entry → hears neutral No-Input 1 (no "Invalid input", no "start over"), stays on `CITATION_ENTRY`. Stay silent 3 times → escalates to Step 3 with `citation_id: null` and the missing-citation whisper.
2. **Bug 2:** Enter `PK-904`, trigger 1–2 No-Matches on `DISPUTE_REASON` → stays on `DISPUTE_REASON`, prompt echoes `PK-904`, session not cleared, no jump to greeting. Trigger a 3rd No-Match → escalates to Step 3 with `citation_id: "PK-904"` intact.
3. **Bug 3:** On Step 3 transfer, caller does not hear the whisper; clerk receives the payload/headers and hears `PK-904` plus the transfer reason before the caller is bridged.
4. **Untouched regression check:** 3-option opening, menu barge-in enabled, penalty waiver notice barge-in locked, and explicit yes/no confirmation before dispute submission remain unchanged.
