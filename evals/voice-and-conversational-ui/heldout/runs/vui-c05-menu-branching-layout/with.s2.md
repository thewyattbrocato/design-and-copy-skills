*Assumptions:* Callers may be on noisy station platforms or mobile hands-free; fallback channels are an SMS text link and live agents; no fares, schedules, URLs, phone numbers, or wait times are invented (missing facts use bracketed placeholders).

---

## 1. Two-Level Branching Structure (12 → 4 Branches, 2–4 Options Each)

Every menu stays within **2–4 brief options**. Voice callers who say a specific intent (e.g., *"refund"*, *"bike locker"*, *"next train"*, *"paratransit"*) bypass the sub-menu and jump straight to the matching leaf node; keypad callers reach any item in **two taps max**.

```text
Cascade Metro Transit (M0 — Top Level)
├── 1. Live service (M1)
│   ├── 1. Live delays (M1.1)            ← SMS live alert map
│   ├── 2. Route detours (M1.2)          ← SMS detour map
│   └── 3. Next-train schedules (M1.3)   ← SMS full timetable
├── 2. Fares and passes (M2)
│   ├── 1. Fares (M2.1)                  ← SMS full fare chart
│   ├── 2. Monthly passes (M2.2)         ← SMS purchase/renewal link
│   ├── 3. Refunds (M2.3)                ← SMS refund form or agent
│   └── 4. Group bookings (M2.4)         ← SMS group form or group desk
├── 3. Paratransit, parking, and bikes (M3)
│   ├── 1. Paratransit accessibility (M3.1) ← Direct agent transfer (default) or SMS booking link
│   ├── 2. Station parking (M3.2)        ← SMS parking map & rules
│   └── 3. Bike lockers (M3.3)           ← SMS locker map & signup link
└── 4. Lost items and complaints (M4)
    ├── 1. Lost items (M4.1)             ← SMS claim form or agent
    └── 2. Complaints (M4.2)             ← Agent (default/first) or SMS form

Global keys (active at every routine node):
  0  → Live agent (U0) with verified context attached
  *  → Back one level / Main menu
  #  → Repeat current prompt
```

**Why this grouping:** All 12 intents sit once in a clear mental-model bucket—real-time trips (`M1`), money/ticketing (`M2`), getting onto the system (`M3`), and post-trip issues (`M4`). Naming *"Paratransit, parking, and bikes"* explicitly keeps accessibility visible at the top level instead of hiding it under *"complaints"* or a vague *"more"* bucket.

---

## 2. Priority Ordering Rules

1. **Top-level ordering (time sensitivity & frequency):**
   - **1. Live service** first — callers standing on a platform or mid-trip need immediate answers. *(If a major system outage is active, prepend one barge-in-enabled line before `M0`: `"Alert: [line name] has [short disruption summary]."`)*
   - **2. Fares and passes** second — highest recurring non-disruption volume.
   - **3. Paratransit, parking, and bikes** third — keeps **paratransit** explicitly named at Level 1 without pushing the menu to 5 branches. *(If local policy or call volume mandates zero-hop paratransit access, assign it a dedicated direct-dial number or promote it to a standalone top-level slot by folding lost items into stations.)*
   - **4. Lost items and complaints** last — post-trip and non-emergent, though both keep a fast live-agent escape.
2. **Intra-menu ordering:**
   - **`M1` (Live service):** Active disruptions (`delays` → `detours`) come before routine lookups (`next-train schedules`).
   - **`M2` (Fares and passes):** Everyday pricing (`fares` → `monthly passes`) precedes high-friction exceptions (`refunds`) and lower-frequency `group bookings`.
   - **`M3` (Paratransit, parking, and bikes):** **Paratransit** leads at `1` for accessibility priority, followed by higher-volume `station parking`, then `bike lockers`.
   - **`M4` (Lost items and complaints):** Time-sensitive `lost items` precedes `complaints`; inside `M4.2`, the live agent (`0`) is read before the text form (`1`) so frustrated riders do not feel brushed off.
3. **Label before digit:** Every menu speaks the topic *before* its keypad digit (*"Live service, press 1"*) so listeners only have to remember the digit once they recognize their option.

---

## 3. Spoken Prompts for Every Node

*All prompts end with a clear turn cue. Single-item lookups use implicit echo; external SMS sends and irreversible/financial actions require explicit yes/no confirmation.*

### Level 1 & Level 2 Menus

