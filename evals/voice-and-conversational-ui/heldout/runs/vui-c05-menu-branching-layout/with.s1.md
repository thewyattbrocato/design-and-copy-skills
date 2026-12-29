*Assumes callers dial from noisy transit environments using either voice or keypad, with no call-volume logs yet—priority ordering is set by urgency, frequency, and accessibility stakes, and bracketed `[placeholders]` mark values to supply from live systems.*

## 1. Two-Level Branching Structure

Every menu stays within **2–4 short options** and **2 navigation levels** (Main Menu → Sub-menu → Leaf intent). All 12 original options map cleanly with zero orphans or duplicates:

```text
Node 0 — Main Menu (4 options + global 0 / direct voice shortcuts)
├── 1. Node 1 — Delays & Schedules                [Priority 1: real-time / time-critical]
│   ├── 1.1 Live delays                           (readout + SMS alert link)
│   ├── 1.2 Route detours                         (summary + SMS detour map)
│   └── 1.3 Next-train schedules                  (next 2 trains + SMS full timetable)
│
├── 2. Node 2 — Fares, Passes & Refunds           [Priority 2: core ticketing / money]
│   ├── 2.1 Fares                                 (base/reduced answer + SMS fare chart)
│   ├── 2.2 Monthly passes                        (price/scope + SMS link or manage)
│   ├── 2.3 Refunds                               (SMS claim form / status / confirm)
│   └── 2.4 Group bookings                        (SMS form / sales callback)
│
├── 3. Node 3 — Accessibility, Lost Items & Complaints  [Priority 3: high-stakes rider care]
│   ├── 3.1 Paratransit accessibility             (direct voice shortcut from Node 0 + specialist 0)
│   ├── 3.2 Lost items                            (SMS claim form / Lost & Found agent)
│   └── 3.3 Complaints                            (short recording / SMS form / Rider Care)
│
└── 4. Node 4 — Parking & Bike Lockers            [Priority 4: lower-urgency amenities]
    ├── 4.1 Station parking                       (status/rate + SMS lot map)
    └── 4.2 Bike lockers                          (status + SMS map/rental link)

Global exits on every menu:
  0 / "agent"     → Node A (Live agent transfer with context)
  * / "repeat"    → Replay current node prompt
  9 / "back"      → Main Menu (from any sub-menu or leaf)
```

---

## 2. Exact Spoken Prompts (Every Node)

### Level 1 — Main Menu

- **Node 0 — Optional conditional prefix** *(play only when applicable, before the menu)*
  - *Required call-recording disclosure (only if mandated):* `"Calls may be recorded for quality and safety."` *(barge-in OFF)*
  - *Active major safety hazard:* `"Safety alert: [station or line] is closed due to [hazard]. Follow staff instructions and avoid the area."` *(barge-in OFF)*
  - *Routine active disruption:* `"Service alert: [line name] has [short delay or closure summary]."` *(barge-in ON)*
- **Node 0 — Main Menu:**
  > `"Cascade Metro Transit. Delays and schedules, press 1. Fares, passes, and refunds, press 2. Accessibility, lost items, and complaints, press 3. Parking and bike lockers, press 4. Say what you need, or press 0 for an agent."`

### Level 2 — Focused Sub-Menus

- **Node 1 — Delays & Schedules:**
  > `"Delays and schedules. Live delays, press 1. Route detours, press 2. Next-train schedules, press 3. Press 9 for the main menu, or 0 for an agent."`
- **Node 2 — Fares, Passes & Refunds:**
  > `"Fares, passes, and refunds. Fares, press 1. Monthly passes, press 2. Refunds, press 3. Group bookings, press 4. Press 9 for the main menu, or 0 for an agent."`
- **Node 3 — Accessibility, Lost Items & Complaints:**
  > `"Accessibility, lost items, and complaints. Paratransit and accessibility, press 1. Lost items, press 2. Complaints, press 3. Press 9 for the main menu, or 0 for an agent."`
- **Node 4 — Parking & Bike Lockers:**
  > `"Parking and bike lockers. Station parking, press 1. Bike lockers, press 2. Press 9 for the main menu, or 0 for an agent."`

### Leaf Intents (Task Prompts & Readouts)

