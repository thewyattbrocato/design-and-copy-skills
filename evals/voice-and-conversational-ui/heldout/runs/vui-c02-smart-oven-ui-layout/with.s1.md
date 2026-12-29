*Assumptions: Far-field countertop speaker with no screen, paired Hartwell phone app, `en-US` / `es-US` household languages (`°F` default, `°C` supported in app); appliance-specific hardware limits and policies appear in `[brackets]` where unconfirmed, and timing/length values are starting targets to tune in testing.*

---

## 1. Interaction Foundations

### Turn-Taking Cues & Earcon Set
Replace repetitive *"Please speak after the beep"* prompts with four distinct, short earcons plus natural spoken turn-end cues:

| Earcon | Pattern | Meaning |
|---|---|---|
| **Listening open** | Soft rising two-note chime | Mic is open for a command or follow-up turn |
| **Action accepted** | Single muted tick | Reversible action fired immediately (light, shutoff, timer set) |
| **Turn closed / canceled** | Soft descending note | Cancelled, timed out safely, or returned to standby |
| **Attention / safety** | Low double-tone | Safety check, heat confirmation, error, or timer alarm (timer uses its own brighter pulse) |

- **Front-load the outcome or status**, keep one question per turn, and use everyday verbs callers naturally say (`turn on`, `set`, `stop`, `cancel` / `prender`, `poner`, `parar`, `cancelar`).
- **End every input-expecting prompt with a crisp cue** placing trigger words last (*"Say yes to start, or cancel."* / *"Di sí para empezar, o cancelar."*). Omit spoken turn-end cues only on immediate Tier 1/2 actions or once a user is mid-recipe and already fluent.
- **Language matching & code-switching:** Reply in the utterance's dominant language across the full turn and confirmation chain. Accept mixed utterances (e.g., *"pon el timer de 20 minutos"*, *"preheat el horno to 425"*), replying in the dominant grammatical language without forcing the user to repeat themselves or switch settings.

### Confirmation Depth Spectrum

| Tier | Policy | Applies to |
|---|---|---|
| **1 — Immediate** | Execute at once + tick earcon (optional 2–3 word feedback); no question | Oven light on/off |
| **2 — Implicit echo** | Execute at once + fold key slot into brief confirmation; no yes/no turn | Timers; **turn off the oven** (fail-safe direction); lowering heat |
| **3 — Explicit yes/no** | Hold action; read back exact mode, temp, unit, and safety check; require yes/no | Starting heat from off (`→ 425°F`); upward jumps ≥ `[large jump threshold]` |
| **3+ — Hard gate** | Voice requests hand off to phone app or physical `[Start/Confirm]` button by default; optional voice-only path requires owner match + non-interruptible warning + specific phrase | Self-clean high-heat cycle |

### Barge-In Policy Matrix

| Turn type | Barge-in | Rule |
|---|---|---|
| Wake chime, greetings, status checks | **Allow** | Repeat users act immediately without waiting |
| Light / timer / shutoff confirmations | **Allow** | Keep kitchen flow brisk |
| Cooking-guide steps, ingredient peeks, help examples | **Allow** | Users interrupt to say *"next"*, *"repeat"*, or *"stop"* |
| Timer alarms (chime + short callout) | **Allow** | Messy hands can silence or snooze immediately |
| **Safety warnings** (empty-cavity check, self-clean fume/lock warning, residual-heat/abort-lock notice) | **Disable for consent** | **Discard early affirmative speech** (`"yes"` / `"sí"`) uttered before the warning ends |
| **Core authorization sentence** (final temp/unit or self-clean commitment read-back) | **Disable for consent** | Ensures the listener hears exact stakes before answering |
| **Safety-abort override** (*"stop"*, *"cancel"*, *"turn off the oven"* / *"para"*, *"cancela"*, *"apaga el horno"*) | **Always allow** | Abort words may interrupt *any* prompt, even locked disclosures |

Re-enable normal barge-in immediately on the reply turn after a restricted read-back.

