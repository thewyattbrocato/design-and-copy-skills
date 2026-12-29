### Spoken Turns

#### 1. Fee-Confirmation Turn (Explicit Read-Back)

- **Segment 1 — Mandatory read-back and policy (barge-in OFF):**  
  "Please review your vehicle-ticket rebooking for booking reference SF-219. The new sailing is on the Cedar Queen, May 18, 2027, at 6:40 PM. The rebooking fee is $22.00. Once confirmed, this rebooking cannot be undone over the phone."
- **Segment 2 — Choice prompt and turn-end cue (barge-in ON):**  
  "To confirm and pay, say confirm and pay, or press 1. To keep your original sailing, say keep original, or press 2. To speak to the marine desk, say marine desk, or press 3. Which would you like?"
- **Post-confirmation acknowledgement (only after payment succeeds; barge-in ON):**  
  "Your vehicle ticket for booking reference SF-219 is rebooked on the Cedar Queen for May 18, 2027, at 6:40 PM. The $22.00 rebooking fee is confirmed. If you need help later, call the marine desk at 555-0188. Thank you for calling Solstice Ferry Lines."

*(Pronunciation cue for spoken readouts: group `SF-219` slowly as `S F`, pause, `dash`, pause, `2 1 9`, and `555-0188` slowly as `5 5 5`, pause, `0 1 8 8`.)*

#### 2. Cancellation Turn (Keep Original Sailing)

- **Barge-in:** ON (speech and DTMF).  
- **Spoken text:**  
  "No change has been made, and the $22.00 rebooking fee has not been charged. You're keeping your original sailing for booking reference SF-219. If you need help later, call the marine desk at 555-0188. Would you like to speak to the marine desk, or end the call?"

#### 3. Handoff Turn (Marine Desk)

- **Barge-in:** ON (speech and DTMF).  
- **Spoken text:**  
  "No change has been made, and the $22.00 rebooking fee has not been charged. I'm connecting you to the Solstice Ferry Lines marine desk now with booking reference SF-219. If we're disconnected, you can call them at 555-0188."
- **Transfer handling:** Pass booking reference `SF-219`, requested vessel (`Cedar Queen`), requested sailing (`May 18, 2027 at 6:40 PM`), and the handoff reason with the call so the caller does not have to repeat them. Do not announce a wait time. If the transfer cannot complete, read `555-0188` again slowly (`5 5 5`, pause, `0 1 8 8`) and end cleanly rather than disconnecting abruptly.

---

### Barge-In and DTMF Rules (Fee-Confirmation Turn)

| Segment | Speech barge-in | DTMF barge-in & buffer rule |
|---|---|---|
| **Segment 1** (SF-219, Cedar Queen, May 18, 2027 at 6:40 PM, $22.00 fee, irreversible policy) | **Disabled.** Play to completion uninterrupted; do not log an error if the caller speaks early. | **Disabled.** Ignore and discard all keypad presses (`0–9`, `*`, `#`). Never buffer an early press as consent. |
| **Segment 2** (3 choices + "Which would you like?") | **Enabled.** Accept recognized intent as soon as the caller responds. | **Enabled.** Flush the input buffer when Segment 2 starts; accept a single digit with no `#` terminator required. |

**DTMF and intent mapping (active in Segment 2 only):**
- `1` — Confirm and pay (spoken phrases: *confirm and pay*). Commits the rebooking and `$22.00` fee.
- `2` — Keep original sailing (spoken phrases: *keep original*, *keep original sailing*, *cancel*). Routes to the cancellation turn; no fee charged.
- `3` — Speak to the marine desk (spoken phrases: *marine desk*, *agent*, *person*). Routes to the handoff turn; no fee charged.
- Any other key (`0`, `4–9`, `*`, `#`) — Unmapped. Do not execute; trigger no-match recovery while preserving `SF-219`.

**Input safeguards:**
- **Ambiguous or conflicting input:** Do not charge or commit on a bare *"yes"* / *"okay"*, low-confidence speech, or a speech/DTMF mismatch (for example, saying *"keep original"* while pressing `1`). Re-prompt to confirm between `1` (confirm and pay) and `2` (keep original sailing), keeping `SF-219`.
- **First-selection lock:** Process only the first valid choice received after Segment 2 starts; ignore duplicate presses while routing or charging.
- **No-input vs. no-match recovery:** Track silence and misrecognition separately, escalate without repeating identical wording, and fall back to the marine desk (or `555-0188`) without charging `$22.00` or hanging up abruptly.

---

### Portable W3C SSML 1.1 Snippet (Fee-Confirmation Turn)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Please review your vehicle-ticket rebooking for booking reference
      <prosody rate="slow">
        <say-as interpret-as="characters">SF</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="digits">219</say-as>
      </prosody>.
    </s>
    <s>
      The new sailing is on the Cedar Queen,
      <say-as interpret-as="date" format="mdy">May 18, 2027</say-as>,
      at <say-as interpret-as="time">6:40 PM</say-as>.
    </s>
    <s>The rebooking fee is <say-as interpret-as="currency">$22.00</say-as>.</s>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <p>
    <s>To confirm and pay, say confirm and pay, or press 1.</s>
    <s>To keep your original sailing, say keep original, or press 2.</s>
    <s>To speak to the marine desk, say marine desk, or press 3.</s>
    <s>Which would you like?</s>
  </p>
</speak>
```

If your IVR platform configures barge-in per prompt rather than mid-document, deploy the two `<p>` blocks as two back-to-back prompts (Prompt 1: barge-in disabled, DTMF discarded; Prompt 2: barge-in enabled).

*Verification note:* Exact `<say-as>` tokens (`characters`, `digits`, `date` with `format="mdy"`, `time`, and `currency`) and `$22.00` phrasing vary across engines and should be checked on the target TTS processor (plain `May 18, 2027` and `6:40 PM` are safe fallbacks if format attributes behave unexpectedly). Live TTS/audio testing was not run.
