# Overnight Spoken Directions Research Plan

## One-Page Plan

- **Decision and who acts:** Decide whether to keep, revise, conditionally silence, or default off spoken turn-by-turn directions for overnight plow shifts—and which specific problem, if any, needs fixing. Decision-maker: `[boss / product lead name to confirm]`.
- **Assumption and cost of guessing wrong:** Daytime supervisors assume the voice is "just annoying." Building on that guess risks spending `[engineering/rollout effort to confirm]` fixing tone or removing audio while missing a dispatch-radio conflict, routing mismatch, hardware issue, or a feature newer drivers rely on.
- **Evidence already in hand (pull before interviewing):**
  - Usage logs indicate many overnight drivers turn off spoken directions in the first hour. Exact counts (`n of N`), shift comparison (day vs. overnight), exact minute muted, re-enable rate, route type, truck/cab unit, and app version: `[to pull]`.
  - Daytime supervisors say the voice is "just annoying" (secondhand report from a different shift and role—treat as a lead, not evidence).
  - Support tickets, dispatch notes, radio complaints, and past field reports: `[to pull]`.
- **Research question:** Produce a ranked list of verified reasons overnight drivers turn off spoken directions during the first hour, contrasted against overnight drivers who leave them on, with the cab/route conditions tied to each reason—so the team can decide what (if anything) to change.
- **Hypotheses to test (unverified, not findings):**
  - Competes with two-way dispatch/radio audio.
  - Cab noise, speaker placement, or Bluetooth issues make prompts garbled or startling in the dark.
  - Turn-by-turn directions mismatch plow routing (loops, passes, dead-ends, cul-de-sacs), making prompts noisy or wrong.
  - Veteran drivers already know their routes by memory.
  - Prompt timing, frequency, or verbosity interrupts concentration or plow controls.
  - Fatigue, glare, or distraction to a second cab occupant `[confirm 1- vs. 2-person cabs]`.
  - Accidental tap, or muting audio to stop unrelated alerts.
  - Specific truck, OS, or app-version bug concentrated in overnight units.
- **Method and smallest version:**
  1. **Log & record check first (what, where, when):** Segment usage logs and tickets to see if muting clusters by shift, experience/driver ID (anonymized), route, truck model, firmware, or time-in-shift, and whether drivers leave it off or turn it back on.
  2. **1:1 story interviews (core—why):** Rough starting target of **5–8 overnight drivers who turn spoken directions off** plus **2–3 overnight drivers who leave them on** (contrast group), held parked/off-route at the depot or shift boundary (~30 min target `[adjust to shift rules]`). Stop when new sessions stop changing conclusions; add a few if they still do.
  3. **Optional silent cab ride-alongs:** **2–3 overnight shifts** as a silent observer only (zero questions while moving), pending city safety and union approval, to observe radio chatter, lighting, noise, mount placement, and plow workload directly.
  4. **Methods excluded for now:** No focus groups (group/supervisor pressure hides real behavior) and no broad survey yet (polling opinions before themes are known produces guesses). Run a short overnight-fleet survey only *after* interviews if you need to size a confirmed cause.
- **Who, by behavior:** Drivers who personally drove an overnight plow/salting route in the past 30 days, mixing experienced regulars and newer/storm-call drivers across the route types and cab setups prominent in the logs `[to confirm]`. **Left out (note beside every finding):** daytime-only drivers, supervisors/dispatchers (already consulted as stakeholders), and drivers who decline participation.
- **Recruiting / screener:** Generic invite ("a short paid chat about overnight plow routes and cab tools"—do not name the app or mention spoken directions). If privacy and labor rules allow, sample off vs. on cohorts directly from logs without exposing identities to supervisors; otherwise use the 4-item screener below. Non-fits still receive the promised paid time/incentive; set their data aside.
- **Roles (tasks, not headcount; one person may hold multiple):**
  - *Log owner* `[to assign]`: pulls segmented usage logs and support/dispatch records.
  - *Recruiting & access coordinator* `[to assign]`: clears city safety/union rules and schedules around overnight shift start/end.
  - *Facilitator* `[to assign; ideally not the route-app designer]`: runs 1:1s, gets consent, sticks to neutral prompts. If the designer must facilitate, disclose it up front and stay strictly scripted.
  - *Note-taker / silent observer* (optional, out of sight): captures raw quotes/events; never speaks in the session.
  - *Data custodian* `[to assign]`: codes participants (`P1`, `P2`…), strips route/driver identifiers before sharing, and stores files in `[shared location to confirm]`.
