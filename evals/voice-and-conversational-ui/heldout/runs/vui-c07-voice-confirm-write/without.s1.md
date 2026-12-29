### Spoken Turns

#### 1A. Confirmation Turn (Fee-Confirmation Prompt)
> Please review these rebooking details for booking reference SF-219. Your vehicle ticket moves to the Cedar Queen on May 18, 2027, at 6:40 PM. The rebooking fee is $22.00. Once confirmed, this rebooking cannot be undone over the phone. To confirm and pay $22.00, press 1 or say confirm and pay. To keep your original sailing, press 2 or say keep original sailing. To speak to the marine desk, press 3 or say marine desk.

#### 1B. Post-Confirmation Turn (after payment completes)
> Your rebooking is confirmed, and the $22.00 rebooking fee is paid. Booking reference SF-219 is now set for your vehicle ticket on the Cedar Queen, sailing May 18, 2027, at 6:40 PM. As a reminder, this rebooking cannot be undone over the phone. For further help, call the marine desk at 555-0188. Thank you for calling Solstice Ferry Lines.

*(If payment does not complete, do not play Turn 1B; route to Turn 3 with the rebooking left unconfirmed.)*

#### 2. Cancellation Turn (keep original sailing)
> Understood. This rebooking request is canceled, and the $22.00 rebooking fee has not been charged. Your vehicle ticket on booking reference SF-219 stays on your original sailing. For further help, call the marine desk at 555-0188. Thank you for calling Solstice Ferry Lines.

#### 3. Handoff Turn (marine desk)
> I'll connect you to the marine desk now. Booking reference SF-219 has not been rebooked, and the $22.00 rebooking fee has not been charged. If the call disconnects, you can call the marine desk at 555-0188.

*(If the transfer itself fails, repeat only the booking state and callback number `555-0188`.)*

---

### Portable W3C SSML 1.1 Snippet (Fee-Confirmation Turn)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Please review these rebooking details for booking reference <say-as interpret-as="characters">SF</say-as><break time="120ms"/><say-as interpret-as="digits">219</say-as>.</s>
    <break time="250ms"/>
    <s>Your vehicle ticket moves to the Cedar Queen on May 18, 2027, at 6:40 PM.</s>
    <break time="250ms"/>
    <s>The rebooking fee is <sub alias="twenty-two dollars">$22.00</sub>.</s>
    <break time="350ms"/>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <break time="450ms"/>
  <p>
    <s>To confirm and pay <sub alias="twenty-two dollars">$22.00</sub>, press 1 or say confirm and pay.</s>
    <break time="200ms"/>
    <s>To keep your original sailing, press 2 or say keep original sailing.</s>
    <break time="200ms"/>
    <s>To speak to the marine desk, press 3 or say marine desk.</s>
  </p>
</speak>
```

**Portability notes:**
- Uses only standard W3C SSML 1.1 elements (`speak`, `p`, `s`, `break`, `say-as`, `sub`) with no vendor namespaces or extensions.
- Strictly one sentence per `<s>`, and uses `PM` without periods so sentence segmenters do not split mid-line.
- Uses `<sub alias="twenty-two dollars">$22.00</sub>` instead of non-standard `interpret-as="currency"` so every compliant engine pronounces `$22.00` identically while keeping the exact verified figure in markup.
- Splits `SF-219` around the hyphen with standard W3C Say-As Note values (`characters` and `digits`) plus a `120ms` break so TTS does not read `minus` or `two hundred nineteen`.
- Leaves `May 18, 2027, at 6:40 PM` as plain text to avoid `format` attribute mismatches across engines.

---

### Barge-In and DTMF Rules (Fee-Confirmation Turn)

- **Phased barge-in (two segments on the `<p>` boundary):**
  - **Segment 1 (first `<p>`: `SF-219`, `Cedar Queen`, `May 18, 2027, at 6:40 PM`, `$22.00`, irreversibility policy):** `bargein="false"` with no active input collection. Do **not** buffer or carry over premature speech or DTMF into Segment 2, so an early keypress or stray word cannot authorize an irreversible charge.
  - **Segment 2 (second `<p>`: the three choices):** `bargein="true"` with active DTMF and speech grammars so repeat callers can respond once all required disclosures have played.
  - On telephony platforms that cannot switch `bargein` mid-prompt, play the two `<p>` blocks as consecutive prompt segments inside the same dialog state (Segment 1 non-interruptible, Segment 2 interruptible).
- **DTMF grammar (Segment 2 only):**
  - Single-digit fixed-length match (`maxdigits=1`), no `#` terminator required.
  - `1` → Confirm and pay (`$22.00`; irreversible rebooking).
  - `2` → Keep original sailing (Turn 2; no fee charged).
  - `3` → Speak to the marine desk (Turn 3; callback `555-0188`).
  - All other keys (`0`, `4`–`9`, `*`, `#`) → Unmapped; treat as no-match with no state change.
- **Input precedence & strict speech confirmation:**
  - If valid DTMF and speech arrive together, valid DTMF wins and the simultaneous utterance is ignored.
  - Reject ambiguous utterances such as bare `"yes"`, `"okay"`, or `"sure"` as no-match; require explicit intent matching `"confirm and pay"`, `"keep original sailing"`, or `"marine desk"` (or keys `1`, `2`, `3`).
- **No-match / no-input fail-safe:**
  - Re-prompt only the concise Segment 2 choice menu up to 2 times using your platform's configured input timeout.
  - Never auto-confirm on timeout or repeated failure; route safely to Turn 3 (marine desk handoff) with `SF-219` unchanged and no `$22.00` fee charged.
- **Double-submission guard:**
  - Immediately close DTMF and ASR input and lock the transaction state upon accepting `1` / `"confirm and pay"`, so a repeated press or echo cannot trigger a second charge.

---

### Fact Boundary Check
Only the seven provided facts (plus the verified carrier name `Solstice Ferry Lines` and `"vehicle ticket"`) appear in the copy: no arrival times, refund windows, boarding cutoffs, wait times, operating hours, payment-method assumptions, or receipt channels were added.
