This redesign replaces Cascade Metro Transit’s 12-item flat list (~55–70 s to hear end-to-end) with a **max-depth-2 voice tree** of **5 top-level routes** (25 s max, 4 focused sub-menus of 2–4 items + 1 direct fast-track for paratransit). Every original intent is mapped once, named at Level 1 so first-time callers do not have to guess, and paired with consistent global escapes.

---

### 1. Two-Level Branching Structure (12/12 Intents Mapped)

```text
[Optional Pre-Menu Banner — active major disruption only]
        │
        ▼
Node 0: Main Menu (Level 1 — 62 words, ~25 s)
 ├── 1  Service & Schedules ──► Node 1 (Level 2)
 │       ├── 1  Live delays              (Node 1.1)  [SMS: all alerts]
 │       ├── 2  Next-train schedules     (Node 1.2)  [SMS: full timetable + map]
 │       └── 3  Route detours            (Node 1.3)  [SMS: detour map]
 │
 ├── 2  Fares, Passes & Bookings ──► Node 2 (Level 2)
 │       ├── 1  Fares                    (Node 2.1)  [SMS: zone & fare chart]
 │       ├── 2  Monthly passes           (Node 2.2)  [SMS: buy/reload link]
 │       ├── 3  Refunds                  (Node 2.3)  [SMS: refund form]
 │       └── 4  Group bookings           (Node 2.4)  [SMS: group request form]
 │
 ├── 3  Paratransit & Accessibility ──► Node 3 (Level 1 Direct Fast-Track — no sub-menu hop)
 │       └── Priority specialist queue               [SMS: guide + booking link]
 │
 ├── 4  Parking & Bike Lockers ──► Node 4 (Level 2)
 │       ├── 1  Station parking          (Node 4.1)  [SMS: parking map + live status]
 │       └── 2  Bike lockers             (Node 4.2)  [SMS: locker map + rental link]
 │
 └── 5  Lost Items & Complaints ──► Node 5 (Level 2)
         ├── 1  Lost items               (Node 5.1)  [SMS: lost-item form]
         └── 2  Complaints               (Node 5.2)  [SMS: complaint form + tracking]

Global Reserved Keys (every node):
  0  = Agent (with current topic context)    9  = Text a link (offered where visual/long info applies)
  *  = Repeat current prompt                 #  = Go back to Node 0 (Level 2+ only)
```

---

### 2. Priority Ordering Rationale

Ordering balances **urgency, everyday call volume, accessibility equity, and trip-blocking impact**:

| Level / Node | Order (first → last) | Why this order |
|---|---|---|
| **Pre-menu banner** | Active major disruption *(conditional)* | Diverts stranded callers in ≤10 s during outages/closures; **suppressed during normal service** to avoid dead preamble. |
| **Node 0 (Top level)** | `1` Service → `2` Fares → `3` Paratransit → `4` Parking → `5` Lost/Complaints | Urgent live-trip calls (`1`) and high-volume transactions (`2`) come first. `3` **Paratransit** is promoted ahead of parking/reports as a **1-hop direct fast-track** for ADA/mobility urgency. `4` Facility storage is routine; `5` post-trip reports are non-urgent. |
| **Node 1 (Service)** | `1` Live delays → `2` Next-train schedules → `3` Route detours | Real-time disruptions lead, high-frequency departure checks follow, route detours sit third (dynamically promoted to `1` during planned closures or severe detours). |
| **Node 2 (Fares)** | `1` Fares → `2` Monthly passes → `3` Refunds → `4` Group bookings | Broadest lookup first, recurring passes second, billing disputes third (with immediate agent option), lower-volume advance bookings last. |
| **Node 4 (Parking)** | `1` Station parking → `2` Bike lockers | Broader commuter volume precedes niche locker rentals. |
| **Node 5 (Reports)** | `1` Lost items → `2` Complaints | Recovery is time-sensitive (items transfer to central storage); complaints are high-care but not minute-sensitive. |

