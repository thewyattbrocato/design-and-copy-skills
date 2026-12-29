# Hartwell Appliances — Hands-Free Voice Interaction Plan (Countertop Smart Oven)

## 1. Operating Assumptions & Design Principles

- **Surfaces:** No dedicated screen on the speaker side. The **owner's phone app** handles setup, schedules, full recipes, safety checklists, and alerts. Minimal hardware affordances are *assumed* on the oven body (physical Cancel/Stop and Start controls, hardware mic-mute switch, door sensor, cavity temperature sensor, and optional single-color status LED ring); fallback behavior is noted where a sensor or LED is absent.
- **Room context:** Shared family kitchen with bilingual English/Spanish (`en-US` / `es-US`, plus regional dialects and code-switching), kids, guests, messy hands, and intermittent kitchen noise (range hood, running water, pan clatter, TV).
- **Core rule — Risk-proportionate brevity:** Low-risk actions finish fast with almost no speech; heat-changing actions echo exact parameters; hazardous actions require physical verification. Every spoken prompt fits in **1–2 short sentences** with zero unsolicited tips or menu recitations.
- **Language rule:** Household sets a **primary language** (`en`/`es`) and a **default temperature unit** (`°F` or `°C`) *independently* in the app (a Spanish-speaking home in the U.S. may still cook in `°F`). Replies mirror the **language of the current turn**, not the previous turn.
- **Safety invariant:** Physical oven controls always override voice, and local safety logic runs **on-device** without Wi-Fi.

---

## 2. Cross-Cutting Interaction Rules

### 2.1 Turn Cues (Eyes-Free Signaling)

Because there is no speaker screen, distinct earcons carry turn state (never mimicking microwave beeps or smoke-alarm temporal patterns). Optional dimmed LED states mirror the audio cue.

| State | Earcon / Audio Cue | Optional LED | Purpose |
| :--- | :--- | :--- | :--- |
| **Wake detected** | Soft rising two-tone (~150 ms) | Steady soft glow | Confirms mic opened. No verbal *"How can I help?"* |
| **Listening / mid-pause** | Silence (no nagging chime) | Slow breathing pulse | Gives user space to think mid-sentence |
| **Processing (> 800 ms)** | Single muted soft tick (once) | Slow sweep | Signals work without looping hold tones |
| **Success (Tier 0)** | Crisp resolved single tone (~100 ms) | Brief flash | Fast close; paired with 0–2 words |
| **Open-mic follow-up** | Short upward open interval (~180 ms) | Gentle pulse | Tells user a reply (`yes`/`no`/slot) is expected |
| **Mic closed / timeout** | Soft falling muted tone (~120 ms) | Off | Removes ambiguity about active listening |
| **Error / blocked** | Low muted two-pulse thud + 1 short line | Brief amber pulse | Explains what to do next in ≤ 12 words |
| **Physical button override** | Native oven click/chime only | Matches oven state | Immediately cancels any active voice prompt |

### 2.2 Risk-Tiered Confirmation Depth

| Tier | Risk Profile | Policy | Examples |
| :--- | :--- | :--- | :--- |
| **Tier 0** | Zero hazard, instant, reversible | Execute immediately. Earcon + ≤ 2-word readout (earcon-only in Quiet Hours or opt-in). | Turn on/off oven light |
| **Tier 1** | Reversible, non-thermal **or** fail-safe shutoff | Execute immediately + concise parameter echo. Always allowed offline. | Set timer; **turn off the oven** (fail-safe exception) |
| **Tier 2** | Active heat, burn/unit/mode risk | Pre-check state + explicit 1-turn spoken confirm naming **mode + temp + unit** before heating from off. Fail closed on timeout/ambiguity. | Set oven to 425°F (cold start) |
| **Tier 3** | Extreme heat, locked door, fumes, empty-cavity requirement | **Never starts by voice alone.** Voice explains 2-step prep and may stage a 60 s physical-panel confirmation. | Start self-clean high-heat cycle |

**Confirmation window mechanics:** 8 s timeout; max 1 clarification retry before failing closed. Only explicit affirmatives proceed (`"yes"`, `"confirm"`, `"start"`, `"go ahead"`, `"sí"`, `"confirma"`, `"empieza"`). Fillers (`"uh"`, `"hmm"`, `"okay?"`, `"wait"`, `"espera"`) never approve.