### Safety & Privacy Guards (Shared Kitchen, Kids, Guests)
- **Privilege tiers (no screen required):**
  - **Open to anyone (kids, guests, unrecognized voices):** Oven light, timers, reading cooking-guide steps, basic oven status (`off`, `preheating`, `still hot`), and **turning off the oven** (always works, even under child lock).
  - **Gated (starting heat, high temps ≥ `[high-heat threshold]`, self-clean):** Check **door-closed sensor** + **child-lock state** first. Require verified owner voice (when enabled) + explicit confirmation for heating, and default self-clean to **owner phone-app approval or physical `[Start/Confirm]` button**.
- **Anti-chaining & anti-bystander guards:**
  - Reject single-breath chained consent (*"set oven to 425 and yes"*). Wait for the read-back, then listen in a fresh turn window.
  - Use acoustic echo cancellation so the oven's own speaker, nearby TV, or radio cannot confirm a command.
  - If the speaker profile changes mid-confirmation (e.g., adult asks, kid yells *"yes"*), reject the affirmative and push approval to the Hartwell app.
  - Send an immediate **owner phone-app push notification** whenever heat starts or self-clean is requested/started.
- **Acoustic privacy:**
  - Never speak owner account details, phone numbers, email addresses, saved payment/order info, Wi-Fi names, or private dietary/account notes aloud in a shared room. Say *"I sent that to your Hartwell app."* / *"Lo envié a la app Hartwell."*
  - Provide a **hardware mic-mute switch** (electrically disconnects mics; distinct from software quiet hours) and a **visible LED** whenever the mic is open for a follow-up turn.
  - Voice matching is optional convenience gating only—not sole security—and retains no ambient audio outside the active wake/turn window (exact policy: `[privacy retention setting]`).

### Accent, Bilingual & Pause Tolerances
- **ASR locale coverage:** Load broad US, Latin American, and Peninsular Spanish plus accented English models (not single-region packs). Include colloquial verbs (*"prender"*, *"encender"*, *"quitar"*, *"apagar"*) and code-switching grammars.
- **Endpointing & turn timeouts (starting targets for tuning):**
  - **Mid-command pause tolerance:** `[1.2–1.8 s]` of silence before closing capture so older adults, kids, and speakers switching languages mid-phrase (*"pon… uh… veinte minutos"*) are not cut off.
  - **Single-word confirmation endpoint:** `[0.7–1.0 s]` for crisp `yes / no / cancel / sí / no / cancelar`.
  - **No-input turn timeout:** `[5–8 s]` before Step 1 re-prompt (accounts for wet hands or stepping to check the oven).
- **Asymmetric ASR confidence thresholds:**
  - **Fail-safe commands** (`turn off`, `stop`, `cancel`, `apaga`, `para`, `cancela`): Bias toward high recall so emergency shutoffs succeed over exhaust hoods, sizzling, or accented speech.
  - **Hazardous commands** (heat start, temperature digits, affirmative `"yes"`/`"sí"`, self-clean): Enforce a strict `[high-risk confidence floor]` against ambient kitchen noise (vent fan, boiling water, blender, chatter).
- **Numeric homophones & unit safety:**
  - Watch for English (`four`/`for`, `15`/`50`, `325`/`425`/`450`) and Spanish (`quince`/`cincuenta`, `veinte`/`treinta`, `325`/`425`) confusions. When two temps compete or confidence falls below `[high-risk confidence floor]`, **never guess**—ask a two-option disambiguation (*"Did you mean 325 or 425 degrees Fahrenheit?"*).
  - If a number exceeds `[max oven temp]` in the active unit (e.g., `"425"` spoken while set to `°C`), **block heating** and clarify °F vs. °C.

---

## 2. Five-Command Interaction Spec

### (1) "Turn on the oven light"
- **Sample triggers:** EN: *"turn on the oven light"*, *"light on"* · ES: *"prende la luz del horno"*, *"enciende la luz"* · Mixed: *"turn on la luz"*
- **Confirmation:** **Tier 1 (Immediate)** — light toggles instantly; no spoken yes/no.
- **Barge-in:** Allow.
- **Safety / privacy guard:** Open to everyone (kids, guests, child lock on).
- **Spoken response:**
  - EN: `[tick]` *(Optional ultra-brief: `"Light on."` — earcon-only in quiet hours.)*
  - ES: `[tick]` *(Optional: `"Luz encendida."`)*