---

### 3. Exact Spoken Prompts (Every Node)

> **Conventions:** Bracketed items (`[Line]`, `[X]`, `[price]`, etc.) are dynamic TTS/data slots populated at runtime. Timing assumes natural IVR pacing (~145 wpm with brief pauses). Prompts use **goal → digit → spoken cue** consistently because callers on noisy platforms/buses tap DTMF more reliably than speaking, while still hearing an exact voice match immediately.

#### Pre-Menu Alert Banner *(conditional — major disruptions only; ~24 words, ~10 s)*
> "Service alert: [Line or route] has [brief delay or closure]. For details, press 1 or say 'delays.' Otherwise, hold a moment for the main menu."

#### Node 0 — Main Menu *(Level 1; 62 words, ~25 s)*
> "Cascade Metro Transit.
> For delays, detours, or train times, press 1 or say 'service.'
> For fares, passes, refunds, or groups, press 2 or say 'fares.'
> For paratransit or accessibility, press 3 or say 'paratransit.'
> For parking or bike lockers, press 4 or say 'parking.'
> For lost items or complaints, press 5, or say 'lost' or 'complaint.'
> Press 0 anytime for an agent."

*(Global `*`, `#`, and `9` are intentionally omitted from Node 0 to keep it lean; `9` is offered contextually where maps, charts, timetables, or forms exist.)*

#### Node 1 — Service & Schedules *(Level 2; 50 words, ~20 s)*
> "Service and schedules.
> For live delays, press 1 or say 'delays.'
> For next-train schedules, press 2 or say 'schedules.'
> For route detours, press 3 or say 'detours.'
> For a map by text, press 9 or say 'text me.'
> Press pound for the main menu, or 0 for an agent."

- **Node 1.1 — Live Delays:**
  - *Active disruption:* "Active delays now: [top 1–2 affected lines, ≤15 words]. For all alerts by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."
  - *Normal service:* "No active delays are reported across Cascade Metro Transit right now. Press pound to go back, or 0 for an agent."
- **Node 1.2 — Next-Train Schedules:**
  - *Lookup:* "Say your station or line, or enter your 4-digit stop code. I'll read the next two trains only. For the full timetable and map by text, press 9 or say 'text me,' or press 0 for an agent."
  - *Result:* "[Station], [direction]: next trains in [X] and [Y] minutes. For the full schedule by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."
- **Node 1.3 — Route Detours:**
  - *Active detour:* "Active detours: [route and stop change, max 2 routes]. For the full detour map by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."
  - *Normal service:* "There are no active route detours right now. Press pound to go back, or 0 for an agent."

#### Node 2 — Fares, Passes & Bookings *(Level 2; 47 words, ~19 s)*
> "Fares, passes, and bookings.
> For single-ride fares, press 1 or say 'fares.'
> For monthly passes, press 2 or say 'passes.'
> For refunds, press 3 or say 'refunds.'
> For group bookings, press 4 or say 'groups.'
> Press pound for the main menu, or 0 for an agent."

- **Node 2.1 — Fares:**
  > "Adult single-ride fares are [price], with reduced rates for youth, seniors, and riders with disabilities. For the full zone and fare chart by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."
- **Node 2.2 — Monthly Passes:**
  > "Monthly passes cover unlimited rides for 30 days and can be bought or reloaded online. For the pass link by text, press 9 or say 'text me.' For help with a card or renewal, press 0 for an agent."
- **Node 2.3 — Refunds:**
  > "To start a refund or report a duplicate charge, press 9 or say 'text me' for the refund form. To handle it by phone now, press 0 for an agent. Press pound to go back."
- **Node 2.4 — Group Bookings:**
  > "Group discounts apply to parties of [N] or more. For the booking request link by text, press 9 or say 'text me.' To plan a trip with an agent, press 0. Press pound to go back."

