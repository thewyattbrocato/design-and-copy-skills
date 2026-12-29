*Assumption: Callers use a mix of mobile phones in noisy stations and landlines or assistive devices; missing operational values (line names, fees, minimum group size, wait times, and masked digits) use bracketed placeholders.*

## 1. Two-Level Branching Tree (12 Intents → 4 Branches × 3 Leaves)

Cuts a ~50-second flat 12-item readout into a shallow two-level tree capped at **3–4 choices per menu**. Every original intent maps once with zero orphaned items, plus direct voice shortcuts and global escapes (`0`, `8`, `*`, `9`).

```text
N0 — Top Level: Cascade Metro Transit (4 branches + 0 agent + open intent)
├── 1  N1 — Delays & Schedules
│   ├── 1  N1.1  Live delays            [line lookup + top-2 readout / 8 map link]
│   ├── 2  N1.2  Route detours          [route/station lookup + 8 detour map link]
│   └── 3  N1.3  Next-train schedules   [next-2 departures + 8 full timetable link]
├── 2  N2 — Fares, Passes & Refunds
│   ├── 1  N2.1  Fares                  [single / reduced / zone + 8 fare chart link]
│   ├── 2  N2.2  Monthly passes         [check / renew / buy; explicit confirm on charge]
│   └── 3  N2.3  Refunds                [request / status; explicit confirm on submit]
├── 3  N3 — Paratransit, Lost Items & Complaints
│   ├── 1  N3.1  Paratransit access     [rides / elevator-ramp outages / 0 dispatch*]
│   ├── 2  N3.2  Lost items             [report / status + 8 photo/detail form link]
│   └── 3  N3.3  Complaints             [file / status + 8 feedback form link]
└── 4  N4 — Parking, Bikes & Group Bookings
    ├── 1  N4.1  Station parking        [station lookup + 8 rates/permits/lot map link]
    ├── 2  N4.2  Bike lockers           [availability & rates / issue + 8 locker map link]
    └── 3  N4.3  Group bookings         [8 booking form link / 0 group desk]

*Zero-hop voice bypass from N0: "paratransit", "ADA", "wheelchair", or "elevator"
 routes straight to N3.1. Same for direct intent phrases like "lost item", "refund",
 or "group tickets". Urgent safety phrases ("emergency", "fire", "harassment")
 override all menus to a safety notice.
```

---

## 2. Priority Ordering Rationale

Ordering follows **immediacy, rider vulnerability, and frequency**—never alphabetical order.

| Level / Menu | Order (First → Last) | Why |
|---|---|---|
| **Top level (`N0`)** | `1` Delays/Schedules → `2` Fares/Passes/Refunds → `3` Paratransit/Lost Items/Complaints → `4` Parking/Bikes/Group Bookings | Live service is the highest-volume, most time-sensitive need; billing/pass tasks are second; high-stakes rider support precedes lower-urgency station amenities and advance group planning. |
| **Within `N1`** | Live delays → Route detours → Next-train schedules | Active disruptions override routine timetable checks. |
| **Within `N2`** | Fares → Monthly passes → Refunds | Broadest quick lookup first, account management second, exception handling third. |
| **Within `N3`** | Paratransit → Lost items → Complaints | Mobility/ADA access is highest-priority (plus zero-hop bypass from `N0` and priority dispatch on `0`); lost items are time-sensitive while items are still on vehicles; complaints are post-trip. |
| **Within `N4`** | Station parking → Bike lockers → Group bookings | Daily commute amenities precede infrequent advance trips. |

*Pre-menu advisory rule:* Only prepend a one-sentence service banner before `N0` during a system-wide disruption. Keep barge-in **allowed** for routine advisories and **disabled** only for active safety warnings.

---

## 3. Exact Spoken Prompts (Every Node)

Every prompt puts the **trigger phrase before the digit** (so callers match their goal before remembering a number), uses short spoken clauses, and closes with an explicit turn-taking cue. Barge-in is **allowed** on every prompt below unless explicitly flagged otherwise.

### Top Level
- **`N0` — Main Menu**
  > "Cascade Metro Transit. For delays or schedules, press 1. For fares, passes, or refunds, press 2. For paratransit, lost items, or complaints, press 3. For parking, bikes, or group bookings, press 4. Press 0 for an agent, or tell me what you need."

### Branch 1 — Service & Schedules
- **`N1` — Sub-Menu**
  > "Service and schedules. For live delays, press 1. For route detours, press 2. For next-train schedules, press 3. Press star to go back, or 0 for an agent. Which one?"
- **`N1.1` — Live Delays**
  > "Live delays. Which line are you checking? Say the line name, or say 'all lines' for a quick summary."
  - *Implicit echo + visual cap (max 2 items read aloud):*
    > "Checking the [line name] line. There are [count] active delays. I can read the top two, or text you the live alert map. Say 'read them,' press 8 for the text link, or press 0 for an agent."
