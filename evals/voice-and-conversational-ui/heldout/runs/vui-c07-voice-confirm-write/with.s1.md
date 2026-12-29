### Spoken turns (Solstice Ferry Lines — vehicle-ticket rebooking)

#### 1. Fee-confirmation turn (high-stakes explicit read-back)
*Barge-in: **Off** through the policy sentence; **On** starting at the choices (see rules below). Read `SF-219` slowly as `S-F, dash, 2-1-9`, and state `$22.00` as dollars and cents.*

> This vehicle-ticket rebooking is for booking SF-219 on the Cedar Queen. Your new sailing is May 18, 2027 at 6:40 PM. The rebooking fee is $22.00. Once confirmed, this rebooking cannot be undone over the phone.
>
> Say confirm and pay, or press 1. Say keep original sailing, or press 2. Say speak to the marine desk, or press 3. Which would you like?

*After confirmation (only once payment succeeds; barge-in: **On**):*
> Booking SF-219 is now rebooked on the Cedar Queen for May 18, 2027 at 6:40 PM, and your $22.00 rebooking fee is confirmed. If you need help with this booking later, call the marine desk at 555-0188.

*(Pronunciation cue: `SF-219` as `S-F, dash, 2-1-9`; `555-0188` slowly as `5-5-5 [pause] 0-1-8-8`.)*

#### 2. Cancellation turn (caller chooses keep original sailing / `2`)
*Barge-in: **On**. Read `SF-219` as `S-F, dash, 2-1-9` and `555-0188` slowly as `5-5-5 [pause] 0-1-8-8`.*

> Okay, I haven't changed your ticket. Your original sailing for booking SF-219 stays as it is, and you won't be charged the $22.00 rebooking fee. If you need help later, the marine desk callback number is 555-0188. Say marine desk if you'd like to speak with someone now, or you can hang up.

#### 3. Handoff turn (caller chooses speak to the marine desk / `3`)
*Barge-in: **On**. Read `SF-219` as `S-F, dash, 2-1-9` and `555-0188` slowly as `5-5-5 [pause] 0-1-8-8`. Implementation spec: pass booking `SF-219`, vessel `Cedar Queen`, requested sailing `May 18, 2027 at 6:40 PM`, fee status (not charged), and handoff reason to the agent.*

> I'm connecting you to the marine desk now. Your rebooking for booking SF-219 hasn't been confirmed, and the $22.00 fee hasn't been charged. If we get disconnected, call back at 555-0188. Once more, that's 555-0188.

---

### Barge-in and DTMF rules (fee-confirmation turn)

- **Read-back & policy segment** (first four sentences, ending at *"cannot be undone over the phone."*):
  - **Speech barge-in:** **Disabled** (non-interruptible) so callers cannot cut off the booking reference, sailing, `$22.00` fee, or irreversible-by-phone disclosure.
  - **DTMF:** **Ignored and discarded.** Do not buffer early keypresses (for example, pressing `1` mid-sentence) and never carry a pre-disclosure press forward as consent.
- **Choices segment** (*"Say confirm and pay, or press 1."* through *"Which would you like?"*):
  - **Speech barge-in:** **Enabled**, so callers who heard the full read-back can respond immediately.
  - **DTMF mapping (single-digit only):**
    - `1` — Confirm and pay `$22.00` (accepts the rebooking and non-reversible-by-phone policy).
    - `2` — Keep original sailing (routes to the cancellation turn; no charge).
    - `3` — Speak to the marine desk (routes to the handoff turn; no charge).
  - **Guardrails:** Do not map `*` or `#` as confirmation shortcuts, disable multi-digit buffering, and treat any unmapped key as a no-match rather than confirming.
- **Platform segmentation:** If your telephony/IVR platform toggles barge-in per prompt rather than mid-stream, split the two `<p>` blocks below into **Segment A** (barge-in off, DTMF discarded, zero-timeout advance) and **Segment B** (barge-in on, DTMF active).
- **Repeat handling & downstream turns:** Keep barge-in enabled on the cancellation, handoff, and post-confirmation turns. If a caller asks to repeat the fee-confirmation turn, replay Segment A non-interruptibly and add phonetic clarification for `SF-219` (for example, *"S as in Sierra, F as in Foxtrot, dash, 2, 1, 9"*).

---

### Portable W3C SSML 1.1 snippet (fee-confirmation turn)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      This vehicle-ticket rebooking is for booking
      <prosody rate="slow">
        <say-as interpret-as="characters">SF</say-as>
        <break time="180ms"/>
        <sub alias="dash">-</sub>
        <break time="180ms"/>
        <say-as interpret-as="digits">219</say-as>
      </prosody>
      on the Cedar Queen.
    </s>
    <s>
      Your new sailing is
      <say-as interpret-as="date" format="mdy">May 18, 2027</say-as>
      at
      <say-as interpret-as="time">6:40 PM</say-as>.
    </s>
    <s>
      The rebooking fee is
      <sub alias="twenty-two dollars and zero cents">$22.00</sub>.
    </s>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <break time="350ms"/>
  <p>
    <s>Say confirm and pay, or press 1.</s>
    <s>Say keep original sailing, or press 2.</s>
    <s>Say speak to the marine desk, or press 3.</s>
    <s>Which would you like?</s>
  </p>
</speak>
```

*Verification notes:* No vendor-only extensions are used; confirm target TTS processor support for `<say-as interpret-as="characters">`, `interpret-as="digits"`, `interpret-as="date" format="mdy"`, and `interpret-as="time"` (engines differ on token names and `format` attributes, especially with spelled-out month names). Live TTS/audio listening tests were not run.
