# Research Plan: Overnight Turn-by-Turn Audio Mute

## One-Page Plan

- **Decision and who acts:** Decide what (if anything) to change about spoken turn-by-turn directions on overnight shifts — keep as is, fix audio/routing/hardware/controls, scope an overnight default, or redesign the voice — before committing engineering or voice-production work. Decision-maker: `[boss / product lead to confirm]`, coordinating with city fleet operations `[to confirm]`.
- **Assumption and cost if wrong:** Daytime supervisors assume the voice is `"just annoying"`. If muting instead stems from radio/dispatch interference, inaccurate or repetitive plow-route cues, cab acoustics, hardware defects, or route familiarity/habit, changing the voice wastes months of design/vendor/engineering effort and leaves the real operational friction unfixed.
- **Evidence already in hand (and its gaps):**
  - *Usage logs:* Show many overnight-shift drivers turn off spoken directions within the first hour. **Gap:** Logs show *what* and *when*, not *why*; exact counts (`n of N`), daytime comparison rate, exact minute-to-mute distribution, re-enable rate, and breakdowns by route/truck/app version/storm event are `[to confirm]`.
  - *Daytime supervisor feedback:* Opinion that the voice is `"just annoying"`. **Gap:** Proxy judgment from people who do not work the overnight shift; cannot stand in for overnight-driver behavior.
- **Research question:** Produce a **ranked list of observed reasons** overnight snowplow drivers disable spoken turn-by-turn directions within the first hour — cross-checked against log patterns (shift, minute-to-mute, route type, truck/device, storm vs. routine shift, re-enable behavior) — so the team can pick the right fix before building.
- **Method and smallest version:**
  1. **Existing logs & records first** (Week 1, zero recruiting): Slice logs and pull any existing support tickets, dispatch logs, or bug reports to spot where and when muting clusters.
  2. **5–8 one-on-one behavioral interviews** with overnight drivers (20–30 min, off-road/post-shift, **not** a focus group). Add a **parked-cab walkthrough** (5–10 min, if cleared by safety/union rules) so drivers can point to mounts, speakers, and radio controls instead of describing them from memory. Add **2–3 daytime drivers** (actual drivers, not supervisors) only as a small comparison. Stop early if new sessions stop surfacing new causes; add 2–3 sessions if causes are still diverging.
  3. **Follow-up sizing or retest only after themes exist:** If a cause needs fleet-wide sizing (e.g., which truck models collide with the radio), send a 3–5 item behavioral check grounded in the interview themes — *never* a "do you like the voice" poll. Before any fleet-wide rollout, retest the proposed fix with **3–5 fresh overnight drivers** (parked cab / simulated route, nobody helping).
  - *Why not a survey or focus group first:* Surveys miss unknown cab/route causes and push guesswork; focus groups flatten minority views and risk peer or supervisor pressure.
- **Who, by behavior (and who is excluded):**
  - *Primary:* Active drivers who drove an overnight shift in the last `[30 days / last storm, to confirm]` and turned off spoken directions during that shift. Mix across `[to confirm]`: arterial vs. residential/cul-de-sac routes, veteran vs. newer drivers, and truck/device generations.
  - *Comparison:* 2–3 active daytime drivers (same recent window) + 1 separate background check with an overnight supervisor/dispatcher on radio traffic and policy (not as a proxy for drivers).
  - *Left out:* Seasonal/backup drivers inactive during the window, drivers on leave, and daytime supervisors from the driver sample. (Mechanics/fleet IT are consulted separately as stakeholders if hardware varies by truck.)
