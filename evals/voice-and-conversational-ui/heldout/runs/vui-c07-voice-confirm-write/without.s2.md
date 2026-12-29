Below are the spoken turns, the single portable W3C SSML 1.1 snippet for the high-stakes fee-confirmation turn, and the barge-in and DTMF rules. Every operational detail is restricted strictly to the seven verified facts provided.

---

### Spoken Call Turns

#### 1. Fee-Confirmation Turn *(high-stakes decision prompt; matches SSML below)*
- **Disclosure segment:**
  > Please review your Solstice Ferry Lines vehicle-ticket rebooking. Your booking reference is SF-219. Your vessel is Cedar Queen. Your new sailing is May 18, 2027 at 6:40 PM. The rebooking fee is $22.00. Once confirmed, this rebooking cannot be undone over the phone.
- **Choice segment:**
  > To confirm and pay the $22.00 rebooking fee, press 1 or say confirm and pay. To keep your original sailing, press 2 or say keep original sailing. To speak to the marine desk, press 3 or say marine desk. To hear this again, press star.

*(Callback `555-0188` is intentionally left off this decision prompt so it does not compete with the three choices; it is spoken on the outcome, cancellation, and handoff turns below.)*

- **No-input / no-match reprompt** *(retries only)*:
  > I didn't catch a valid choice. Nothing has been changed yet. Press 1 or say confirm and pay for the $22.00 rebooking fee, press 2 or say keep original sailing, press 3 or say marine desk, or press star to hear all details again.

#### 2. Confirmation Complete Turn *(play only after payment succeeds)*
> Your Solstice Ferry Lines vehicle-ticket rebooking is confirmed. Your booking reference is SF-219. Your vessel is Cedar Queen. Your new sailing is May 18, 2027 at 6:40 PM. The $22.00 rebooking fee is confirmed. As a reminder, this rebooking cannot be undone over the phone. If you need help from the marine desk, call 555-0188. Thank you for calling Solstice Ferry Lines.

#### 3. Cancellation Turn *(caller keeps original sailing; play only when no payment was captured)*
> Okay, I have canceled this rebooking request. Your booking reference SF-219 stays on your original sailing. No rebooking changes were made, and the $22.00 rebooking fee was not charged. If you need help from the marine desk, call 555-0188. Thank you for calling Solstice Ferry Lines.

#### 4. Marine Desk Handoff Turn *(transfer; no wait time promised)*
- **Caller selected marine desk:**
  > Okay, I am transferring you to the marine desk. No rebooking changes have been made, and the $22.00 rebooking fee has not been charged. Please have your booking reference SF-219 ready. If the call disconnects, the marine desk callback number is 555-0188.
- **Escalation after max retries** *(replace the first sentence)*:
  > I did not get a clear choice, so I am transferring you to the marine desk.

*(If you render Turns 2–4 through TTS as well, wrap `555-0188` in `<say-as interpret-as="telephone">` or read digits individually, and mirror the `SF-219` pattern from the snippet below.)*

---

### Portable W3C SSML 1.1 Snippet — Fee-Confirmation Turn

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Please review your Solstice Ferry Lines vehicle-ticket rebooking.</s>
    <break time="250ms"/>
    <s>Your booking reference is <prosody rate="slow"><say-as interpret-as="characters">SF</say-as><break time="150ms"/><say-as interpret-as="characters">219</say-as></prosody>.</s>
    <break time="250ms"/>
    <s>Your vessel is Cedar Queen.</s>
    <break time="250ms"/>
    <s>Your new sailing is May 18, 2027 at 6:40 PM.</s>
    <break time="250ms"/>
    <s>The rebooking fee is <prosody rate="slow"><sub alias="twenty-two dollars">$22.00</sub></prosody>.</s>
    <break time="300ms"/>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <break time="500ms"/>
  <p>
    <s>To confirm and pay the <sub alias="twenty-two dollars">$22.00</sub> rebooking fee, press 1 or say confirm and pay.</s>
    <break time="250ms"/>
    <s>To keep your original sailing, press 2 or say keep original sailing.</s>
    <break time="250ms"/>
    <s>To speak to the marine desk, press 3 or say marine desk.</s>
    <break time="250ms"/>
    <s>To hear this again, press star.</s>
  </p>