- **Edge case:** If already on, don't toggle off—respond briefly: `"The light's already on."` / `"La luz ya está encendida."`

### (2) "Set a 20-minute baking timer"
- **Sample triggers:** EN: *"set a 20-minute baking timer"*, *"timer for 20 minutes, baking"* · ES: *"pon un timer de 20 minutos para hornear"*, *"temporizador de veinte minutos"* · Mixed: *"set a timer de veinte minutos"*
- **Confirmation:** **Tier 2 (Implicit echo)** — starts immediately and reads back label + duration so misrecognitions (e.g., 12 vs. 20, 15 vs. 50) are caught immediately.
- **Barge-in:** Allow.
- **Safety / privacy guard:** Open to everyone. Note explicitly in product docs: **timers alert only; they do not shut off oven heat.** (If a user says *"bake for 20 minutes"*, disambiguate `"kitchen timer"` vs. `"timed cook shutoff"`—never assume shutoff silently.)
- **Spoken response:**
  - EN: `[tick]` `"20-minute baking timer set."`
  - ES: `[tick]` `"Temporizador para hornear de 20 minutos listo."`
- **Edge case (existing timer):** If a timer already exists, use 2-option disambiguation by recency/label:
  - EN: `"You have a [existing timer] running. Add a second 20-minute baking timer, or replace it?"`
  - ES: `"Tienes activo [existing timer]. ¿Agrego un segundo de 20 minutos o lo reemplazo?"`
  - Cap simultaneous spoken listing at 2–3 timers; if more exist, summarize count and push the full list to the Hartwell app.

### (3) "Set oven to 425 degrees"
- **Sample triggers:** EN: *"set oven to 425 degrees"*, *"preheat to 425"* · ES: *"pon el horno a 425 grados"*, *"precalienta a 425"* · Mixed: *"set el horno at 425"*
- **Confirmation:** **Tier 3 (Explicit yes/no + exact mode, temp, unit, and cavity check)** when starting from `off` or jumping up ≥ `[large jump threshold]`. *(Exception: lowering temperature mid-cook uses Tier 2 implicit echo; tiny upward nudges ≤ `[small nudge threshold]` during an active owner cook session may optionally use implicit echo.)*
- **Barge-in:** **Disabled** for affirmative consent during the mode/temp/empty-cavity sentence (early `"yes"` discarded). Abort words (*"cancel"*, *"stop"*, *"cancela"*) always interrupt.
- **Safety / privacy guard:**
  - Check child lock & door-closed sensor first. If child lock is on: `"Oven heating is locked. Ask an adult, or approve in the Hartwell app."` / `"El calentamiento está bloqueado. Pide a un adulto o aprueba en la app Hartwell."`
  - If guest/unrecognized voice hits `[high-heat threshold]`, hold pending and offer app approval.
  - On start, push an immediate alert to the owner's phone (`Bake 425°F preheating`).
- **Spoken flow:**
  - EN: `[attention]` `"Ready to preheat Bake to 425 degrees Fahrenheit. Make sure nothing flammable is inside. Say yes to start, or cancel."`
  - ES: `[attention]` `"Listo para precalentar en Hornear a 425 grados Fahrenheit. Revisa que no haya nada inflamable adentro. Di sí para empezar, o cancelar."`
  - After `"yes"` / `"sí"`: `[tick]` `"Preheating Bake to 425."` / `"Precalentando en Hornear a 425."`
- **Edge cases:**
  - **Homophone / low confidence:** `"Did you mean 325 or 425 degrees Fahrenheit?"` (confirm with Tier 3 after selection).
  - **Impossible unit (`°C` active):** `"425 exceeds the Celsius limit of [max oven temp]. Say a Celsius temp, or switch units in the Hartwell app."`
  - **Timeout / Step 3 no-match:** Leave oven **off** (fail-closed) and say `"Canceled—oven stays off."`