- **Screener (neutral, behavioral, no product lead):** Frame neutrally as *"a short paid chat about cab setup and tools used during recent shifts."* Avoid mentioning "annoying voice," "turn-by-turn," or singling out the audio setting beforehand.
  1. Shifts worked in the past 30 days *(select all)*: Daytime / Evening / Overnight / Dispatch only / Did not drive.
  2. Route types driven most recently *(select all)*: Highways & arterials / Residential loops & dead-ends / Downtown / Yard & staging.
  3. Cab settings or tools adjusted during the first hour of a recent shift *(select all, buried among decoys)*: Radio channel / Seat or mirrors / Plow or salter controls / Audio or alert settings / Cab climate / Map zoom / Other.
  4. Open recall check: *"Briefly walk me through the last time you adjusted something in the cab during the first hour of a shift."*
  - *Exclude:* Anyone who helped design, pick, or procure the app; daytime-only supervisors from the driver cohort; vendors. Ensure participation is voluntary and non-punitive.
- **Roles (tasks, not headcount):**
  - *Checklist & logistics owner:* Pulls logs, clears safety/union/privacy approvals, books off-road windows.
  - *Facilitator:* Runs 1-on-1s (**not** the app designer, voice vendor, or the driver's direct supervisor; if no neutral person is available, disclose the role and stick strictly to the neutral script).
  - *Note-taker:* Records raw actions/quotes separately from interpretation; stays silent.
  - *Observers:* Zero inside the room with supervisors; any remote/unseen observer is disclosed during consent.
  - *Decider:* `[boss / product lead to confirm]`, acting on the ranked findings.
- **Schedule (relative to Friday sign-off; exact dates `[to confirm]`):**
  - *By Friday (this plan):* Approve scope, log access, non-punitive anonymity rules, and neutral facilitator.
  - *Week 1 (Logs & Prep):* Slice existing logs/tickets; map truck/audio/radio hardware differences; run stakeholder checks; finalize neutral guide; book Week 2 windows around shift changes.
  - *Week 2 (Fieldwork):* Conduct 5–8 overnight driver sessions (+ parked-cab checks if cleared) and 2–3 daytime comparisons; save raw coded notes the same day.
  - *Week 3 (Synthesis & Readout):* Group observations bottom-up, pair with log slices, deliver 1-page readout ranking causes and recommending the specific change/retest (no feature build committed before readout).
  - *Week 4+ (only if warranted):* Prototype retest with 3–5 fresh drivers, or a live pilot run over whole weeks (avoiding major holiday or non-storm weeks) with one pre-set metric.
- **Fallback (decided in advance):**
  - If recruiting stalls past end of Week 1 → switch to shorter 15-minute post-shift handover chats (paid on clock `[to confirm]`), or run 4–5 overnight drivers now and schedule the remaining 2–3 after the next storm rather than substituting daytime supervisors.
  - If logs lack cab-, route-, or minute-level fields → rely on the parked-cab walkthrough and record truck/cab model and route type manually during each interview.
- **Results that would change the plan:**
  - *Causes cluster on voice tone, phrasing, or verbosity* (with accurate routes and clean audio) → revise voice style/frequency/brevity, retest with 3–5 fresh drivers, then pilot.
  - *Causes cluster on inaccurate, late, or excessive plow-route cues* (dead-ends, repeat passes, cul-de-sacs) → pause voice changes; fix plow-specific routing/guidance logic first.
  - *Causes cluster on dispatch radio collisions, cab noise, Bluetooth/speaker clipping, or fatigue* → adjust audio routing/ducking, alert cadence, or visual-only overnight mode; flag hardware defects to fleet ops.
  - *Drivers mute at minute 1 out of habit and never re-enable* (especially veterans on familiar routes) → test default-off / opt-in audio or unfamiliar-route triggers instead of tuning the voice.
  - *Muting isolates to specific trucks, mounts, OS/app versions, or storms* → treat as a targeted bug/config/training fix before any broader redesign.
  - *Sharp split between new vs. veteran drivers or route types* → design configurable defaults/modes rather than one-size-fits-all.
- **Limits:**
  - A 5–8 driver sample surfaces *which causes exist and how they happen*, not fleet-wide prevalence — report all findings as `n of N`, never percentages under ~30 people.
  - City fleets often involve union rules, public-records laws, and supervisor-subordinate power dynamics; treat this as an operational outline and bring in a trained neutral researcher or union liaison if drivers face political or disciplinary risk.

---

## Hypotheses to Test (Not Findings)

- **H1 (Supervisor hypothesis):** Voice tone, pacing, or wording is `"just annoying"` over a long overnight shift.
- **H2 (Audio / radio conflict):** Spoken directions overlap with two-way dispatch radio, plow/blower noise, or overall alert overload.
- **H3 (Plow-route mismatch):** Frequent turns, dead-ends, alleys, U-turns, or repeat passes generate noisy, late, or unhelpful instructions.
- **H4 (Familiarity / habit):** Experienced drivers who know their routes turn audio off immediately; newer drivers may rely on it or turn it off when overwhelmed.
- **H5 (Hardware / bug / default):** Specific cab speakers, Bluetooth pairings, mounts, volume ceilings, or app bugs cause garbled/startling audio or unintended muting.

---

## Week 1 Log & Record Pull (Before Talking to Drivers)

Pull raw counts (`n of N`), not just percentages, covering a representative span of shifts (include storm and routine nights; avoid treating a single holiday night as typical):

- Mute count and rate: overnight vs. daytime vs. evening shifts.
- Time-to-mute distribution: minute 0–5 (habit/default) vs. minute 5–60 (triggered by an event, route segment, or radio traffic).
- Re-enable rate: turned back on later in the shift, next shift, or permanently off.
- Clustering: by truck/cab model, device/OS/app version, Bluetooth vs. built-in speaker, route type, driver tenure, and weather/event severity.
- Existing qualitative records: dispatch/helpdesk tickets, IT complaints, driver-reported bugs, and prior release notes mentioning audio or routing.
- *Guardrail:* Logs narrow the questions; they do not prove *why*.

---

## Neutral Driver Interview Guide (20–30 min, Off-Road)

- **Team goal (do not read aloud):** Hear the real sequence of events during the first hour of a recent overnight shift and uncover what preceded turning audio off.
- **Intro & consent (2–3 min):** Plain-language purpose (improving cab tools, *not* grading drivers), no right/wrong answers, can skip or stop anytime, what is recorded, who sees it (unattributed; supervisors never see identities or raw notes), retention period, and disclosure of any silent observer. Get explicit permission before recording.
- **Warm-up facts:** Shift pattern, approximate time driving overnight routes, route types, truck/cab audio setup used last shift.
- **Story prompts:**
  1. *"Walk me through your last overnight shift, from getting into the cab through the first hour."*
  2. *"Tell me about the last time you changed any sound, alert, or screen setting in the cab. What was happening right before that?"*
  3. *"On that shift, when you needed to check where to go next, what did you rely on?"*
  4. *"Think back to the last time the cab got loud or busy — radio traffic, plow noise, weather, anything. What did you do?"*
  5. *"Think of the last time you drove a route you knew well compared with one less familiar. What differed in how you set up the cab?"*
  6. *(Only if the driver brings up spoken directions themselves, mirroring their exact words):* *"Say more about that — what happened right before and right after? What have you done with it since?"*
  7. *(Fallback near the end only if cab audio never came up organically):* *"Walk me through how the route screen behaved on your last shift — what you saw and what you heard, if anything."*
- **Probes (short, then wait):** *"Say more about that."* / *"What happened next?"* / Silence (do not fill pauses).
- **Parked-cab walkthrough (optional, 5–10 min, engine off/parked):** *"Show me where your hands and eyes go during the first hour, and where sound comes from in this cab."*
- **Close:** *"Is there anything about overnight shifts or cab setup I should have asked that I didn't?"* + permission for a brief follow-up.

*Avoid during sessions:* Don't ask "do you like the voice," "is it annoying," "would you use X," or "what features do you want"; don't defend or explain the app; don't supply UI labels the driver didn't use.

---

## Stakeholders to Check Before Launch (Private, 15–30 min Each)

| Role | What they need | What they can block | Open friction / check |
|---|---|---|---|
| Boss / product lead `[to confirm]` | Confident decision on whether to invest in audio/voice changes | Budget, engineering priority, readout sign-off | Confirm what evidence changes the roadmap and timeline |
| Overnight supervisor & dispatch lead | Smooth shift coverage, radio discipline, no missed routes | Access to overnight drivers, off-road scheduling | Surface how night shift differs from daytime assumptions |
| Daytime supervisors (already heard) | Fewer complaints, workable fleet defaults | Informal pushback if their `"just annoying"` read is challenged | Re-frame as checking *overnight cab reality* rather than overruling them |
| Fleet ops / safety / union rep `[to confirm]` | Driver safety, paid time, contract & public-records compliance | Access, recording permission, parked-cab walkthroughs, confidentiality | Confirm non-punitive protection, FOIA/retention rules, and incentive/clock rules |
| Fleet IT / mechanics `[to confirm]` | Stable truck/device installs and low support load | Hardware/Bluetooth/speaker audit data | Check whether cab hardware or mounts vary across trucks |

---

## Bias Controls, Safety & Consent

| Where bias enters | Counter in this plan |
|---|---|
| **Who you asked** (relying on daytime supervisors or vocal volunteers) | Recruit active overnight drivers by behavior across route types, tenure, and truck models; note who is missing beside every finding. |
| **How you asked** (hinting at `"annoying"` or pitching solutions) | Keep screener and prompts neutral and story-based; have someone outside the product team check the guide before Week 2. |
| **Who is in the room** (supervisors, designers, or visible observers) | No direct supervisors or product designers moderating; 1-on-1 only; silent remote observers disclosed or excluded; code identities. |
| **How you read it** (confirming the daytime supervisor story) | Pre-commit to the decision rules above before fieldwork; keep raw observations separate from interpretations. |

**Safety & privacy rules:**
- **Never interview a driver who is driving** or run remote calls during active plowing. End any call immediately if a driver is operating a vehicle, in danger, or distressed. (If any ride-along is later requested, require formal city safety sign-off and strictly observe — no questions during maneuvers.)
- Code participants as `P1`, `P2`, etc.; store any ID key separately and never share raw notes or identities with supervisors.
- Confirm public-records / retention rules `[to confirm]` before audio recording; default to coded notes-only if audio poses privacy or union risk.
- File notes same day using consistent naming (`plow-audio_P1_YYYY-MM-DD`).

---

## Synthesis & Readout Standards (Week 3)

1. Same-day notes: raw actions and verbatim quotes first; separate line for interpretation; flag any questions the driver asked about the app as evidence.
2. Group bottom-up by trigger, barrier, or driver's own words — do **not** force notes into H1–H5 if something unexpected appears.
3. Report counts strictly as `n of N` alongside sample source and limits (e.g., *"4 of 7 overnight drivers interviewed; excludes seasonal backups"*). Never report percentages from small groups.
4. Present each theme as **Observation → Pattern → Insight → Decision needed**, ranked by evidence strength and shift impact. Keep **solutions separate from findings**; label single-driver mentions as *leads*.
5. Close the readout with what remains unknown and the cheapest next step (e.g., targeted fix + 3–5 driver parked-cab retest, or a fleet-wide behavioral check).

*Assumption:* Assuming no prior overnight-driver interviews or transcripts exist, that usage logs can be pulled by shift, and that off-road interviews are permissible under local safety/union rules (`[all to confirm]`).
*What a human must do:* Pull and slice the logs, obtain city/union/safety approval and non-punitive consent, recruit and schedule drivers off-road, run and record/note the sessions, store coded files securely, and make the final build decision.
