### Redesign Summary

Moving Cascade Metro Transit from a flat 12-option turn (~45–55 s of uninterrupted audio) to a **two-level voice tree** cuts working-memory load from 12 items to **5 clear top-level groups** (plus a direct 1-hop lane for paratransit), **2–4 items per sub-menu**, and ~21 s for the full root menu—less with barge-in or direct voice shortcuts. Every original intent is named explicitly on Turn 1, so riders never have to guess which bucket hides their task.

---

### 1. Two-Level Branching Structure

All 12 original intents map once with no overlap and no filler sub-menus:

```text
[Optional] Active Disruption Alert Banner (only during major outages)
    │
    ▼
LEVEL 1 — Main Menu (Root)
 ├── [1] Service & Schedules  ────────────────►  Sub-menu 1
 │        ├── [1] Live delays                     (brief readout + SMS map)
 │        ├── [2] Route detours                   (brief readout + SMS map)
 │        └── [3] Next-train schedules            (station prompt → 2 trains + SMS timetable)
 │
 ├── [2] Fares, Passes & Bookings  ───────────►  Sub-menu 2
 │        ├── [1] Fares                           (base fare summary + SMS fare table)
 │        ├── [2] Monthly passes                  (price/renewal summary + SMS buy link)
 │        ├── [3] Refunds                         (policy summary + SMS form or agent)
 │        └── [4] Group bookings                  (threshold info + SMS form or agent)
 │
 ├── [3] Paratransit & Accessibility  ────────►  Direct Route (1 hop — no sub-menu)
 │                                                (immediate Accessibility Desk transfer
 │                                                 + optional SMS guide while waiting)
 │
 ├── [4] Parking & Bikes  ────────────────────►  Sub-menu 4
 │        ├── [1] Station parking                 (rates/hours summary + SMS lot map)
 │        └── [2] Bike lockers                    (access/cost summary + SMS locker map)
 │
 └── [5] Lost Items & Complaints  ────────────►  Sub-menu 5
          ├── [1] Lost items                      (urgent report + SMS form or agent)
          └── [2] Complaints                      (context tag → agent or SMS form)

Global Escapes (live at every node)
 ├── [0] / "agent"     ──► Live Agent (context-preserved, priority-routed)
 ├── [8] / "text me"   ──► One-Time SMS Link (schedules/maps hub or current topic link)
 ├── [9] / "repeat"    ──► Repeat current prompt
 ├── [*] / "main menu" ──► Return to Main Menu (back one level)
 └── [#]               ──► Finish digit entry (phone number / station code only)
```

> **Why 5 top-level groups instead of 4?** Grouping 12 items into 4 buckets forces either burying **paratransit & accessibility** inside a vague label (bad for urgent accessibility callers) or pairing it with complaints. Five groups keep every intent named on Turn 1, hold every sub-menu to **2–4 items**, and preserve a direct 1-hop path for paratransit.

---

### 2. Priority Ordering Rules

Intents are ordered by **urgency first, everyday volume second, equity/zero-friction access third, and asynchronous tasks last**—both at the root and inside every sub-menu:

| Level / Branch | Order | Rationale |
| :--- | :--- | :--- |
| **Root Menu** | `1` Service & Schedules → `2` Fares/Passes/Bookings → `3` Paratransit & Accessibility → `4` Parking & Bikes → `5` Lost Items & Complaints | Active riders standing on a platform hear trip status first; high-volume fare calls come second; ADA/paratransit stays in the top three with **no sub-menu hop**; lower-urgency station logistics and post-trip support sit last. |
| **Sub-menu 1** | `1` Live delays → `2` Route detours → `3` Next-train schedules | Active disruptions precede planned detours and routine departure lookups. |
| **Sub-menu 2** | `1` Fares → `2` Monthly passes → `3` Refunds → `4` Group bookings | Quickest, highest-volume self-service questions come before rarer transactional requests. |
| **Sub-menu 3** | Direct route (no sub-menu) | Only one intent exists; adding a sub-menu would penalize riders with a wasted turn. |
| **Sub-menu 4** | `1` Station parking → `2` Bike lockers | Daily parking volume exceeds bike-locker inquiries. |
| **Sub-menu 5** | `1` Lost items → `2` Complaints | A freshly lost item on an active train is time-sensitive and recoverable; complaints are retrospective. |