| Node | Exact spoken prompt |
|---|---|
| **M0** (Top level) | "Cascade Metro Transit. Live service, press 1. Fares and passes, 2. Paratransit, parking, and bikes, 3. Lost items and complaints, 4. Press 0 for an agent, or tell me what you need." |
| **M1** (Live service) | "Live service. Live delays, press 1. Route detours, 2. Next-train schedules, 3. Press star to go back, or 0 for an agent." |
| **M2** (Fares & passes) | "Fares and passes. Fares, press 1. Monthly passes, 2. Refunds, 3. Group bookings, 4. Press star to go back, or 0 for an agent." |
| **M3** (Paratransit, parking & bikes) | "Paratransit, parking, and bikes. Paratransit accessibility, press 1. Station parking, 2. Bike lockers, 3. Press star to go back, or 0 for an agent." |
| **M4** (Lost items & complaints) | "Lost items and complaints. Lost items, press 1. Complaints, 2. Press star to go back, or 0 for an agent." |

### Leaf Nodes (Actions, Short Readouts & Off-Channel Routing)

| Node | Exact spoken prompt | Confirmation depth |
|---|---|---|
| **M1.1** Live delays | *Prompt:* "Which line or route do you want to check?"<br>*Result:* "Checking live delays on [line name]. [One-sentence delay summary.] For the live alert map by text, press 1. Check another line, 2. Or 0 for an agent." | Implicit echo |
| **M1.2** Route detours | *Prompt:* "Which route do you want detour info for?"<br>*Result:* "Checking detours for [route name]. [Brief stop-change summary.] For the detour map by text, press 1. Go back, star. Or 0 for an agent." | Implicit echo |
| **M1.3** Next-train schedules | *Prompt:* "Which station are you leaving from?"<br>*Result:* "Next trains from [station name]: [direction one] in [minutes], [direction two] in [minutes]. For the full timetable by text, press 1. Check another station, 2. Or 0 for an agent." | Implicit echo |
| **M2.1** Fares | "Standard rides are [amount], with reduced fares available. For the full fare chart by text, press 1. Monthly passes, 2. Or 0 for an agent." | None (read-only) |
| **M2.2** Monthly passes | "Monthly passes. Hear prices and rules, press 1. Buy or renew by text link, 2. Check or cancel a pass with an agent, 0. Which would you like?" | Explicit yes/no if in-call purchase/cancel is later added *(read back `[pass type]`, `[amount]`, `[billing date]`)* |
| **M2.3** Refunds | "Refunds. Get a refund form by text, press 1. Review a charge with an agent, 0. Or star to go back." | Explicit yes/no if self-service refund runs in-call: *"Refunding [amount] for [fare or pass] to the card ending in [last four digits]. This can't be undone once sent. Say yes or press 1 to submit, or say no or press 2 to cancel."* |
| **M2.4** Group bookings | "Group bookings cover [minimum group size] riders or more. Get the group booking form by text, press 1. Reach the group desk, 0. Which would you like?" | None (routes to `U_SMS` or `U0`) |
| **M3.1** Paratransit accessibility | "Connecting you to our paratransit team now. For an accessible pickup booking link by text instead, press 1 before we transfer—or just stay on the line." | None for transfer; explicit for SMS |
| **M3.2** Station parking | *Prompt:* "Which station do you need parking info for?"<br>*Result:* "Parking at [station name]: [open/full status or brief rate note]. For the parking map and rules by text, press 1. Check another station, 2. Or 0 for an agent." | Implicit echo |
| **M3.3** Bike lockers | *Prompt:* "Bike lockers. Which station?"<br>*Result:* "Bike lockers at [station name]: [availability or signup note]. For locker locations and the signup link by text, press 1. Check another station, 2. Or 0 for an agent." | Implicit echo |
| **M4.1** Lost items | "Lost items. Get our quick lost-and-found form by text, press 1. Check on a lost item with an agent, 0. Or star to go back." | None (routes to `U_SMS` or `U0`) |
| **M4.2** Complaints | "Sorry something went wrong on your trip. To speak with an agent now, press 0. To get the complaint form by text so you can add details, press 1. Which do you prefer?" | None (routes to `U0` or `U_SMS`) |

*Disambiguating similar station/line names (e.g., `M1.1–M1.3`, `M3.2–M3.3`):* Rank the top 2–3 matches by active route/proximity/recency, differentiate near-homophones by suffix or neighborhood (never raw IDs), and ask one choice question (*"First, Cedar Avenue Station; second, Cedar Park Station. Say first or second."*). If more than 3 match, narrow with one question (*"Which line is that station on?"*).

---

## 4. Barge-In & DTMF Symmetry Policy

| Turn type | Barge-in (voice & DTMF) | DTMF symmetry & rule |
|---|---|---|
| Optional active-outage alert & `M0`–`M4` menus | **Allowed** | Exact 1:1 parity: every spoken option maps to `1–4`, plus global `0` (agent), `*` (back), `#` (repeat). Spoken deep-link intents skip sub-menus. |
| Informational readouts (`M1.1–M1.3`, `M2.1`, `M3.2–M3.3`) | **Allowed** | Callers can interrupt with `1` (text link), `2` (new lookup), `*`, or `0` the moment they hear what they need. |
| No-input / No-match recovery Steps 1–2 | **Allowed** | Same keys stay active; Step 2 explicitly surfaces digits for noisy platforms or speech barriers. |
| Legal / recording disclosure *(if required before `M0` or `U0`)* | **Disabled** (keep sentence ultra-short) | **Ignore and discard early DTMF presses** until the sentence finishes. Never buffer an early press as consent or routing. Re-enable barge-in immediately on the next prompt. |
| Critical commitment read-back (e.g., in-call refund/purchase or SMS opt-in consent if regulated) | **Disabled** on the core commitment sentence | **Discard early DTMF presses** during the exact read-back (`[amount]`, `[last four digits]`, irreversibility). Accept `1` (yes) / `2` (no) only *after* the prompt opens. |

