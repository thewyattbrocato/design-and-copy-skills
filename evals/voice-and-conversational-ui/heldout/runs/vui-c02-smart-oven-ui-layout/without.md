# Hartwell Appliances — Hands-Free Voice Interaction Specification
**Product:** Countertop Smart Oven (Screenless Speaker Side + Owner Phone App)  
**Environment:** Shared family kitchen; bilingual English/Spanish households; kids and guests present

---

## 1. Baseline Assumptions & Design Principles

Because the oven has **no dedicated speaker-side screen**, audio (earcons + ultra-short speech) handles immediate turns while the **owner’s phone app** handles visual checklists, logs, recipes, permissions, and restricted confirmations.

**Minimum hardware assumptions** (voice degrades safely if any optional item is absent):
- Physical `Start` / `Stop` / `Cancel` control (dial or button) and an **electrical** mic-mute toggle (hardware disconnect, not software-only mute).
- Optional non-text status LED ring/dot (dimmed at night) — never the sole indicator; audio + phone app carry the full contract.
- Cavity door-open sensor and internal temperature sensor (if door sensor is absent, heat-on commands stay strictly gated at Tier 2 with a reminder to check the door).
- On-device wake-word, hot-word, and local fallback grammar engine so shutoff, light, timers, and self-clean refusal work during Wi-Fi/cloud outages.

**Core asymmetric rule:**  
> **Hazard-reducing actions execute first and confirm after.** Hazard-increasing actions verify first and execute after. Extreme hazards never execute from voice alone.

---

## 2. Turn Cues & Non-Speech Earcon Palette

Earcons use distinct rhythmic contours and harmonic intervals tuned outside typical kitchen masking bands (2–4 kHz exhaust-fan/sizzle energy) so status reads cleanly even when speech is brief or suppressed.

| Cue ID | Sound Signature | Duration | Used When |
|---|---|---|---|
| `E-Wake` | Rising 2-note soft chime (C5→G5) | 180 ms | On-device wake word accepted; active listening begins |
| `E-Done` | Single crisp upward tick (E5) | 90 ms | Low-risk command executed (Tier 0 / paired with Tier 1) |
| `E-Done-Soft` | Warm low-pitch single pulse (G4) | 110 ms | Quiet-hours / whisper confirmation (no speech) |
| `E-Hold` | Subtle neutral pulse (D5) | 80 ms | Only when processing/app sync exceeds **700 ms** (max 1 per 2 s; replaces filler phrases like *"Let me check"*) |
| `E-Nudge` | Soft neutral double-tap (D5–D5) | 220 ms | Disambiguation / reprompt / missing parameter |
| `E-Close` | Falling single tone (G4→C4) | 140 ms | Timeout or cancelled turn with no action taken |
| `E-Block` | Low descending double-thud (A3→E3) | 280 ms | Refused/gated action (e.g., voice self-clean, door open, Voice Heat Lock) |
| `E-Alarm` | Distinct event patterns: **Timer** = rising triple-chime pulse; **Preheat** = warm 2-note chime once; **Safety/Fault** = sharp rapid pulse | Variable | Non-speech-first alerts (cuts through fans before spoken label) |

**Turn-taking windows:**
- **Wake-to-first-speech timeout:** `2.5 s` → `E-Close`, no nag.
- **Follow-up listening window:** **Opened only** when the oven explicitly asks a question (Tier 2 confirmation, disambiguation) or during an active cooking-guide step (`6.0 s` for questions; `15 s` local-only hot-word window after a step). Zero lingering open-mic window after Tier 0 actions.
- **Post-command correction window (Tier 1 only):** `4.0 s` on-device hot-word spotting (`Cancel` / `No` / `Cancelar`) — no cloud audio stream unless triggered.

---

## 3. Confirmation Depth Tiers

