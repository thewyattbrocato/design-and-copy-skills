### Design Overview: Two-Level Voice Tree

The redesigned menu replaces **12 options in one ~45–55 second turn** with **5 top-level options (45 words, ~18 s)** and focused **2–4 option sub-menus** (max 2 turns to any destination, **1 turn** for Paratransit & Accessibility). Every one of the 12 legacy items is named explicitly at Level 1 so callers never guess where an item hides.

```text
Level 0 — Cascade Metro Transit (Main Menu)
│  [Optional conditional pre-prompt: 1-sentence active outage banner]
│
├── 1. Live Service & Schedules  (3 sub-options)
│      ├── 1-1. Live delays             → audio summary (max 2 lines) + SMS map
│      ├── 1-2. Next-train schedules    → next 2 departures + SMS timetable/map
│      └── 1-3. Route detours           → brief summary + SMS detour map
│
├── 2. Fares, Passes & Group Bookings  (4 sub-options)
│      ├── 2-1. Fares                   → brief summary + SMS fare chart
│      ├── 2-2. Monthly passes          → brief summary + SMS pass link
│      ├── 2-3. Refunds                 → SMS claim form or agent (0)
│      └── 2-4. Group bookings          → SMS request form or agent (0)
│
├── 3. Paratransit & Accessibility  (direct route — no sub-menu)
│      └── Dedicated specialist queue
│
├── 4. Station Parking & Bike Lockers  (2 sub-options)
│      ├── 4-1. Station parking         → SMS parking map & rates
│      └── 4-2. Bike lockers            → SMS locker locations & sign-up link
│
├── 5. Lost Items & Complaints  (2 sub-options)
│      ├── 5-1. Lost items              → SMS report form or agent (0)
│      └── 5-2. Complaints              → agent (0) first, or SMS written form
│
└── Global keys (active at every node, never reassigned)
       ├── 0   → Live agent (with current node context attached)
       ├── 8   → Text link (SMS) for visual/long-form asset on eligible nodes
       ├── 9   → Repeat current prompt
       └── *   → Back one level (replays Main Menu if already at Level 1)
```

> **Why 5 top-level buckets instead of 4?** A 4-bucket tree forces a grab-bag node combining *parking, bike lockers, lost items, and complaints*—making callers wade through unrelated items on both turns. Five crisp buckets cost only **4 extra words (~1.5 s)** at Level 1, preserve semantic purity, and keep Paratransit one hop from the greeting.

---

### Exact Spoken Prompts (Every Node)

Pacing assumption: **~150 words/min** (clear IVR speech). Prompts use **topic-first phrasing** (`For [intent], press [key]`) so callers match their goal before hearing the digit. Brackets `[...]` denote dynamic live data slots (no prices, routes, URLs, or hours invented).

#### Top Level & Optional Outage Banner

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **Disruption Pre-Prompt** *(only during active major outage)* | `"Service alert: [1-sentence disruption summary]. For details, press 1. For the main menu, press 2. For an agent, press 0."` | ~20–25 words (~8–10 s) |
| **Main Menu (Level 1)** | `"Cascade Metro Transit. For delays, train times, or detours, press 1. For fares, passes, refunds, or group bookings, press 2. For paratransit and accessibility, press 3. For parking or bike lockers, press 4. For lost items or complaints, press 5. For an agent, press 0."` | 45 words (~18 s) |

*Cut on purpose:* No `"Please listen carefully as our menu options have changed"` preamble and no `"or say X"` repeated after every option. Returning callers reach Option 1 within 2 seconds; `0`, `8`, `9`, and `*` remain active silently at every turn.

#### Branch 1 — Live Service & Schedules

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **1. Sub-menu** | `"Service and schedules. For live delays, press 1. For next-train schedules, press 2. For route detours, press 3. For a map or schedule by text, press 8. Press star to go back."` | 32 words (~13 s) |
| **1-1. Live delays** *(leaf)* | `"Live delays. [Dynamic: 'No major delays right now.' OR 'Current delays: [1-sentence summary of up to 2 lines].'] To check another line, say its name. For the live map by text, press 8. For an agent, press 0."` | ~31–38 words (~12–15 s) |
| **1-2. Next-train schedules** *(leaf)* | **Ask:** `"Next-train schedules. Say your station name, or press 8 for the full timetable and map by text."` <br>**Answer (cap at 2 departures):** `"[Station], [direction]: next trains in [X] and [Y] minutes. For the full timetable by text, press 8. To check another station, press 1. Press star to go back."` | 17 words (~7 s) / ~28 words (~11 s) |
| **1-3. Route detours** *(leaf)* | `"Route detours. [Dynamic: 'No active detours right now.' OR '[Count] active detours, starting with [1-sentence summary].'] For the detour map by text, press 8. Press star to go back."` | ~25–30 words (~10–12 s) |

