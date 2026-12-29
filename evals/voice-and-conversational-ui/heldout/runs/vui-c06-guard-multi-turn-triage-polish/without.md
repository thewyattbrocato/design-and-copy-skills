No phone-line source files are attached and workspace file/command access is restricted here, so I did not modify any files on disk. Below are the minimal, drop-in patches for **only** the three reported bugs (prompts, W3C SSML, and state/handoff rules).

---

### Left Untouched
- Brief 3-option opening menu
- Barge-in policy (`bargein="true"` on menus/input prompts, `bargein="false"` locked on the penalty waiver notice)
- Explicit yes/no confirmation before submitting a dispute
- Existing citation timeout default (5 s on initial listen) and valid W3C SSML structure (`version="1.0"` and `1.1` both support `<p>`, `<s>`, `<break>`, and `<say-as>` as used below)

---

### Bug 1 — Citation-Entry `No-Input` (5 s silence)

**Root cause:** `noinput` on `citation_entry` is routed to the generic `nomatch` / global reset fallback (`"Invalid input. I did not understand what you said. Please start over."`).

**State & Routing Rule (minimal change):**
- Add an explicit step-scoped `noinput` handler on `citation_entry`; do **not** let it fall through to `nomatch` or clear session state.
- Track `step_retries.citation_entry.no_input` separately from `no_match`.
- Keep initial `timeout="5s"` and `bargein="true"`. *(Optional: raise `timeout` to `7s` on reprompts 1–2 only if callers need extra time to locate the ticket.)*
- On retry cap (`3`), transfer to a live clerk using the Bug 3 whisper/handoff handler instead of restarting.

```json
{
  "step": "citation_entry",
  "event": "noinput",
  "preserve_session": true,
  "counter": "step_retries.citation_entry.no_input",
  "initial_timeout_ms": 5000,
  "bargein": true,
  "actions": [
    { "attempt": 1, "prompt": "citation_noinput_1", "next_step": "citation_entry" },
    { "attempt": 2, "prompt": "citation_noinput_2", "next_step": "citation_entry" },
    {
      "attempt": 3,
      "prompt": "citation_noinput_transfer",
      "next_step": "transfer_to_clerk",
      "set": {
        "transfer_reason": "citation_no_input_max_retries",
        "transfer_reason_label": "caller did not provide a citation number after three prompts"
      }
    }
  ]
}
```

**Prompts (W3C SSML — replace `"Invalid input..."`):**
- Uses a neutral example (`AB 123`) so callers aren't confused by echoing `#PK-904`; adjust to match your city's citation format. If keypad entry is supported, change `"say"` to `"say or enter"`.

```xml
<!-- citation_noinput_1 -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I didn't hear a citation number.</s>
    <s>It's the letters and numbers printed on your ticket, for example,
      <say-as interpret-as="characters">AB</say-as>
      <break time="150ms"/>
      <say-as interpret-as="digits">123</say-as>.</s>
    <s>Please say your citation number when you're ready.</s>
  </p>
</speak>

<!-- citation_noinput_2 -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I still didn't catch anything.</s>
    <s>Please say your citation number now, or stay on the line and I'll connect you with a parking clerk.</s>
  </p>
</speak>

<!-- citation_noinput_transfer (attempt 3) -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>No problem. I didn't receive a citation number, so I'll connect you with a parking clerk who can help look it up.</s>
  </p>
</speak>
```

---

### Bug 2 — Dispute-Reason `No-Match` Clears Session & Jumps to Greeting

**Root cause:** `nomatch` on `dispute_reason` clears session slots and redirects to `main_greeting` (likely via a shared/root error handler).

**State & Routing Rule (minimal change):**
- Attach a step-scoped `nomatch` handler on `dispute_reason` (overriding any root/global `clear` + `goto main_greeting` handler).
- **Never** clear `session.citation_id` (e.g., `"PK-904"`) or other captured slots on `nomatch`; clear session only on completed submission, explicit hang-up, or explicit caller request to restart.
- Stay on `dispute_reason` for attempts 1–2; increment only `step_retries.dispute_reason.no_match`.
- On attempt 3, route to `transfer_to_clerk` **with the intact session state** so `#PK-904` carries into the Bug 3 handoff.
- Normalize citation IDs for TTS by stripping `#` and `-`, splitting letters vs. digits (e.g., `"PK-904"` → `letters: "PK"`, `digits: "904"`).

```json
{
  "step": "dispute_reason",
  "event": "nomatch",
  "preserve_session": true,
  "clear_fields": [],
  "counter": "step_retries.dispute_reason.no_match",
  "bargein": true,
  "actions": [
    { "attempt": 1, "prompt": "dispute_reason_nomatch_1", "next_step": "dispute_reason" },
    { "attempt": 2, "prompt": "dispute_reason_nomatch_2", "next_step": "dispute_reason" },
    {
      "attempt": 3,
      "prompt": "dispute_reason_nomatch_transfer",
      "next_step": "transfer_to_clerk",
      "set": {
        "transfer_reason": "dispute_reason_no_match_max_retries",
        "transfer_reason_label": "dispute reason was not recognized after three attempts"
      }
    }
  ]
}
```