- **`N1.2` — Route Detours**
  > "Route detours. Which route or station do you need? Or press 8 for a text link to the detour map."
- **`N1.3` — Next-Train Schedules**
  > "Next-train schedules. Say your station name, or press 8 for a text link to the full timetable and map."
  - *Implicit echo + max 2 departures:*
    > "Got it, [station name]. Next [direction] train departs in [minutes], then [minutes]. Press 1 for the other direction, press 8 for the full timetable by text, or press 0 for an agent."

### Branch 2 — Fares, Passes & Refunds
- **`N2` — Sub-Menu**
  > "Fares, passes, and refunds. For fares, press 1. For monthly passes, press 2. For refunds, press 3. Press star to go back, or 0 for an agent. Which one?"
- **`N2.1` — Fares**
  > "Fares. For single rides, press 1. For reduced fares, press 2. For zone pricing, press 3. Press 8 for the full fare chart by text, or 0 for an agent."
- **`N2.2` — Monthly Passes**
  > "Monthly passes. To check a pass, press 1. To renew one, press 2. To buy a new pass, press 3. Press star to go back, or 0 for an agent."
- **`N2.3` — Refunds**
  > "Refunds. To request a refund, press 1. To check a refund status, press 2. Press star to go back, or 0 for an agent."

### Branch 3 — Paratransit, Lost Items & Complaints
- **`N3` — Sub-Menu**
  > "Paratransit, lost items, and complaints. For paratransit and accessibility, press 1. For lost items, press 2. For complaints, press 3. Press star to go back, or 0 for an agent. Which one?"
- **`N3.1` — Paratransit & Accessibility** *(ADA Priority)*
  > "Paratransit and accessibility. For ride status or booking, press 1. For elevator or ramp outages, press 2. Press 0 for accessibility dispatch. Which one?"
- **`N3.2` — Lost Items**
  > "Lost items. To report a lost item, press 1. To check a report, press 2. Press 8 for a text link to the report form, or 0 for an agent."
- **`N3.3` — Complaints**
  > "Complaints. To file a complaint, press 1. To check a status, press 2. Press 8 for a text link to the feedback form, or 0 for an agent."

### Branch 4 — Parking, Bikes & Group Bookings
- **`N4` — Sub-Menu**
  > "Parking, bikes, and group bookings. For station parking, press 1. For bike lockers, press 2. For group bookings, press 3. Press star to go back, or 0 for an agent. Which one?"
- **`N4.1` — Station Parking**
  > "Station parking. Which station are you checking? Or press 8 for a text link to parking rates, permits, and lot maps."
- **`N4.2` — Bike Lockers**
  > "Bike lockers. For availability and rates, press 1. For locker access or issues, press 2. Press 8 for a text link to the locker map, or 0 for an agent."
- **`N4.3` — Group Bookings**
  > "Group bookings, for groups of [minimum group size] or more. Press 8 for a text link to the booking form, or press 0 for the group desk. Which one?"

### High-Stakes Confirmation & Disambiguation Turns
- **Pass purchase/renewal (`N2.2`)** — *explicit yes/no; barge-in disabled on commitment sentence:*
  > "You're about to charge [amount] to the card ending in [last four digits] for a [month] monthly pass. This posts immediately. Say yes to confirm, or no to cancel."
- **Refund submission (`N2.3`)** — *explicit yes/no; barge-in disabled on commitment sentence:*
  > "I'll submit a refund request for [amount] to the card ending in [last four digits] for trip [grouped reference]. Say yes to submit, or no to cancel or change it."
- **Paratransit ride cancellation with penalty (`N3.1`)** — *explicit yes/no; barge-in disabled on commitment sentence:*
  > "Canceling your [date and time] ride from [short address] may incur a [fee/no-show rule]. Say yes to cancel, or no to keep it."
- **Complaint submission (`N3.3`)** — *explicit yes/no:*
  > "I'm ready to file this complaint about [route or station] on [date]. Say yes to submit, or no to change it."
- **Station/line disambiguation** *(max 3 spoken candidates ordered by likelihood/proximity; narrow first if >3 match; never read raw IDs):*
  > "I found two matches for Central. First, Central Station on the [line A] line; second, Central Park on the [line B] line. Say first or second, or press 0 for an agent."

---

## 4. Barge-In & DTMF Symmetry Matrix

Every spoken choice maps **1:1** to both natural voice phrases and a keypad digit—zero digit-only hidden paths. Global utility keys (`0`, `8`, `*`, `9`) never collide with menu digits (`1`–`4`).