#### Branch 2 — Fares, Passes & Group Bookings

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **2. Sub-menu** | `"Fares and passes. For fares, press 1. For monthly passes, press 2. For refunds, press 3. For group bookings, press 4. Press star to go back."` | 26 words (~10.5 s) |
| **2-1. Fares** *(leaf)* | `"Fares. [1-sentence fare summary from live table.] For the full fare chart by text, press 8. For an agent, press 0. Press star to go back."` | ~25–28 words (~10–11 s) |
| **2-2. Monthly passes** *(leaf)* | `"Monthly passes. [1-sentence price and renewal summary from live table.] To buy or manage a pass by text link, press 8. For an agent, press 0. Press star to go back."` | ~30 words (~12 s) |
| **2-3. Refunds** *(leaf)* | `"Refunds. For the refund request form by text, press 8. To speak with an agent about a refund, press 0. Press star to go back."` | 25 words (~10 s) |
| **2-4. Group bookings** *(leaf)* | `"Group bookings. For the group request form and rate details by text, press 8. To plan with an agent, press 0. Press star to go back."` | 26 words (~10.5 s) |

#### Branch 3 — Paratransit & Accessibility (Direct Route)

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **3. Direct route** | `"Paratransit and accessibility. Connecting you to a specialist now. Press star to return to the main menu."` | 17 words (~7 s) |

*Note:* Inserts a brief ~1.5-second pause before connecting to the Paratransit & Accessibility queue so callers can press `*` if mis-selected. Only split this into a sub-menu later if call logs show heavy non-agent volume solely for elevator/accessibility status.

#### Branch 4 — Station Parking & Bike Lockers

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **4. Sub-menu** | `"Parking and bike lockers. For station parking, press 1. For bike lockers, press 2. Press star to go back."` | 19 words (~8 s) |
| **4-1. Station parking** *(leaf)* | `"Station parking. For the station parking map and rates by text, press 8. For an agent, press 0. Press star to go back."` | 23 words (~9 s) |
| **4-2. Bike lockers** *(leaf)* | `"Bike lockers. For locker locations and the sign-up link by text, press 8. For an agent, press 0. Press star to go back."` | 23 words (~9 s) |

#### Branch 5 — Lost Items & Complaints

| Node | Exact Spoken Prompt | Words / Est. Time |
|---|---|---|
| **5. Sub-menu** | `"Lost items and complaints. For a lost item, press 1. To file a complaint, press 2. For an agent, press 0. Press star to go back."` | 26 words (~10.5 s) |
| **5-1. Lost items** *(leaf)* | `"Lost items. For the lost-item report form by text, press 8. To talk to an agent, press 0. Press star to go back."` | 23 words (~9 s) |
| **5-2. Complaints** *(leaf)* | `"Complaints. To speak with an agent, press 0. To get the written complaint form by text, press 8. Press star to go back."` | 24 words (~9.5 s) |

*(Notice `5-2` puts agent `0` ahead of the SMS form `8` to match higher caller frustration/escalation intent.)*

---

### Priority Ordering Rules

No Cascade Metro call-volume telemetry is included here, so ordering follows transit-operations urgency first and should be tuned after 30–60 days of real call logs:

1. **Level 1 ordering (urgency → frequency → rider impact → post-trip):**
   - `1` Live Service & Schedules — real-time platform urgency and peak-hour spikes.
   - `2` Fares, Passes & Group Bookings — everyday payment and ticketing intent.
   - `3` Paratransit & Accessibility — accessibility-priority direct route (never buried inside a misc/support bucket).
   - `4` Station Parking & Bike Lockers — pre-trip logistics, lower urgency.
   - `5` Lost Items & Complaints — post-trip follow-up; high empathy need, dedicated fast escape to `0`.
2. **Sub-menu ordering:**
   - **Branch 1:** *Live delays* (`1`) before *next-train schedules* (`2`) before *route detours* (`3`)—active disruption beats routine lookup.
   - **Branch 2:** *Fares* (`1`) → *monthly passes* (`2`) → *refunds* (`3`) → *group bookings* (`4`)—broadest/highest-frequency down to planned-ahead requests.
   - **Branch 4:** *Station parking* (`1`) before *bike lockers* (`2`).
   - **Branch 5:** *Lost items* (`1`, time-sensitive recovery) before *complaints* (`2`).