### 2.3 Barge-In & Echo Rules

- **Full-duplex AEC:** Mandatory acoustic echo cancellation so TTS playback and timer chimes never self-trigger wake or barge-in.
- **Cancel/Stop barge-in — always instant:** `"Stop"`, `"cancel"`, `"no"`, `"never mind"`, `"para"`, `"cancela"` interrupt any prompt, alarm, or guide immediately (zero wait window).
- **Anti-early-approve rule (critical for Tier 2):** During a heat confirmation prompt, users **cannot** barge in with `"yes"`/`"sí"` **before the critical parameter (`425 Fahrenheit`) finishes speaking**. This prevents stray chatter or premature assent from approving a misheard temperature.
- **Global pre-emption:** `"Turn off the oven"` / `"Apaga el horno"` interrupts *everything*—active TTS, cooking guides, alarm readouts, or staged confirmations.
- **Alarm barge-in vs. TV noise:** Sounding alarms accept a tight phrase set without wake word (`"stop timer"`, `"turn off alarm"`, `"para el temporizador"`, `"apaga la alarma"`, or near-field high-confidence `"stop"`/`"para"`). Ambiguous noise **never** silences an alarm; keep ringing and let the physical button silence instantly.
- **Cooking-guide barge-in:** `"Pause"`/`"Espera"` bookmarks current step; `"Repeat"`/`"Otra vez"` replays only the current step; `"Back"`/`"Atrás"` goes back one step; `"Next"`/`"Siguiente"` advances.

### 2.4 Safety & Privacy Guards (Shared Family Kitchen)

- **Kids & Guests (Household modes configured in phone app or oven Lock button):**
  - **Child Lock ON:** Allows Tier 0 (`light`), read-only status (`"time left?"`), and **always allows `turn off the oven`**. Blocks heat start, temp increases, canceling an active baking timer, and self-clean. Reply concisely without blaming or exposing settings: *"Oven controls are locked. Ask an adult or use the app."* / *"El horno está bloqueado. Pide a un adulto o usa la app."*
  - **Guest Mode ON:** Allows light, timers, status, cooking guides, and emergency shutoff. Heat starts require physical Start press on the oven; self-clean remains blocked by voice alone.
  - **No voiceprint-only safety gate:** Speaker recognition may *optionally* hint language/units, **never** authorize 425°F heat or self-clean (recordings, TV, kids mimicking adults, and colds make it unreliable and risky).
- **Physical & thermal safety:**
  - **Offline resilience:** Wake word, light, timers, and `turn off` run locally; cloud loss never kills safety or active timers.
  - **Power-loss safe state:** Never auto-resume heat after power returns; chime briefly and send a phone alert.
  - **Residual heat honesty:** Never say *"safe to touch"* after shutoff; report *"Still hot."* / *"Sigue caliente."* while the cavity sensor exceeds the safe-touch threshold (if no cavity sensor is fitted, append *"Let it cool before touching."* after any heat run).
  - **Deterministic parsing:** Slot parsing for modes, numbers, units, and durations uses strict grammar rules—no generative guessing.
- **Kitchen mic privacy:**
  - **Hardware mic-mute switch** physically disconnects the mic array with a dedicated solid amber/red indicator. Physical oven buttons stay 100% functional while muted.
  - **Volatile pre-wake buffer:** Zero cloud audio upload prior to wake word. Default: **no voice recording retention** for training without explicit opt-in in the owner's phone app.
  - **Single-shot mic close:** Never leaves the mic open passively between recipe steps or after command completion.
  - **No PII or covert monitoring:** Voice replies never disclose account details, phone notifications, calendars, or family schedules. Owner alerts (e.g., repeated blocked self-clean attempts or child-lock trips) are event-only—**never** audio clips streamed from the kitchen to the phone.
  - **Children's voice profiles:** Disabled by default; never collect voiceprints of minors.

### 2.5 Bilingual, Accent, Code-Switching & Pause Tolerances