| Key | Spoken Aliases | Global Action |
|---|---|---|
| `1`–`4` (`N0`) / `1`–`3` (Level 2) | Item names & synonyms (e.g., `"passes"`, `"detours"`, `"wheelchair"`) | Select option in current menu (matches exact spoken order) |
| `0` | `"agent"`, `"person"`, `"representative"`, `"operator"` | Transfer to live agent (or specialist desk in `N3.1` / `N4.3`) |
| `8` | `"text me"`, `"send a link"`, `"map"`, `"timetable"`, `"chart"` | Send SMS link for current node's visual content |
| `*` | `"back"`, `"previous"`, `"main menu"` | Return to parent menu (at `N0`, replays brief menu) |
| `9` | `"repeat"`, `"say that again"` | Replay current prompt from start (unadvertised on primary turns to stay crisp) |

| Turn Type | Barge-In (Voice + DTMF) | Why / Early-Press Handling |
|---|---|---|
| Brand greeting & `N0`–`N4` menus | **Allowed** | Repeat riders skip straight to their choice within seconds. |
| Leaf prompts, recovery Step 1–2, top-2 readouts | **Allowed** | Fast correction and skimming by ear. |
| Routine service advisories | **Allowed** | Doesn't block urgent callers checking a different line. |
| Legally mandated disclosures (call recording, consent, fee terms) | **Disabled** | **Ignore and discard early DTMF presses**—never buffer an early press as consent. |
| Safety warnings (active hazard, evacuation, `911`/transit police alert) | **Disabled** | Ensures full warning is heard before any action. |
| Core commitment sentence of irreversible/paid read-backs (`N2.2`, `N2.3`, penalized `N3.1` cancel, `N3.3` submit) | **Disabled on commitment sentence only** | **Discard early DTMF presses** until the prompt opens for yes/no; re-enable barge-in on the next routine turn. |

*Acoustic privacy:* Only read `[last four digits]` of payment cards or masked phone numbers aloud after verifying identity; never announce full card, account, or ungrouped confirmation numbers in open transit environments.

---

## 5. Escape Paths: Live Agent, Text Links & Error Recovery

### A. Straight to a Live Agent (`0`)
- Active at `N0` and every sub-menu/leaf (only suppressed while a non-interruptible safety/legal/payment sentence finishes).
- **Context passed on handoff** so callers never repeat themselves: current node, recognized intent, captured slots (`[line name]`, `[station name]`, verification flag), failure reason if escalated from error recovery, and **specialist queue routing**:
  - `N3.1` → Accessibility Dispatch (priority queue)
  - `N4.3` → Group Desk
  - All other nodes → General Transit Agent
- **Transfer prompt** *(no invented wait times):*
  > "Connecting you to [an agent / accessibility dispatch / the group desk] now. I'm sharing what you selected so you won't need to repeat it."

### B. Text/SMS Link Escape for Long Schedules, Maps & Forms (`8`)
Never read raw URLs, full fare tables, multi-stop detour lists, or entire timetables aloud. Push them to SMS from any node—especially `N1.1`–`N1.3`, `N2.1`, `N3.2`–`N3.3`, and `N4.1`–`N4.3`:
1. **Confirm destination number first** (external send + landline/shared-phone safety):
   > "I can text you the [live alert map / detour map / full timetable / fare chart / form] for [route or station]. Should I send it to your number ending in [last four digits]? Say yes, say a different number, or press 0 for an agent."
2. **Confirm send without reading the URL aloud:**
   > "Sent. Check your texts for the Cascade Metro [map / timetable / form] link. Anything else, or press 0 for an agent?"
3. **If landline, declined, or SMS fails:**
   > "No problem—I can connect you to an agent to read the exact stops you need, or send it to an email address. Which would you prefer?"

### C. Three-Step Non-Repeating Error Recovery
Track a **combined error counter** (silence + misrecognition) so mixed failures still exit cleanly around 3 consecutive errors (or 4 total turns without progress). Preserve already-captured slots on retry; never repeat identical wording or hard-hang-up.

| Step | No-Input (Silence / Timeout) | No-Match (Unrecognized Speech) |
|---|---|---|
| **1 — Soft re-prompt** | "Still there? Delays, fares, rider help, or parking—or press 0 for an agent." | "Sorry, I missed that. Which area: delays, fares, paratransit and support, or parking?" |
| **2 — Narrowed + 2 examples** | "Take your time. Say something like 'live delays' or 'monthly pass,' or press 1 through 4. Press 0 for an agent." | "Let's keep it simple. Say 'next train' or 'lost item,' or press 1 for schedules, 2 for fares, 3 for support, or 4 for parking." |
| **3 — Safe exit** | "I'm not hearing anything, so I'm connecting you to an agent now. You can also press 8 before transferring for a text link." *(End call only after extended true silence post-notice.)* | "I'm still having trouble catching that. I'll connect you to an agent now with what you've shared so far—or say 'text me' for our mobile links." |

*Formatting & verification note:* When implementing prompts in TTS/SSML, chunk reference numbers and phone digits into short spoken groups, verify engine-specific `interpret-as` tokens and local station-name pronunciations on your target TTS processor, and run live audio testing (live TTS/audio testing was not performed for this draft).