*(Unassigned digits `6` and `7` stay intentionally unused at Level 1 as a buffer against future expansion and accidental key presses.)*

---

### 3. Exact Spoken Prompts (Every Node)

Written for the ear: **goal before digit** (*"For X, press 1"*), natural contractions, no read-aloud URLs, and no legacy *"our menu options have recently changed"* filler. Spoken timings assume ~150 words/min plus brief pauses between options.

#### Optional Pre-Menu Disruption Banner
*Plays only when a major outage or reroute is active; skippable via barge-in.*
> "Service alert: [Line] has [15-minute delays] near [Station]. Press 1 for details, or hold for the main menu." *(~20 words / ~8 s)*

#### Level 1 — Main Menu (Root)
> "Cascade Metro Transit. Speak or press anytime. For delays, detours, or schedules, press 1. For fares, passes, refunds, or group bookings, press 2. For paratransit or accessibility, press 3. For parking or bike lockers, press 4. For lost items or complaints, press 5. For a map or schedule text, press 8. For an agent, press 0." *(53 words / ~21 s speech, ~23 s with pauses)*

*(Note: `9` repeat and `*` main menu stay active silently on Root to avoid reciting 9 keys in one turn; they are surfaced inside sub-menus and recovery prompts.)*

#### Branch 1 — Service & Schedules
* **Sub-menu 1** *(35 words / ~14 s)*:
  > "Service and schedules. For live delays, press 1. For route detours, press 2. For next-train schedules, press 3. For maps by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 1.1 — Live Delays**:
  > "Active delays: [reads top 1–2 affected lines only, max 12 seconds — or 'All lines are running on time.'] For the live delay map by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 1.2 — Route Detours**:
  > "Current detours: [names top 1–2 affected routes only — or 'No active detours right now.'] For full detour maps by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 1.3 — Next-Train Schedules**:
  > "Say your station name, or press 8 to get the live schedule and map by text."
  * *After station match (reads next 2 departures only, never full timetables):*
    > "Next trains from [Station]: [Direction A] in [4] and [14] minutes; [Direction B] in [7] and [17] minutes. For the full timetable by text, press 8. To check another station, press 9. For the main menu, press star."
  * *If station isn't recognized after 1 retry:*
    > "I didn't catch that station. I can text you the live schedule link—press 8—or press 0 for an agent."

#### Branch 2 — Fares, Passes & Bookings
* **Sub-menu 2** *(33 words / ~13 s)*:
  > "Fares, passes, and bookings. For fares, press 1. For monthly passes, press 2. For refunds, press 3. For group bookings, press 4. For the main menu, press star. For an agent, press 0."
* **Node 2.1 — Fares**:
  > "Standard single-ride fares are [amount], with reduced fares for seniors, youth, and riders with disabilities. For the full zone fare chart by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 2.2 — Monthly Passes**:
  > "Monthly passes are [amount] and work on all trains and buses. To get the buy or reload link by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 2.3 — Refunds**:
  > "Refund requests are reviewed within [5] business days. For the refund form by text, press 8. To speak with billing, press 0. For the main menu, press star."
* **Node 2.4 — Group Bookings**:
  > "Groups of [10] or more qualify for discounted tickets. For the group request form by text, press 8. To book with an agent, press 0. For the main menu, press star."

#### Branch 3 — Paratransit & Accessibility (Direct Route)
* **Node 3 — Immediate Handoff** *(25 words / ~10 s; begins queue routing immediately)*:
  > "Paratransit and accessibility. I'm connecting you directly to our accessibility desk. If you'd also like our rider guide texted to you, press 8 while you wait."

#### Branch 4 — Parking & Bikes
* **Sub-menu 4** *(31 words / ~12 s)*:
  > "Parking and bikes. For station parking, press 1. For bike lockers, press 2. For a map by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 4.1 — Station Parking**:
  > "Station parking is [free / daily rate] and first-come, first-served. For the parking lot map and real-time availability link by text, press 8. For the main menu, press star. For an agent, press 0."