#### Under Node 1 — Delays & Schedules
- **1.1 Live delays**
  - *Slot ask:* `"Which line or route should I check?"`
  - *Readout (implicit echo):* `"Live status for [line name]: [delay summary, or 'running on time']. Press 1 to get live alert updates by text, press 2 to check another line, press 9 for the main menu, or 0 for an agent."`
- **1.2 Route detours**
  - *Slot ask:* `"Which bus route or rail line should I check for detours?"`
  - *Readout (implicit echo):* `"Detours on [route name]: [short detour summary, up to two affected stops]. Want the detour map by text? Say yes or press 1, press 9 for the main menu, or 0 for an agent."`
- **1.3 Next-train schedules**
  - *Turn 1 (station):* `"Which station are you leaving from?"`
  - *Turn 2 (only if multi-line or two directions apply):* `"Going [direction A] or [direction B] on [line name]?"`
  - *Readout (cap at 2 arrivals — never read a timetable):* `"Next [direction] trains from [station name] leave in [minutes] and [minutes]. Want the full schedule by text? Say yes or press 1, press 2 for another station, or 9 for the main menu."`

#### Under Node 2 — Fares, Passes & Refunds
- **2.1 Fares** *(front-loads the answer before offering options)*
  > `"A standard single ride is [base fare]; reduced fare is [reduced fare]. Press 1 for the full zone fare chart by text, press 2 for monthly passes, press 9 for the main menu, or 0 for an agent."`
- **2.2 Monthly passes**
  > `"A monthly pass is [pass price] for [pass scope]. Press 1 for a text link to buy or renew. Press 2 to check or cancel an existing pass. Or press 0 for an agent."`
  - *If canceling auto-renewal in-call — commitment sentence (barge-in OFF):* `"This cancels your [pass type] auto-renewal starting [effective date]. You keep access through [end date] and won't be billed again."`
  - *Binary prompt (barge-in ON):* `"Should I confirm this cancellation? Say yes or press 1, or say no or press 2 to keep it."`
- **2.3 Refunds**
  > `"For a refund, press 1 to get the claim form by text, or press 2 to check an existing request. For billing help, press 0."`
  - *Status lookup ask (implicit echo after lookup):* `"Say your confirmation code, or press pound after typing it."`
  - *If submitting a refund in-call — commitment sentence (barge-in OFF):* `"I'm submitting a refund of [refund amount] to the card ending in [last four digits]. Once submitted, it cannot be undone."`
  - *Binary prompt (barge-in ON):* `"Should I submit it? Say yes or press 1, or say no or press 2 to cancel."`
- **2.4 Group bookings**
  > `"Group bookings cover [minimum group size] or more riders. Press 1 for the booking form by text, press 2 to request a group-sales callback, or press 0 for an agent."`

#### Under Node 3 — Accessibility, Lost Items & Complaints
- **3.1 Paratransit accessibility** *(0 routes to the accessibility/paratransit desk, not general support)*
  > `"Paratransit and accessibility. Press 1 to book, confirm, or check a ride. Press 2 for elevator or ramp outages. Press 3 for eligibility info by text. Or press 0 for the paratransit desk."`
- **3.2 Lost items** *(avoids forcing callers to read long item details aloud — accounts for a lost phone inside Node S)*
  > `"For lost items, I can text you the claim form to add details and photos, or connect you with Lost and Found. Press 1 for the text form, or press 0 to speak with someone."`
- **3.3 Complaints**
  > `"I'm sorry you had trouble. Press 1 to leave a brief complaint now, press 2 for the written form by text, or press 0 for Rider Care."`
  - *If leaving a brief complaint (barge-in OFF only if recording notice is legally required):* `"Your message is recorded for review. Please share the date, route, and what happened, then press pound when you're done."`

#### Under Node 4 — Parking & Bike Lockers
- **4.1 Station parking**
  - *Slot ask:* `"Which station's parking do you want to check?"`
  - *Readout (implicit echo):* `"[Station name] parking is [open / near full / full] at [daily rate]. Press 1 for the lot map and permit link by text, press 2 for another station, or press 9 for the main menu."`
- **4.2 Bike lockers**
  - *Slot ask:* `"Which station's bike lockers should I check?"`
  - *Readout (implicit echo):* `"[Station name] has [open / no open] bike lockers. Press 1 for the locker map and rental link by text, press 2 for another station, or press 9 for the main menu."`

---

## 3. Priority Ordering

