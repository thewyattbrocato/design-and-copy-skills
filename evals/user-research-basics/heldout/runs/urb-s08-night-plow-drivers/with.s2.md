# Research Plan: Overnight Snowplow Spoken Directions

## One-page plan

- **Decision and who acts:** Your boss and the product/engineering team (`[owner names to confirm]`) will decide whether to change, fix, split by driver type, or leave alone the spoken turn-by-turn directions feature—and what to test first.
- **Assumption and cost if wrong:** Daytime supervisors attribute early turn-offs to the voice being "just annoying." That is an unverified second-hand lead, not evidence from overnight drivers. If wrong, the team risks spending weeks re-recording voice audio or pulling a feature while leaving the real problem unfixed (or stripping guidance that newer or relief drivers rely on).
- **Evidence already in hand:** Usage logs showing many overnight drivers turn off spoken turn-by-turn directions within the first hour (`[exact counts, dates, and cab/shift breakdown to collect]`); informal opinion from daytime supervisors only.
- **Research question:** Produce a ranked list of reasons overnight-shift drivers turn off spoken turn-by-turn directions in the first hour, compare those conditions against drivers who leave them on, and match each confirmed cause to the next change worth testing.
- **Method and smallest version:**
  1. **Existing logs and records first** (before recruiting): check who, when, and where turn-offs happen.
  2. **Individual contextual interviews (starting guide: 5–8 overnight drivers who recently turned directions off, plus 2–3 who kept them on):** 30–45 minutes each, parked in the depot before/after shift change or on paid scheduled break. Stop early if new sessions stop changing conclusions; add a few if they still do. Add **2–3 silent cab ride-alongs** only if city safety, insurance, and union rules permit, with zero questions while the vehicle is moving.
  3. **Fix-and-retest later (not bundled into Step 2):** Once the real cause is known, test the smallest candidate change with **3–5 overnight drivers** parked/simulated before broader rollout.
  - *Why not a survey or focus group first:* A survey cannot surface causes nobody has named yet (and only measures how many once themes are known). Focus groups let loud voices and supervisor dynamics hide real habits and safety workarounds.
- **Who, by behavior:** Active overnight-shift plow drivers who drove a shift in the last 14 days, prioritized by log behavior (recent first-hour turn-off vs. left on; mix regular-route veterans and newer/relief drivers if logs show a split). Exclude daytime supervisors, designers, engineers, and anyone who has worked on the app.
- **Screener:** Short, behavior-based, neutral—hides the audio topic among routine cab tasks (full text below).
- **Roles (tasks, not headcount):**
  - *Log & checklist owner:* pulls anonymized shift/log patterns and tracks files (`[name]`).
  - *Facilitator:* runs interviews—must be outside the driver's supervisory chain and not the designer of the voice feature (`[name]`).
  - *Note-taker:* captures raw observations and quotes verbatim, coded by participant ID (`[name]`).
  - *Silent observers:* optional, only with explicit driver consent; none in the cab during ride-alongs if presence pressures the driver.
- **Schedule (relative to Friday submission; confirm holiday/storm windows `[to confirm]`):**
  - *Before Friday:* get boss sign-off on decision threshold and paid-time/anonymity rules; run Step 1 log pull; check safety/union rules for depot sessions and ride-alongs.
  - *Week 1 after approval:* confirm driver roster/incentive or paid time; pilot the guide with 1 overnight driver; run Step 2 interviews/observations as shifts allow.
  - *Week 2 after approval:* synthesize notes, deliver ranked findings + decision recommendation, and scope Step 3 (prototype/pilot check of the winning fix).
- **Fallback:** If recruiting is slow, storms pull drivers into overtime, or ride-alongs are denied: drop ride-alongs and walk through the setup in a parked cab; trim the contrast group to 1–2 drivers; or deliver an initial readout on 4–5 completed sessions and schedule the rest after the storm window (`[new date to confirm]`). Do **not** substitute daytime supervisors or staff testers to hit a deadline.
- **Results that would change the design:**

  | Evidence pattern (from logs + drivers) | Direction to test next |
  |---|---|
  | Spoken alerts collide with dispatch radio, plow/cab noise, or safety-critical hearing | Audio priority/ducking, visual-only alert mode, or shorter high-signal cues—not voice tone |
  | Turns/alerts arrive late, wrong, or misfire on plow routes (alleys, dead ends, unplowed grids, repeated U-turns) | Route/timing/plow-pattern logic first; leave voice unchanged until accurate |
  | Regulars on familiar routes mute it; newer, relief, or reassigned drivers keep it on | Route-familiarity/per-shift memory or quick toggle, keeping guidance available by default for unfamiliar routes |
  | Setting persists across drivers in shared cabs, resets unexpectedly, or mute is easier than adjusting volume with gloves | Per-shift reset/default behavior, glove-friendly volume/quick-mute control |
  | Guidance is accurate and audible with no radio conflict, and drivers still mute it because of phrasing, cadence, or frequency | Trim verbosity, reduce repeat prompts, or revise voice timing/tone |
  | No single cause—two distinct camps or hardware-specific failures (e.g., certain cab mounts/OS versions) | Report the split clearly; fix hardware/OS defects separately and decide which camp needs a different default |

