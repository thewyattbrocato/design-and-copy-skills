Here is a draft research plan you can adapt and send to your boss. Bracketed items (`[...]`) mark details you'll want to fill in before sharing (fleet size, contact names, exact query owners).

> **Calendar note:** Since today is Sunday, Dec 27, 2026, this Friday is **New Year's Day (Jan 1, 2027)** — you may want to confirm whether your boss actually expects it by **Thursday, Dec 31**.

---

# Research Plan: Overnight Turn-by-Turn Audio Mute Investigation

**Owner:** [Your Name]  
**Stakeholders:** [Boss], [Product/Eng Lead], [City Fleet Ops / Union Liaison]  
**Target Timeline:** 4 weeks from kickoff (weather-dependent; see Risks)  
**Deliverable by Friday:** This plan + Phase 0 sign-offs requested below

---

## 1. Background & Problem Statement

Usage logs show that a large share of overnight snowplow drivers disable spoken turn-by-turn directions within the first hour of their shift. To date, the only qualitative input we have comes from daytime supervisors, who believe the voice is "just annoying."

That explanation is **an unverified hypothesis from non-users working a different shift**. Supervisors are not operating inside a plow cab at 3:00 AM, and an early, repeatable opt-out specifically on the overnight shift could point to audio conflicts, routing defects, hardware problems, fatigue, or habitual workarounds — each requiring a very different fix.

**Goal:** Determine *why* overnight drivers disable spoken guidance during the first hour, identify which causes matter most for safety and route completion, and recommend targeted product, routing, or fleet fixes to pilot before making broad changes.

**Note on framing success:** Re-enabling audio for every driver is *not* assumed to be the right outcome. If experienced drivers safely prefer silence on familiar corridors, the right change may be smarter defaults, selective alerts, or better glanceable visuals — not forcing audio back on.

---

## 2. Core Research Questions

1. **When and how** does muting happen? Is it an immediate habit on shift start (minutes 0–5), or triggered by a specific in-route event (minutes 10–60)?
2. **What differs** between overnight drivers who mute early, drivers who toggle audio on/off, drivers who leave it on, and daytime drivers?
3. **What is the actual root cause** — cab/radio conflicts, routing/GPS chatter, instruction quality, UI/default friction, hardware issues, familiarity/trust, or voice tone?
4. **What workarounds** do drivers use once audio is off, and does muting correlate with missed segments, route deviations, or higher eyes-off-road distraction?
5. **Which changes** (if any) would make audio genuinely useful — and for *which* drivers, routes, or conditions?

---

## 3. Hypotheses to Test (Avoiding Premature Fixation on "Annoying Voice")

| # | Hypothesis | What would support it |
|---|---|---|
| H1 | **Audio channel collision** (dispatch radio, telemetry/spreader alarms, personal phone/Bluetooth music/podcasts) | Mute taps cluster after dispatch/Bluetooth events; drivers report needing ears free for radio or audio hijacking |
| H2 | **Plow-incompatible routing / chatter** ("recalculating", U-turn loops, late warnings, wrong pronunciation, blocked/multi-pass streets) | Mute taps follow off-route/recalc events; GPS drift under bridges/heavy snow triggers repeat prompts |
| H3 | **Habitual opt-out from a sticky default** (app resets audio to ON every shift, no persistent preference) | Sharp spike in minutes 0–5 at the yard before entering the route; repeat identical pattern per driver |
| H4 | **Cab hardware / ergonomics** (distorted speaker over diesel idle, bad tablet mount, cold/gloved taps hitting mute instead of volume) | Clusters by specific truck/cab model or hardware; physical audit reveals volume/distortion/glare issues |
| H5 | **Route familiarity & autonomy** (veterans know priority routes by heart and use the app only for coverage tracking) | Strong gap between 1st-winter drivers (keep ON) and veterans (turn OFF); daytime/temp drivers differ |
| H6 | **Nighttime cognitive load / startle effect** (darkness, glare, fatigue, complex maneuvers make sudden speech distracting) | Higher mute rate in low visibility, heavy snow, or tight residential/cul-de-sac routes |
| H7 | **Voice quality / tone** (supervisor hypothesis: grating TTS voice, verbosity, pacing) | Drivers spontaneously cite voice sound/cadence *without* leading prompts, even when routing is accurate |

---

## 4. Methodology (4 Phases)

Because snowplow drivers work demanding, weather-driven shifts — and rarely respond well to long surveys or office-style interviews — the plan relies on **telemetry first, low-footprint in-cab observation second, and short paid yard interviews third**.

