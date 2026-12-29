*Assumption: Proposed DTMF digits (`1`, `2`, `3`) are interaction bindings mapped to your three spoken choices; no arrival times, refund windows, boarding cutoffs, wait times, payment methods, or message fallbacks are included.*

---

### Spoken turns

#### 1. Fee-confirmation turn (explicit read-back)
> "Please review this rebooking for booking SF-219. The new sailing is on the Cedar Queen on May 18, 2027 at 6:40 PM. There is a rebooking fee of $22.00. Once confirmed, this rebooking cannot be undone over the phone.
>
> How would you like to proceed? Say confirm and pay, or press 1. Say keep original sailing, or press 2. Say speak to the marine desk, or press 3."

*Why named intents instead of bare yes/no:* With three branches and an irreversible $22.00 fee, explicit phrases (`confirm and pay`, `keep original sailing`, `speak to the marine desk`) prevent an ambiguous "yes" or "okay" from triggering payment.

#### 2. Cancellation turn (caller chooses *keep original sailing* / presses `2`)
> "Okay, your original sailing for booking SF-219 is unchanged. This rebooking was canceled, and the $22.00 rebooking fee was not charged. To talk with someone about your booking, say speak to the marine desk. Otherwise, you can hang up."

- **Barge-in / DTMF:** Enabled (routine confirmation and exit turn).

#### 3. Handoff turn (caller chooses *speak to the marine desk* / presses `3`)
> "I'm transferring you to the marine desk now. No changes have been made to booking SF-219, and the $22.00 rebooking fee has not been charged. I'm passing along your booking reference and your requested sailing on the Cedar Queen. If we get disconnected, call the marine desk directly at 555-0188. Please hold while I connect you."

- **Barge-in / DTMF:** Enabled on transfer notice (not a legally mandated disclosure).
- **Speech pacing & context notes:** Read `555-0188` slowly in grouped chunks (`555`, brief pause, `0188`) rather than relying on an ungrouped `telephone` tag. Pass `SF-219`, `Cedar Queen`, `May 18, 2027 at 6:40 PM`, and transfer reason to the agent via call metadata—omit the "I'm passing along..." sentence if backend context passing is not wired yet.

---

### Barge-in and DTMF rules (fee-confirmation turn)

Split this turn into two phases so callers must hear the full stakes before any input can authorize payment, without making the choice prompt sluggish:

| Phase | Content | Speech barge-in | DTMF behavior |
|---|---|---|---|
| **Phase 1: Read-back & policy** | `SF-219`, `Cedar Queen`, `May 18, 2027 at 6:40 PM`, `$22.00` fee, and no-undo policy (through `</p>` before `<mark name="disclosure_complete"/>`) | **Disabled** | **Ignore and discard** all presses; do **not** buffer or apply early presses as consent |
| **Phase 2: Choice prompt** | "How would you like to proceed?" through the three options | **Enabled** | **Active, single-digit immediate** (no `#` terminator required) |

**Proposed DTMF mapping (Phase 2 only):**
- **`1`** — Confirm and pay (`$22.00` fee; irreversible over the phone).
- **`2`** — Keep original sailing (route to cancellation turn; no fee charged).
- **`3`** — Speak to the marine desk (route to handoff turn; no fee charged).
- **Any other key (`0`, `4–9`, `*`, `#`)** — Treat as no-match. Never charge or cancel on an unassigned key.

**Safety guards:**
- Silence (no-input), low-confidence speech, and unrecognized keys **never** default to confirming payment.
- If valid DTMF `1` collides with conflicting spoken intent (e.g., "keep" or "desk"), **do not charge**—re-prompt once or transfer to the marine desk.
- Keep separate progressive no-input and no-match recovery paths ending safely at the marine desk (`555-0188`), and re-enable barge-in on all subsequent routine turns.

---

### Portable W3C SSML 1.1 snippet (fee-confirmation turn)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Please review this rebooking for booking <prosody rate="slow"><say-as interpret-as="characters">SF</say-as><break time="200ms"/><sub alias="dash">-</sub><break time="200ms"/><say-as interpret-as="digits">219</say-as></prosody>.</s>
    <s>The new sailing is on the Cedar Queen on <say-as interpret-as="date" format="mdy">May 18, 2027</say-as> at <say-as interpret-as="time">6:40 PM</say-as>.</s>
    <s>There is a rebooking fee of <prosody rate="slow"><say-as interpret-as="currency">$22.00</say-as></prosody>.</s>
    <s>Once confirmed, this rebooking cannot be undone over the phone.</s>
  </p>
  <mark name="disclosure_complete"/>
  <p>
    <s>How would you like to proceed?</s>
    <s>Say confirm and pay, or press 1.</s>
    <s>Say keep original sailing, or press 2.</s>
    <s>Say speak to the marine desk, or press 3.</s>
  </p>
</speak>
```

*SSML notes:* Uses strictly portable W3C SSML 1.1 with no vendor-only extensions and one sentence per `<s>`. SSML itself cannot toggle barge-in or DTMF—wire the telephony platform to flip both on at `<mark name="disclosure_complete"/>` (or play the two `<p>` blocks as separate prompt segments if your platform does not consume `<mark>` events).

*Verification note:* Verify exact `<say-as>` token and attribute support (`characters`, `digits`, `date` with `format="mdy"`, `time`, and `currency`—especially whether `$22.00` speaks cents as desired) and `<mark>` callback handling on your target TTS processor. Live TTS/audio listening tests were not run.