| Tier | Behavior | Spoken Budget | Applies To |
|---|---|---|---|
| **Tier 0** | Execute immediately + `E-Done` (optional 2-word confirm daytime) | 0–2 words | Light on/off, recipe navigation, mute, dismissing info |
| **Tier 1** | Execute immediately + brief explicit read-back (no yes/no gate) | 2–6 words | Timer set/modify/stop, queries, **and Fail-Safe `turn off the oven`** (never gated, never locked) |
| **Tier 2** | **Gate:** Read back **mode + value + unit** → require explicit Yes/No *before* executing | 4–6 words prompt; 3–4 words ack | Starting/raising heat (`set oven to 425`), changing active bake temp. *(Enrolled adults may opt into Tier 1 for their own voice in the app; factory default is Tier 2.)* |
| **Tier 3** | **Hard Gate:** `E-Block` + refuse voice-only execution + push checklist card to owner phone (or physical dial) | 7–9 words | Self-clean high-heat cycle, disabling safety alerts, changing permissions/PIN |

---

## 4. Barge-In Rules

**Echo & false-trigger protection:** Full-duplex acoustic echo cancellation (AEC) subtracts the oven’s own TTS reference signal so it never self-triggers. Non-lexical noise (blender, door slam, sizzle, dog bark, off-axis TV speech >3 m) does not abort playback; if a trigger ducks TTS (`-12 dB`) and ASR finds no valid intent within `1.2 s`, playback resumes at the interrupted clause.

| System State | Allowed Barge-In Triggers | Latency / Cut Behavior | Restrictions |
|---|---|---|---|
| **Cooking-guide step / general info** | Wake word **or** on-device nav words (`Stop`, `Para`, `Next`, `Siguiente`, `Repeat`, `Repite`, `Pause`, `Pausa`) | Cut TTS within **≤120 ms** (30 ms fade); execute immediately | None |
| **Tier 1 read-back** (e.g., timer set) | Wake word **or** correction/cancel words (`Cancel`, `Cancelar`, `No`, `Turn off`, `Apaga`) | Immediate cut + undo/update | None |
| **Active timer alarm** | **Wake-word-exempt** on-device hot-words (`Stop`, `Para`, `Snooze`, `Pospón`, `Silencio`) + wake word | Immediate silence; `Stop` silences **only** the ringing alarm, never oven heat | Elevated SNR/proximity threshold so TV/casual chatter saying *"stop"* doesn't kill dinner's timer |
| **Tier 2 safety read-back** (`Bake at 425°F. Start?`) | Negative/cancel (`No`, `Stop`, `Cancel`, `Para`, `Cancela`) **always** interrupt | Instant abort + `E-Close` | **No bare `Yes` / `Sí` barge-in until the full mode + temp + unit finishes playing** (blocks approving a misheard `450` or `Broil`) |
| **Safety warnings / Tier 3 refusal** | **`Turn off` / `Apaga el horno`** always barges in and executes | Immediate shutoff | `Yes` / `OK` / `Start` **cannot** barge in or override warnings during the hazard clause (~2.5 s) |

---

## 5. Safety & Privacy Guards

### Safety (Physical, Thermal & Shared-Household Access)
- **Asymmetric access policy** (uses opt-in **enrolled adult voice profiles** vs. **unverified voices** — never brittle, privacy-invasive "child voice classifiers"):
  - *Unverified / Guest / Child:* Allowed — light, timers, status queries, cooking-guide nav, and **`turn off the oven` (always)**.
  - *Starting/raising heat:* Tier 2 default for all voices. App offers optional **Voice Heat Lock** (restricts voice preheat to enrolled adults; unverified voices get `E-Block` + a 1-tap approval push to the owner’s phone).
  - *Tier 3 (Self-Clean):* **No voice profile is trusted alone** — recordings, TV audio, or mimicry cannot bypass the gate. Requires owner phone app (biometric/PIN + checklist) or physical dial confirmation.