* **Node 4.2 — Bike Lockers**:
  > "Bike lockers are available at select stations with a transit card or app. For the locker map and rental link by text, press 8. For the main menu, press star. For an agent, press 0."

#### Branch 5 — Lost Items & Complaints
* **Sub-menu 5** *(24 words / ~10 s)*:
  > "Lost items and complaints. For lost items, press 1. For complaints, press 2. For the main menu, press star. For an agent, press 0."
* **Node 5.1 — Lost Items**:
  > "Items found on trains are held at our Lost and Found office for [30] days. To file a quick report by text, press 8. To speak with Lost and Found now, press 0."
* **Node 5.2 — Complaints**:
  > "Sorry you had a rough trip. To submit details with a photo by text, press 8. To speak with a rider specialist now, press 0."

#### Recovery / Error Prompts (No-Input & No-Match)
*No-input wait timer: **4 seconds** after menu completion before Attempt 1.*
* **Attempt 1 (gentle, shorter reprompt)**:
  > "Sorry, I didn't get that. Press 1 for service, 2 for fares, 3 for paratransit, 4 for parking and bikes, or 5 for lost items and complaints. Press 8 for a text link, 9 to repeat, or 0 for an agent."
* **Attempt 2 (DTMF-first fallback for noisy platforms)**:
  > "I'm having trouble hearing you. Please use your keypad: 1 service, 2 fares, 3 paratransit, 4 parking and bikes, 5 lost items, 8 text link, or 0 agent."
* **Attempt 3 (zero-loop auto-escape)**:
  > "Let me get a person to help. Connecting you to an agent now." *(Warm transfer with no further retries.)*

#### Escape Node Prompts
* **Live Agent (`0` / "agent") — Open Hours**:
  > "Sure, getting you an agent now. [If wait > 90 s: 'Our wait is about [X] minutes. Stay on the line, or press 1 to keep your spot and get a callback.']"
* **Live Agent (`0` / "agent") — After Hours**:
  > "Our agents are back at [6 a.m.] tomorrow. For maps, schedules, or self-service forms by text, press 8. To leave a voicemail for a callback, press 1."
* **One-Time Text Link (`8` / "text me")**:
  * *Caller ID mobile check & explicit one-time consent*:
    > "I can send one text with [the live schedule and map / this page's link] to [XXX-XXX-XXXX]. Press 1 to send it there, press 2 to enter another number, or press 0 for an agent."
  * *If `2` (alternate number)*:
    > "Enter your 10-digit mobile number, then press pound."
  * *Confirmation*:
    > "Sent—just one text, no spam. Check your messages in a moment. Press star for the main menu, or hang up whenever you're ready."
  * *If landline / SMS rejected / send fails*:
    > "That number can't receive texts. Press 2 to try a mobile number, press 0 for an agent, or press star for the main menu."
  * *Sample SMS payloads (sent, never read aloud)*:
    * Root / Branch 1: `Cascade Metro: Live delays, detours, schedules & map: cascademetro.org/live (1-time text, reply STOP to opt out)`
    * Contextual nodes: `cascademetro.org/fares`, `/passes`, `/refunds`, `/groups`, `/paratransit`, `/parking`, `/bikes`, `/lost`, `/feedback`

---

### 4. Barge-In & DTMF / Voice Symmetry

#### 1:1 Symmetry Table
Every digit has an exact canonical voice trigger **plus** natural rider synonyms. Direct leaf phrases spoken at the Root Menu bypass the sub-menu completely (**1-turn shortcut** for repeat riders).