#### Node 3 — Paratransit & Accessibility *(Level 1 Direct Fast-Track; 37 words, ~15 s)*
> "Connecting you directly to paratransit and accessibility support. Your estimated wait is [X] minutes. For the paratransit guide and booking link by text while you hold, press 9 or say 'text me.' Otherwise, stay on the line."

*(No sub-menu hop; routes to queue tag `PARATRANSIT_PRIORITY`. Caller does not need to press anything to connect.)*

#### Node 4 — Parking & Bike Lockers *(Level 2; 43 words, ~17 s)*
> "Parking and bike lockers.
> For station parking, press 1 or say 'parking.'
> For bike lockers, press 2 or say 'bikes.'
> For a station map by text, press 9 or say 'text me.'
> Press pound for the main menu, or 0 for an agent."

- **Node 4.1 — Station Parking:**
  > "Parking availability, daily rates, and permit rules vary by station. For the station parking map and live status by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."
- **Node 4.2 — Bike Lockers:**
  > "Station bike lockers are rented by the month or day where available. For locker locations and the rental link by text, press 9 or say 'text me.' Press star to repeat, pound to go back, or 0 for an agent."

#### Node 5 — Lost Items & Complaints *(Level 2; 33 words, ~14 s)*
> "Lost items and complaints.
> For a lost item, press 1 or say 'lost.'
> To file a complaint, press 2 or say 'complaint.'
> Press pound for the main menu, or 0 for an agent."

- **Node 5.1 — Lost Items:**
  > "Lost items are logged daily at Central Lost and Found. For the fastest report, press 9 or say 'text me' for the lost-item form. To describe an item with an agent, press 0. Press pound to go back."
- **Node 5.2 — Complaints:**
  > "We're sorry you had a problem. For a written report with tracking, press 9 or say 'text me' for the complaint form. To speak with an agent now, press 0. Press pound to go back."

#### Utility & Error-Recovery Prompts

- **Global Agent Transfer (`0` / "agent"):**
  > "Got it—connecting you to an agent with your topic selected. Wait time is [X] minutes."
  *(If wait > 3 min, append:)* "Press 1 or say 'callback' to keep your place in line and get a call back, or stay on the line."
- **SMS Opt-In Confirmation (`9` / "text me"):**
  > "To text your [topic] link to the number ending in [last 4 digits], press 1 or say 'yes.' To enter a different mobile number, press 2 or say 'other.' To stay on the line for an agent, press 0."
  - *Sent:* "Sent. Check your texts for the link. Press pound for the main menu, 0 for an agent, or hang up when you're ready."
  - *Landline / send failure:* "I can't text this number. Press 2 to enter a mobile number, or press 0 to speak with an agent."
- **No-Input (4 s silence):**
  - *Retry 1:* "I didn't hear anything." + *[replay options only, omit brand greeting]*.
  - *Retry 2 → Auto-escalate:* "I still didn't catch that. Let me get you to an agent."
- **No-Match (unrecognized speech/key):**
  - *Retry 1:* "Sorry, I didn't get that. Using your keypad works best." *(add keypad hint only when line noise is elevated)* + *[replay current node options]*.
  - *Retry 2 → Auto-escalate:* "No problem—connecting you to an agent who can help."

---

### 4. Barge-In & DTMF Symmetry Rules

| Control | DTMF | Canonical Voice Trigger(s) | Scope |
|---|---|---|---|
| Branch selections | `1`–`5` | Exact spoken cue announced on the current node | Local to current menu |
| Agent escape | `0` | `"agent"`, `"representative"`, `"operator"` | Global (every node, including banner) |
| SMS link handoff | `9` | `"text me"`, `"send a link"`, `"text"` | Global in grammar; advertised where visual/long info applies |
| Repeat prompt | `*` | `"repeat"`, `"say that again"` | Global (every node) |
| Go back | `#` | `"back"`, `"main menu"` | Level 2+ (on Node 0, plays *"You're at the main menu"* and replays options) |