**Full keypad usability:** Callers in loud stations, on muted mics, or with speech differences can complete **every** route—including agent transfer and SMS links—using keypad digits alone, with zero voice-only dead ends.

---

## 5. Escape Paths: Live Agent, Text Links & Error Recovery

### Live Agent Escape (`U0`)
Triggered globally by pressing **`0`** or saying *"agent"*, *"person"*, *"representative"*, or *"help"*—plus automatically after error recovery Step 3. Preserve verified slots (`[selected menu]`, `[line/station]`, `[last error type]`) in the screen pop so callers never repeat themselves.
> **U0 prompt:** "Connecting you to an agent with your [topic or station] details ready. [Estimated wait: [wait time], if available.]"
> *(If a recording notice is legally required, play it once here with barge-in off before queueing: "This call may be recorded for quality and training.")*

### Text-Link Handoff (`U_SMS`) — Schedules, Maps, Tables & Forms
Never read raw URLs, multi-column timetables, detour directions, or parking/locker maps aloud. Every data-heavy leaf offers **`1` / *"text me"*** to hand off cleanly while protecting acoustic privacy (only `[last four digits]` is spoken):
> **U_SMS confirm (if caller ID is present):** "I can text the [timetable / map / form] link to the number ending in [last four digits]. Send it there? Say yes or press 1, or say no or press 2 to enter another number."
> **U_SMS alternate number:** "What ten-digit mobile number should I text? You can say it or key it in." *(Echo back in grouped digits with explicit yes/no before sending.)*
> **U_SMS sent:** "Sent. Check your texts for the [item] link. Anything else? Press star for the main menu, or hang up when you're done."
> **Landline / declined fallback:** "No problem. To speak with an agent who can look it up with you, press 0—or press star to go back."

### Three-Step Error Recovery Ladder (Distinct Silence vs. Misrecognition)
Track a shared counter across both types; escalate after **3 consecutive failures** (or 4 total without progress). Never repeat identical wording, never wipe verified slots (like an already-chosen station), and never hard-hang-up on callers.

| Step | No-input (silence / timeout) | No-match (unrecognized speech) |
|---|---|---|
| **1 — Soft re-prompt** | "Still there? Live service, 1. Fares and passes, 2. Paratransit, parking, and bikes, 3. Lost items and complaints, 4. Or 0 for an agent." | "Sorry, I missed that. Say service, fares, paratransit, or lost items—or press 1 through 4." |
| **2 — Narrowed + 2 examples** | "Take your time. You can say 'next train' or 'monthly pass'—or press 1 through 4, or 0 for an agent." | "Let's try that simply. Say something like 'live delays' or 'refund'—or use your keypad: 1 for live service, 2 for fares, 3 for paratransit and parking, 4 for lost items and complaints." |
| **3 — Safe exit** | "I'm not hearing anything, so I'm connecting you to an agent now with your place in the menu saved." | "I'm still having trouble catching that. I'll connect you to an agent now—or press 1 first if you'd like our full transit directory by text." |

---

## 6. Portable W3C SSML 1.1 Snippet (`M0` Top-Level Menu)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Cascade Metro Transit.</s>
    <s>Live service, press <say-as interpret-as="cardinal">1</say-as>.<break time="250ms"/></s>
    <s>Fares and passes, <say-as interpret-as="cardinal">2</say-as>.<break time="250ms"/></s>
    <s>Paratransit, parking, and bikes, <say-as interpret-as="cardinal">3</say-as>.<break time="250ms"/></s>
    <s>Lost items and complaints, <say-as interpret-as="cardinal">4</say-as>.<break time="300ms"/></s>
    <s>Press <say-as interpret-as="cardinal">0</say-as> for an agent, or tell me what you need.</s>
  </p>
</speak>
```

*For any spoken phone number or claim code on fallback turns, format digits in grouped chunks inside `<prosody rate="slow">` with `250–300ms` `<break>` pauses, expand `"SMS"` to `"text message"` via `<sub alias="text message">`, and spell dates in natural words rather than ISO strings.*

*Verification note:* Exact `<say-as interpret-as="...">` tokens (such as `cardinal` vs. plain digits) vary by TTS engine and should be checked on the target processor; live TTS/audio testing and acoustic trials were not run.
