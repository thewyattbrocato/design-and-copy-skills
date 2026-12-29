# Hartwell Smart Oven — Hands-Free Spoken Interaction Specification

**Target device:** Countertop smart oven with far-field mic array, speaker, physical mic-mute switch, and oven-side physical controls (dial / Start / Self-Clean). **No screen on the speaker side**; optional minimal status LED/cavity light cues are *reinforcing only*—audio carries 100% of meaning. The owner's **phone app** handles high-friction safety approvals, long-form content, settings, and privacy controls.

**Household context:** Shared family kitchen (65–75 dB ambient noise spikes from range hoods, water, sizzle, TV), wet/floury hands, bilingual English/Spanish speakers (including code-switching), plus children and guests.

**Design principle:** Action-first, shortest honest feedback, **proportional confirmation**, bilingual parity, and **safety overrides convenience** (fail-safe to off, fail-closed on heat).

---

## 1. Turn Cues & Audio State Machine

All states are distinguishable by sound alone without chatty phrases like *"How can I help?"*. Earcons are language-neutral, warm harmonic tones (low harshness).

| State | Audio Cue | Optional LED Cue | Timeout / Exit |
| --- | --- | --- | --- |
| **Wake / Listening** | Soft rising 2-note chime (~150 ms) | Steady soft white ring | Speech onset or 8 s silence → soft falling exit chime |
| **Local fast action** | Skip processing cue; go straight to confirmation/action | Brief blink | Completes in < 400 ms (no double-chime clutter) |
| **Thinking (cloud / > 700 ms)** | Subtle single low muted pulse at ~700 ms | Slow sweep | Stops as soon as TTS or action fires |
| **Waiting for answer (slot-fill / Tier 2)** | Spoken question ending with crisp upward inflection; soft open-mic tick | Breathing amber ring | **8 s** listen window; 1 short retry on unclear speech; **closes silently without executing** on 2nd miss or timeout |
| **Success (instant / low-risk)** | Short warm single confirm note (or brief 1–4 word echo) | Brief green/white fade | Immediately idle |
| **Blocked / Refused / Error** | Muted descending 2-note tone (never harsh buzzer) + 1 plain-language reason + next step | Brief amber flash | Immediately idle |
| **Hardware Mic Muted** | Crisp mechanical switch click + single low muted confirmation tone (only on toggle) | Solid red mute indicator | Local timers/alarms and speaker alerts still sound; **voice input is physically disconnected** |
| **Critical Safety Alert** | Distinct urgent repeating cadence (reserved solely for overheat, smoke/fault, door-lock hazards) | Pulsing red | Persists until acknowledged or cleared; bypasses Quiet Hours |

**Acoustic adaptation:** Speaker gain tracks ambient kitchen noise (capped during Quiet Hours), while Acoustic Echo Cancellation (AEC) suppresses self-triggering during TTS and alarms.

---

## 2. Confirmation Depth (Risk-Tier Model)

| Tier | Profile | Auth Gate | Spoken Feedback Rule | Undo / Recovery |
| --- | --- | --- | --- | --- |
| **Tier 0 — Earcon Only** | Reversible, zero hazard, immediately visible (e.g., oven light, volume down) | Anyone | Soft chime only (or ≤ 3 words if across the room / ambiguous scope) | Say reverse command |
| **Tier 1 — Immediate + Brief Readback** | Reversible non-heat state, **or** emergency safety shutoff | Anyone (safety off **never** blocked) | Execute first, confirm after (≤ 10 words); zero `"Are you sure?"` | 10 s voice undo (timers) or app Resume (oven off, requires Tier 2 to reheat) |
| **Tier 2 — Explicit Readback + Confirm** | Thermal / energy / mode change (e.g., 425°F preheat, temp bump, resume bake) | **Enrolled Adult** (Owner/Adult voiceprint) *or* physical Start / app tap | Read back **mode + exact value + unit (°F/°C)**; require explicit affirmative **after** readback completes | Immediate `"Turn off the oven"` or `"Cancel"` |
| **Tier 3 — Hard Voice Refusal + Out-of-Band Gate** | Extreme thermal / smoke / auto-lock hazard (self-clean high-heat) | **Blocked by voice for everyone** (including Owner) | Refuse in ≤ 2 short sentences; push checklist to phone (adults only) + point to 3 s physical hold on oven | Cancel heats immediately; door remains locked until cool |