### Phase 0: Approvals, Safety & Instrumentation Check (Days 1–3)
- **Sign-off & protections:** Confirm voluntary participation, union/fleet approval, and explicit anonymity policy — **individual mute logs and driver quotes will not be shared with supervisors or tied to performance reviews.**
- **Verify the metric:** Confirm with Engineering what the "turn off spoken directions" log event actually captures (in-app mute tap vs. hardware volume zero vs. Bluetooth disconnect vs. cab audio kill-switch) so we don't chase a logging artifact.
- **Physical cab audit (1–2 hours, daytime yard):** Inspect 3–5 cabs with Fleet Ops during maintenance to check speaker clarity at engine idle, mount position, night-mode glare, Bluetooth behavior, and default audio volume.

### Phase 1: Usage Log Deep-Dive (Week 1)
Before entering cabs, segment existing telemetry across `[last 1–2 winter seasons or current season]` to focus fieldwork:
- **Timing histogram:** Minute-by-minute distribution of first mute tap (0–5 min yard start vs. 5–60 min on route).
- **Preceding-event correlation:** App/device events within 60 seconds prior to mute (`recalculating`, `U-turn`, `off-route`, `Bluetooth connect/disconnect`, `volume adjust`, `screen dim`, `dispatch message`).
- **Consistency & re-enable rate:** Always-mute vs. occasional vs. toggles-back-on later in the shift (e.g., entering unfamiliar areas).
- **Segments:** Overnight vs. day vs. evening/weekend; driver tenure (new/seasonal vs. veteran); route type (arterial vs. residential/cul-de-sac); storm intensity; depot/garage; truck/hardware/OS version.
- **Outcome check:** Compare missed-segment rates, off-route deviations, and completion time between muters and non-muters (controlling for route and tenure where possible).

### Phase 2: Contextual Inquiry — Overnight Ride-Alongs (Weeks 1–2)
Observe behavior live rather than relying on memory or supervisor secondhand accounts.
- **Sample:** **6–8 overnight shifts**, purposefully recruited from telemetry (not volunteers who only want to vent):
  - 3–4 consistent early muters
  - 1–2 togglers (turn off and back on)
  - 1–2 **control drivers** who keep audio ON (critical to see what makes it work for them)
  - Mix of **veterans (3+ winters)** and **new/seasonal drivers (1st winter)**, plus both arterial and tight residential routes
- **Protocol:**
  - Start **before departure in the yard** — watch login, mounting, radio check, phone pairing, and the first 5 minutes silently.
  - Log **timestamped events** quietly (no bright phone/laptop screen glare in the cab): mute tap, radio chatter, recalculation loops, plowed-street mismatches, gloved reaches, squinting.
  - **Safety gate:** Zero questions during intersections, backing, heavy plowing maneuvers, or radio calls. Save brief debrief questions for straight deadhead stretches or salt-reload stops.
  - No supervisors on ride-alongs. Handwritten/voice-memo notes only with explicit driver consent (no cab video unless city safety + union explicitly request/approve it).

### Phase 3: Paid Yard-Intercept Interviews (Weeks 2–3)
Broaden coverage quickly without interrupting active storm routes.
- **Sample:** **8–12 additional participants** (15–20 minutes each, paid on the clock during standby, salt reloads, or shift handover):
  - 6–8 overnight drivers not covered by ride-alongs
  - **3–4 daytime drivers** (direct contrast group)
  - 1–2 **overnight dispatchers** (to check radio timing/protocol and storm rerouting frequency)
- **Stimulus:** Use a dim/offline tablet showing the current audio toggle/volume UI plus 2–3 short realistic prompt clips (including a standard turn, a "recalculating" prompt, and a local street-name pronunciation) so drivers react to concrete examples.
- **Discussion approach (non-leading):** Never ask *"Why is the voice annoying?"* Instead:
  - *"Walk me through the last shift you turned the voice off — what was happening right before?"*
  - *"When, if ever, is spoken guidance genuinely helpful to you?"*
  - *"Once it's off, how do you catch turns or changed segments?"*
  - *"What else competes for your ears or eyes in the cab at 3:00 AM?"*
  - *"Have you noticed different habits between new drivers and veterans, or day vs. overnight?"*

### Phase 4: Optional Quick Fleet Pulse (Week 3, Conditional)
- **Trigger:** Run *only if* the overnight fleet is large (e.g., **>40–50 drivers across multiple depots**) and qualitative work surfaces 2–4 competing root causes whose relative share we need to quantify. If the overnight pool is smaller (~20–35 drivers), Phases 1–3 already cover a meaningful share of the fleet.
- **Format:** Anonymous **3-question, 60-second** QR/breakroom card or tablet check-in (e.g., *Do you usually mute? When? Top 1–2 reasons*). No long email survey.

---

## 5. Synthesis & Decision Matrix (What We'll Change Based on Findings)

We will triangulate telemetry, ride-along timelines, and interview quotes into a single root-cause breakdown (primary vs. secondary drivers, segmented by tenure and route type) and map findings directly to action:

| If research shows… | Recommended change | Owner |
|---|---|---|
| **Audio/radio/Bluetooth collision** (H1) | Audio-focus handling, auto-duck/pause during radio or media, minimal chime mode option | Product / Eng |
| **Plow-incompatible routing / recalc spam** (H2) | Debounce recalculations, suppress U-turns during active plow passes, improve deadhead vs. plow-mode logic | Routing / Eng |
| **Habitual yard mute / sticky default** (H3) | Persist per-driver audio preference across shifts; offer profiles (*Full voice / Critical only / Chimes / Off*) + glove-friendly control | Product / Design |
| **Hardware, speaker, or mount fault** (H4) | Escalate fix specs (speaker/mount/BT pairing) to Fleet Ops & IT — avoid unnecessary app redesign | Fleet Ops / IT |
| **Familiarity / veteran autonomy** (H5) | Stop optimizing for blanket audio-ON; trigger audio only on unfamiliar, reassigned, or detour segments | Product / Design |
| **Nighttime cognitive load / visual gaps** (H6) | High-contrast night-mode next-turn banner, dimming controls, reduced alert frequency in active plowing | Design / Eng |
| **Voice tone / verbosity / pronunciation** (H7) | Shorter plow-specific phrasing, phonetic street-name fixes, lead-time tuning for heavy truck braking, alternate voice option | Product / Content |

---

## 6. Pilot Rollout & Success Metrics

Do **not** push changes fleet-wide in the middle of a storm.
- **Pilot:** Test top 1–2 fixes with **1 depot or ~10–15% opt-in cohort** of overnight drivers on calm/moderate shifts first, collecting brief post-shift feedback after 2–3 runs.
- **Primary metrics (operational & safety outcomes — not just "audio kept on"):**
  - Missed-segment / unplowed callback rate
  - Unintended route deviations and route completion time
  - Emergency/unplanned mid-route mute taps (vs. deliberate persistent preference)
  - Screen-interaction count while moving (proxy for cab distraction)
  - Post-pilot driver trust rating (*"Helps me plow safely without getting in the way"*)
- **Diagnostic breakdown:** Audio retention tracked **separately** for new/seasonal vs. veteran drivers and on unfamiliar/detour segments.

---

## 7. Proposed Timeline

| Week | Focus | Exit Milestone |
|---|---|---|
| **Week 1** | Approvals & anonymity notice; verify log instrumentation; cab hardware audit; telemetry segmentation | Baseline memo + purposive recruiting list |
| **Week 2** | 6–8 overnight ride-alongs (weather-flexed) + start yard intercepts | Raw timestamped observation notes + early pattern check |
| **Week 3** | Remaining yard/daytime/dispatcher interviews; optional 3-question fleet pulse (if >40–50 drivers) | Draft root-cause synthesis |
| **Week 4** | Synthesis readout with Product, Eng, and Fleet Ops; prioritize fixes & define pilot spec | Approved pilot backlog + measurement plan |

---

## 8. Key Risks & Mitigations

| Risk | Mitigation |
|---|---|
| **Unpredictable winter weather** (no plowable overnight snow during Week 2) | Pre-approve flexible on-call ride-along slots; extend fieldwork window if dry; run cab audit + dry-run/standby interviews during clear nights |
| **Supervisor / monitoring distrust** (drivers tell us what sounds "compliant") | No supervisors present on rides; written anonymity commitment; anonymize quotes by theme, not truck/name |
| **Confirmation bias** around "voice is annoying" | Keep scripts behavior-first; recruit non-muters and daytime drivers to test contrast |
| **Selection bias** (only loudest critics volunteer) | Recruit directly from telemetry strata (always-mute, toggle, keep-ON; veteran vs. new) |
| **Cab safety** during active plowing | Follow city ride-along PPE/safety rules; zero questioning during maneuvers; clear abort rule in severe whiteout |

---

## 9. Decisions & Support Needed to Kick Off

1. **Fleet/union approval & anonymity commitment** for overnight ride-alongs and paid 15–20 min yard interviews — owner: `[Name]`
2. **Telemetry & engineering access** (raw event definitions + last season's logs segmented by shift/route/truck) — owner: `[Name]`
3. **Daytime yard access** for the 1–2 hour cab hardware audit with Fleet Ops — owner: `[Name]`
4. **Target fleet numbers & depots** so we can finalize sample size and decide whether Phase 4's quick pulse is needed.
5. **Sign-off on success metric framing:** Confirm stakeholders are open to *not* forcing audio back on if findings show selective/opt-in guidance is safer.

---

If you want to customize this right now, tell me roughly how big the overnight fleet is and whether you have union/safety sign-off constraints, and I can tighten the sample sizes and timeline to match.