- **Schedule (relative to Friday approval; adjust to snow events):**
  - *Before Friday:* Share this plan; boss confirms decision owner, access, and budget/shift-time approval `[to confirm]`.
  - *Working days 1–3 post-approval:* Pull logs and tickets; clear safety/union/supervisor sign-off; finalize invite and consent script.
  - *Working days 4–10 post-approval:* Run initial parked 1:1s (+ silent ride-alongs if approved); log raw notes separately from interpretations the same day.
  - *Working days 11–13 post-approval:* Check theme saturation (schedule 2–3 extra sessions if still shifting); deliver synthesis (`observation → pattern → insight → decision`, counts as `n of N`, no solutions inside findings).
- **Fallback (agreed before start):** If overnight recruiting or labor sign-off slips past Day 5 post-approval: (a) push the readout by one week to catch the next storm/rotation window, (b) start with 4–5 audio-off and 1–2 audio-on drivers now and add the remainder in a second wave, or (c) drop ride-alongs and run parked shift-change sessions only.
- **Result that would change the design:**

| Verified main pattern (`n of N`, source-backed) | Direction to act on |
|---|---|
| Radio/dispatch audio collisions | Change audio priority/ducking or dispatch-aware silencing—not the voice itself |
| Route/maneuver instructions wrong or mistimed for plowing | Fix plow-routing logic and prompt timing before changing audio style |
| Veteran drivers know routes; newer drivers rely on prompts | Revisit shift/experience defaults or fast toggle rather than removing prompts |
| Garbled audio from cab noise, speaker, or Bluetooth | Investigate hardware path, volume floor, or non-audio cues |
| Voice tone, verbosity, or fatigue drives shut-offs | Prototype a terser/quieter prompt mode and test with 3–5 *new* overnight drivers |
| Accidental muting or conflated with other alerts | Separate alert controls and clarify labels/placement |
| Concentrated in a subset of trucks, routes, or versions | Fix that targeted bug/config before changing the fleet-wide experience |
| Mixed causes or weak counts across sessions | Do not redesign yet; run 2–3 targeted follow-ups or a single-topic fleet sizing survey |

- **Reporting & bias counters:** Report every count as `n of N` with source and bias beside it (never percentages or "significant" at this sample size); mark single-source remarks as leads. Counters: (1) *Who you asked*—recruit beyond easy daytime volunteers and list who is missing; (2) *How you asked*—have someone outside the project review prompts so "annoying" and our hypothesis stay out; (3) *Who is in the room*—no supervisors, no visible observers, anonymous codes, depot/cab context where safe; (4) *How you read it*—the decision table above is locked before sessions begin.
- **Limits:** Small qualitative samples find *why*, not fleet-wide rates, and reflect only the sampled depot/routes/shifts. City snowplow fleets are specialist, safety-critical, and often unionized workplaces—loop in a trained researcher or human-factors specialist if internal capacity is thin, and confirm labor/recording rules first.

---

## Stakeholder Alignment (brief 1:1 checks before Day 4)

| Role | What they need | What they can block | Open tension / watch-out |
|---|---|---|---|
| Boss / product lead `[name]` | Clear evidence on what to change (or leave alone) | Budget, roadmap, launch call | Expecting a quick voice tweak vs. a deeper routing/hardware fix |
| Daytime supervisors | Predictable routes, fewer complaints, feeling heard | Intro access to overnight shifts | Anchored on "just annoying"; keep informed, exclude from sessions |
| Overnight shift leads / dispatch | Smooth shift handoffs, no storm disruption | Scheduling, cab/ride-along access | Radio chatter may be central; interview separately from drivers |
| Union / safety / legal `[if applicable]` | Driver safety, privacy, no performance surveillance | Session approval, recording, ride-alongs | Must verify anonymity and paid time before recruiting |
| Fleet IT / hardware support | Actionable bug/unit data | Log pulls, truck/device specs | May already know about bad speakers, mounts, or firmware |