- **Unverified shutoff logging:** Because `turn off` always executes, if an unverified voice kills an active timed bake, the oven logs the event and sends a soft owner push (*"Oven turned off — 12 min left on Bake"*) without blocking safety.
- **Thermal & physical interlocks:**
  - Door-open check before preheat/self-clean (`"Close the door first."` / `"Cierra la puerta primero."`).
  - Cook mode range bounds enforced (e.g., Bake `150–475°F` / `65–245°C`); invalid values rejected with concise range hint.
  - **Active-cook collision check:** Never silently overwrite an active bake temp/timer; state current temp before confirming change.
  - **Mid-cycle self-clean shutoff:** Cuts heating elements immediately while keeping the door locked until cavity cools below the hardware safety unlock threshold.
- **Local/offline resilience:** If Wi-Fi drops, all Tier 0–1 local controls and fail-safe shutoff keep working on-device; Tier 3 stays hard-blocked offline (physical dial only).

### Privacy (Shared Family Kitchen)
- **Zero idle cloud streaming:** Wake-word ring buffer overwrites locally in RAM; audio leaves the device only after `E-Wake` triggers.
- **No PII read-aloud:** Never speak the owner’s name, phone notifications, calendar items, account details, occupancy status, or per-person history aloud in a shared room.
- **No child voiceprint profiling:** Never enroll or store voiceprints for minors or guests. Adult voice enrollment is strictly opt-in in the owner’s app, stored as **local embeddings only**.
- **Minimal retention:** Raw audio clips are discarded after turn fulfillment (no storage by default; opt-in diagnostics only). The phone app keeps brief text-only operational logs (`"Kitchen: Oven off — 6:42 PM"`).
- **Physical mic mute:** Hardware electrical disconnect; emits no wake response when off (local controls + app still work).

---

## 6. Accent, Dialect, Code-Switching & Pause Tolerances

### Bilingual & Code-Switching Handling
- **Parallel EN/ES ASR + Language-ID:** Both models listen simultaneously per turn — households never flip a language toggle for a visiting relative.
- **Single-turn Spanglish / code-switching** parses natively without correcting the speaker:
  - *"Prende the oven light"* · *"Set a veinte-minute baking timer"* · *"Pon el horno at cuatro veinticinco"* · *"Apaga el oven"*
- **Reply language matching:** Reply matches the **dominant verb/matrix language** of the last turn (e.g., *"Pon un timer de 20 minutos"* → replies in Spanish; *"Set a timer for veinte minutos"* → replies in English). Neutral shared tokens (`Stop`, `OK`) fall back to the household primary language. Seamless mid-flow switching (`EN` prompt → `"Sí"` confirms cleanly).