> **Anti-blind-confirm rule (Tier 2):** A bare *"yes"* / *"yeah"* / *"sí"* spoken **before** the oven finishes reading the temperature and unit is rejected. Prompt specifies the phrase *"yes, start"* / *"sí, empezar"*.

---

## 3. Core Command Specification (Five Commands)

*Phrase targets assume baseline natural pacing. Spanish variants use idiomatic kitchen phrasing across common dialects (`encender/prender`, `temporizador/timer`, `autolimpieza`).*

### (1) `"turn on the oven light"`
*(ES: "enciende la luz del horno" / "prende la luz" / code-switch: "turn on la luz del horno")*
- **Tier & Auth:** **Tier 0** · Open to everyone (owner, adult, guest, child, unrecognized) · **Local offline.**
- **EN / ES Response:**
  - Standard: Soft confirm chime + optional 3-word scope tag *"Oven light on."* / *"Luz del horno encendida."* (distinguishes from other smart kitchen lights without asking a clarifying question).
  - Quiet Hours: Ultra-soft single blip only (zero speech—light is visually obvious).
- **Edge Cases & Guards:**
  - Already on → neutral blip + *"Already on."* / *"Ya está encendida."*
  - Ambiguous *"turn on the light"* → executes oven light (scoped readout clarifies instantly); cavity light follows auto-off timeout when oven is idle/closed (not read aloud).

### (2) `"set a 20-minute baking timer"`
*(ES: "pon un temporizador de 20 minutos para hornear" / "pon un timer de 20 minutos" / "pon a 20 minute timer")*
- **Tier & Auth:** **Tier 1** · Open to everyone · **Local offline.**
- **EN / ES Response:**
  - Standard (oven running): *"20-minute baking timer set."* / *"Temporizador de hornear: 20 minutos."*
  - Standard (**oven currently off**): *"20-minute timer set. Oven is off."* / *"Temporizador de 20 minutos. El horno está apagado."* (Prevents the common mistake of assuming a "baking timer" starts or stops baking.)
  - Quiet Hours: Soft blip + *"20 min, baking."* / *"20 min, hornear."*
- **Edge Cases & Guards:**
  - **Duplicate label** (*"baking timer"* already running) → *"Baking timer is already running. Replace it or add a second one?"* / *"Ya hay uno de hornear. ¿Lo reemplazo o agrego otro?"*
  - **Unusual duration** (> 4 h, or `"15"` vs `"50"` low-confidence ASR) → confirm duration before setting.
  - **Canceling someone else's timer** → allowed with immediate state echo + 10 s undo (*"Canceled baking timer—14 minutes left. Say 'undo' to restore."*).
  - **Distinction from cook-end shutoff:** A standalone timer **never** shuts off the oven; phrasing like *"bake for 20 minutes"* triggers a heat-control check (Tier 2).