---

## Consent, Anonymity & Safety Rules

- **Plain-language intro:** Purpose of the chat (improving overnight route tools), the tool is being checked—not driver performance—no wrong answers, skip any question or stop anytime.
- **Recording & observers:** Ask explicit permission *before* recording. State who will see notes, how long files are kept `[retention period to confirm]`, and whether anyone else is watching/listening.
- **Anonymity wall:** Code every driver (`P1`, `P2`…); keep names, badge numbers, and uniquely identifying route/shift details out of shared reports so supervisors cannot attribute quotes.
- **Hard vehicle-safety rule:** Never interview or ask questions while a driver is driving or plowing. End or pause immediately if dispatch calls, conditions turn unsafe, or the driver is fatigued or distressed. Ride-alongs are strictly silent observation.
- **File hygiene:** Log raw notes separately from interpretation the same day; save consistently (`snowplow-audio-P01-YYYY-MM-DD`) in `[shared location to confirm]`.

---

## Attachment A: 4-Item Behavioral Screener *(only if not sampling from logs)*

*Invite frame: "Paid 30-minute conversation about overnight plow shifts and cab tools." Do not name the app or mention spoken directions.*

1. **Recent work (30 days, select all that apply):** Daytime plow/salting route · Overnight plow/salting route · Yard/vehicle prep · Dispatch/supervisor desk · Training/ride-along · Equipment repair · None of these. *(Target: Overnight plow/salting route.)*
2. **Last overnight shift, first hour (select all that apply):** Cab heater/defroster · Salt spreader rate · Two-way radio volume · Screen brightness · Spoken route prompts · Plow blade angle · Mirror controls · Windshield wipers · None of these. *(Routes to contrast groups without flagging the sole topic.)*
3. **Open check:** "In a sentence or two, tell me about the last unexpected issue you dealt with on a winter route." *(Checks ability to recount concrete events.)*
4. **Exclusions:** "Have you worked as a shift supervisor or dispatch manager, or joined a city software feedback session recently?" *(Exclude supervisors/dispatch/design/research staff and recent study participants.)*
5. **Quota tracker (not a gate):** Years driving overnight plow routes, plus primary truck/route type `[to map to log clusters]`, to balance veteran vs. newer drivers.

---

## Attachment B: 1:1 Interview Guide (~30 min, parked/off-duty)

*Team goal (do not read aloud): Understand what happened in the first hour of the driver's last overnight shift and what drove leaving spoken directions on or turning them off.*

- **Intro & consent (3 min):** Plain-language purpose, anonymity from supervisors, right to skip/stop, permission to record, who sees notes.
- **Warm-up facts (3 min):** How long driving overnight routes; solo or two-person cab; typical route type on last shift.
- **Story prompts (checklist, not a script—use the driver's own words):**
  1. "Walk me through the last overnight shift you drove, from climbing into the cab through the first hour out on the route."
  2. "What was making sound or competing for your attention in the cab during that first hour?"
  3. "Walk me through anything you changed or adjusted on the cab controls or screen once you started moving."
  4. *(Only if they mention turning audio/prompts off or adjusting sound):* "Take me back to that exact moment—what was happening right then? What did you do next? Did it stay that way for the rest of the shift?"
  5. "Tell me about the last time the route instructions did not match what you actually needed to plow."
  6. "Once you were set up for the shift, how did you keep track of where to go next?"
  7. *(Only near the end if spoken directions never came up):* "On that last shift, were spoken directions on or off for you? Walk me through what happened with them."
- **Neutral probes:** "Say more about that." · "What happened next?" · "How did you handle that?" · *(Pause—wait through silence; do not defend or explain the app.)*
- **Close (2 min):** "Is there anything about running overnight routes I should have asked?" · "Would it be okay to follow up briefly if a quick clarifying question comes up?"

---

*Assumptions:* Assumes no prior overnight driver interviews exist, usage logs can be pulled with anonymized driver/cab fields, and this targets a single city fleet before deciding whether to involve a specialist researcher.
*What a human must do:* Pull the logs and tickets, obtain city safety/union/supervisor sign-off and shift time approval, recruit and compensate drivers, run and consent the sessions, and store coded notes securely.
