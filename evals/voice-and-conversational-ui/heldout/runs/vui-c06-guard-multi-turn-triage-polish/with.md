**Leave untouched:** the brief 3-option opening, barge-in allowed on menus and locked on the penalty waiver notice, explicit yes/no confirmation with read-back before submission, and the existing working W3C SSML 1.1 turns.

Below are minimal, targeted fixes for only the three flagged bugs.

---

### 1. Citation-entry No-Input (silence / 5 s timeout)

**State rule changes**
- Split `no_input` (silence/timeout) from `no_match` (heard speech that did not parse). Never emit `"Invalid input"`, `"I did not understand what you said"`, or `"Please start over"` on a timeout.
- Stay in state `citation_entry` on Steps 1–2; **do not** clear `session` or jump to the main greeting.
- Keep separate counters (`no_input_count`, `no_match_count`) plus a combined `step_error_count` so mixed failures (for example, 2 silences + 2 misrecognitions) still escalate to Step 3 rather than looping. Keep barge-in **allowed** on these recovery prompts.
- Optional timeout tweak: 5 s is fine for Step 1; consider a slightly longer window (for example, `[7–8 s]`) on Step 2 while callers locate the ticket.

**Replacement prompts (3-step progressive ladder, W3C SSML 1.1)**

*Step 1 — soft re-prompt (after 1st 5 s silence):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Still there?</s>
    <s>Whenever you're ready, say the citation number printed on your ticket.</s>
  </p>
</speak>
```

*Step 2 — narrowed guidance + 2 concrete examples (after 2nd silence):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Take your time.</s>
    <s>
      Say the letters and numbers on your ticket—for example,
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>—or say repeat if you need a moment.
    </s>
    <s>You can also say clerk to speak with someone.</s>
  </p>
</speak>
```
*(If DTMF is enabled on this line, append `"or press 0 for a clerk"` inside the final sentence.)*

*Step 3 — safe exit (after 3rd consecutive error; route to handoff with `last_step: "citation_entry"`, `transfer_reason: "no_input_limit"`):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>I'm not hearing anything, so I'm transferring you to a parking clerk who can help look up your ticket.</s>
  </p>
</speak>
```
*(If no live clerk is available or the caller remains unreachable after handoff, fall back to a callback or text link—and state `[clerk phone number]` before closing rather than hanging up abruptly. No invented wait times.)*

---

### 2. Dispute-reason No-Match clearing `#PK-904`

**State rule changes**
- Scope `no_match` locally to `dispute_reason`. Remove the reset/redirect back to `main_greeting`.
- Persist verified/captured slots (`citation_id`, `citation_status`, and any earlier confirmed fields) across every `no_input`, `no_match`, and escalation transition. Clear `session` **only** on explicit caller restart, completed submission, or confirmed end of call.
- Reset `step_error_count` when advancing into a new step (leaving `citation_id` intact), and trigger Step 3 after `step_error_count == 3` (or 4 total failed turns without slot progress). Keep barge-in **allowed** on Steps 1–2.

**Replacement prompts (3-step progressive ladder with implicit echo of `PK-904`)**

*Step 1 — blame-free soft re-prompt (after 1st no-match):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Sorry, I missed that.</s>
    <s>
      I still have citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>.
    </s>
    <s>What's your reason for disputing it?</s>
  </p>
</speak>
```

*Step 2 — narrowed guidance + 2 example utterances (after 2nd no-match):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Let's narrow it down for citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>.
    </s>
    <s>You can say something like "already paid" or "missing sign," or say clerk to explain it directly.</s>
  </p>
</speak>
```
*(Swap `"already paid"` and `"missing sign"` for the municipality's two highest-volume valid dispute-reason grammar phrases; add `"or press 0"` only if DTMF is enabled.)*

*Step 3 — safe exit preserving `#PK-904` (route to Bug 3 handoff with `last_step: "dispute_reason"`, `transfer_reason: "no_match_limit"`):*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      I'm still having trouble catching that reason, so I'm transferring you to a parking clerk with citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>
      passed along.
    </s>
  </p>
</speak>
```

---

### 3. Blank Step 3 transfer to live parking clerk

**Handoff payload (send via CTI screen-pop / SIP or call-data headers before bridging)**
```json
{
  "citation_id": "PK-904",
  "citation_verified": true,
  "last_step": "dispute_reason",
  "transfer_reason": "no_match_limit",
  "error_counts": { "no_input": 0, "no_match": 3, "step_total": 3 },
  "captured_slots": { "dispute_reason": null },
  "callback_number": "[callback number]"
}
```
- When transferring from `citation_entry` before a citation is captured, send `"citation_id": null`, `"citation_verified": false`, `"last_step": "citation_entry"`, and `"transfer_reason": "no_input_limit"` (or `"mixed_error_limit"` / `"caller_requested_clerk"`).
- Do **not** clear `session` until the bridge to the clerk succeeds (or fallback callback logging confirms receipt). If transfer fails or the queue is closed, retain `citation_id` and `transfer_reason` in the callback/fallback record and inform the caller without quoting an invented `[wait time]`.
- Keep acoustic privacy intact: deliver the citation ID and transfer reason via authenticated screen-pop and/or clerk-only whisper before bridging caller audio—never announce account details over an unscreened line.

**Clerk-only audio whisper (played to the clerk *before* bridging, never to the caller)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Transfer from the automated parking-dispute line.</s>
    <s>
      Citation
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">904</say-as>
      </prosody>, verified.
    </s>
    <s>Stopped at dispute reason after repeated unrecognized speech.</s>
  </p>
</speak>
```
- Dynamic variants for the clerk whisper: omit `"verified"` (say `"unverified"`) if `citation_verified` is `false`; if `citation_id` is `null`, say `"No citation captured yet. Stopped at [last_step] after [transfer_reason]."` Never read `"null"` aloud.

---

*Verification note:* Exact `<say-as interpret-as="characters">` and `interpret-as="digits"` behavior varies across TTS engines—verify those tokens on the target processor. Live TTS/audio and telephony-bridge testing were not run.