### (4) "Turn off the oven"
- **Sample triggers:** EN: *"turn off the oven"*, *"stop heating"*, *"oven off"* · ES: *"apaga el horno"*, *"detén el calor"* · Mixed: *"apaga the oven"*
- **Confirmation:** **Tier 2 (Immediate fail-safe execution + implicit echo)** — **never** gate shutoff behind yes/no; delays increase burn/smoke risk.
- **Barge-in:** **Highest-priority override** — interrupts any active prompt, recipe step, alarm, or locked read-back.
- **Safety / privacy guard:** Open to **everyone** (kids, guests, unrecognized voices, even under child lock or quiet hours).
- **Spoken response:**
  - Hot cavity (> `[safe touch temp]`): `[tick]` `"Oven off. Inside is still hot."` / `"Horno apagado. Sigue caliente adentro."`
  - Cool cavity: `[tick]` `"Oven off."` / `"Horno apagado."`
  - Timer still active (add 1 short clause only; **never** cancel timers silently): `"Baking timer is still running."` / `"El temporizador de hornear sigue activo."`
  - If aborting **self-clean**: `[attention]` `"Self-clean stopped. Door stays locked until it cools."` / `"Autolimpieza detenida. La puerta sigue bloqueada hasta que se enfríe."`
- **Edge case:** If already off, respond `"Oven's already off."` (plus residual-heat clause if still > `[safe touch temp]`). Never offer bare `"say undo"` to restart heat; restarting requires a fresh Tier 3 command.

### (5) "Start the self-clean high-heat cycle"
- **Sample triggers:** EN: *"start the self-clean high-heat cycle"*, *"run self-clean"* · ES: *"inicia el ciclo de autolimpieza"*, *"empieza la autolimpieza"*
- **Confirmation:** **Tier 3+ (Hard safety gate)** — extreme heat (`[self-clean peak temp]`), door lock-out (`[self-clean duration]` + `[cooldown time]`), fumes/ventilation hazard (including pet birds), damage if racks/foil/pans remain inside.
- **Default policy (recommended for shared screenless kitchens):** **Voice initiates request only**; require confirmation on the Hartwell phone app or physical `[Start/Confirm]` button.
  - EN: `[attention]` `"Self-clean locks the oven at extreme heat for [self-clean duration]. Remove racks and pans first. For safety, confirm in the Hartwell app or press [Start/Confirm] on the oven."`
  - ES: `[attention]` `"La autolimpieza bloquea el horno a calor extremo por [self-clean duration]. Retira rejillas y bandejas primero. Por seguridad, confirma en la app Hartwell o presiona [Start/Confirm] en el horno."`
- **Optional owner-enabled voice-confirm path** *(only when owner opts in, child lock is off, owner voice matches above threshold, door-closed sensor is true, and ambient noise is low)*:
  - **Barge-in:** **Locked for affirmative consent** across the entire safety warning + commitment sentence (early `"yes"`/`"confirm"` discarded); `"cancel"` / `"stop"` / `"cancela"` still immediately aborts.
  - **Specific phrase required (never bare `"yes"`/`"sí"`):**
    - EN: `[attention]` `"Self-clean reaches [self-clean peak temp], locks the door for [self-clean duration] plus cooldown, and releases fumes—ventilate the room and keep pets away. Confirm the oven is completely empty. Say 'confirm self-clean' to start, or cancel."`
    - ES: `[attention]` `"La autolimpieza llega a [self-clean peak temp], bloquea la puerta por [self-clean duration] más enfriamiento y genera humo: ventila el espacio y aleja mascotas. Confirma que el horno está vacío. Di 'confirmar autolimpieza' para empezar, o cancelar."`
  - Push an immediate, one-tap **Cancel** alert to the owner's phone.
- **Edge cases:**
  - **Door open:** Refuse immediately (*"Close the oven door first, then request self-clean again."*). Do **not** queue it to auto-start when the door shuts.
  - **Already hot / cooling from prior cycle:** State it cannot start right now without guessing a wait time (*"Oven is still too hot to start self-clean. Check the Hartwell app when ready."*).

---

## 3. Separate 3-Step Recovery Ladders

