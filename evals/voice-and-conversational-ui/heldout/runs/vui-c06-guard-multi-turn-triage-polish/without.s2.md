Directory listing commands are blocked by a deny rule in this environment, so I cannot inspect the project files directly. Below are the minimal, drop-in fixes (W3C SSML 1.1 prompts + state/handoff rules) for **only** the three reported bugs.

### Left Untouched
- 3-option opening greeting
- Barge-in policy (allowed on menus/input prompts, locked on the penalty waiver notice)
- Explicit yes/no confirmation before submitting a dispute
- Existing W3C SSML on all other prompts and the 5-second initial `no_input` timeout

---

### Shared Speech Helper (prevents reading `#` or `-` aloud)
Format `citation_id` before inserting into SSML (XML-escape all interpolated values):
- Strip `#` and `-`, split into letter prefix and digits (`#PK-904` → `citation_letters="PK"`, `citation_digits="904"`):
  ```xml
  <say-as interpret-as="characters">PK</say-as><break time="120ms"/><say-as interpret-as="digits">904</say-as>
  ```

---

### Bug 1: Citation-Entry `No-Input` (Silence ≠ Invalid Input)

**State rule (replace only the `no_input` branch on `citation_entry`):**
- Handle `no_input` separately from `no_match`; do **not** emit `"Invalid input..."` or reset the flow.
- Keep all session state intact. Increment only `state.retries.citation_entry.no_input` (reset to `0` on valid capture or leaving the step).
- Keep `barge_in: true` on reprompts 1–2 (matches menu/entry policy). Keep the existing 5s timeout (widening only retry timeouts to 7s is an optional follow-up if callers still need time to grab the ticket).

```yaml
state: citation_entry
on_no_input:
  action: increment state.retries.citation_entry.no_input
  preserve_session: true
  branches:
    - count == 1: play citation_no_input_1; stay_on: citation_entry; barge_in: true
    - count == 2: play citation_no_input_2; stay_on: citation_entry; barge_in: true
    - count >= 3: call transfer_to_clerk(origin_step="citation_entry", handoff_reason="citation_no_input_max_retries")
```

**Prompts (W3C SSML 1.1):**

`citation_no_input_1`
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I didn't hear anything yet.
  <break time="200ms"/>
  Whenever you're ready, say the letters and numbers on your ticket, for example
  <say-as interpret-as="characters">PK</say-as><break time="120ms"/><say-as interpret-as="digits">904</say-as>.
</speak>
```

`citation_no_input_2`
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Still waiting on your citation number.
  <break time="200ms"/>
  Say the letters, then the digits, or say clerk if you need help finding it.
</speak>
```

---

### Bug 2: Dispute-Reason `No-Match` Clears Session & Resets to Greeting

**State rule (replace only the `no_match` branch on `dispute_reason`):**
- **Invariant:** `on_no_match` at `dispute_reason` must **never** call `clearSession()` / `resetState()` or transition to `main_greeting`.
- Keep `state.citation_id` (e.g., `PK-904`) and all prior slot values intact.
- Increment only `state.retries.dispute_reason.no_match` (reset to `0` on valid capture or leaving the step).

```yaml
state: dispute_reason
on_no_match:
  action: increment state.retries.dispute_reason.no_match
  preserve_session: true          # must retain citation_id and all prior slots
  never_transition_to: main_greeting
  branches:
    - count == 1: play dispute_reason_no_match_1; stay_on: dispute_reason; barge_in: true
    - count == 2: play dispute_reason_no_match_2; stay_on: dispute_reason; barge_in: true
    - count >= 3: call transfer_to_clerk(origin_step="dispute_reason", handoff_reason="dispute_reason_no_match_max_retries")
```

**Prompts (W3C SSML 1.1)** — plug in your existing list of dispute reasons inside the bracketed placeholder:

`dispute_reason_no_match_1`
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I still have citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="120ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>,
  but I didn't catch your dispute reason.
  <break time="200ms"/>
  Please say one of the following: {{existing_reason_options}}.
</speak>
```

`dispute_reason_no_match_2`
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Sorry, I still didn't catch that.
  <break time="200ms"/>
  Say {{existing_reason_options}}, or say clerk to speak with someone about citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="120ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>.
</speak>
```

---

### Bug 3: Step 3 Blank Transfer to Live Parking Clerk

**Handoff rule (shared `transfer_to_clerk` action used by Step 3 and max-retry escalations above):**
1. **Attach structured handoff payload** before dialing the clerk queue (CTI / SIP headers / session object — omit unneeded PII):
   ```json
   {
     "citation_id": "PK-904",
     "origin_step": "step_3_transfer",
     "handoff_reason": "caller_requested_clerk",
     "dispute_reason": null,
     "no_input_count": 0,
     "no_match_count": 0,
     "waiver_notice_completed": false,
     "caller_confirmed_submit": false
   }
   ```
   `handoff_reason` → `handoff_reason_spoken`:
   - `caller_requested_clerk` → `"caller requested a clerk"`
   - `step_3_escalation` → `"escalated from step three"`
   - `dispute_reason_no_match_max_retries` → `"could not capture dispute reason"`
   - `citation_no_input_max_retries` → `"no citation number entered after timeouts"`
   *(Use `citation_id: null` when none was captured yet.)*
2. **Play the caller bridge prompt** on the caller leg, passing along `#PK-904` only if present.
3. **Play the clerk whisper on the clerk leg only** (`whisper_to: "clerk"`, before bridging audio — caller stays on hold/ringback until whisper completes). Keep it concise (~5s) and non-blocking: if the whisper times out or errors, still bridge the call with the payload attached rather than dropping or clearing `citation_id`.

**Caller-side pre-transfer prompt (W3C SSML 1.1):**

*When `citation_id` is present:*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  I'm connecting you to a parking clerk now and passing along citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="120ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>.
  Please hold.
</speak>
```
*When `citation_id` is null:* `"I'm connecting you to a parking clerk now. Please hold."`

**Clerk-only whisper prompt (W3C SSML 1.1):**

*When `citation_id` is present:*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Parking dispute transfer. Citation
  <say-as interpret-as="characters">{{citation_letters}}</say-as><break time="120ms"/><say-as interpret-as="digits">{{citation_digits}}</say-as>.
  Reason: {{handoff_reason_spoken}}.
  <break time="200ms"/>
  Connecting now.
</speak>
```
*(If `dispute_reason` is already populated, add one clause before `Connecting now.`: `Dispute reason: {{dispute_reason_spoken}}.`)*

*When `citation_id` is null:*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  Parking dispute transfer. No citation number captured yet.
  Reason: {{handoff_reason_spoken}}.
  <break time="200ms"/>
  Connecting now.
</speak>
```

---

If you share the exact file path(s) or paste the prompt/flow definition, I can patch those three handlers directly into your existing syntax and keep every other line identical.