- **Barge-in policy:**
  - **ON** for the pre-menu banner, Node 0, Nodes 1–5, and all info readouts (`1.1`–`1.3`, `2.1`–`2.4`, `4.1`–`4.2`, `5.1`–`5.2`).
  - DTMF cuts playback immediately; speech uses echo cancellation with a **250–300 ms energy threshold** so train brakes, wind, or coughs do not falsely trigger barge-in. If ambient noise fails twice, the turn gracefully stays DTMF-active without nagging the caller to speak louder.
  - **OFF** only on brief irreversible confirmations (*"Sent. Check your texts..."* and the opening sentence of `Node 3` fast-track connect) so callers do not accidentally interrupt or double-submit an action.
- **No voice-only or keypad-only dead ends:** Every announced digit accepts its spoken word (and `"one"`, `"two"`, etc.), and every spoken trigger maps to an announced digit. Never reject a valid choice with *"Please press the number instead."*
- **Returning-caller shortcuts (silent, zero prompt bloat):**
  - *Deep-intent speech grammar:* Saying any leaf intent from Node 0 (e.g., `"bike lockers"`, `"refund"`, `"next train"`, `"lost my wallet"`) skips Level 2 and routes straight to that leaf node.
  - *DTMF type-ahead:* Buffered two-digit input jumps straight through (e.g., `2-3` → Refunds, `1-2` → Next-train schedules, `4-2` → Bike lockers).
- **Accessibility & response pacing:** Minimum **4.0 s** input timeout before Retry 1 (comfortable on transit lines without feeling hung); full **TTY/TDD/Relay** pass-through; **max 2 retries** on any error before automatic agent transfer.

---

### 5. Escape Paths: Agent Handoff & Long-Content SMS Links

#### A. Straight-to-Agent Escape (`0` or `"agent"`)
1. **Available everywhere**—including during the alert banner, mid-prompt, inside SMS confirmation, and after 2 consecutive no-input/no-match turns.
2. **Context carry-over (CTI screen-pop):** Passes `{node_id, last_intent, stop_code, sms_attempted}` to the agent desktop so callers never repeat what they already selected.
3. **Queue protection:** `Node 3` routes to `PARATRANSIT_PRIORITY`; all other nodes route to general or topic-tagged queues with a **callback offer whenever wait > 3 minutes**.

#### B. SMS Text-Link Escape (`9` or `"text me"`) for Long Schedules, Maps & Forms
- **Hard audio-truncation rule:** The voice system **never reads a multi-stop timetable, zone matrix, or turn-by-turn detour map aloud**.
  - `1.2 Next-train schedules` reads **only the next 2 departures** for the requested station/stop code, then offers `9` for the full timetable and live map.
  - `1.1 Live delays` and `1.3 Route detours` cap spoken output at **≤2 affected lines/routes** before offering `9` for the full map/alerts page.
- **Topic-specific links** (each `9` sends the link matching the caller's *current* node, not a generic homepage):
  - `1` / `1.1` → Live system map & all active alerts
  - `1.2` → Stop-specific live timetable & route map (pre-filtered if stop code was provided)
  - `1.3` → Interactive detour map
  - `2.1` → Zone & reduced-fare chart
  - `2.2` → Monthly pass purchase/reload portal
  - `2.3` → Refund & duplicate-charge form
  - `2.4` → Group booking request form
  - `3` → Paratransit rider guide & online booking portal
  - `4` / `4.1` → Station parking map & live space status
  - `4.2` → Bike locker locations & rental portal
  - `5.1` → Lost-item report form
  - `5.2` → Complaint form with tracking ID
- **Consent & landline fallback:** Because transit callers may call from a landline, work phone, or shared number, `9` always plays the 1-step confirmation above (defaulting to Caller ID last 4 digits, `2` for an alternate mobile number, `0` for an agent if SMS fails or the caller prefers voice).
