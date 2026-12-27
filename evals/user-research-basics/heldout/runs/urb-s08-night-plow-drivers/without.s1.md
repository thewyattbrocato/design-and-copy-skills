# Research Plan: Why Overnight Snowplow Drivers Mute Spoken Directions

**Goal:** Find out why overnight drivers turn off spoken turn-by-turn directions during the first hour of their shift—and choose the right product, audio, or routing fix instead of guessing.  
**Why what we have isn't enough:** Daytime supervisors aren't in the cab overnight. "Just annoying" is a reasonable hypothesis, not a finding. If the real cause is dispatch-radio interference, bad U-turn prompts during plowing loops, cab noise/volume, or driver habit, swapping the voice won't fix it—and could waste a release cycle or make night driving less safe.  
**Approach:** Start with sharper log and context checks before taking drivers' time, then combine brief, paid overnight driver interviews, dispatcher check-ins, and cab observations (with dry-weather/parked fallbacks if storm ride-alongs are restricted).  
**Estimated timeline:** 3–4 weeks from kickoff (with an initial log + dispatcher read after Week 1; exact field timing depends on storm weather and depot approvals).

---

## 1. Key Questions & Decisions This Supports

This plan is built to answer two questions:
1. **What actually triggers the mute**—and why does it cluster on the overnight shift within the first hour?
2. **What should we change** (and test with a small pilot) before shipping anything citywide?

Depending on what we learn, the decision may be to fix **audio/radio interaction**, **routing/prompt timing**, **nighttime volume/hardware setup**, **defaults by driver experience**, **voice phrasing**, or **a combination**—not necessarily the voice itself.

---

## 2. Competing Hypotheses to Test

We should test daytime supervisors' theory fairly alongside other plausible cab realities:

| Hypothesis | Why it fits "overnight + first hour" | What we'd look for / ask | If true, likely change |
|---|---|---|---|
| **Voice / phrasing really is annoying** *(supervisors' hypothesis)* | Irritation builds fast once prompts start; repetitive phrasing grates more in a quiet night cab. | Specific complaints about tone, speed, verbosity, or street-name pronunciation; muted even when routes are accurate and quiet. | Improve TTS voice/cadence, shorten prompts, fix street-name pronunciations. |
| **Audio collision with radio / dispatch** | First-hour roll call, weather briefings, or hazard calls on two-way radio collide with app audio. | Mutes cluster around dispatch peaks; drivers say they can't hear dispatch (or prompts bleed over their mic). | Auto-duck/pause voice during radio activity, route to separate speaker/ear, or add one-tap mute. |
| **Volume, speaker, or cab-rig mismatch** | Cold start, dark cab, engine/plow noise, or tablet Bluetooth/AUX pairing causes jarring or garbled volume. | Mutes correlate with specific truck models, mounts, or Bluetooth rigs; drivers report sudden loud prompts or unadjustable volume. | Independent app volume, night volume ceiling, clearer audio-output defaults, glove-friendly mute/volume controls. |
| **Plow-pattern / recalculation spam** | Snowplows don't drive point-to-point—they loop cul-de-sacs, back up, salt-reload, and make multi-pass runs. | Mutes fire right after "recalculating," U-turn prompts, reversing, or repeated cues within 30–60 seconds; inaccurate or impossible turn advice. | Plow-aware routing/suppression (silence loops, reverses, off-route nagging; switch to zone/pass cues). |
| **Route familiarity / low value for veterans** | Experienced overnight drivers know their districts cold; spoken cues feel like noise unless a route is unfamiliar. | Veterans mute immediately (even at minute 0–2); newer/relief/float drivers keep it on or mute later. | Role/familiarity presets ("off," "hazards/turns only," "full guidance"); opt-in default for familiar routes. |
| **First-hour workflow or learned habit** | Trainers or peers tell drivers to mute during pre-trip, yard departure, or right after shift briefing. | Mute happens in the yard or exact same minute every shift; onboarding docs or peer habits recommend turning it off. | Revisit onboarding guidance, default-off with easy opt-in, or delay voice start until leaving the yard. |
| **Fatigue, sensory overload, or cab mates** | Overnight hours amplify startle/headaches in dark cabs, or bother a second rider in paired cabs. | Mutes correlate with late-shift/overnight fatigue, low-stimulation preference, or two-person rigs (if used). | Softer pre-alert tone, minimal-mode voice, cab-configuration setting. |

---

## 3. Research Plan (4 Phases)

### Phase 1: Log, Hardware & Context Audit *(No driver disruption)*
Before asking drivers for time, narrow the problem using what already exists:
- **Re-cut the usage logs:**
  - **Timing inside hour 1:** Separate **minute 0–2** mutes (habit/pre-trip) from **minute 10–60** mutes (likely triggered by a route, audio, or radio event).
  - **Shift comparison:** Compare overnight vs. daytime vs. swing/weekend shifts—do daytime drivers leave it on, or just mute later/less visibly?
  - **Re-enable behavior:** Do drivers *ever* turn voice back on (whiteouts, unfamiliar relief routes, return-to-yard trips, late shift)?
  - **Correlates:** Break down by truck/tablet/mount model, audio output type (speaker/AUX/Bluetooth), district/route type (arterials vs. residential cul-de-sacs), and—where permitted and anonymized—driver tenure/float status. Check whether mute taps cluster right after "recalculating," consecutive prompts, yard exit, or low-speed/reverse maneuvers.
- **Check surrounding context:** Review existing support tickets, prior feedback, onboarding/training checklists (is someone telling new drivers to mute it?), cab audio hardware specs, and any city/union safety policy requiring audio navigation.
- **1–2 overnight dispatcher check-ins (20–30 min each):** Dispatchers hear cab audio over driver mics and know exactly when first-hour radio traffic peaks.

*Output:* A tighter shortlist of hypotheses and the specific driver cohorts to sample.

---

### Phase 2: Low-Friction Depot Pulse *(Optional broad signal)*
To avoid hearing only from the loudest volunteers or one shift crew, run a **3-question, 60-second** check at overnight shift start/end in the depot breakroom (paper card with optional QR—no app popup while driving, **no supervisor standing nearby**):
1. *When you turn off spoken directions, what's usually happening right before?* (multiple choice based on Phase 1 + "other")
2. *Do you ever turn it back on during a shift? When?*
3. *What else is usually playing or on in the cab during the first hour?* (radio/dispatch, music/podcasts, cab partner, nothing)

*Gate:* Confirm with union/ops that a breakroom card or 1-minute shift-huddle prompt is allowed on paid time without creating annoyance. If not, skip straight to Phases 3–4.

---

### Phase 3: Overnight Cab Observation *(See the real trigger)*
Target **6–8 overnight sessions** across varied rigs, routes, and behaviors (see Section 4). The researcher observes quietly during driving and notes exact timestamps of:
- Pre-trip/yard start, audio setup, and radio checks
- Lighting/glare, cab noise, gloves, and tablet reach
- Radio interruptions, plow passes, cul-de-sac loops, reversing, and recalculations
- The exact moment a driver reaches to mute (or says they would have), and any glance-away behavior after muting

**Safety & Weather Fallbacks** *(in case insurance, liability, or union rules block ride-alongs during active storms, or no snow falls in the window):*
- **Option A (preferred if active storm ride-alongs are barred):** Clear-weather overnight dry-run ride-along on a real route.
- **Option B (if no passengers are allowed at all):** **Stationary in-cab walkthrough** in the yard—sit in the actual truck with engine, wipers/beacons, and radio on, replay a sample route with prompts, and walk through the first hour step by step.

*(Avoid recording cab video/audio unless already standard, explicitly consented, and cleared with the union.)*

---

### Phase 4: Short, Paid Driver Interviews *(15–20 min each)*
Target **10–12 drivers** (can overlap with observed drivers), scheduled **on paid shift time** right before shift start, during a parked depot/salt reload break, or on a dry standby night—**never** daytime Zoom calls that interrupt sleep.

**Core prompts (concrete, recent-shift focus):**
- *"Walk me through your last overnight shift from pulling out of the yard to your first reload—when did you touch the app or turn the voice off?"*
- *"What was going on in the cab right before you muted it?"* (Ask about radio, traffic, route accuracy, visibility, gloves.)
- *"Have you ever kept it on—or turned it back on mid-shift? What was different about that night?"*
- *"If a brand-new driver took your truck tonight, what would you tell them to set up on the app before leaving?"*
- *(Only near the end, if unprompted)* *"How do the voice, volume, and wording themselves feel?"*
- *(If stationary near the truck)* *"Show me how you adjust volume or mute it with your gloves on."*

**What NOT to ask:**
- Don't open with *"Supervisors told us the voice is annoying—do you agree?"* (anchors the answer).
- Don't cite an individual driver's usage log (*"We saw you muted at 11:14 PM"*—feels like surveillance).
- Don't pitch solutions early (*"Would a friendlier voice help?"*—invites polite yeses instead of root causes).

---

## 4. Sampling & Recruiting (Who We Need)

Because we're looking for **causes and failure modes** (not citywide percentages), sample purposively across contrast groups rather than convenience picks:

| Segment | Target | Why we need them |
|---|---|---|
| **Overnight immediate muters** (min 0–2) | 3–4 | Separates pre-trip habit/policy/setup annoyance from mid-route bugs. |
| **Overnight mid-hour muters** (min 10–60) | 4–5 | Highest likelihood of catching a concrete trigger (radio, loop, recalculation). |
| **Overnight "keepers"** (rarely/never mute) | 2–3 | Critical contrast: what's different about their truck, route, tenure, or workflow? |
| **New, relief, or float drivers** | 2–3 (can overlap) | Tests whether voice is actually valuable when a driver doesn't know the route. |
| **Daytime drivers** (sanity check) | 2 | Confirms whether this is truly overnight-specific or also happening quietly during the day. |
| **Overnight dispatchers** | 1–2 | Captures first-hour radio volume and whether prompts bleed over cab mics. |

*(Total qualitative interviews: ~12–14 people including dispatchers, plus 6–8 observation/walkthrough sessions overlapping where possible. Adjust counts if Phase 1 logs show a single sharp cohort.)*

**Avoiding bias:** Do **not** ask daytime supervisors to hand-pick "cooperative" drivers. Recruit via union steward / shift-lead notice or voluntary sign-up sheet at the overnight depot, using anonymized segments to make sure we aren't only talking to veterans or one garage.

---

## 5. Ethics, Trust, Safety & Access Rules

Municipal drivers often view cab telemetry cautiously—getting trust right determines whether we get honest answers:
- **Explicit non-punitive framing:** *"We're trying to stop the app from getting in your way overnight. This is not a compliance audit, and we won't share individual answers or usage logs with supervisors."*
- **Aggregate, anonymous reporting:** Never attribute quotes or log behavior to named drivers; omit truck IDs if they could identify someone.
- **Early union / ops alignment:** Bring the fleet manager and union representative in *before* posting flyers or pulling individual-level logs.
- **Zero driving distraction:** Never ask drivers to answer questions, tap screens, or record voice memos while moving or plowing. All interaction happens parked or off-road.
- **Respect sleep and pay:** Run interviews during paid shift windows or dry standby; if off-shift participation is needed, confirm compensated time under city/union rules.

---

## 6. Timeline & Weather Contingency

*(Assumes kickoff right after Friday approval; shift dates if holiday schedules or storm emergencies intervene.)*

| Window | Workstream | Dry-weather vs. Storm? | Deliverable |
|---|---|---|---|
| **Week 1** | Approvals (union/ops/ride-along policy), Phase 1 log & ticket/onboarding audit, hardware check, 1–2 dispatcher calls. | Dry-weather | **Initial Readout:** Confirmed mute-timing curve (min 0–2 vs. 10–60), top 2–3 hypotheses, finalized interview/observation plan. |
| **Week 2** | Recruit overnight cohorts, run optional Phase 2 depot pulse, start Phase 4 interviews (paid shift-window slots) and stationary cab walkthroughs if ride-alongs aren't cleared. | Dry-weather (or storm if active) | Early themes + exact quotes/triggers from first ~5–6 drivers. |
| **Week 3** | Complete remaining interviews + 6–8 cab observations (use next active overnight storm if cleared; otherwise dry-run route + parked walkthrough). | Storm-preferred (with dry fallback) | Full trigger breakdown across cohorts + prioritized problem list. |
| **Week 4** | Synthesis with ops/engineering/design, validate any city/safety policy constraints, propose **1–2 targeted fixes + small pilot design**. | Dry-weather | **Decision Brief & Pilot Plan** (what to build, what not to touch, how to measure). |

**Note on storm variability:** If no major overnight storm hits inside Weeks 2–3, don't stall indefinitely—complete Weeks 1–4 using dry-run/stationary checks and schedule **2–3 confirmatory storm debriefs** during the next storm event before scaling changes citywide.

---

## 7. From Findings to Action (Decision & Measurement Plan)

Once we finish Phase 4, we'll evaluate options using this matrix and **pilot with 1 depot/crew on the next 1–2 storms** before citywide rollout:

| If research points to... | Recommended change to pilot | What we measure in the pilot |
|---|---|---|
| **Dispatch/radio collision** | Auto-duck/pause voice on dispatch or hazard callouts; independent audio channel if hardware allows. | Fewer mid-hour mutes during radio peaks; dispatcher complaints; driver feedback. |
| **Plow-pattern / recalculation spam** | Suppress U-turn & off-route prompts during loops, reversing, and known pass patterns; switch to sparse next-zone cues. | Fewer mutes immediately after recalcs; reduced false reroutes; completion time. |
| **Volume / hardware / glove friction** | Independent app volume, night volume ceiling, reliable speaker/AUX routing, large glove-friendly mute/unmute toggle. | Successful mute/volume changes with gloves; fewer sudden-volume complaints. |
| **Low need for veterans (value for rookies)** | Preset modes ("Off," "Critical Turns/Hazards Only," "Full Guidance")—plus onboarding check so veterans aren't forced off-default against preference. | Higher retention among new/relief drivers; faster setup & fewer annoyed veterans. |
| **Voice / phrasing genuinely annoying** | New TTS voice, shorter phrasing, fixed street-name pronunciations, reduced verbosity. | Lower annoyance score on follow-up pulse; voice kept on in non-problem contexts. |

> **Metric warning — don't optimize raw mute rate alone.**  
> Making the mute button harder to find or forcing voice on will cut mutes while hurting safety and driver trust. Pair **mute timing/retention** (segmented by new vs. veteran and overnight vs. daytime) with **guardrail metrics**: eyes-off-road/glare feedback, missed turns or reroute loops, safety/near-miss reports, dispatcher radio-interference reports, and a 1-question driver "did this help or get in the way?" pulse after the pilot storm.

---

## 8. Key Risks & Mitigations

- **Driver distrust ("HQ is spying on us"):** Mitigate via union buy-in, anonymous reporting, and zero supervisor involvement in recruitment/interviews.
- **No ride-along approval (liability/insurance):** Pre-approve Option A (dry-run) or Option B (stationary cab walkthrough) in Week 1 so fieldwork doesn't stall.
- **Storm-emergency lockout / no snow:** Keep Week 1–2 log, dispatcher, interview, and stationary work weather-independent; use a small storm follow-up once snow arrives.
- **Incomplete logs (no truck audio or radio timestamps):** Expect logs to show *when*, not *why*—rely on Phase 3/4 cab context to fill gaps rather than over-interpreting timestamps.
- **Safety/policy conflict:** Check city rules early before proposing "off by default" so we don't design a non-compliant change.

---

## 9. Decisions Needed to Kick Off (For Friday Review)

1. **Log access & privacy rules:** Approval to pull segmented usage logs (timestamp curve, shift, truck/audio hardware, route type—anonymized if driver IDs exist) plus support tickets and training materials.
2. **Direct overnight access (without supervisors in the room):** Green light to recruit overnight drivers via depot/union channels and interview on **paid shift time** (15–20 min per driver).
3. **Ride-along clearance:** Confirm whether active-storm cab ride-alongs are permitted, or if we should plan on clear-weather dry-runs / stationary yard walkthroughs.
4. **Ops & union point of contact:** Name the fleet manager and union steward I should align with first.
5. **Scope check:** Confirm we're open to routing, audio, or default-setting changes—not just swapping the TTS voice—if the evidence points there.

---

If you want, I can also draft the **1-page union/ops outreach note** or the **3-question depot breakroom pulse card** so everything's ready to attach on Friday.