3. **Never renumber digits during outages:** Keep `1`–`5` and sub-digits fixed for commuter muscle memory. Surface active incidents through the **Disruption Pre-Prompt** and dynamic sentence inside `1-1` / `1-3` instead of reshuffling keys.

---

### Barge-In & DTMF Symmetry

#### 1:1 Keypad + Voice Matrix (plus Level 1 Flat Bypass)

Every numbered choice accepts **either** its DTMF key **or** natural speech. At Level 1, the speech recognizer also listens for **all 12 leaf intents directly** so callers can skip straight to a leaf in one utterance:

| Destination | DTMF Path | Branch / Leaf Voice Synonyms | Level 1 Flat-Bypass Utterances |
|---|---|---|---|
| Live Service & Schedules | `1` | `"service"`, `"schedules"`, `"trains"`, `"status"` | — |
| Live delays | `1` → `1` | `"delays"`, `"late"`, `"outage"`, `"disruption"` | `"live delays"`, `"is my train late"`, `"service alert"` |
| Next-train schedules | `1` → `2` | `"next train"`, `"schedule"`, `"timetable"`, `"arrival"` | `"next train"`, `"train times"`, `"schedule for [station]"` |
| Route detours | `1` → `3` | `"detours"`, `"reroute"`, `"closure"`, `"bypass"` | `"route detour"`, `"bus detour"`, `"closed stop"` |
| Fares, Passes & Group | `2` | `"fares"`, `"tickets"`, `"passes"`, `"money"` | — |
| Fares | `2` → `1` | `"fares"`, `"ticket price"`, `"how much"` | `"fare price"`, `"cost to ride"`, `"single fare"` |
| Monthly passes | `2` → `2` | `"monthly pass"`, `"pass"`, `"renew"`, `"subscription"` | `"monthly pass"`, `"renew my pass"` |
| Refunds | `2` → `3` | `"refund"`, `"money back"`, `"overcharged"` | `"refund"`, `"dispute a charge"` |
| Group bookings | `2` → `4` | `"group"`, `"group booking"`, `"field trip"`, `"charter"` | `"group booking"`, `"group tickets"` |
| Paratransit & Accessibility | `3` | `"paratransit"`, `"accessibility"`, `"ADA"`, `"wheelchair"`, `"elevator"` | `"paratransit"`, `"accessible ride"`, `"mobility"` |
| Station Parking & Bikes | `4` | `"parking"`, `"bikes"`, `"lockers"` | — |
| Station parking | `4` → `1` | `"parking"`, `"garage"`, `"park and ride"`, `"lot"` | `"station parking"`, `"parking rates"` |
| Bike lockers | `4` → `2` | `"bike"`, `"bike locker"`, `"bicycle"`, `"locker"` | `"bike locker"`, `"bicycle storage"` |
| Lost Items & Complaints | `5` | `"lost"`, `"complaints"`, `"support"`, `"issue"` | — |
| Lost items | `5` → `1` | `"lost item"`, `"lost and found"`, `"left my bag"` | `"lost my wallet"`, `"lost and found"` |
| Complaints | `5` → `2` | `"complaint"`, `"file a complaint"`, `"feedback"`, `"report"` | `"make a complaint"`, `"report a problem"` |
| Live agent *(global)* | `0` | `"agent"`, `"representative"`, `"person"`, `"human"`, `"operator"` | Active at every node |
| Text link *(global, eligible nodes)* | `8` | `"text me"`, `"send a link"`, `"text map"`, `"SMS"` | Active on Nodes `1`, `2`, `4`, `5` and all leaves |
| Repeat *(global)* | `9` | `"repeat"`, `"say that again"`, `"what"` | Active at every node |
| Back *(global)* | `*` | `"back"`, `"previous"`, `"main menu"` | Active at every node |

*Why `8` instead of `#` for SMS?* Callers often hit `#` instinctively to confirm or skip an entry; reserving `#` prevents accidental text-link triggers.

#### Barge-In & Transit-Noise Rules
- **Barge-in ON:** Main Menu, all sub-menus (`1`, `2`, `4`, `5`), all leaf prompts, all informational summaries, and all error reprompts. Support **type-ahead DTMF** (`1` then `2` rapidly jumps straight to Next-train schedules).
- **Barge-in policy on Pre-Prompt:** Keep DTMF barge-in (`1`, `2`, `0`) ON immediately so returning callers are never trapped, but suppress casual speech barge-in during the first 1.5 s to avoid ambient platform noise clipping the alert.
- **Loud-environment safeguard:** Because transit callers often call from stations and buses, **DTMF always cancels speech immediately** even in heavy background noise. Set a higher speech-activation confidence threshold during playback; on low confidence, ask for a keypad press instead of looping misrecognitions.
- **Barge-in OFF (only exception):** Mandatory safety/emergency announcements if ever triggered.

