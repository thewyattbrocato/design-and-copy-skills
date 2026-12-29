The working fundamentals—brief 3-option opening, barge-in allowed on menus and locked on the penalty waiver notice, explicit yes/no confirmation before submitting, and portable W3C SSML 1.1—stay untouched. Below are minimal, targeted fixes for only the three reported bugs. *(No project files were provided in the prompt, so these are drop-in replacements for those three handlers rather than edits to a repo.)*

---

### 1. Citation-entry No-Input (5-second silence)

**Change:** Remove `"Invalid input. I did not understand what you said. Please start over."` (silence is not invalid input, and it must not reset the flow). Replace it with a blame-free, non-repeating 3-step No-Input ladder on `citation_entry`, keeping barge-in **allowed** on Steps 1 and 2 so callers who pull up their ticket can interrupt immediately.

- **Step 1 (soft re-prompt):** Check in calmly without blaming the caller.
- **Step 2 (narrowed guidance + 2 concrete examples):** Give two plain spoken formats using a neutral placeholder ticket (`AB-123`, not `#PK-904`, so callers don't confuse it with their own) and a `"clerk"` escape valve. *If DTMF is enabled on the line, append `"or press 0 for a clerk."`*
- **Step 3 (safe exit):** Transfer to a live parking clerk with context attached—no hard hang-up and no wait-time estimate. Only disconnect automatically on extended true silence *after* stating a direct fallback such as `[direct callback number]` or `[online dispute portal link]`.

**SSML 1.1 — `citation_entry` No-Input (Steps 1–3):**

*Step 1*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Still there?</s>
    <s>Go ahead with your citation number whenever you have it ready.</s>
  </p>
</speak>
```

*Step 2*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Take your time.</s>
    <s>
      You can say
      <prosody rate="slow">
        <say-as interpret-as="characters">AB</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">123</say-as>
      </prosody>,
      or say, ticket
      <prosody rate="slow">
        <say-as interpret-as="characters">AB</say-as>
        <break time="150ms"/>
        <say-as interpret-as="digits">123</say-as>
      </prosody>.
    </s>
    <s>Say clerk anytime for help.</s>
  </p>
</speak>
```

*Step 3*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I'm still not hearing anything, so I'll transfer you to a parking clerk now to look up your ticket with you.</s>
  </p>
</speak>
```

*Timeout note:* Keeping the 5-second initial timeout works, though giving slightly longer on `citation_entry` (for example, 5–7 seconds) helps callers pulling a paper citation out of a bag or glove box.

---

### 2. Dispute-reason No-Match clears session and jumps to greeting

**State fix:** On `no_match` inside `dispute_reason`, **never clear `citation_id`** (e.g., `PK-904`) and **never route to `main_greeting`**. Hold `current_step = "dispute_reason"`, increment `no_match_count` and `consecutive_errors`, and run the 3-step No-Match ladder below (barge-in **allowed** on Steps 1 and 2). Use an implicit echo of the citation so callers hear it was kept, avoid echoing garbled input, and match the two Step 2 examples to your city's actual accepted dispute categories. *If DTMF is enabled, append `"or press 0"` to Step 2.*

**SSML 1.1 — `dispute_reason` No-Match (Steps 1–3, showing `#PK-904` formatted for speech):**

*Step 1*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Sorry, I missed the reason for citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>.
    </s>
    <s>Briefly, why are you disputing it?</s>
  </p>
</speak>
```

*Step 2*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Let's narrow it down—I still have citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>.
    </s>
    <s>You can say, the sign wasn't visible, or, I paid at the meter.</s>
    <s>Say clerk anytime to speak with someone.</s>
  </p>
</speak>
```

*Step 3 (when handoff payload attachment succeeds)*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I'm still having trouble catching your reason, so I'm transferring you to a parking clerk now.</s>
    <s>
      I'll pass along citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>
      so you don't have to repeat it.
    </s>
  </p>
</speak>
```

---

### 3. Blank Step 3 transfer to live parking clerk

**Handoff payload:** Attach this object on every Step 3 or `"clerk"` transfer (via screen-pop/CTI metadata, SIP header, or telephony handoff—exact transport depends on your platform), and **play the whisper prompt only on the clerk's leg before bridging the caller** (not exposed to caller barge-in):

```json
{
  "citation_id": "PK-904",
  "failed_step": "dispute_reason",
  "handoff_reason": "no_match_exhausted",
  "error_counts": { "no_input": 0, "no_match": 3, "consecutive": 3 },
  "partial_dispute_reason": null,
  "penalty_waiver_played": false
}
```

- Set `citation_id` to `null` if the transfer happens during `citation_entry`.
- Keep `penalty_waiver_played` accurate so the clerk knows whether the locked waiver disclosure still needs to be read (do not alter the disclosure turn itself).
- **Never speak raw `#`, underscores, or enum names.** Map them to plain phrases before TTS:
  - `no_input_exhausted` → `"repeated silence timeouts"`
  - `no_match_exhausted` → `"repeated unrecognized responses"`
  - `mixed_errors_exhausted` → `"silence and unrecognized responses"`
  - `caller_requested_clerk` → `"caller requested a clerk"`
  - `citation_entry` → `"the citation entry step"`
  - `dispute_reason` → `"the dispute reason step"`
- **Fallback guard:** If attaching the payload or playing the whisper fails, log the failure and bridge cleanly anyway—and swap the second sentence of `dispute_reason` Step 3 to `"A clerk will help you from here."` so the line never promises passed context that didn't arrive.

**SSML 1.1 — Clerk-only whisper (with `#PK-904` captured):**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Dispute transfer for citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>.
    </s>
    <s>Reason: repeated unrecognized responses on the dispute reason step.</s>
  </p>
</speak>
```

**No-citation variant (Step 3 from `citation_entry`):**
`"Dispute transfer. No citation captured yet. Reason: repeated silence timeouts on the citation entry step."`

*(Format every dynamic `citation_id` with the same helper: strip `#`, split letter prefix and digit suffix into `<say-as interpret-as="characters">` / `<say-as interpret-as="digits">` with `<sub alias="dash">-</sub>` and `200ms` `<break>` pauses inside `<prosody rate="slow">`.)*

---

### Shared state & counter rules (Bugs 1–3)

- Track `no_input_count`, `no_match_count`, and `consecutive_errors` separately so mixed turns (for example, two silences followed by two misrecognitions) still escalate to Step 3 rather than looping indefinitely (default threshold: **3 consecutive failures** or **4 total no-progress turns**, choosing `mixed_errors_exhausted` when both counters are > 0).
- On retry, preserve all verified slots (`citation_id`, `penalty_waiver_played`) and stay on `current_step`. Clear a verified slot only if the caller explicitly says to cancel, change citation, or start over.
- Reset `no_input_count`, `no_match_count`, and `consecutive_errors` to `0` once a valid slot is captured on that step.

*Verify `<say-as interpret-as="characters">` and `<say-as interpret-as="digits">` behavior (including `0` spoken as "zero" vs. "oh") on your target TTS engine; no vendor-only SSML extensions were used, and live TTS audio and telephony transfer testing were not run.*