| Scope | DTMF | Canonical Voice | Natural Synonyms / Direct Root Shortcuts |
| :--- | :--- | :--- | :--- |
| Root → Branch 1 | `1` | "service" | "delays", "detours", "schedules", "train times", "next train" *(jumps straight to 1.1/1.2/1.3)* |
| Root → Branch 2 | `2` | "fares" | "prices", "passes", "monthly pass", "refund", "group booking" *(jumps straight to 2.1–2.4)* |
| Root → Branch 3 | `3` | "paratransit" | "accessibility", "ADA", "wheelchair", "dial-a-ride" |
| Root → Branch 4 | `4` | "parking" | "station parking", "bike", "bike locker" *(jumps straight to 4.1/4.2)* |
| Root → Branch 5 | `5` | "lost items" | "lost and found", "left my phone", "complaint", "feedback" *(jumps straight to 5.1/5.2)* |
| Sub-menu 1 | `1 / 2 / 3` | "delays / detours / schedules" | "late", "outage", "reroute", "next train", "timetable" |
| Sub-menu 2 | `1 / 2 / 3 / 4` | "fares / passes / refunds / group bookings" | "ticket price", "reload pass", "money back", "field trip" |
| Sub-menu 4 | `1 / 2` | "parking / bike lockers" | "garage", "lot", "bicycle", "locker" |
| Sub-menu 5 | `1 / 2` | "lost items / complaints" | "lost wallet", "report issue", "driver complaint" |
| **Global Escape** | **`0`** | **"agent"** | "representative", "person", "operator", "human", "help" |
| **Global Escape** | **`8`** | **"text me"** | "text link", "send a map", "schedule link", "SMS" |
| **Global Nav** | **`9`** | **"repeat"** | "say that again", "what?" |
| **Global Nav** | **`*`** | **"main menu"** | "go back", "start over", "menu" |
| **Input Terminator** | **`#`** | — | Ends phone number or station-ID keypad entry only |

*(Inside the SMS confirmation mini-flow only, `1` = confirm Caller ID and `2` = enter another number; `0` agent and `*` cancel to main menu remain live.)*

#### Barge-In Policy (Transit-Tuned)
* **On everywhere by default**: Callers can speak or press a key at any moment during the alert banner, Root Menu, sub-menus, or informational readouts. Audio stops immediately (**0 ms latency for DTMF**).
* **Noisy-platform protection**: Because callers dial from platforms and moving trains, raise the speech barge-in confidence/VAD threshold above baseline so PA announcements, horn blasts, and brakes don't falsely cut prompts. DTMF barge-in stays fully unrestricted.
* **Narrow guard on confirmations**: Apply a brief **500 ms guard** at the start of the SMS consent line and agent-transfer announcement so an accidental cough doesn't skip confirmation; still honor `0` instantly.
* **Zero re-learning**: Global keys (`0`, `8`, `9`, `*`) never change meaning across levels, and `#` is never overloaded as a menu option.

---

### 5. Direct Escape Paths: Agent vs. Text Link

| Escape Path | Trigger | Where It Applies | Operational Behavior |
| :--- | :--- | :--- | :--- |
| **Live Agent (Voice)** | `0`, `"agent"`, `"person"`, or **3 failed turns** | Every node, including inside alert banner and SMS flow | Preserves caller context via screen-pop (e.g., node `2.3` → Billing queue with "Refund" tag; node `3` → dedicated **Paratransit/Accessibility desk**; node `5.1` → Lost & Found; `5.2` → Rider Specialist) so callers never repeat themselves. Offers callback if wait > 90 s; voicemail + SMS option after hours. |
| **One-Time Text Link (SMS)** | `8`, `"text me"`, or proactive offer inside visual nodes | Root Menu (maps & schedules hub) and any leaf with tables, maps, or forms (`1.1–1.3`, `2.1–2.4`, `3`, `4.1–4.2`, `5.1–5.2`) | Replaces long spoken timetables, full detour lists, lot/locker maps, and multi-field forms. Confirms Caller ID (or accepts an alternate 10-digit mobile + `#`), captures explicit 1-time consent (no recurring marketing), sends a short link (never read aloud), and provides an immediate landline/failure fallback to `0` (agent) or alternate number (`2`). |

**Design Guardrail:** Read at most **2 items aloud** in any dynamic list (next 2 departures, top 2 delays/detours); anything longer automatically pivots to the SMS link (`8`) or an agent (`0`).
