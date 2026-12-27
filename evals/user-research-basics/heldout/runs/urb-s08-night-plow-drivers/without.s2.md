Here is a ready-to-send research plan you can drop into a doc or email for your boss. *(Note: Friday is Jan 1, 2027 — if your office is closed for New Year's Day, you may want to send it Thursday, Dec 31.)*

---

# Research Plan: Overnight Snowplow Spoken Directions Mute Investigation

## Summary & Goal
Usage logs show that many overnight snowplow drivers turn off spoken turn-by-turn directions within the first hour of their shift. So far, our only explanation comes from daytime supervisors, who believe the voice is "just annoying." Because daytime supervisors aren't operating plows overnight in active cab conditions, we should treat that as **one hypothesis among several**, not a conclusion.

**Goal:** Determine *why* overnight drivers mute spoken directions during the first hour, identify who needs audio vs. who doesn't, and decide what (if anything) to change in the app, routing, audio settings, or hardware setup—without compromising in-cab safety or radio communication.

**What we are *not* assuming:** That drivers *should* leave spoken directions on. If muting is a rational response to radio traffic or memorized routes, the right fix may be smarter defaults, quieter cues, or fixing route instructions—not making drivers keep the voice on.

---

## Core Research Questions
1. **When** in the first hour does the mute happen (e.g., minute 0–2 in the yard before rolling out, vs. 15–60 minutes into an active route), and do drivers ever turn it back on?
2. **Who** mutes vs. keeps audio on (overnight vs. daytime, veteran route owners vs. newer/relief drivers, arterial vs. residential routes, specific truck/tablet setups)?
3. **What** is actually triggering the mute (cab noise/radio competition, bad or irrelevant plow instructions, timing/chatter, voice quality/volume spikes, hardware/Bluetooth bugs, or pre-shift habit)?
4. **How** do drivers navigate once audio is off, and are they compensating safely or incurring extra glance load/missed turns?
5. **What** change(s) would genuinely help drivers—and how should we validate those changes safely before a full rollout?

---

## Hypotheses to Test (Not Assume)
| Hypothesis | What it would look like in logs / field |
|---|---|
| **1. Pre-shift habit / known routes** | Muted within 0–5 min at the yard before moving; veterans mute more than floaters; app doesn't persist driver preferences across shifts. |
| **2. Radio & cab-noise competition** | Muted when dispatch/foreman chatter spikes or hydraulics/blowers get loud; drivers cite missing radio calls or cognitive overload. |
| **3. Plow-unfriendly or inaccurate routing** | Muted right after route deviations, rerouting bursts, cul-de-sacs, dead-ends, or impossible wing-plow turns. |
| **4. Timing, cadence, or verbosity** | Muted after entering dense residential grids with back-to-back prompts, or late/repetitive prompts at slow plowing speeds (5–15 mph). |
| **5. Voice quality / night fatigue *(supervisor theory)*** | Muted steadily across routes regardless of radio or road errors; specific TTS mispronunciations, harsh tone, or jarring volume spikes at night. |
| **6. Hardware / audio-routing friction** | Clustered by truck model, tablet mount, Bluetooth/aux setup, or OS version; volume drops/resets precede mute; app hijacks cab audio. |
| **7. Crew norms / shared cab state** | Drivers copy peers, follow a union/garage habit, or inherit a previous shift's misconfigured volume setting. |

---

## Research Approach (3 Phases)

### Phase 1: Log Slicing & Fast Groundwork *(Week 1, no field disruption)*
Before going into cabs, analyze existing telemetry to tighten our questions and pick the right sample:
- **Mute timing curve:** Break the first hour into buckets (`0–2 min`, `3–10 min`, `11–30 min`, `31–60 min`) and separate parked/yard mutes from moving mutes.
- **Re-enable rate:** Check if drivers turn voice back on later (e.g., unfamiliar segments, highway transit, cleanup).
- **Context splits:** Compare overnight vs. daytime, storm vs. dry/pre-treat shifts, route type (arterial vs. residential/cul-de-sac), tenure/relief drivers, truck/tablet hardware, and app version.
- **Events right before mute:** Volume-down presses, reroutes, missed turns, route deviations, screen dimming, or app switching.
- **Contrast group:** Pull data on drivers who *keep* audio on past hour 1 so we don't only talk to muters.

**Output:** A 1-page data brief that rules out obvious hardware/bug clusters and guides who we recruit.

---

### Phase 2: Overnight Field Research & Interviews *(Weeks 2–3)*
A daytime interview won't recreate an overnight cab. This phase pairs quiet in-cab observation with short paid interviews:

1. **Overnight Ride-Alongs (6–8 sessions)**
   - **Window:** Cover the **first 60–90 minutes of the shift** (pre-trip in the yard through roll-out and the first active route segment), since that is when muting happens.
   - **Mix:** Prioritize ~4–6 frequent muters (split between instant yard-muters and mid-route muters) and ~2 drivers who leave audio on; cover both arterial and residential routes, plus at least one newer/relief driver.
   - **What to observe silently:** Tablet placement and screen glare, speaker/Bluetooth setup, cab noise level, dispatch radio interruptions, moment and trigger event of muting (or volume changes), mirror/lever workload, and backup navigation cues (landmarks, paper route sheets, dispatch calls).
   - **Safety rule:** Strict observational posture while the plow is moving. No asking drivers to tap the app, explain their thinking, or hold complex conversations during traffic, turns, backing, whiteouts, or active radio calls. Save questions for parked breaks, yard time, or post-shift.

2. **Short Paid Semi-Structured Interviews (10–14 drivers + 2–3 supervisors/dispatchers)**
   - **Format:** 15–20 minutes, on the clock (shift start/end or scheduled break), including some drivers we couldn't ride with across different yards/districts.
   - **Sample:**
     - Overnight frequent muters (both early/yard and mid-route)
     - Overnight non-muters or toggle-back users
     - Relief/newer drivers unfamiliar with beats
     - 2–3 daytime drivers (to explain the shift difference)
     - 2–3 supervisors/foremen/dispatchers (**include overnight leadership**, not only daytime) to understand where the "annoying voice" narrative came from and whether radio/dispatch habits contribute.

3. **Optional Phase 2b: Parked In-App Micro-Pulse**
   - Only launch **after** initial interviews reveal the real top reasons (so we don't bias choices), and only if engineering and fleet policy approve it.
   - **Safety guardrail:** Only ever show while parked / `speed = 0` or on the end-of-shift summary screen—never while driving. One tap, optional, skippable: *"You muted voice directions this shift—what was the main reason?"* (5–6 options from qualitative findings + "Other" + "Skip").

---

### Phase 3: Solution Check & Small Pilot *(Weeks 3–5, weather-permitting)*
Translate findings into 1–3 targeted changes (see Decision Framework below) and test them before city-wide rollout:
1. **Parked cab & audio-playback check (half-day):** Test proposed audio cues, chimes, or UI adjustments inside a real truck cab with simulated radio chatter, blower, and hydraulic noise—while stationary.
2. **Small overnight pilot (2–3 storm events or ~2 weeks):** Test on a small opt-in cohort of volunteer rigs (mixed tenure/routes). Measure both driver feedback and telemetry before changing defaults fleet-wide.

---

## Recruiting, Trust & Logistics
- **Recruit directly on overnight shift**, not through daytime supervisors alone (prevents getting only agreeable or senior daytime-adjacent drivers). Coordinate via overnight foremen and, if applicable, union stewards.
- **Explicit non-punitive framing:** Tell drivers clearly upfront—and in writing if helpful—that logs and interviews are solely to improve the app, not to monitor, score, or discipline individuals. No names or identifying cab details go to management.
- **Recording & privacy:** Default to handwritten/timestamped notes during ride-alongs. Ask explicit consent before recording audio or taking photos, and do not capture dispatch traffic with personal info, license plates, or bystanders.
- **Safety & municipal clearance:** Confirm fleet ride-along waivers, required PPE (hi-vis vest, winter boots, cold-weather gear), radio etiquette, and paid-time/union approval before scheduling overnight sessions.
- **Fallback if there's no snow:** Don't stall the project waiting for a blizzard. Run Phase 1 logs, yard pre-trip observations, dry-run/pre-treatment ride-alongs, and interviews on schedule; hold 2–4 "on-call" storm ride-along slots ready for the next active weather event.

---

## Core Interview Guide (Non-Leading)
*Avoid leading questions like "Is the voice annoying?" or "Would a calmer voice help?" Anchor on a specific recent shift instead.*

1. **Last shift walkthrough:** "Walk me through your last overnight shift from starting the truck to finishing your first loop. When did you touch the app—and if you muted voice directions, what was happening right before?"
2. **Audio environment:** "In that first hour, what are you listening to or paying attention to? Has the app ever gotten in the way of hearing something important?"
3. **Trust & accuracy:** "Think about the last time the app gave you a turn or timing cue that felt off for plowing. What happened, and what did you do?"
4. **Navigation backup:** "With voice off, how do you know where to turn next? Is there anything harder or easier when it's off?"
5. **Other drivers / shifts:** "Do you leave settings the way the last shift left them, or change them every night? When would you actually *want* spoken directions—if ever?"
6. **Hardware check:** "Where does the sound come out in your rig, and is the volume predictable when you start up?"
7. **For non-muters:** "What makes the voice useful enough to leave on? Are there moments you turn it down or wish it behaved differently?"

---

## Decision Framework: Mapping Findings to Changes
Rather than assuming one fix, the findings point directly to the right action:

| Primary Root Cause Found | Action to Take |
|---|---|
| **Habit / memorized routes** (instant yard mute) | Persist per-driver audio preference across shifts; default quietly for repeat beat owners; improve glanceable map/progress cues. |
| **Radio / cab noise competition** | Add brief non-speech alerts/chimes, radio/priority ducking (if hardware supports), or clear visual-first mode; stop competing with dispatch. |
| **Plow-unfriendly / wrong routing** | Fix route logic, pass ordering, and turn suppression for plow maneuvers. Changing voice tone won't solve bad directions. |
| **Timing / verbosity / repetition** | Add concise mode (major turns, missed segments, or unfamiliar streets only); adjust prompt distances to slow plow speeds. |
| **Voice quality / volume / night fatigue** | Fix local street pronunciation, smooth volume spikes/startup level, add night-friendly tone or selectable voice vs. chime. |
| **Hardware / Bluetooth / audio bug** | Engineering fix to stop hijacking cab audio, separate volume channel, and remember last-used output/level. |
| **Split by experience** (veterans vs. floaters) | Offer persistent role-based modes (`Full` / `Minimal` / `Off`) tied to driver login or route familiarity. |

### How We Will Measure Success (After a Change)
Do **not** treat "lower mute rate" alone as success—forcing drivers to leave unhelpful audio on is worse than muting. Track:
- Missed turns, reroute spikes, and manual taps while moving (should drop or hold steady, never rise).
- Unplanned mutes mid-route vs. intentional, persisted profile choice.
- Driver-reported clarity, fatigue, and zero interference with dispatch radio calls.
- Toggle-back behavior and qualitative sentiment from the pilot crew.

---

## Timeline & Deliverables
| Phase | Timing | Deliverable |
|---|---|---|
| **Approval & alignment** | Next week | Sign-off on plan, safety/ride-along clearance, log access, overnight contact |
| **Phase 1: Log analysis** | Week 1 | 1-page segmentation brief + finalized recruiting quotas |
| **Phase 2: Field & interviews** | Weeks 2–3 *(hold storm slots as needed)* | Synthesis memo: ranked root causes with evidence, driver segments, and recommended change(s) |
| **Phase 3: Concept check & pilot** | Weeks 3–5 *(storm-dependent)* | Readout of parked cab test + pilot metrics → ship / iterate / close decision |

---

## Key Risks & Mitigations
- **No storm during field window:** Run dry-run/pre-treatment shifts and interviews immediately; keep 2–4 flexible storm-response ride-along slots open.
- **Drivers distrust telemetry / fear discipline:** Union/steward briefing beforehand, anonymous quotes, explicit non-punitive framing.
- **Daytime bias skews recruiting:** Recruit directly at overnight roll calls; include non-muters and floaters.
- **Safety / distraction in cabs:** Silent observation while moving; parked-only debriefs and micro-pulse prompts.
- **Fixing the wrong thing ("make the voice nicer"):** Require evidence across logs + field observation before committing engineering to TTS/voice redesign.

---

## Assumptions & Decisions Needed From You
To kick off Week 1, I need confirmation on:
1. **Log access & schema:** Can eng/analytics confirm we log mute timestamps, truck/hardware ID, shift, route type, and re-enable events (plus anonymized driver/beat IDs)?
2. **Overnight access & safety:** Who owns fleet ride-along waivers/PPE sign-off, and who is our overnight foreman / union steward point of contact?
3. **Paid interview time:** Are we cleared to run 15–20 minute interviews on the clock (shift overlap or break)?
4. **Scope & engineering appetite:** Are we open to routing/default-setting/hardware fixes—not just voice changes—if the evidence points there?
5. **Target decision date:** When do you want the Phase 2 readout so any fix fits the rest of this winter season (or next season's roadmap)?

---

If you want to tailor this before sending—for instance, tightening it into a 1-page executive memo, or adding specific truck/log fields your team actually collects—let me know what constraints or details you already have.