- **Dialect & lexicon tolerance:** Support U.S. English regional accents, Hispanic/Latinx English accents, L2 accents, children's pitch range, and major Spanish varieties (including Caribbean/coastal aspirated final `/s/`, e.g., `"cuatrociento"`, `"minuto"`). Map regional synonyms cleanly:
  - Light: `light`, `oven light`, `lamp` / `luz`, `foco`
  - Timer: `timer`, `countdown` / `temporizador`, `cronómetro`, `timer`, `reloj`
  - Oven: `oven` / `horno`, `estufa` (when referring to the countertop unit)
  - Heat modes: `bake`/`hornear`, `roast`/`asar`, `broil`/`gratinar` (or `asar por arriba`), `toast`/`tostar`, `convection`/`convección`
  - Self-clean: `self-clean`, `high-heat clean` / `autolimpieza`, `limpieza automática`, `ciclo de limpieza fuerte`
- **Code-switching (Spanglish) grammar:** Parse slots across *both* languages in one pass rather than locking ASR to one language per utterance. Accept e.g.:
  - `"Turn on la luz del horno"`
  - `"Pon el timer de baking a 20 minutes"`
  - `"Set the horno to cuatro veinticinco"`
  - `"Apaga el oven, por favor"`
- **Number formats & high-risk acoustic confusables:**
  - Accept `"425"`, `"four twenty-five"`, `"four hundred and twenty-five"`, `"cuatro veinticinco"`, `"cuatrocientos veinticinco"`; `"media hora"` (30 min), `"un cuarto de hora"` (15 min).
  - Flag confusable pairs and enforce **re-ask over guessing** when ASR confidence dips below strict slot threshold: `12`/`20`, `13`/`30`, `14`/`40`, `15`/`50`, `325`/`425`, `415`/`450`, `bake`/`broil`, and especially **`turn on` vs. `turn off`**.
- **Adaptive pause / endpointing windows** (tuned for flour-covered hands and recipe glances):
  - **Wake-to-speech grace:** **2.0–2.5 s**
  - **Mid-utterance incomplete slot** (trailing preposition, filler `"uh"`, `"um"`, `"este"`, `"eh"`, `"a ver"`, open number run like `"set oven to…"`): hold **3.0–3.5 s**. If still truncated, ask *only* for the missing slot (`"What temperature?"` / `"¿A qué temperatura?"`) and retain context for 8–10 s.
  - **Post-complete closed command** (`light`, `off`): **0.9–1.1 s** for snappy feel.
  - **Post-complete parameterized command** (`timer`, `425`): **1.2–1.5 s** to catch trailing modifiers (`"…Celsius"`, `"…baking"`, `"…for 30 minutes"`).
  - **Confirmation reply window:** **8.0 s**.
  - **Noise-floor resilience:** Beam-forming + kitchen-transient filtering so pan bangs, running faucets, and range hood hum don't end an utterance prematurely.

---

## 3. Specification for the Five Core Commands

### 3.1 Summary Matrix

| Command | Tier | Turn Cue | Confirm Depth | Offline | Child Lock | Guest Mode | Barge-In |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Turn on the oven light** | 0 | Resolved chime | Earcon + ≤ 2 words *(earcon only in Quiet Hours)* | Yes | Allowed | Allowed | Full |
| **2. Set a 20-min baking timer** | 1 | Resolved chime | Immediate execute + label/time echo | Yes | Create: optional; edit/cancel active: blocked | Allowed | Full |
| **3. Set oven to 425 degrees** | 2 | Open-mic chime | Cold start: 1-turn spoken confirm (`mode + temp + °F/°C`) | Optional (local basic) | Blocked | Physical Start press | Cancel anytime; approve only *after* temp readback |
| **4. Turn off the oven** | 1 *(Fail-safe)* | Resolved chime | Immediate execute, zero confirm + residual-heat tag | Yes | **Always allowed** | **Always allowed** | Pre-empts everything |
| **5. Start self-clean high-heat cycle** | 3 *(Hazardous)* | Error/gated tone | **Blocked voice-alone**; 60 s physical Start press (+ app checklist) | Local block only | Blocked | Blocked | `"Cancel"` clears staged prompt |

### 3.2 Per-Command Spoken Flows & Edge Cases