### Accent, Dialect & Lexical Coverage
- **Dialects:** Major EN varieties (US regional, AAVE, UK/Commonwealth, South Asian English, L1-Spanish-accented English) and major ES varieties (Mexican/US Spanish, Caribbean *s*-aspiration/*d*-elision, Andean, Río de la Plata, Peninsular).
- **Accepted regional synonyms:**
  - *Light:* `light`, `lamp`, `inside light` | `luz`, `foco`, `lámpara` (`prende` / `enciende` / `apaga`)
  - *Timer:* `timer`, `countdown`, `alarm` | `timer`, `temporizador`, `reloj`, `alarma`, `cronómetro`
  - *Cook:* `bake`, `roast`, `air fry`, `broil`, `preheat`, `set` | `hornear`, `asar`, `freír con aire`, `gratinar`, `precalentar`, `pon`, `ajusta`
  - *Off:* `turn off`, `shut off`, `stop`, `kill`, `cancel` | `apaga`, `apágalo`, `para`, `detén`, `cancela`
  - *Self-clean:* `self-clean`, `deep clean`, `clean cycle`, `pyrolytic` | `autolimpieza`, `limpieza profunda`, `ciclo de limpieza`, `pirolítico`

### Numeric, Unit & Confusable-Pair Hardening
- **°F vs. °C overlap danger zone (`150–260` bare number):** In bilingual households where relatives may think in Celsius (e.g., `220°C ≈ 428°F` bake vs. `220°F` low hold), **any bare value between 150 and 260 without explicit unit** triggers a 4-word disambiguation before Tier 2 confirm: *"220 Fahrenheit or Celsius?"* / *"¿220 Fahrenheit o Celsius?"* Values `261–500` map to `°F` (explicit `°C` above `260` rejects as out of cook range).
- **High-risk confusable pairs:**
  - EN: `fifteen`/`fifty`, `fourteen`/`forty`, `thirteen`/`thirty`, `off`/`on`, `bake`/`cake`
  - ES: `quince`/`cincuenta`, `catorce`/`cuarenta`, `cuatro`/`cuarenta`, `dos`/`doce`, `siete`/`setenta`, `apaga`/`abre`
  - Mixed prosody: *"four twenty-five"*, *"four hundred twenty-five"*, *"4-2-5"*, *"cuatrocientos veinticinco"*, *"cuatro veinticinco"*.
- **Confidence gates:** Never auto-execute a confusable numeric value when ASR confidence is **`< 0.85`** (timers) or **`< 0.92`** (heat). On `off` vs. `on` ambiguity, **never energize** — ask or bias safe.

### Adaptive Pause & Endpointing Tolerances
| Turn Type / Pattern | Trailing Silence Timeout | Handling |
|---|---|---|
| Short deterministic (`light on`, `turn off`, `stop`, `next`) | **500–650 ms** | Snappy response |
| Parameterized / incomplete slot (`"set a..."`, `"pon el horno en..."`, dangling article/number) | **1,400–1,800 ms** | Waits for thinking/translation pauses before cutting off |
| Mid-utterance fillers (`uh`, `um`, `este`, `pues`, `eh`, `a ver`) | **Up to 2,500 ms** | Treated as hesitation, ignored in intent parsing |
| Slow cadence (`< 1.8 syllables/s`, e.g., kids, older adults, L2) | **+400 ms auto-extension** | Purely prosodic per-turn tuning; nothing stored |
| Hard single-turn cap | **10 s max** | Prevents background chatter from stalling the queue |

### Confidence-Tiered Repair Ladder (Never Blame the Accent)
1. **Pass 1 (missing/noisy slot):** Ask only for the missing piece (*"How many minutes?"* / *"¿Cuántos minutos?"*).
2. **Pass 2 (still ambiguous):** Narrow to a binary choice (*"15 or 50 minutes?"* / *"¿15 o 50 minutos?"*).
3. **Pass 3 (failed):** Play `E-Close`, exit cleanly, hand off to physical dial/app (*"Try the dial or app."* / *"Usa el botón o la app."*). **Max 2 retries.**

---

## 7. Spoken Interaction Plan: Five Realistic Commands

| # | Command & Sample Variants (EN / ES / Mixed) | Tier & Auth | Turn Cue | Exact Spoken Replies (Word-Budgeted) | Key Edge Cases & Barge-In |
|---|---|---|---|---|---|
| **1** | **"Turn on the oven light"**<br>EN: *"light on"*, *"oven light"*<br>ES: *"prende la luz del horno"*, *"enciende la luz"*<br>Mix: *"prende the oven light"* | **Tier 0**<br>All voices; local-only | `E-Wake` → `E-Done` (500–650 ms endpoint) | **Daytime:** `E-Done` + EN: *"Light on."* (2w) / ES: *"Luz encendida."* (2w)<br>**Quiet hours:** `E-Done-Soft` only<br>**Already on:** EN: *"Already on."* (2w) / ES: *"Ya estaba encendida."* (3w) | Rationale for optional 2-word daytime confirm: speaker across a kitchen island may not see inside the cavity. `"Turn off the light"` only toggles light (never kills oven heat). Zero follow-up mic window. Full barge-in. |
| **2** | **"Set a 20-minute baking timer"**<br>EN: *"bake timer 20 minutes"*<br>ES: *"pon un timer de veinte minutos"*, *"temporizador de horneado, 20 minutos"*<br>Mix: *"set a veinte-minute timer"* | **Tier 1**<br>All voices; local-only | `E-Wake` → 1.6 s endpoint on incomplete phrase → `E-Done` | **EN:** *"Baking timer: 20 minutes."* (4w)<br>**ES:** *"Timer de horneado: 20 minutos."* (5w) *(mirrors `timer` vs. `temporizador`)*<br>**If oven is off:** *"Baking timer: 20 minutes. Oven's off."* (6w) / *"Timer de horneado: 20 minutos. Horno apagado."* (7w)<br>**2nd timer:** *"Added second baking timer: 20 minutes."* (6w) | Never overwrites an active timer silently. Bare number (no unit) defaults to minutes for `1–180` and reads `"minutes"` aloud so errors catch instantly. `15`/`50` low-conf → *"15 or 50 minutes?"*. 4 s on-device undo/correction barge-in (`"No, 25"` → *"Updated: 25 minutes."*). |
| **3** | **"Set oven to 425 degrees"**<br>EN: *"preheat to 425"*, *"bake at 425"*<br>ES: *"pon el horno a 425"*, *"precalienta a cuatrocientos veinticinco"*<br>Mix: *"set oven to cuatrocientos veinticinco"* | **Tier 2** *(default)*<br>Unverified allowed w/ confirm, or gated if **Voice Heat Lock** is on | `E-Wake` → 1.6 s endpoint → `E-Nudge` → 6 s follow-up window | **Prompt EN:** *"Bake at 425 Fahrenheit. Start?"* (5w)<br>**Prompt ES:** *"Hornear a 425 Fahrenheit. ¿Inicio?"* (5w)<br>**On Yes/Sí:** `E-Done` + *"Heating: Bake, 425 Fahrenheit."* (4w) / *"Calentando: hornear, 425."* (3w)<br>**Door open:** `E-Block` + *"Close the door first."* (4w) / *"Cierra la puerta primero."* (4w)<br>**Timeout/No:** `E-Close` + *"Cancelled. Oven stays off."* (4w) / *"Cancelado. Horno apagado."* (3w) | **Always reads mode + temp + unit** (never silently reuses Broil!). Bare `150–260` → *"220 Fahrenheit or Celsius?"*. Already running at 350 → *"Currently 350. Change to 425 Fahrenheit?"* / *"Está en 350. ¿Cambio a 425?"*. Out of range → `E-Block` + *"Bake range: 150 to 475 Fahrenheit."* Voice Heat Lock → `E-Block` + *"Approve in the app or press Start."* **No `Yes`/`Sí` barge-in until `"425 Fahrenheit"` finishes**; `No`/`Cancel` interrupts immediately. |
| **4** | **"Turn off the oven"**<br>EN: *"shut off the oven"*, *"stop cooking"*<br>ES: *"apaga el horno"*, *"apágalo"*<br>Mix: *"apaga el oven"* | **Tier 1 (Fail-Safe)**<br>**ALL voices**, offline, overrides quiet hours | `E-Wake` → 500 ms endpoint → execute heat-off **before TTS** → `E-Done` | **EN:** `E-Done` + *"Oven off."* (2w)<br>**ES:** `E-Done` + *"Horno apagado."* (2w)<br>**Active timer left:** *"Oven off. 12-minute timer still running."* (6w) / *"Horno apagado. Timer activo: 12 minutos."* (6w)<br>**Already off:** *"Already off."* (2w) / *"Ya estaba apagado."* (3w)<br>**During self-clean:** *"Heating off. Door locked until cool."* (6w) / *"Calor apagado. Puerta bloqueada hasta enfriar."* (6w) | **Never gated, never asks "Are you sure?".** Highest-priority barge-in over any TTS/alarm. Unverified voice cutting an active timed bake still executes + pushes soft log notice to owner's phone. `off`/`on` split confidence never turns oven on. If an alarm is ringing and user says ambiguous *"turn it off"*, silence the alarm first (not heat); if no alarm is ringing, shut heat off. |
| **5** | **"Start the self-clean high-heat cycle"**<br>EN: *"self-clean"*, *"run clean cycle"*<br>ES: *"inicia la autolimpieza"*, *"limpia el horno a alta temperatura"*<br>Mix: *"start autolimpieza"* | **Tier 3 (Hard Gate)**<br>**Blocked by voice for everyone** (even owner) | `E-Wake` → `E-Block` (no yes/no prompt) | **Online EN:** *"Can't start self-clean by voice. Check your phone."* (8w)<br>**Online ES:** *"No inicia por voz. Revisa tu teléfono."* (7w)<br>**Offline EN:** *"Voice can't start self-clean. Remove racks, use the dial."* (9w)<br>**Offline ES:** *"Sin voz. Retira rejillas y usa la perilla."* (8w) | Sends biometric/PIN-gated checklist card to owner phone only: (1) racks/trays/foil removed, (2) heavy spills wiped, (3) area ventilated (move birds/pets — fume hazard), (4) door latched, (5) ~2–3 hr cycle + locked cool-down. **`Yes`/`Start` cannot override.** Never reveals owner's name/phone status aloud to guests. |

---

## 8. Timer Alarms, Cooking-Guide Steps & Quiet-Hours Behavior

### A. Timer Alarms (Noticeable, Hands-Free, Zero Prose)
- **Earcon-first escalation ladder:**
  1. **`0 s`:** `E-Alarm (Timer)` triple-chime at medium level + **label only** (*"Baking timer done."* — 3w / *"Timer de horneado listo."* — 4w).
  2. **`+10 s` (unack'd):** Slightly firmer repeat pulse + label.
  3. **`+30 s`:** Higher urgency + push notification to owner phone(s) (reaches household members out of earshot).
  4. **`+2 min`:** Continuous safety cadence + critical alert push until dismissed (or hardware max duration cap).
- **Multiple concurrent timers:** Name-first 3–4 word alerts (*"Bread timer done."* / *"Timer de pan listo."*). If two finish within `10 s`, merge once: *"Bread and cookie timers done."* (5w) / *"Timers de pan y galletas listos."* (6w). `Stop`/`Para` silences the ringing timer only and flags any remaining active timer in ≤4 words (*"Cookies: 6 minutes left."*).
- **Hands-free controls (wake-word-exempt local hot-words):**
  - `Stop` / `Para` / `Silencio` → Dismiss alarm (never shuts off oven heat).
  - `Snooze` / `Pospón` → **+2 min default** (kitchen-calibrated, not 9 min!) → *"Snoozed 2 minutes."* (3w) / *"Pospuesto 2 minutos."* (3w).
- **Post-timer oven state (configurable in app; default `Alert only`):** Append 2 words only when cooking heat is active vs. auto-off: *"Baking timer done. Heat on."* (5w) vs. *"Baking timer done. Heat off."* (5w).

### B. Cooking-Guide Steps (Chunked, Screenless, Hands-Busy)
- **Hard readout budget:** **1 action per turn, ≤15 words (~5 s speech).** Imperative action first, quantity/time second. **No filler preambles** (*"Awesome! Next step..."* banned).
- **Compact EN/ES sample flow:**
  - Step 1: *"Whisk eggs and milk in a bowl."* (7w) / *"Bate huevos y leche en un tazón."* (7w)
  - Step 2 (auto-linked timer): *"Bake 18 minutes at 375. Start timer?"* (7w) / *"Hornea 18 minutos a 375. ¿Inicio timer?"* (7w) → `"Yes"` / `"Sí"` triggers Tier 1 timer without repeating the step.
  - Done: *"Golden brown on top. Let cool 5 minutes."* (8w) / *"Dorado arriba. Deja enfriar 5 minutos."* (6w)
- **Navigation grammar (local 15 s hot-word window after each step, wake word afterward):** `Next`/`Siguiente`, `Repeat`/`Repite`, `Back`/`Atrás`, `Slower`/`Más despacio` (0.85× TTS rate), `Step?`/`¿Qué paso?`, `Pause`/`Pausa`, `Resume`/`Sigue`.
- **No auto-advance & persistent cursor:** Oven never advances on silence (users may be chopping or washing hands). Cursor saves for **4 hours** across pauses/wake timeouts.
- **High-density overflow → Phone app:** Full ingredient lists, substitutions, nutrition, and visual doneness photos route off-voice: *"Full ingredients sent to your phone."* (6w) / *"Lista completa enviada a tu teléfono."* (6w).
- **Interruption priority:** Active timer alarms and safety alerts immediately pause the cooking step; resume only on explicit `Resume`/`Sigue`.

### C. Quiet-Hours Feedback (Schedule + On-Demand Whisper Mode)
- **Activation:** App schedule (default `22:00–07:00`), voice toggle (*"Quiet mode on"* / *"Modo silencio"*), and **whisper-in / soft-out** matching.
- **Acoustic envelope:** Soft-onset shaping + dynamic range compression capped at **`≤48 dB SPL` at 1 m** (adjustable in app) for non-safety cues, with optional dim amber LED (`≤10%`).

| Event Category | Quiet-Hours Behavior | Phone App Companion |
|---|---|---|
| **Tier 0 / low-risk Tier 1** (`light`, `timer set`, `step nav`) | `E-Done-Soft` **earcon only**, zero speech (unless user explicitly says *"speak"* / *"dímelo"*) | Silent log entry |
| **Timer alarm** | Low-frequency soft rising pulse; **waits 20 s** before gentle local ramp (avoids waking bedrooms if phone is at hand) | **Immediate vibrating push** |
| **Tier 2 heat confirm** (`425°F`) | Compressed whisper-level prompt (*"Bake, 425. Start?"*, 3w) — no verbose preamble | Optional parallel approval push |
| **Tier 3 refusal** (`self-clean`) | Soft `E-Block` + *"Self-clean blocked."* (2w) / *"Autolimpieza bloqueada."* (2w) | Full checklist push (silent/vibrate) |
| **Safety-critical / Fault** (overheat, smoke, abnormal cavity temp, unattended high-heat alert) | **Bypasses quiet hours immediately** — escalates to full intelligible volume + `E-Alarm (Safety)` | Urgent critical-alert override push |

---

## 9. Acceptance & QA Verification Scenarios

1. **Exhaust-fan masking (~65 dB SPL):** `E-Wake`, `E-Done`, and `"Oven off."` remain distinguishable and shutoff executes first-try.
2. **TV / casual chatter barge-in:** Background movie saying *"stop"* does **not** silence a ringing baking timer; near-field speaker saying *"Stop"* / *"Para"* does within ≤120 ms.
3. **Premature `Yes` barge-in block:** Saying `"Yes"` mid-prompt during `"Bake at 425 Fahrenheit. Start?"` does **not** start heating; saying `"No"` / `"Cancel"` aborts instantly.
4. **Spanglish & accent confusables:** *"Pon un timer de quince minutos"* vs. *"cincuenta"* at low SNR triggers `"¿15 o 50 minutos?"` instead of guessing.
5. **°F/°C overlap zone:** Bare *"Set oven to 220"* triggers `"220 Fahrenheit or Celsius?"` rather than silently choosing `220°F` or `220°C`.
6. **Guest/kid self-clean & offline shutoff:** Unverified voice saying *"start self-clean"* gets `E-Block` + phone push only; with Wi-Fi unplugged, *"apaga el horno"* still cuts heating immediately.
7. **Quiet-hours safety override:** At 02:00, `"turn on the oven light"` produces only `E-Done-Soft`, while a simulated overheat fault bypasses quiet hours and pushes a critical phone alert.
8. **Recipe brevity & interruption:** Every cooking-guide turn measures ≤15 words; an expiring timer pauses the current step without losing the cursor.