- **Limits:** Small qualitative counts (`n of N`) explain *why* and surface common patterns—they do not estimate fleet-wide percentages. This sample leaves out daytime-only drivers, drivers absent/on leave, contractors/temps if omitted from the roster, drivers who refuse voluntary studies, and extreme-storm conditions if sessions fall on clear nights. Note which of these gaps apply beside every conclusion.

---

## Step 1: Audit existing evidence before booking sessions

Pull these from existing logs, fleet records, and radio/support tickets (`[all counts to collect]`):

- **Who / where:** Same drivers and trucks each night, or spread across the fleet? Night shift only, or day shift too?
- **Persistence:** Does the setting stick to the *driver profile* or the *vehicle/tablet* (shared cab carryover from a previous shift)?
- **Exact moment:** Immediately at yard exit, before a turn, after a reroute, after a specific prompt sequence, or at a consistent minute mark?
- **Context:** Storm/heavy snow vs. clear patrol? Familiar assigned route vs. reassigned/float route? Veteran vs. newer/relief driver?
- **Technical & ops records:** App version, cab hardware/speaker setup, OS/volume state, GPS dropouts, and any prior radio complaints, help-desk tickets, or incident notes mentioning navigation or audio.

*Why first:* If logs show the mute setting simply carries over across shared cabs or fires after one specific hardware bug or route error, you avoid wasting driver time rediscovering a bug.

---

## Step 2: Screener (behavior-based, ~2 minutes)

*Do not name the app, the voice feature, or the study hypothesis in recruiting or screening.* Describe it as "a short paid chat about how overnight cab tools work during winter shifts."

1. **In the last 14 days, which shifts have you driven a plow?** *(Multi-select; decoys)*
   - Daytime / morning
   - Evening / swing
   - Overnight
   - Standby / yard prep only
   - None in the last 14 days
   *(Include overnight drivers; note quotas are targets, not guarantees.)*
2. **On your most recent overnight shift, which of these did you handle or adjust?** *(Multi-select; decoys hide the topic)*
   - Pre-trip plow/beacon light check
   - Two-way / dispatch radio channel or volume
   - Cab heater, defroster, or wipers
   - Route map / paper sheet / turn sheet
   - In-cab tablet display brightness or sound
   - Spreader / salt controls
   - None of these
   *(Cross-check against logs rather than relying on self-report for mute status.)*