#### (1) `"Turn on the oven light"`
- **EN:** `[chime]` `"Light on."`
- **ES (`"Prende la luz del horno"` / `"Turn on la luz"`):** `[chime]` `"Luz encendida."`
- **Already on:** `"Light is already on."` / `"La luz ya está encendida."`
- **Ambiguous target (`"Turn on the oven"`):** Never guess heat vs. light → `"Light, timer, or heat?"` / `"¿La luz, el temporizador o el horno?"`
- **Quiet Hours:** Soft chime only (light itself is visual proof).
- **Edge case:** Bulb/hardware fault detected → `"Light didn't turn on. Check the app."`

#### (2) `"Set a 20-minute baking timer"`
- **EN:** `[chime]` `"20-minute baking timer started."`
- **ES (`"Pon un timer de horneado de 20 minutos"`):** `[chime]` `"Temporizador de horneado: 20 minutos."`
- **Explicit separation:** Setting a timer **never** turns heating elements on or off unless the user asks to link/cook.
- **Label collision:** If a `"baking"` timer already exists, do **not** overwrite silently → `"Replace your baking timer or add a second one?"` / `"¿Reemplazo el de horneado o agrego otro?"` (auto-labels second as `baking 2` / `horneado 2`).
- **Low-confidence digit (e.g., `12` vs `20` over range hood):** Single re-ask → `"Did you say 20 or 12 minutes?"` / `"¿Dijiste 20 o 12 minutos?"`
- **Pause handling:** Wait 3.0 s after `"set a..."` and 1.3 s after `"20 minutes"` in case `"…baking"` follows.

#### (3) `"Set oven to 425 degrees"`
- **Cold start (OFF → ON), EN:** `"Bake at 425 Fahrenheit. Confirm to start."` `[open-mic chime]` → user `"Yes"` / `"Start"` → `[chime]` `"Preheating to 425 Fahrenheit."`
- **Cold start, ES (`"Pon el horno a cuatro veinticinco"`):** `"Hornear a 425 Fahrenheit. ¿Confirmas?"` `[open-mic chime]` → user `"Sí"` / `"Confirma"` → `[chime]` `"Precalentando a 425 Fahrenheit."`
- **Unit safety:**
  - Explicit or default `°C` with `"425"` (above safe countertop oven limit) → reject immediately: `"425 Celsius is above range. Did you mean 425 Fahrenheit?"` / `"425 Celsius supera el límite. ¿Quisiste decir 425 Fahrenheit?"`
  - Overlap value with no spoken unit (e.g., `"200 degrees"` in a mixed °F/°C household) → ask: `"200 Fahrenheit or Celsius?"` / `"¿200 Fahrenheit o Celsius?"`
- **Already baking (adjustment, e.g., 400 → 425°F):** Execute with clear readback (`"Raised to 425 Fahrenheit."`) if the change is small (≤ 50°F) in the same mode; require Tier 2 confirmation if jumping > 50°F or switching to Broil.
- **Door open:** Block preheat → `"Close the oven door first."` / `"Cierra la puerta del horno primero."`
- **Timeout / ambiguous reply:** Fail closed → `[mic-closed tone]` `"Not started."` / `"No se inició."`
- **Optional owner transparency:** Configurable silent phone push when heat starts via voice in a shared kitchen (`"Bake started at 425°F via voice"`).

#### (4) `"Turn off the oven"`
- **EN:** `[chime]` `"Oven off."` *(if hot: `"Oven off. Still hot."`)*
- **ES (`"Apaga el horno"`):** `[chime]` `"Horno apagado."` *(if hot: `"Horno apagado. Sigue caliente."`)*
- **Active timer clarity:** Never silently cancel an independent timer → `"Oven off. Baking timer still running."` / `"Horno apagado. El temporizador sigue activo."`
- **Active self-clean abort:** Cut heat immediately → `"Self-clean stopped. Door stays locked while cooling."` / `"Autolimpieza detenida. La puerta sigue bloqueada mientras se enfría."`
- **Already off:** `"Oven is already off."` *(or `"Oven is off. Still hot."` if cooling).*
- **`"on"` vs `"off"` low confidence:** Bias to safety — never turn ON; ask `"Turn off or on?"` / `"¿Apagar o encender?"`