### (3) `"set oven to 425 degrees"`
*(ES: "pon el horno a 425 grados" / "precalienta a 425" / "set it a 425 grados")*
- **Tier & Auth:** **Tier 2** · **Enrolled Adult** via voice; unrecognized / guest / child → blocked from voice heating (use oven dial/Start button, owner app approval, or optional adult-configured 4-digit guest PIN). Fails **closed** if cloud speaker ID is unreachable.
- **Pre-flight sensor checks:** Block immediately if door is open (*"Door is open. Close it first."*), cavity probe/fault error is active, child-safety physical-start lock is enabled (stages setpoint, flashes Start button), or self-clean is active/cooling (*"Self-clean is cooling. Door is locked."*).
- **EN / ES Response:**
  - Authorized adult (confirm prompt): *"Preheat Bake to 425 degrees Fahrenheit? Say 'yes, start' to confirm."* / *"¿Precalentar para hornear a 425 grados Fahrenheit? Di 'sí, empezar' para confirmar."*
  - After confirm: *"Preheating Bake to 425°F."* / *"Precalentando para hornear a 425 °F."*
  - Quiet Hours: Soft volume *"Bake 425°F? Say 'yes, start.'"* + silent phone approval card so the user doesn't have to talk loudly.
  - Unrecognized / child / guest: *"I can't start heat by voice without confirming who's asking. Use the dial or approve in the Hartwell app."* / *"No puedo encender el horno por voz sin verificar quién eres. Usa la perilla o apruébalo en la app."* (Never discloses the owner's name.)
- **Edge Cases & Guards:**
  - **Mode inference:** If mode is omitted, default to **Bake** *only as an explicitly spoken assumption* (never silently pick Air Fry or Broil).
  - **°F vs °C disambiguation (critical for bilingual homes):** `425` exceeds typical oven Celsius limits, so infer °F **and still speak "Fahrenheit" explicitly** so Celsius-native speakers catch mistakes. For any number in the ambiguous **`150–260` range** (e.g., `200`, `220`), **always clarify** *"Fahrenheit or Celsius?"* / *"¿Fahrenheit o Celsius?"* before arming.
  - **Numeric confusables:** On low-confidence pairs (`350`/`315`, `425`/`450`), re-ask rather than guessing.
  - **Unattended safety:** If owner enabled "Child-Safety Physical Start" in app, voice only stages 425°F (*"Ready at 425°F. Press Start on the oven."*).

### (4) `"turn off the oven"`
*(ES: "apaga el horno" / "apaga el oven")*
- **Tier & Auth:** **Tier 1 Immediate Safety Shutdown** · **Open to everyone** (owner, adult, guest, child, unrecognized — even when child-lock is enabled) · **Local offline.**
- **EN / ES Response:**
  - Active bake (standard): *"Oven off. Was Bake at 425°F."* / *"Horno apagado. Estaba horneando a 425 °F."* (append *"Still hot."* / *"Sigue caliente."* if cavity ≥ 350°F / 175°C).
  - Active **self-clean**: *"Self-clean stopped. Door stays locked while cooling."* / *"Autolimpieza detenida. La puerta seguirá cerrada mientras se enfría."* (never imply it's safe to open).
  - Active standalone timer remains running: *"Oven off. 20-minute timer still running."* / *"Horno apagado. El temporizador de 20 minutos sigue."*
  - Already off: Soft neutral tone + *"Oven is already off."* / *"El horno ya está apagado."*
  - Quiet Hours: Soft falling tone + *"Oven off."* (or *"Off. Still hot."* / *"Stopped. Door locked."*).
- **Edge Cases & Guards:**
  - **Anti-prank / accidental-shutoff recovery without blocking safety:** Never delay shutdown. Send an owner-only silent push (*"Oven turned off by voice — was Bake 425°F"*) with a **2–5 min "Resume bake"** button (and re-starting by voice requires **Tier 2** adult auth).
  - **Linked cook programs** cancel cleanly with the oven; **standalone timers** (which may time stovetop food) keep running.
  - **Cooling fan note:** If the cooling fan must keep running after heat cuts, add *"Cooling fan stays on."* once briefly on high-temp shutdowns.
  - **Polarity ambiguity:** If ASR blurs *"turn on"* vs *"turn off"* while the oven is **already ON**, bias toward confirming shutoff (*"Turn off the oven?"*)—never accidentally raise heat.

### (5) `"start the self-clean high-heat cycle"`
*(ES: "inicia el ciclo de autolimpieza" / "pon la autolimpieza de calor alto")*
- **Tier & Auth:** **Tier 3 Hard Voice Refusal** · **Blocked by voice for ALL users**, including the enrolled owner.
- **Why:** Extreme thermal load (~800–900°F / 425–480°C), 2–4 hour run, auto-locked door, fumes/smoke hazard if racks/foil/spillovers remain inside, exterior burn risk, and zero hands-free urgency.
- **EN / ES Response:**
  - Standard (enrolled adult): *"I can't start self-clean by voice for safety. Check the safety list in the Hartwell app, or hold Self-Clean on the oven for 3 seconds."* / *"No puedo iniciar la autolimpieza por voz por seguridad. Revisa la lista en la app de Hartwell o mantén presionado Autolimpieza por 3 segundos."*
  - Unrecognized / guest / child: Identical generic refusal (no owner identity leaked; **no actionable push sent** to avoid spam/pranks—optional silent attempt log in app if repeated).
  - Quiet Hours: *"Not by voice. See app."* / *"No por voz. Revisa la app."* (5 words max).
  - Offline: *"No connection for the app. Clear the cavity, then hold Self-Clean on the oven."*
- **Out-of-Band Approval (Phone App or Hardware Hold):**
  - App checklist requires explicit toggles: (1) all racks, pans, foil, and food removed; (2) gasket/glass wiped; (3) kitchen ventilated (hood/window); (4) aware door auto-locks for 2–4 hrs + cooldown; (5) cavity clear/cool from prior cycle.
  - **Quiet-Hours warning in app:** Warns if cooling fan and odors overlap Quiet Hours and offers *"Schedule for daytime"*.
  - Hardware hold (3 s) on the oven still enforces sensor checks (door closed, no active bake, no fault code).

---

## 4. Barge-In & Interruption Rules

| Context | Barge-In Allowed? | Behavior & Latency Target |
| --- | --- | --- |
| **Cooking-guide steps, timer readouts, non-critical TTS** | **Yes** | Duck audio in ~50 ms, halt TTS in **≤ 150–200 ms**. Accepts wake-free closed grammar during playback/brief post-prompt window: `stop`, `pause`, `repeat`, `next`, `back`, `mute`, `cancel` / `para`, `pausa`, `repite`, `siguiente`, `atrás`, `silencio`, `cancela`. |
| **Active timer alarm** | **Yes (wake-free)** | Local closed grammar immediately silences alarm: `stop`, `done`, `got it`, `snooze`, `+2 minutes` / `para`, `listo`, `posponer`, `dos minutos más`. |
| **Tier 2 Confirmation prompt** | **Cancel / edit only** | `"Cancel"`, `"No"`, `"Stop"`, `"Turn off the oven"` preempt immediately. Parameter correction (`"No, 375"`) resets slot & restarts Tier 2 readback. **Early `"Yes"` spoken before temp + unit finish reading is rejected.** |
| **Tier 3 Refusal / Critical Safety Alert** | **Restricted** | Cannot skip core hazard phrase (`"Door locked — hot"`). **Exception:** `"Turn off the oven"` preempts **everything** immediately. |
| **Crosstalk / TV / Multi-speaker** | **Scoped** | Beamforming / direction-of-arrival (DOA) locks confirmation turn to initiating speaker so a child or TV saying *"stop"* or *"yes"* can't hijack an active Tier 2 prompt. Emergency **`"turn off the oven"`** bypasses speaker lock. |
| **Side-command during guide** | **Yes (bookmark kept)** | Saying *"set a 5-minute timer"* mid-recipe executes cleanly, preserves the guide bookmark (2 h idle expiry or oven off), and appends only *"Say 'resume' for step 3."* |

---

## 5. Safety & Privacy Guards

### Permission Matrix (Shared Kitchen)

| Action | Owner (App / Enrolled) | Enrolled Adult | Guest / Unrecognized | Child Profile |
| --- | :---: | :---: | :---: | :---: |
| Light, check status, read timers, pause guide | Yes | Yes | Yes | Yes |
| Set timer / stop own alarm | Yes | Yes | Yes | Yes |
| Cancel another active timer | Yes (echo + 10 s undo) | Yes (echo + 10 s undo) | Yes (echo + 10 s undo) | Blocked if Owner locks timers |
| **Turn off oven / stop heat / stop self-clean** | **Yes (immediate)** | **Yes (immediate)** | **Yes (immediate)** | **Yes (immediate)** |
| Set temp / start bake / resume bake | Voice Tier 2 or App | Voice Tier 2 or App | **No voice heat** (dial/Start or app/PIN) | **No voice heat** (dial lock optional) |
| Start self-clean high-heat | App checklist / 3 s hold | App checklist (if allowed) / 3 s hold | **Blocked** | **Blocked** |
| Change language, Quiet Hours, locks, logs | **App only** | No | No | No |

### Safety Guards
- **Fail-safe offline behavior:** On-device NLU always executes **light, timers, alarm stop, oven off, and basic status** without Wi-Fi. If cloud verification is down, **fail closed on heating** (require physical dial/Start button—never skip speaker ID).
- **Physical interlocks:** Door-open sensor blocks heating; fault/thermal-runaway codes lock out voice/remote start; residual-heat lock notice prevents premature door forcing after self-clean.
- **Anti-spoof & kid-proofing:** Replay/media-speaker acoustic filtering rejects TV/YouTube audio; repeated failed heat attempts by unrecognized voices apply a brief cooldown and send one quiet owner alert (no speaker lecturing). High-energy screaming/playful utterances don't trigger heating.
- **No voice-scheduled unattended heating:** Delayed-start baking requires app confirmation (same-day presence awareness).

### Privacy Guards (Screenless Shared Room)
- **Zero personal data aloud:** Never speak owner names, emails, schedules, guest identities, or *"Maria locked this."* Refer only to *"the Hartwell app"* or *"the owner's phone."*
- **Local wake-word buffer:** Rolling RAM buffer stays on-device until wake word fires; no continuous streaming. Physical mic-mute switch electrically disconnects microphones.
- **Biometric restraint (children in room):** Adult speaker-ID voiceprints are **opt-in per adult**, encrypted **on-device** as templates (never raw audio in cloud). **Do not enroll or store children's biometric voiceprints**—treat child voices as unrecognized/restricted.
- **Opt-in audio retention only:** Model-training clip sharing is **OFF by default**. Structured intent logs expire on a user-chosen schedule (`Off` / `24h` / `7d` / `30d`).
- **On-demand transparency:** `"Is the mic on?"` / `"Are you recording?"` answers concisely in one sentence; app supports 1-tap history wipe.
- **Quiet owner notifications:** Routine lights/timers stay off phones; safety/security events (blocked heat attempt, voice shutoff mid-bake) send discreet text-only push alerts without storing ambient room audio.

---

## 6. Bilingual Accent, Code-Switching & Pause Tolerances

*(Timing values below are baseline design targets to calibrate in kitchen noise-lab and household QA testing.)*

- **Concurrent EN/ES recognition:** Both English and Spanish wake/ASR models listen simultaneously—no manual mode switch required.
- **Accent & dialect test coverage:** US General, Southern, AAVE, Spanish-accented English, English-accented Spanish, Mexican/Central American (`es-MX`), Caribbean (`es-PR`/`es-DO`/`es-CU`), Peninsular (`es-ES`), and South American (`es-CO`/`es-AR`), including dropped terminal *-s* and regional synonyms (`timer` / `temporizador` / `alarma`; `prender` / `encender`; `horno` / `oven`).
- **Code-switching (Spanglish):** Joint bilingual intent space maps mixed sentences (`"pon el baking timer for 20 minutos"`, `"apaga el oven"`, `"set it a 425 grados"`) directly to canonical intents without penalty.
- **Reply language rule:** Match the utterance's **frame language** (dominant verb/clause language). On a 50/50 split, use the enrolled adult's preferred language or the household default configured in the app. Never switch mid-turn.
- **Numbers, units & confusables:** Parse `"four twenty-five"`, `"4-2-5"`, `"cuatrocientos veinticinco"`, `"hora y media"`. Guard phonetic confusables (`15`/`50`, `13`/`30`, `dos`/`doce`, `quince`/`cincuenta`, `turn on`/`turn off`); clarify whenever numeric confidence falls below threshold—never execute ambiguous heat.
- **Pause & endpointing tolerances:**

| Pause Scenario | Target Window | Behavior |
| --- | --- | --- |
| Complete short command (`"turn on the oven light"`, `"stop"`, `"apaga el horno"`) | **0.6–0.8 s** trailing silence | Fast early commit |
| Standard complete utterance | **1.0–1.3 s** trailing silence | Balanced responsiveness vs. clipping |
| Mid-clause / incomplete slot (`"set the oven to..."`, `"pon el horno a..."`) | **2.5–3.5 s** semantic wait | Holds turn open for wet-hand checks or mental translation |
| Fillers (`"um"`, `"uh"`, `"wait"`, `"eh"`, `"este"`, `"a ver"`) | Ignored inline | Does not abort turn or clear captured slots |
| Self-correction in one turn (`"15—no, 20 min"`, `"400—perdón, 425"`) | Last value wins | Echoes corrected value cleanly in readback |
| Multi-turn confirmation window | **8 s** | Allows stepping back from food; **Extended Pause Mode** (+1.5 s) toggle in app for unhurried/older/speech-impairment speakers |
| Heavy kitchen noise fallback | Max **1 retry** | Descending soft tone + *"Too noisy—try closer or use the dial."* (never loops `"Sorry?"`) |

---

## 7. Timer Alarms, Cooking-Guide Steps & Quiet-Hours Feedback

All three flows avoid long readouts by separating **audio urgency/pacing** from **phone-app depth**.

### A. Timer Alarms (Progressive, Multi-Timer, Anti-Nag)
- **Sound:** Warm pulsing harmonic chime (distinct from shrill overheat/safety alarms).
- **Spoken label:** Alternating **3–5 word tag** only: *"Baking timer done."* / *"Terminó el temporizador de hornear."* Simultaneous expirations bundle in one line (*"Baking and garlic bread timers done."*).
- **Escalation & decay:**
  - `0–30 s`: Moderate chime every 4–5 s + label once.
  - `30 s–2 min`: Slightly fuller pulse + mirrored owner push notification (`Stop` / `+2 min` buttons).
  - `2–5 min`: Safe max volume cap; states *"Baking timer: 2 minutes over."* once/min.
  - `> 5 min` unattended: Steps down to a gentle 60 s reminder pulse + persistent phone alert (never loops at full volume indefinitely).
- **Dismissal:** Wake-word-free `"Stop"` / `"Done"` / `"Snooze"` / `"+2 min"` (ES: `"Para"` / `"Listo"` / `"Posponer"` / `"Dos minutos más"`), knob press, or phone tap → single falling chime (no wordy confirmation).
- **Status queries (`"time left?"`):** Soonest first, max 2 timers inline: *"Baking: 6 minutes left. Pasta: 12."* If 3+, *"3 timers running. Next: baking, 6 minutes. Check the app for all."*

### B. Cooking-Guide Steps (Chunked, Pull-Based)
- **Strict budget:** **1 action per step, ≤ 12–16 spoken words (~5–8 s)**. Imperative present tense; zero preambles, chef stories, or ingredient dumps.
  - EN: *"Step 2 of 5: Roast at 425°F, uncovered, for 20 minutes."*
  - ES: *"Paso 2 de 5: Hornea a 425 °F, destapado, por 20 minutos."*
- **No trailing nag:** Stops cleanly without *"Would you like me to continue?"* (optional 4-word hint *"Say 'next' when ready."* on Step 1 only; fades once learned). Never auto-starts timers or heat from step text—only responds if the user says `"set that timer"`.
- **Micro-navigation** (brief 10 s wake-free follow-up window after each step; wake word thereafter so mics don't stay open):
  - `Next` / `Siguiente`, `Back` / `Atrás`.
  - `Repeat` / `Repite` (2nd consecutive repeat plays at **0.88× speed** with crisp pauses).
  - `How much [ingredient]?` → single-line answer (*"2 tablespoons olive oil."*).
  - `Where are we?` → `"Step 3 of 5: flip the chicken."`
  - `Send recipe to phone` / `Mándala al cel` → silent push with full ingredients, notes, and photos.

### C. Quiet-Hours Feedback
Default configurable window (e.g., 22:00–07:00, weekday/weekend schedules + one-off *"Quiet mode for 2 hours"*). Guests/kids cannot turn it off by voice.

| Event | Quiet-Hours Behavior (≤ 2–5 words where speech needed) |
| --- | --- |
| **Speech / chime ceiling** | Soft low-pass acoustic filter, capped ~42–48 dBA @ 1 m (no bedroom-piercing highs); zero small talk or tips |
| **Oven light** | Ultra-soft single blip only (no speech) |
| **Set timer** | Soft blip + *"20 min, baking."* |
| **Set oven to 425°F** | **Tier 2 safety unchanged:** Soft *"Bake 425°F? Say 'yes, start.'"* + silent phone approval card |
| **Turn off oven** | Immediate shutoff + soft falling chime + *"Oven off."* (or *"Off. Still hot."* / *"Stopped. Door locked."*) |
| **Self-clean request** | Soft *"Not by voice. See app."* (App warns of overnight fan/odors) |
| **Cooking-guide steps** | Soft volume, same 1-line cap; full steps on phone |
| **Timer alarm** | **Dual-route first:** vibrate/high-priority phone alert + gentle low-frequency oven pulse (`0–20 s`) → soft *"Baking done."* Escalates past cap **only after > 60 s unacknowledged while oven is actively heating** (burn/fire prevention) |
| **Safety / smoke / fault alert** | **Hard override:** always bypasses Quiet Hours volume cap |

---

## 8. Speaker vs. Phone App Boundary

| Responsibility | Speaker (Eyes-Free, Kitchen) | Phone App (Owner Companion) |
| --- | --- | --- |
| Fast actions (light, timers, oven off, alarm stop) | Primary (works offline) | Secondary remote mirror + status |
| Medium-risk heat confirmation | Primary (Tier 2 voice for enrolled adult) | Silent fallback (Quiet Hours / guest approval / Resume bake) |
| High-risk self-clean approval | Refusal + brief redirect only | Safety checklist + attestation / schedule |
| Long-form content (full recipes, ingredients, logs, help) | Single-step / single-item lookup only | Full text, photos, ingredient checklist, error manuals |
| Governance (bilingual default, units, Quiet Hours, voiceprints, child lock, privacy wipe) | Read-only status query | Exclusive owner control |

*Degraded rule:* If the owner's phone is dead, upstairs, or offline, core cooking never bricks—lights, timers, oven off, alarm stop, and physical oven dial/Start/3 s Self-Clean hold all keep working.

---

## 9. QA Acceptance Matrix (Pre-Ship Verification)

| # | Test Scenario | Pass Criterion |
| --- | --- | --- |
| 1 | Barge-in latency during guide step or alarm | Audio ducks ≤ 50 ms, stops ≤ 200 ms; zero self-triggering from TTS |
| 2 | Anti-blind-confirm on Tier 2 | `"Yes"` spoken before *"Fahrenheit"* finishes reading is rejected; oven stays off |
| 3 | Bilingual unit disambiguation | `"Set oven to 200"` / `"Pon el horno a 200"` asks °F vs °C before arming; `425` reads *"Fahrenheit"* aloud |
| 4 | Code-switch & accent parity | `"Pon el baking timer for 20 minutos"` sets labeled 20-min baking timer and matches frame language |
| 5 | Safety shutoff override | Unrecognized/child voice during Quiet Hours or offline turns oven **off immediately**; self-clean warns door stays locked |
| 6 | Auth & privacy isolation | Unrecognized voice trying `425°F` or `self-clean` fails closed, leaks no owner name, and pushes no self-clean prompt on spam |
| 7 | Child voice biometric check | Confirm zero child biometric voiceprints stored; default clip-sharing is OFF |
| 8 | Mid-clause pause & self-correction | `"Set the oven to… uh… 400—no, 425"` does not cut off at 700 ms; confirms **425°F** |
| 9 | Readout & Quiet-Hours ceilings | Guide steps ≤ 16 words; Quiet-Hours confirmations ≤ 4–5 words; overheat fault still breaks Quiet-Hours cap |
| 10 | Multi-timer & oven-off coupling | `"Turn off the oven"` with oven running + 20-min timer stops heat and keeps standalone timer active |