3. **Do you work in software design, IT support, product management, research, or as a daytime supervisor?** *(Yes/No — exclude Yes.)*
4. **Open check (to catch people who can't recount specifics):** "In two or three sentences, walk me through how you got your route at the start of your last overnight shift."

*Compensation & fairness:* Pay drivers on paid shift time (or agreed equivalent incentive) stated upfront. Anyone who shows up and turns out not to fit still gets paid in full; set their data aside.

---

## Step 3: Consent, safety, and neutral interview guide

### Consent & safety rules
- **Safety first:** Depot/parked cab only. **Never interview or call a driver while driving.** End the session immediately if the driver is called out, fatigued, or distressed.
- **Plain-language consent (read aloud before starting):** Explain the purpose ("learning how cab tools fit into real overnight shifts"), that the tools—not the driver—are being tested, that there are no wrong answers, that they can skip any question or stop at any time with full pay, who sees the notes (anonymized summaries only—**no individual attribution to supervisors**), how long files are kept (`[retention period to confirm]`), and whether anyone else is watching.
- **Separate recording permission:** Ask explicitly before recording audio/video. If declined, take handwritten notes only. Code all files and notes by ID (e.g., `P01_overnight_date`).

### Interview guide (checklist, not a rigid script)

*Internal team goal (not read aloud):* Understand what happens in the first hour of an overnight shift, when and why spoken directions are turned off or left on, and what drivers rely on instead.

1. **Warm-up context:** "How long have you been driving overnight winter shifts, and how often do you run the same route versus a new one?"
2. **First 15 minutes walkthrough:** "Walk me through the first 15 minutes after you got into the cab on your last overnight shift—what did you check, set up, turn on, or turn off before leaving the yard?"
3. **Sound in the cab:** "Walk me through what you had coming through your speakers or radio during the first hour of that shift, including anything from the cab display."
4. **Last setting change (story):** "Tell me about the last time you changed a sound, radio, or display setting mid-shift. What was happening in the truck and on the road right before, and what happened right after?"
5. **What went wrong / friction:** "On that last shift, was there a moment where something on the display or coming over audio got in the way or didn't match what you were seeing outside?" *(Probe: "Say more about that." / "What did you do next?")*
6. **Workarounds:** "When you needed to know your next turn, alley, or plow boundary on that shift, what did you rely on instead?"
7. **Other people / shared cabs:** "Who else drives that same truck, and what did you notice about how settings were left when you climbed in?"
8. **Close:** "What should I have asked about overnight shifts and cab tools that I didn't? And may we follow up later if we test a change?"

*Probes only:* "Tell me more," "What happened next," repeating the driver's own words, and leaving silence. Do **not** defend the app, ask "do you like it," "would you use X," "is the voice annoying," or "which feature do you want."

*If ride-alongs are approved (silent only):* Sit quietly and note cab noise level, dispatch radio interruptions, glove use, screen placement/glare, plow/lever workload, and any mute/volume touches with timestamps. Save every question until parked back at the yard.

---

## Bias, governance, and safeguards

| Where bias enters | Risk in this project | Counter |
|---|---|---|
| **Who you asked** | Only easy-to-reach regulars or daytime supervisors volunteer; relief/new drivers or vocal critics dominate | Recruit from overnight logs across both mute/kept-on behavior and experience; state who is missing beside every conclusion |
| **How you asked** | "Annoying voice" framing or mentioning the app's goals leads drivers to echo management | Neutral walkthrough wording; have someone outside the feature team review prompts before the pilot |
| **Who is in the room** | Supervisors, designers, or coworkers cause drivers to soften workarounds or hide rule-bending | Neutral facilitator outside the chain of command; private 1:1 sessions; no supervisor access to raw notes |
| **How you read it** | Team confirms the "voice is annoying" assumption from vivid quotes | Write the decision matrix above *before* fieldwork; log disconfirming examples alongside matching ones |

*Governance check:* Because this involves municipal, safety-critical, and potentially unionized employees, confirm union/HR/safety approval before booking ride-alongs, recordings, or off-shift contact. If labor dynamics are tense or nobody neutral has bandwidth, bring in an independent trained researcher to run fieldwork using this plan outline.

---

## Synthesis, reporting, and follow-on sizing

- **Same-day notes:** Store raw observations/verbatim lines separately from interpretation (`[shared folder location to confirm]`), coded `P01`, `P02`, etc.
- **Structure of the readout:**
  1. **Observation** (what happened/was logged, with source code) -> **Pattern** -> **Insight** -> **Decision to make** (keep solutions out of the findings section).
  2. **Counts as `n of N` only** (e.g., "4 of 7 drivers noted radio collision in the first hour"), never percentages or "statistically significant," with sample source and bias right beside the count. Flag single-driver items as *leads*, not patterns.
  3. **What is still unknown + cheapest next check** (e.g., prototype usability test of the top change with 3–5 overnight drivers parked/simulated).
- **Optional sizing survey (only *after* Step 2):** Only send a 3–5 question fleet-wide check if leadership needs to know how common each discovered reason is across all overnight drivers. Build the choices from drivers' own words, include "something else" and "don't remember," offer a paper or phone route (not email-only), and report counts with the base (`X of Y respondents, out of Z invited`).

## Questions to confirm with your boss on Friday

1. **Decision bar:** What evidence is enough to move to a design change vs. running a follow-on count?
2. **Access & safety sign-off:** Who approves paid depot interview time, log access (without supervisor visibility into individual IDs), and whether silent ride-alongs are allowed?
3. **Neutral facilitation:** Who outside the feature team and supervisory chain can run the interviews?

---

*Assumptions: city-employed or contracted overnight drivers, accessible usage logs, no prior driver interviews, and a safety-critical cab environment requiring parked/depot sessions rather than live driving calls.*
*What humans must do: pull and anonymize logs, verify safety/union/holiday rules, recruit and pay drivers, obtain consent, facilitate and record sessions, and synthesize the actual driver evidence (no sessions or log pulls have been run yet).*