</speak>
```

**Portability choices in this snippet:**
- Uses only standard W3C SSML 1.1 elements (`<speak>`, `<p>`, `<s>`, `<break>`, `<prosody>`, `<say-as>`, `<sub>`) with no vendor extensions, no `<emphasis>` (unsupported on several neural voices), and no XML comments inside `<speak>`.
- Enforces strictly **one sentence per `<s>`** with no bare text outside `<s>`.
- Uses `rate="slow"` rather than percentage or decimal rates because unsigned `%` values (e.g., `90%`) behave inconsistently across TTS vendors.
- Uses `<say-as interpret-as="characters">` on `SF` and `219` with a `150ms` break instead of a hyphen so engines spell `S F ... two one nine` rather than reading "San Francisco," "two hundred nineteen," or "minus." (Replace `<break time="150ms"/>` with ` dash ` only if callers must hear punctuation spoken.)
- Uses normative `<sub alias="twenty-two dollars">$22.00</sub>` instead of non-normative `interpret-as="currency"` so every engine speaks the fee identically while preserving `$22.00` in source.
- Leaves `May 18, 2027` and `6:40 PM` as plain unambiguous text (with `xml:lang="en-US"`) so they still read accurately if a parser skips `say-as` date/time attributes.

---

### Barge-In and DTMF Rules — Fee-Confirmation Turn

#### Barge-In
- **Disclosure segment (`<p>` 1):** **`bargein="false"`** for **both speech and DTMF** on initial playback and on any `*` replay. Callers must hear the booking reference, vessel, new sailing, `$22.00` fee, and irreversibility policy before a response can be accepted.
- **Choice segment (`<p>` 2):** **`bargein="true"`** for **both speech and DTMF** so callers can act as soon as they hear their option.
- **No-input / no-match reprompts:** **`bargein="true"`** (the full disclosure already played uninterrupted on attempt 1).
- **Buffer flush:** Clear any queued type-ahead DTMF digits and discard any speech captured prior to entering this turn. Ignore—do not buffer—any input received during the `bargein="false"` disclosure segment so an early press cannot auto-execute when the menu opens.
- **Platform note:** If the IVR engine only toggles `bargein` at the prompt boundary (not mid-SSML), split at the `<break time="500ms"/>` seam into two sequential prompts wrapped in the same `<speak>` header: Prompt A (`bargein="false"`) and Prompt B (`bargein="true"`).

#### DTMF Key Map
| Input | Action | Notes |
| --- | --- | --- |
| `1` | Confirm and pay | Irreversible over the phone; triggers payment and then Turn 2 on success. |
| `2` | Keep original sailing | Aborts the rebooking request (does not cancel the ticket); plays Turn 3. |
| `3` | Speak to the marine desk | Plays Turn 4 and transfers. |
| `*` | Replay full turn | Restarts at Disclosure (`bargein="false"`), then Choice (`bargein="true"`). |
| `0` | *Optional alias* → `3` | Include only if Solstice uses `0` globally for desk transfer; leave unannounced. |
| `4`–`9`, `#` | Invalid input (no-match) | Triggers reprompt. Never treat `#` as confirm or submit. |

#### Timing, Arbitration, and Fail-Safe Defaults *(IVR platform config)*
- **Single-digit capture:** Match immediately on one digit (`1`, `2`, `3`, `*`, or optional `0`) with no `#` terminator required and no inter-digit wait.
- **DTMF vs. speech arbitration:** DTMF wins over ASR; on the first valid digit during the choice segment, stop speech recognition and route on the digit.
- **Strict speech grammar:** Map `"confirm and pay"` (and `"confirm"` only at high confidence) to `1`; `"keep original sailing"` / `"keep my original sailing"` to `2`; `"marine desk"` / `"speak to the marine desk"` to `3`. **Do not** accept bare `"yes"`, `"yeah"`, `"sure"`, or `"okay"` as confirmation on this three-choice, irreversible turn—treat them as no-match.
- **Debounce / idempotency:** Lock the turn immediately after the first valid selection so repeated presses of `1` cannot trigger a duplicate charge.
- **Timeouts & retry cap:** Treat silence timeout (e.g., `5–7s` no-input setting) and retry limit (**2 retries / 3 total attempts** for no-input or no-match) as configurable IVR parameters. Cap `*` replays separately (e.g., 2 replays) so callers can review details without exhausting payment retries or looping indefinitely.
- **Fail-safe:** Exhausting retries **never** confirms the rebooking or charges `$22.00`—route directly to the **Marine Desk Handoff Turn (escalation variant)** with `SF-219` and `555-0188`.
