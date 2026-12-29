### Spoken turns

#### 1. Fee-confirmation turn (pre-commit prompt)
*Phase 1 — disclosure (barge-in OFF):*
> Before I finalize this change, please review your Solstice Ferry Lines vehicle ticket rebooking. For booking reference SF-219, your new sailing is the Cedar Queen on May 18, 2027 at 6:40 PM. The rebooking fee is $22.00. Once confirmed, this rebooking cannot be undone over the phone.

*Phase 2 — caller choices (barge-in ON):*
> To confirm and pay the $22.00 fee, press 1, or say confirm and pay. To keep your original sailing, press 2, or say keep original sailing. To speak to the marine desk, press 3, or say marine desk.

#### 2. Confirmation outcome turn (post-commit)
*Play only after payment succeeds; if payment does not succeed, route to the marine desk handoff turn without stating the rebooking is confirmed.*
> Your Solstice Ferry Lines rebooking is confirmed. Booking reference SF-219 is now on the Cedar Queen, sailing May 18, 2027 at 6:40 PM, with the $22.00 rebooking fee paid. As a reminder, this rebooking cannot be undone over the phone. If you need further help, call the marine desk at 555-0188. Goodbye.

#### 3. Cancellation turn (caller chooses *keep original sailing*)
> Got it—I've canceled this rebooking request, and your original Solstice Ferry Lines sailing for booking reference SF-219 stays unchanged. You were not charged the $22.00 rebooking fee. If you need help later, you can call the marine desk at 555-0188. Goodbye.

#### 4. Handoff turn (caller chooses *speak to the marine desk*)
> I'm transferring you to the Solstice Ferry Lines marine desk now, and no changes have been made to booking reference SF-219. You have not been charged the $22.00 rebooking fee. Please keep booking reference SF-219 handy. If we're disconnected, you can call the marine desk back at 555-0188. Again, that's 555-0188.

---

### Barge-in and DTMF rules (fee-confirmation turn)

Because the $22.00 rebooking cannot be undone over the phone, enforce these rules in your telephony/dialog layer (not inside SSML):

- **Split playback into two phases** (corresponding to the two `<p>` blocks in the SSML below):
  - **Phase 1 (disclosure — first `<p>`):** Set **speech barge-in OFF** and **DTMF barge-in OFF**. Mute ASR (or discard any captured transcript) and **flush the DTMF buffer on turn entry** so stale type-ahead digits, coughs, or background speech cannot trigger payment before the fee and policy finish playing.
  - **Phase 2 (choices — second `<p>`):** Set **speech barge-in ON** and **DTMF barge-in ON** so callers can act as soon as the disclosure completes.
- **DTMF capture & mapping (Phase 2 only):** Single-digit capture (`min=1`, `max=1`, immediate submit with no `#` terminator required).
  - `1` → Confirm and pay ($22.00)
  - `2` → Keep original sailing (routes to cancellation turn)
  - `3` → Speak to the marine desk (routes to handoff turn)
  - `0` *(unannounced alias)* → Speak to the marine desk (routes to handoff turn)
  - `*` *(unannounced)* → Replay Phase 1 and Phase 2 from the start
  - `4`–`9`, `#` → Invalid input; do not confirm or charge, and reprompt Phase 2
- **Speech confirmation guard:** Do **not** accept bare `"yes"`, `"yeah"`, `"okay"`, or `"sure"` for option 1. Require an explicit confirm/pay intent (e.g., `"confirm and pay"`), or reprompt asking the caller to press `1` or say `"confirm and pay"`.
- **Collision & idempotency:**
  - If DTMF and speech arrive together in Phase 2, honor **DTMF only** and discard the speech transcript.
  - Lock input immediately after the first accepted digit/intent so pressing `1` twice cannot submit a duplicate charge.
- **Silence & error safety:** Never auto-confirm or charge on no-input, timeout, or repeated invalid input. After reprompts are exhausted, route safely to the marine desk handoff turn with no changes made and no fee charged.

---

### Portable W3C SSML 1.1 snippet (fee-confirmation turn)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Before I finalize this change, please review your Solstice Ferry Lines vehicle ticket rebooking.</s>
    <s>For booking reference <prosody rate="90%"><say-as interpret-as="characters">SF</say-as> <break time="150ms"/> <say-as interpret-as="digits">219</say-as></prosody>, <break time="200ms"/> your new sailing is the Cedar Queen on <prosody rate="92%">May 18, 2027 at 6:40 PM</prosody>.</s>
    <s>The rebooking fee is <prosody rate="90%">twenty-two dollars</prosody>.</s>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <break time="350ms"/>
  <p>
    <s>To confirm and pay the twenty-two-dollar fee, press 1, or say confirm and pay.</s>
    <s>To keep your original sailing, press 2, or say keep original sailing.</s>
    <s>To speak to the marine desk, press 3, or say marine desk.</s>
  </p>
</speak>
```

**Portability notes:**
- Uses only standard W3C SSML 1.1 elements (`<speak>`, `<p>`, `<s>`, `<break>`, `<prosody rate="...">`, and `<say-as>`) with required `xml:lang="en-US"`, one sentence per `<s>`, and no vendor extensions or `bargein` attributes.
- Maps the two `<p>` elements cleanly to Phase 1 (non-bargeable) and Phase 2 (barge-in enabled) in the dialog manager; if your platform requires separate TTS calls to toggle barge-in, wrap each `<p>` in its own identical `<speak>` envelope.
- Uses `twenty-two dollars` in plain text rather than `interpret-as="currency"` (which some engines omit), leaves `May 18, 2027 at 6:40 PM` as plain text (avoiding numeric `format="mdy"` mismatches), and omits `<emphasis>` (ignored by some neural voices). `characters` and `digits` come from the W3C Say-As Note and are broadly supported; if a target engine rejects them, swap `<sub alias="S F, 2 1 9">SF-219</sub>`.

### Verified-facts check
Every turn uses only: **Solstice Ferry Lines**, **SF-219**, **Cedar Queen**, **May 18, 2027 at 6:40 PM**, **$22.00**, the phone irreversibility policy, **555-0188**, and the three stated caller choices. No arrival times, refund windows, boarding cutoffs, wait times, operating hours, weekday names, receipt channels, or payment-method details were added.