Track a **combined counter** across both types (max **3 consecutive failures** or **4 total non-progress turns**). Never repeat the same prompt verbatim. Always **preserve verified slots** (e.g., if `Bake 425°F` was parsed, retry only the confirmation—not the whole command).

| Step | No-input (silence / timeout) | No-match (unrecognized / low confidence) |
|---|---|---|
| **Step 1 — Soft re-prompt** | Blame-free check + shortest ask.<br>EN: *"Still there? Say yes to preheat to 425, or cancel."*<br>ES: *"¿Sigues ahí? Di sí para precalentar a 425, o cancelar."* | Own the miss; don't echo garbled words.<br>EN: *"Sorry, I missed that—start 425 Fahrenheit, or cancel?"*<br>ES: *"Perdón, no te escuché bien. ¿Iniciamos a 425 Fahrenheit, o cancelamos?"* |
| **Step 2 — Narrowed + 2 examples** | Slow slightly, give 2 plain phrases.<br>EN: *"Take your time. Say 'yes, start' or 'cancel oven.'"*<br>ES: *"Sin prisa. Di 'sí, empieza' o 'cancelar horno.'"* | Narrow scope + 2 concrete sample phrases.<br>EN: *"Try saying 'yes, preheat' or 'cancel'—or use the Hartwell app."*<br>ES: *"Intenta decir 'sí, precalienta' o 'cancelar', o usa la app Hartwell."* |
| **Step 3 — Safe fail-closed exit** | Close mic; leave oven unchanged; push tap prompt to app.<br>EN: *"I didn't hear back, so the oven stays off. You can start it in the Hartwell app."*<br>ES: *"No escuché respuesta; el horno sigue apagado. Puedes iniciarlo en la app Hartwell."* | Safe exit with context preserved in app.<br>EN: *"Still having trouble hearing that. I kept the oven off and sent a quick button to the Hartwell app."*<br>ES: *"Sigo teniendo problemas para escucharte. Dejé el horno apagado y envié un botón rápido a la app Hartwell."* |

*Recovery note for ambiguous low-risk commands:* If no intent was captured yet at Step 2, give two everyday examples (*"'turn on the light' or 'set a 20-minute timer'"*). At Step 3, close quietly without blaming the user.

---

## 4. Proactive & Extended Behaviors (No Long Readouts)

### Timer Alarms
- **3–5 word callout + distinct chime:** Lead with the chime, then name *only* the finished timer (never read back start times or durations).
  - EN: `[timer chime]` `"Baking timer's done."`
  - ES: `[timer chime]` `"Listo el temporizador de hornear."`
- **Multiple timers:** Mention a second timer only if it ends within `[60 s]` (*"Baking timer done. Roast timer has 30 seconds."*). Never rattle off a full list unless asked.
- **Escalating chime ladder (capped, not nagging prose):**
  - `0–15 s`: Gentle chime + 1 short spoken callout; barge-in open.
  - `15–60 s`: Brighter chime every `[10 s]`; 1 concise repeat hint at `[30 s]` (*"Say stop or add 2 minutes."*).
  - `> 60 s`: Periodic chime capped at `[alarm max volume]` + persistent push alert to owner's phone (`[owner alert escalation time]`).
- **Separate `"stop"` from `"turn off"`:** During an active alarm, `"stop"` / `"done"` / `"para"` / `"listo"` silences **only the alarm**—never silently kills oven heat. Reply `"Timer stopped."` (plus `"Oven's still at 425."` only if still heating). Offer `"add 2 minutes"` / `"dos minutos más"` for fast snooze/extend.

### Cooking-Guide Steps
- **One atomic action per turn, target ≤ 15–18 spoken words (~6–8 s).** Never read full recipes, multi-step blocks, or ingredient tables aloud.
- **Offload lists to the phone app at kickoff:**
  - EN: `"Four steps, about 35 minutes. Full ingredients are in the Hartwell app. Say start when ready."`
  - ES: `"Cuatro pasos, unos 35 minutos. Los ingredientes están en la app Hartwell. Di empezar cuando estés listo."`