Intents are ordered top-to-bottom by **time sensitivity, call impact, and rider stakes** (keeping Level 1 short at 4 groups rather than dumping 10+ nouns into one breath):

| Rank | Group / Intent | Why it sits here | Fast-path shortcut |
|---|---|---|---|
| **1** | **Delays & Schedules** (`1.1` live delays, `1.2` detours, `1.3` next trains) | Standing-on-platform, urgent, high-volume commuter queries. Putting live delays before detours and schedules gives immediate disruption answers first. | Active disruption banner at Node 0; direct voice phrases (`"delays"`, `"detours"`, `"next train"`) skip Node 1. |
| **2** | **Fares, Passes & Refunds** (`2.1`–`2.4`) | Core revenue/money intents with frequent repeat callers. Base fares answer immediately without an extra slot prompt; `group bookings` sits last inside Node 2 as lower volume. | Direct voice phrases (`"refund"`, `"monthly pass"`, `"group booking"`) skip Node 2. |
| **3** | **Accessibility, Lost Items & Complaints** (`3.1`–`3.3`) | Higher human stakes than station amenities. `Paratransit` sits first inside Node 3 ahead of lost items and complaints so riders never wait through non-urgent options. | Saying `"paratransit"` or `"accessibility"` at Node 0 jumps straight to `3.1` in **one turn**, and `0` inside `3.1` goes straight to the paratransit specialist desk. |
| **4** | **Parking & Bike Lockers** (`4.1`–`4.2`) | Self-service, lower urgency, well suited to quick availability lookup plus an SMS map link. | Direct voice phrases (`"parking"`, `"bike locker"`) skip Node 4. |

*(Re-check exact ordering against real 90-day call logs and disruption-day spikes before locking menu numbers.)*

---

## 4. Barge-In, DTMF Symmetry & Confirmation Depth

### Barge-In Policy (per turn — never locked call-wide)

| Turn type | Barge-in | Early DTMF behavior | Why |
|---|---|---|---|
| Node 0 greeting, routine disruption alert, Nodes 1–4 sub-menus | **Allow** | Accept immediately | Repeat commuters interrupt as soon as they hear their digit or topic. |
| Informational readouts (`1.1`–`1.3`, `2.1`, `4.1`–`4.2`) & help/recovery prompts | **Allow** | Accept immediately | Callers exit the moment they hear the answer they needed. |
| Mandatory call-recording/privacy notice (`Node 0` prefix, `3.3` record prompt) | **Disable** | **Ignore & discard** | Skipping risks invalid consent or legal non-compliance. |
| Active physical safety hazard alert (`Node 0` safety prefix) | **Disable** | **Ignore & discard** | Skipping creates physical safety risk. |
| Irreversible commitment sentence (`2.2` cancel auto-renewal, `2.3` submit refund) | **Disable** (re-enable on the following yes/no prompt) | **Ignore & discard** (never buffer early `1` as consent) | Caller must hear exact amount/date/last-four stakes before authorizing. |

### DTMF & Voice Symmetry

- **Goal first, key second** on every option (`"Live delays, press 1"`), so callers hear their goal before storing a digit.
- **1-to-1 parity:** Every digit maps to a matching spoken phrase and synonyms (`1` = `"live delays"` / `"delays"`, `2` = `"route detours"` / `"detours"`, etc.), so speech and keypad callers get identical destinations.
- **Global direct-intent grammar:** Any of the 12 intent names spoken at Node 0 (e.g., `"refund"`, `"paratransit"`, `"bike locker"`, `"group booking"`) bypasses the sub-menu straight to that leaf.
- **Universal fixed keys:**
  - `0` / `"agent"`, `"person"`, `"operator"`, `"representative"` → Live agent (`Node A`, or specialist desk from `2.3` / `3.1` / `3.2` / `3.3`).
  - `*` / `"repeat"` → Replay the current node prompt.
  - `9` / `"back"`, `"main menu"` → Return to Node 0 *(one key suffices in a 2-level tree)*.
  - `#` → Reserved exclusively as the input terminator on multi-digit entries (e.g., refund code, phone number, voice complaint end).

### Confirmation Depth