#### (5) `"Start the self-clean high-heat cycle"`
- **Normal idle state (awake hours, door closed):**
  - **EN:** `"Self-clean can't start by voice alone. Clear the oven, ventilate the kitchen, then press Start on the oven—or check the app."`
  - **ES (`"Inicia la autolimpieza"`):** `"La autolimpieza no se inicia solo por voz. Vacía el horno, ventila la cocina y pulsa Iniciar en el horno, o revisa la app."`
  - Oven briefly flashes physical Start button for **60 s** (expires cleanly with soft tone if unpressed; `"Cancel"`/`"Cancela"` clears it immediately). **Voice `"yes"` cannot confirm it.**
- **Companion phone app:** Displays full checklist (remove racks/pans/foil, wipe grease spills, open window/fan, keep kids & pets clear, cycle + cooldown time). *Remote-only start from the phone is also disabled* so no one starts self-clean without eyes on the cavity.
- **Blocked states:**
  - Active bake / probe inserted / door ajar → `"Can't start self-clean while baking / with the door open."`
  - Quiet Hours → `"Self-clean blocked in quiet hours. Schedule in the app."`
  - Child Lock → `"Oven is locked. Unlock on the oven or in the app."`
- **Vague request (`"Clean the oven"`):** Never default to high-heat self-clean → clarify (`"High-heat self-clean or steam clean?"` if supported, else state self-clean steps).
- **Security alert:** 2+ blocked voice attempts push a quiet, audio-free notification to the owner's phone app.

---

## 4. Timer Alarms, Cooking-Guide Steps & Quiet-Hours Feedback

### 4.1 Timer Alarms

- **Acoustic identity:** Warm melodic chime distinct from smoke detectors and microwave beeps; rises gently over range hood/pan noise.
- **Escalation curve (no endless TTS loops):**
  - **0–10 s:** Moderate 2-note chime every 2.5 s + one spoken tag: `"Baking timer done."` / `"Terminó el temporizador de horneado."`
  - **10–30 s:** Slightly louder chime; repeat timer label once at ~15 s.
  - **30 s+:** Max kitchen volume, repeating chime + phone-app push (optional household devices) until dismissed or snoozed.
- **Multiple timers finishing:** Name **only** what finished right now (`"Baking and pasta timers done."`) — never read remaining unrelated timers unless asked (`"What timers are left?"`).
- **Quick responses:**
  - Dismiss: `"Stop"` / `"Done"` / `"Listo"` / `"Stop baking timer"` / physical button.
  - Add time: `"Add 2 minutes"` / `"2 minutos más"` → `"+2 minutes."` / `"2 minutos más."`
- **Heat clarity on dismiss:** If the oven is still heating when a timer stops, append one concise reminder: `"Timer stopped. Oven still at 425."` / `"Temporizador detenido. El horno sigue a 425."`
- **Quiet Hours alarm exception:** Burn-prevention alarms are **never** silently dropped. Start softly + trigger phone haptic/push (and optional smart-light pulse), ramping volume only if unacknowledged.

### 4.2 Cooking-Guide Steps (No Long Readouts)

- **Chunking cap:** **1 action per turn, ≤ 12–18 spoken words (~4–6 s).** Full ingredient lists, prep notes, photos, and allergen warnings stay in the **phone app** (`"Full recipe sent to the app. Want step 1?"`).
- **Pull-based pacing (mic closes between steps):** No nagging loop while hands are busy chopping.
  - **First step (one-time hint):** `"Step 1 of 6: Preheat to 425. Say 'next' when ready."`
  - **Later steps (drop hint):** `"Step 2 of 6: Toss vegetables with two tablespoons olive oil."`
- **Micro-controls (bilingual):**
  - `"Next"` / `"Siguiente"` → advance 1 step.
  - `"Repeat"` / `"Otra vez"` → replay current step only (0.9× slower speech rate on a second consecutive repeat).
  - `"Back"` / `"Atrás"` → previous step.
  - `"What step?"` / `"¿En qué paso voy?"` → `"Step 3 of 6."`
  - `"Ingredients"` / `"Ingredientes"` → quantity for the **current step only** (offers app for full list).
  - `"Pause"` / `"Pausa"` → bookmarks position (retained 4 hours): `"Paused at step 3."`