- **Step shape:** Step number + one action + key quantity/temp. Include `"Say next or repeat."` only on Steps 1–2; drop the repetitive cue on later steps.
  - EN: `"Step 2. Put the tray on the middle rack at 425 degrees. Say next when ready."`
  - ES: `"Paso 2. Pon la bandeja en la rejilla media a 425 grados. Di siguiente cuando estés listo."`
- **Voice navigation (barge-in always allowed):** `"next"` / `"siguiente"`, `"repeat"` / `"repite"`, `"back"` / `"atrás"`, `"pause"` / `"pausa"`, `"ingredients"` (reads max 2–3 amounts needed *for the current step*; pushes larger lists to the app).
- **Standby between steps:** Do **not** leave the mic open continuously while food cooks. Return to wake standby after `[8–10 s]`, preserving the current step index so *"next step"* resumes cleanly.
- **Heat-change guardrail:** Any step raising oven temperature triggers the normal **Tier 3 confirmation turn**—never embed heat ignition silently inside a recipe step.

### Quiet-Hours Feedback
- **Configurable `[quiet-hours window]` in the Hartwell app** (distinct from the hardware mic-mute switch).
- **Routine commands (light, status, setting timer):** Cap output at `[quiet-hours max volume]` with a soft muted earcon and ultra-short reply (*"Light on."*, *"20-minute timer set."*, or earcon-only mode in the app). Never scold users for speaking during quiet hours.
- **Long requests (cooking guides, multi-timer checks, settings):** Summarize in 1 short phrase and mirror full text to the phone app (*"Sent the steps to your app."* / *"Envié los pasos a tu app."*).
- **Timer alarms in quiet hours:** Soft chime + single capped-volume callout + simultaneous phone push/haptic alert (option in app to allow loud kitchen alarms for wake-critical timers).
- **Non-negotiable safety overrides:** Smoke/overheat faults, door-open overheat alerts, **self-clean warnings/lockouts**, residual-heat notices on shutoff, and `"turn off the oven"` confirmations **override quiet-hours muting** to an intelligible capped level and always send a high-priority phone push.

---

## 5. Portable W3C SSML 1.1 Examples (Illustrative)

*Core snippets use standard W3C SSML 1.1 only—no vendor-specific tags and no bracketed placeholders inside XML bodies.*

**Command 3 — Explicit Preheat Read-Back (`en-US`, barge-in locked for affirmative consent until `<s>` 2 ends)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Ready to preheat Bake to <say-as interpret-as="cardinal">425</say-as> degrees Fahrenheit.</s>
    <s>Make sure nothing flammable is inside.</s>
  </p>
  <break time="250ms"/>
  <p>
    <s>Say yes to start, or cancel.</s>
  </p>
</speak>
```

**Command 3 — Explicit Preheat Read-Back (`es-US`)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-US">
  <p>
    <s>Listo para precalentar en Hornear a <say-as interpret-as="cardinal">425</say-as> grados Fahrenheit.</s>
    <s>Revisa que no haya nada inflamable adentro.</s>
  </p>
  <break time="250ms"/>
  <p>
    <s>Di sí para empezar, o cancelar.</s>
  </p>
</speak>
```

**Cooking-Guide Step 2 (`en-US`, barge-in allowed)**
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Step <say-as interpret-as="cardinal">2</say-as>.</s>
    <break time="200ms"/>
    <s>Put the tray on the middle rack at <say-as interpret-as="cardinal">425</say-as> degrees.</s>
    <s>Say next when ready.</s>
  </p>
</speak>
```

*Optional target-engine extension (non-portable):* For quiet-hours soft replies, keep `<prosody volume="soft">` in the portable core or handle gain reduction in appliance hardware DSP; avoid mixing proprietary neural *whisper* tags into portable SSML files.

---

*Verification notes: Confirm `interpret-as="cardinal"` handling and bilingual prosody (plus IPA tuning for the brand name **Hartwell** if mispronounced) on your target TTS engine. Live TTS playback, bilingual code-switch testing, and far-field kitchen-noise trials have not been run—validate endpointing timeouts, ASR thresholds, and child/guest gating in real kitchen acoustics before shipping.*