- **None / immediate:** Navigation (`1`–`4`, `9`, `*`).
- **Implicit echo (low-risk lookups):** Live delays, detours, next-train schedules, station parking, bike lockers (fold recognized line/station straight into the answer).
- **Explicit yes/no with key-detail read-back:** Sending an SMS link (external send + privacy), canceling a monthly pass auto-renewal, submitting a refund, or requesting a callback/group booking. Always provide a plain cancel/no option.

---

## 5. Direct Escapes: Live Agent & Text-Link Handoffs

### What Moves to Text/SMS Instead of Speech
Never read raw URLs, dense tables, or multi-step maps aloud. These always route to **Node S**:
- Full timetables & multi-stop schedules (`1.3`)
- Live alert subscriptions (`1.1`) & route detour maps (`1.2`)
- Full zone fare charts (`2.1`) & pass purchase/renewal checkout (`2.2`)
- Refund, lost-item, complaint, and group-booking forms (`2.3`, `3.2`, `3.3`, `2.4`)
- Paratransit eligibility guides (`3.1`)
- Station parking lot maps/permits (`4.1`) & bike locker maps/rentals (`4.2`)

### Node S — Text-Link Handoff (privacy-safe: last 4 digits only)
- *Mobile caller ID detected:*
  > `"I can text you the [schedule / detour map / claim form] at the number you're calling from, ending in [last four digits]. Should I send it? Say yes or press 1. To use a different number, press 2. Or press 0 for an agent."`
- *Landline, blocked caller ID, or caller chose `2` (or lost their phone on `3.2`):*
  > `"Say or type the 10-digit mobile number where I should text the [item name], then press pound. Or press 0 to speak with an agent."`
- *After send confirmation:*
  > `"Sent to the number ending in [last four digits]. Press 9 for the main menu, or press 0 if you still need an agent. Otherwise, goodbye."`

### Node A — Live Agent Escalation
- *Prompt (no invented wait times):*
  > `"Connecting you to [general support / billing / the paratransit desk / Lost and Found / Rider Care]. [Include real-time wait estimate only if live queue data exists; otherwise omit.]"`
  - *If queue wait exceeds threshold:* `"You can keep holding, or press 1 to get a callback at the number ending in [last four digits], or press 2 for the link by text."`
- **Context passed to agent screen:** Originating node, resolved intent, any verified slots (line, station, direction, reference code), SMS link already sent (yes/no), and failure trigger if escalated via recovery ladder—so callers never repeat themselves.

---

## 6. Disambiguation & Three-Step Recovery Ladder

### Disambiguating Similar Stations or Lines
- Rank the **top 2–3 matches** by live context (active alerts, nearest station if available, or rider frequency)—never random alphabetical dumps.
- Distinguish near-homophones by a concrete secondary cue (street suffix, line color/name, or direction):
  > `"Two stations match Main: first, Main Street on [line A]; second, Main Avenue on [line B]. Say first, second, or press 1 or 2."`
- If **more than 3** match, narrow with one short question first (`"Is that a rail station or a bus stop?"`).

### Separate Non-Repeating Recovery Ladders
*Track errors across both counters; escalate to `Node A` after **3 consecutive** failures or **4 total** failed turns without progress. Carry verified slots forward on every retry.*

| Step | No-Input (silence / timeout) | No-Match (unrecognized speech) |
|---|---|---|
| **Step 1 — Soft re-prompt** | `"Still there? Delays and schedules, press 1; fares, passes, and refunds, press 2; accessibility, lost items, and complaints, press 3; or parking and bike lockers, press 4."` | `"Sorry, I missed that. Say delays, fares, accessibility, parking, or press 0 for an agent."` |
| **Step 2 — Narrowed guidance + 2 examples** | `"Take your time. You can say something like 'next train' or 'monthly pass'—or press 1 through 4, or 0 for an agent."` | `"Let's keep it simple. Say 'live delays' or 'lost item,' use keys 1 through 4, or press 0 for an agent."` |
| **Step 3 — Safe exit (no hard hang-up)** | `"I'm not hearing a response, so I'm connecting you to an agent now with what we have so far."` *(After extended true silence on unreachable lines only, announce the callback/text option before ending.)* | `"I'm still having trouble catching that. I'll connect you to an agent now—or press 1 to get a menu link by text instead."` |

---

*Note: Live TTS/audio testing was not run; validate prompt pacing, `[placeholder]` values, and any future SSML pronunciation/date/number formatting on the target telephony processor, and re-verify priority order against real call logs.*
