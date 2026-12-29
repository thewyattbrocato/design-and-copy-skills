The working parts of the line stay untouched: the brief 3-option opening, barge-in allowed on menus and locked on the penalty waiver notice, explicit yes/no confirmation before submitting, and the existing W3C SSML structure.

Below are targeted replacements for only the three flagged bugs.

---

### 1. Citation-entry No-Input (5-second silence)

**Root cause & rule fix**
- Split `no_input` (silence timeout) out from `no_match` (unrecognized speech) on the `citation_entry` state. Silence must never trigger an invalid-input apology or reset to the greeting.
- Keep `state = citation_entry`, increment `citation_entry.no_input_count` (and the shared no-progress counter below), and keep **barge-in allowed** on all three prompts.
- Optional pacing check: 5 seconds can feel tight if a caller is pulling out a paper ticket; consider a slightly longer silence timeout on this specific prompt only if callers routinely time out while searching.

**3-step No-Input ladder (`citation_entry`)**
- **Step 1 (soft re-prompt):**
  `"Still there? Say your citation number when you're ready."`
- **Step 2 (narrowed guidance + 2 examples + keypad exit):**
  `"Take your time. Say the letters and numbers on your ticket, like P K 1 2 3, or say 'parking clerk.' You can also press 0 to reach someone."` *(Only include `press 0` if DTMF transfer is enabled.)*
- **Step 3 (safe exit):**
  `"I'm not hearing anything, so I'll transfer you to a parking clerk now."` *(Do not hang up abruptly or state an unverified wait time. If an online/text fallback exists, append `[online dispute / callback option]`.)*

**Portable W3C SSML 1.1 (Step 2 example code)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Take your time.</s>
    <s>
      Say the letters and numbers on your ticket, like
      <prosody rate="slow">
        <say-as interpret-as="characters">PK</say-as>
        <break time="200ms"/>
        <say-as interpret-as="digits">123</say-as>
      </prosody>,
      or say parking clerk.
    </s>
    <s>You can also press <say-as interpret-as="digits">0</say-as> to reach someone.</s>
  </p>
</speak>
```

---

### 2. Dispute-reason No-Match resets session after `#PK-904`

**Root cause & state/transition fix**
- Remove any `reset_session()` call or `-> main_greeting` transition from `dispute_reason.no_match` (and `dispute_reason.no_input`).
- Persist verified slots (`citation_id`, `citation_verified: true`) across retries and Step 3 escalation. Reset the session **only** when the caller explicitly asks to start over / dispute a different ticket, or after the dispute completes or cancels cleanly.
- Stay in `state = dispute_reason`, increment `dispute_reason.no_match_count` (plus the shared no-progress counter), keep **barge-in allowed**, never echo garbled speech back, and reset only the step-local retry counter once a reason is captured.
- Implicitly echo `#PK-904` on retry so the caller knows the ticket was not lost (no extra yes/no turn needed—the existing explicit yes/no confirmation before submission stays intact).

**3-step No-Match ladder (`dispute_reason`)**
- **Step 1 (soft re-prompt):**
  `"Sorry, I missed the reason for ticket P K dash 9 0 4. Briefly, why are you disputing it?"`
- **Step 2 (narrowed guidance + 2 examples + keypad exit):**
  `"Let's keep it simple for ticket P K dash 9 0 4. You can say something like 'broken meter' or 'missing sign'—or press 0 for a parking clerk."` *(Swap `'broken meter'` / `'missing sign'` for your city's two most common dispute categories if different; keep `press 0` only if DTMF transfer is enabled.)*
- **Step 3 (safe exit, context preserved):**
  `"I'm still having trouble catching the reason for ticket P K dash 9 0 4. I'll connect you to a parking clerk now and pass your ticket number along so you won't have to repeat it."` *(No invented wait time; triggers the warm handoff rule in Bug 3.)*

**Portable W3C SSML 1.1 (Step 1 with `#PK-904` substituted at runtime)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>
      Sorry, I missed the reason for ticket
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
*(Omit the `#` symbol in speech; inject the live `citation_id` prefix and digits dynamically rather than hardcoding `PK` / `904`.)*

---

### 3. Blank Step 3 transfer to a live parking clerk

**Root cause & handoff rule fix**
- Replace the blind transfer with a **context-preserving transfer** that passes a structured payload to the clerk desktop/CTI layer **and** plays a short **clerk-only whisper** before bridging the caller.

**Transfer payload (attached to screen pop / SIP or CTI call variables)**
```json
{
  "citation_id": "PK-904",
  "citation_verified": true,
  "dispute_reason": null,
  "source_step": "dispute_reason",
  "escalation_reason": "no_match_max_retries",
  "attempts": {
    "no_input": 0,
    "no_match": 3,
    "total_no_progress": 3
  },
  "waiver_notice_completed": false
}
```
- When Step 3 fires on `citation_entry` before capture, set `citation_id: null`, `citation_verified: false`, `source_step: "citation_entry"`, and `escalation_reason: "no_input_max_retries"` (or `"mixed_errors_max_retries"` when combined counters trip).
- Carry `waiver_notice_completed` only so the clerk knows whether the penalty waiver notice still needs to be read before accepting a submission.

**Clerk-only whisper (plays to the clerk *before* bridging; not audible to the caller)**
- *With verified citation (`dispute_reason` escalation):*
  ```xml
  <speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
    <p>
      <s>Transfer from the parking dispute line.</s>
      <s>
        Verified citation:
        <prosody rate="slow">
          <say-as interpret-as="characters">PK</say-as>
          <break time="200ms"/>
          <sub alias="dash">-</sub>
          <break time="200ms"/>
          <say-as interpret-as="digits">904</say-as>
        </prosody>.
      </s>
      <s>Reason for transfer: three unrecognized attempts on the dispute reason step.</s>
      <s>Bridging caller now.</s>
    </p>
  </speak>
  ```
- *Without captured citation (`citation_entry` escalation):*
  `"Transfer from the parking dispute line. No citation number captured yet. Reason for transfer: no input after three prompts on citation entry. Bridging caller now."`
- *If no clerk is available / transfer fails:* do not drop the call silently—offer `[callback option / online dispute channel / office hours]`.

---

### Shared counter rule (prevents alternating-error loops)

Track step-local `no_input_count` and `no_match_count` **plus** a combined `total_no_progress` counter across both types, escalating to Step 3 at roughly 3 consecutive failures or 4 total turns without progress as a starting point (so two silences followed by two misses still exit cleanly to a clerk).

*Engine & test note:* Verify `<say-as interpret-as="characters">` and `interpret-as="digits"` support on your target TTS engine (tokens vary across processors; no vendor-only extensions are included above). Live TTS/audio testing was not run.