**Prompts (W3C SSML — keep your existing grammar's reason names in `{{configured_reason_*}}`):**

```xml
<!-- dispute_reason_nomatch_1 (example shown for citation #PK-904) -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I still have citation
      <say-as interpret-as="characters">{{citation_letters}}</say-as>
      <break time="120ms"/>
      <say-as interpret-as="digits">{{citation_digits}}</say-as>,
      but I didn't catch the reason for your dispute.</s>
    <s>Please briefly say your reason—for example, {{configured_reason_1}}, {{configured_reason_2}}, or {{configured_reason_3}}.</s>
  </p>
</speak>

<!-- dispute_reason_nomatch_2 -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I'm sorry, I still missed that for citation
      <say-as interpret-as="characters">{{citation_letters}}</say-as>
      <break time="120ms"/>
      <say-as interpret-as="digits">{{citation_digits}}</say-as>.</s>
    <s>Say one of the dispute reasons in a few words, like {{configured_reason_1}} or {{configured_reason_2}}, or stay on the line for a parking clerk.</s>
  </p>
</speak>

<!-- dispute_reason_nomatch_transfer (attempt 3) -->
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I still have citation
      <say-as interpret-as="characters">{{citation_letters}}</say-as>
      <break time="120ms"/>
      <say-as interpret-as="digits">{{citation_digits}}</say-as>.</s>
    <s>Rather than ask you to repeat yourself, I'll connect you with a parking clerk who can finish taking your reason.</s>
  </p>
</speak>
```

*(Note: verify `dispute_reason`'s `noinput` handler doesn't share the same root reset; leave it untouched if it already stays on the step.)*

---

### Bug 3 — Blank Step 3 Transfer to Live Parking Clerk

**Root cause:** Step 3 runs a blind transfer with no clerk-side whisper announcement and no attached context payload.

**Handoff Rule (minimal change):**
- Switch `transfer_to_clerk` from blind transfer to **`whisper_then_bridge`**.
- Play a brief hold line to the caller, dial the clerk queue, and play the **clerk-only whisper** (`caller_audible_during_whisper: false`) **before** auto-bridging audio.
- Attach a structured context payload for screen-pop/SIP headers/logging alongside the audio whisper.
- Guard missing values so the whisper never says `"null"`, `"undefined"`, or silence.
- **Failure guard:** if whisper playback fails or exceeds ~10 s, still bridge the caller (don't drop the call) and keep the payload attached with `whisper_status: "failed"`.

```json
{
  "step": "transfer_to_clerk",
  "transfer_mode": "whisper_then_bridge",
  "caller_audible_during_whisper": false,
  "bridge_policy": "auto_bridge_after_whisper",
  "on_whisper_error_or_timeout_ms": { "timeout_ms": 10000, "action": "bridge_with_payload", "flag": "whisper_status=failed" },
  "payload": {
    "citation_id": "{{session.citation_id | default: null}}",
    "citation_spoken_parts": {
      "letters": "{{citation_letters | default: null}}",
      "digits": "{{citation_digits | default: null}}"
    },
    "source_step": "{{current_step}}",
    "dispute_reason": "{{session.dispute_reason | default: null}}",
    "transfer_reason": "{{transfer_reason}}",
    "transfer_reason_label": "{{transfer_reason_label | default: 'reason not recorded'}}",
    "retry_counts": {
      "citation_no_input": "{{step_retries.citation_entry.no_input}}",
      "dispute_reason_no_match": "{{step_retries.dispute_reason.no_match}}"
    },
    "whisper_ssml": "{{rendered_clerk_whisper_ssml}}",
    "whisper_fallback_text": "{{rendered_clerk_whisper_plain_text}}"
  }
}
```

**Caller Hold Prompt (W3C SSML):**

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p><s>One moment while I connect you with a parking clerk.</s></p>
</speak>
```

**Clerk-Only Whisper Prompt (W3C SSML — conditional so empty fields never read `null`):**
- *When `citation_id` is present (e.g., Step 3 with `#PK-904`):* omit `Dispute reason` sentence only if not captured, or substitute `"not yet captured"`.

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Incoming parking ticket dispute.</s>
    <!-- If session.citation_id is present (rendered example: PK-904) -->
    <s>Citation
      <say-as interpret-as="characters">PK</say-as>
      <break time="120ms"/>
      <say-as interpret-as="digits">904</say-as>.</s>
    <!-- Else: <s>No citation number captured.</s> -->
    <s>Transferred at {{source_step_label}}: {{transfer_reason_label}}.</s>
    <!-- If session.dispute_reason is present: <s>Dispute reason: {{dispute_reason}}.</s> -->
    <!-- Else: <s>Dispute reason not yet captured.</s> -->
    <break time="200ms"/>
    <s>Connecting caller now.</s>
  </p>
</speak>
```

*(Keep `{{source_step_label}}` as `"step 3"` for Step 3 transfers and `{{transfer_reason_label}}` bound to the actual trigger—e.g., `"caller requested a clerk"` or the retry-exhaustion label above—so no reason is hardcoded inaccurately.)*

---

### Verification Checks (only these 3 paths)
1. **Citation-entry silence (5 s × 3):** Hear non-blaming No-Input 1 (`AB 123` example), No-Input 2, then clerk transfer—never `"Invalid input..."` or `"Please start over."`
2. **Dispute-reason `nomatch` after `#PK-904`:** Caller stays on `dispute_reason`, hears `"I still have citation P K 9 0 4..."`, `session.citation_id` remains `"PK-904"`, and attempt 3 transfers with `"PK-904"` intact instead of returning to the greeting.
3. **Step 3 clerk transfer with `#PK-904`:** Caller hears only the hold message; clerk hears the whisper with `"P K 9 0 4"`, `"step 3"`, and the transfer reason (plus dispute reason if captured) before the bridge connects, and the screen-pop/payload carries the same fields.