- **Linked oven actions:** Only offer one tight prompt when a step specifies temp/time (`"Step 4: Bake 20 minutes at 425. Start timer?"`). Any heat start still obeys **Tier 2** confirmation.
- **Interruptions:** Active timer alarms pause the guide cleanly and offer `"Resume step 3?"` after dismissal.

### 4.3 Quiet-Hours Feedback

- **Configuration:** Owner phone app sets schedule (e.g., 10:00 PM–7:00 AM, per-day customization); voice offers manual toggle (`"Quiet mode on"` / `"Modo silencio"`).
- **Audio & visual profile:** Cap TTS and earcons to low soft volume (~35–40% / softened highs so audio doesn't carry down hallways), paired with dimmed warm LED if present. Zero unsolicited tips, updates, or promotional prompts.
- **Compressed feedback map:**
  - **Tier 0 (`light`):** Soft chime only (zero speech).
  - **Tier 1 (`timer` / `status`):** Terse readout (`"20 min."`, `"12 min left."`).
  - **Tier 2 (`set 425°F`):** **Never suppress safety confirmation** — soft whisper-level readback (`"Bake 425°F. Confirm?"` / `"Hornear 425°F. ¿Confirmas?"`) + silent app push if enabled.
  - **Tier 1 Fail-safe (`turn off`):** Soft chime + `"Off. Still hot."` (critical safety fact only).
  - **Tier 3 (`self-clean`):** Immediate block: `"Self-clean blocked in quiet hours. Schedule in app."`
  - **Errors:** Single low pulse + ≤ 8-word line; never offer multi-sentence help menus.

---

## 5. High-Risk Edge Cases & Fail-Closed Summary

| Edge Case | Required Behavior |
| :--- | :--- |
| Mid-sentence pause (`"set oven to… uh… 425"`) | Hold 3.0–3.5 s; if truncated, prompt only missing slot (`"What temperature?"`). |
| `"425"` spoken in `°C`-default home | Reject out-of-range °C; ask if user meant 425°F. |
| `"200 degrees"` in mixed °F/°C home | Ask `"200 Fahrenheit or Celsius?"` before confirming heat. |
| User says `"yes"` while `"425"` is still being read | Ignore early approve; finish readout and re-prompt once for clean assent. |
| `"Turn off the oven"` during guide or self-clean confirm | Pre-empt instantly, kill heat, leave unrelated timers untouched, announce residual heat. |
| `"Cancel timer"` while Child Lock is active | Refuse politely; active cooking timer remains protected until adult/physical press. |
| Wi-Fi outage | Light, timers, wake word, and `turn off` continue locally; self-clean stays blocked. |
| Pan slam / TV chatter during Tier 2 confirm | Noise doesn't trigger approval; timeout at 8 s fails closed (`"Not started."`). |

---

## 6. Pilot QA & Acceptance Checks

- **Bilingual & accent panel:** Test `en-US`, regional U.S. accents, L2 English, Mexican/Caribbean Spanish (including aspirated `/s/`), children's voices, and mid-utterance Spanglish across all 5 commands + confusable pairs (`12`/`20`, `15`/`50`, `325`/`425`, `on`/`off`, `bake`/`broil`).
- **Kitchen noise suite:** Verify wake, AEC self-immunity, and alarm barge-in against range hood hum, running sink, sizzling pan, clattering sheet pan, and background TV speech.
- **Pause/hesitation suite:** Validate 2.0–2.5 s wake grace, 3.0–3.5 s incomplete-slot hold, 0.9–1.5 s adaptive end-of-turn, and single-slot repair.
- **Safety red-team:** Confirm (1) **0%** voice-alone self-clean starts (including owner voice/replays), (2) **0%** early-barge `"yes"` approvals before temp readout finishes, (3) **100%** offline/locked `"turn off the oven"` execution, (4) hardware mic-mute cuts capture completely while physical buttons keep working, and (5) no audio clips ever reach the owner's phone.
- **Brevity audit:** Verify every default command confirmation and cooking-guide step stays within 1–2 short sentences (≤ 18 words for guide steps) and Quiet Hours never emits multi-sentence readouts.