---

### Escape Paths: Live Agent & Text Link (SMS)

#### Escape A — Straight to a Live Agent

- **Trigger:** DTMF `0`, voice `"agent"` / `"representative"` / `"human"` / `"operator"`, repeated `0` presses, or **2 consecutive no-inputs / no-matches** (never hang up on a caller).
- **Exact transition prompt:**
  > `"Connecting you to an agent with your topic noted. One moment."` *(10 words, ~4 s)*
- **Context handoff (no re-explaining):** Pass the caller's last node tag (e.g., `2-3 Refunds`, `5-1 Lost Items`, `3 Paratransit`) and station/line slot to the agent screen-pop. Route `3` to the dedicated Paratransit & Accessibility queue.
- **Error recovery ladder (2 strikes → auto-escalate):**
  - **No-input #1** *(after 4 s silence)*: `"Sorry, I didn't catch that. Say what you need, or press 1 for service, 2 for fares, 3 for paratransit, 4 for parking and bikes, 5 for lost items or complaints, or 0 for an agent."` *(At sub-menus, replay only that sub-menu's short prompt.)*
  - **No-match #1:** `"I didn't understand. Try a short phrase like 'next train' or 'refund,' use your keypad, or press 0 for an agent."`
  - **Strike 2 (no-input or no-match #2):** `"Let me get a person to help. Connecting you to an agent now."` → route straight to agent queue.
- **After-hours fallback** *(only when live agents are closed—slot in real hours)*:
  > `"Our agents are available [operating hours]. I can still check service status, text you a link or form, or take a message for [node topic]. Press 1 for a text link, or 2 to leave a message."`

#### Escape B — One-Time SMS Text Link for Long Schedules, Maps & Forms

Audio readouts never exceed **2 departures** (`1-2`) or **2 affected lines / 1 sentence** (`1-1`, `1-3`). Visual assets, full timetables, route maps, fare tables, parking maps, locker sign-ups, and claim/complaint forms route straight to SMS via **`8`** (or `"text me"`).

| Step | Exact Spoken Prompt | Notes |
|---|---|---|
| **1. Confirm Caller ID** *(consent + privacy)* | `"I can send a one-time text with the [asset name]—no marketing messages. To text the number you're calling from, ending in [XXXX], press 1 or say 'yes.' To use a different mobile number, press 2. For an agent, press 0."` | Last 4 digits only; one-time transactional opt-in; never reads raw URLs aloud. |
| **2. Alt Mobile Number** *(if `2`)* | `"Enter or say your 10-digit mobile number."` → Read back: `"Sending to [digits]. Press 1 to send, or 2 to re-enter."` | Accepts DTMF or spoken digits; max 2 retries before offering agent (`0`). |
| **3. Success & Exit** | `"Sent. It should arrive shortly. For another topic, press star. To repeat, press 9. Otherwise, you can hang up anytime."` | Non-blocking—doesn't force callers to listen to a closing survey. |
| **4. Landline / Failure Fallback** | `"I couldn't text that number—it may not accept texts. To enter a mobile number, press 2. To speak with an agent, press 0."` | On `1-2` (schedules), append: `"To hear the next two departures now, press 1."` |

---

### Before vs. After & Post-Launch Verification

| Metric | Legacy Flat Menu | Redesigned Voice Tree |
|---|---|---|
| Options heard in Turn 1 | **12 items** (~45–55 s) | **5 buckets** (45 words, ~18 s) |
| Max options in any sub-menu | N/A | **2–4 items** (7.5–13 s) |
| Hops to Paratransit | Wait through item 7 | **1 hop** (key `3` or voice) |
| Long schedules / maps | Read aloud or dead end | **2-departure cap + one-time SMS link (`8`)** |
| Agent escape | Undiscoverable / last item | **`0` anytime + 2-strike auto-escalate** |

**Check after 30–60 days of live calls:**
1. **Zero-out rate (`0` pressed within 10 s)** — confirms whether Level 1 phrasing matches caller mental models.
2. **SMS link completion vs. landline fallback rate** — confirms whether schedules/maps deflect calls without stranding landline callers.
3. **Top-level flat-bypass hits** — identifies which of the 12 leaf intents (if any, e.g., elevator status or a seasonal surge) deserve promotion to an earlier slot.
