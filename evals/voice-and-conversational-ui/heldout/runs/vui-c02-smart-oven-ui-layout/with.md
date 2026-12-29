### Key Assumptions
This plan assumes a paired US-market Hartwell smart oven configured with a household temperature unit (`[°F / °C]`), household primary language (`[EN / ES]`), optional owner-controlled `[child-lock]` settings, and push notifications in the companion phone app; exact cycle specs, wake phrase, and quiet-hours defaults are bracketed until finalized by product and safety engineering.

---

## 1. Global Voice Interaction Rules

### Turn-taking cues (audio-only, no speaker screen)
- **Lead with the action or status.** Skip greetings, brand taglines, and filler ("Sure, I'd be happy to help with that!").
- **One question per turn; cap spoken choices at 3–4 short items.** If more options exist, narrow with one attribute question first or push the full list to the owner's phone app.
- **Signal open mic gently.** Use a brief rising listen earcon (`[earcon: mic-open]`) instead of repeating "Please speak after the beep" on every turn, and end every question with a plain, active-voice phrase showing what works (e.g., *"Say yes to preheat, change it, or cancel."*).
- **Audio/app division of labor.** Read only what fits easily in one breath; never read raw URLs, serial numbers, ingredient tables, multi-field settings, or full manuals aloud. Confirm the handoff briefly: *"I sent it to the owner's app."*

### Safety, guest & acoustic-privacy guards
| Access tier | Who can use | Allowed by voice | Guardrail |
|---|---|---|---|
| **Tier 1: Open** | Anyone (kids, guests, household) | Turn light on/off; set, check, or stop timers; **turn off the oven**; check current temp/time left | Never gated by child-lock or PIN. Safety shutoff is always unlocked. |
| **Tier 2: Standard cook** | Household / permitted guests | Start or change cook temp/mode within `[normal cooking range]`; step through a cooking guide | Explicit confirmation from idle; honors optional `[child-lock]` set in the app (if locked, refuse politely and point to the app/panel). |
| **Tier 3: Owner-verified** | Owner only | Start high-heat self-clean; clear safety lockouts; change language, quiet hours, or privacy prefs | **Never ask for a spoken PIN** in a shared room. Require out-of-band confirmation in the `[owner phone app]` (or `[physical oven control hold]`). |

- **Shared-room privacy.** Never read aloud account emails, phone numbers, Wi-Fi identifiers, order history, PINs, or private notification text. When delivering private or detailed info, say only *"Details are in the owner's app."*
- **Anti-accidental triggers.** Require `[wake phrase]` (except while answering an active prompt, confirming, or stopping a ringing timer). Reject ambiguous partial TV/room chatter rather than guessing heat actions.
- **Physical safety beats convenience.** High-heat commands never launch from a single unconfirmed voice utterance, and any active self-clean door lock persists regardless of how it is stopped.

### Confirmation depth & barge-in policy
Barge-in stays **on by default** and is disabled **only** on short safety warnings and core commitment read-backs—never locked across an entire session.

| Turn category | Confirmation depth | Barge-in | Early-speech rule |
|---|---|---|---|
| Light toggle, timer stop/snooze, emergency/oven shutoff | **None** (immediate action + concise echo) | **Allow** | Execute immediately; accept follow-on command |
| Routine timer creation, cooking-guide steps, status check | **Implicit echo** (repeat key detail inside result) | **Allow** | Interrupt cleanly to adjust, skip, or cancel |
| Starting heat from cold, large temp/mode jumps, unit/mode ambiguity | **Explicit yes/no + key-detail read-back** | **Restrict on core read-back sentence**; allow on yes/no cue | **Discard any `"yes"`/`"sí"` captured before the unit & temp finish playing** |
| High-heat self-clean disclosure & authorization gate | **Explicit read-back + out-of-band owner approval** | **Restrict on safety disclosure**; allow on cancel/exit cue | **Discard early `"yes"`/`"sí"`** until full safety notice finishes |
| Greetings, help text, error Step 2 examples, cooking tips | N/A | **Allow** | Let repeat users cut straight to their command |

### Accent, bilingual & pause tolerances
- **Per-turn language matching.** Maintain a household default (`[EN / ES]`), but reply in the language used in the utterance. Accept common code-switching (*"pon un timer de 20 minutos"*, *"set el horno a 425"*, *"apaga the oven"*): match the dominant language of the turn, or fall back to `[household default]` if evenly mixed.
- **Accent & voice diversity.** Tune acoustic and endpointing profiles for varied English and Spanish regional accents, L2 phrasing, higher-pitched kids' voices, and slower older speakers. Avoid English idioms, jokes, or slang in prompts and recovery text—plain literal verbs translate and recognize more reliably.
- **No-guess safety on bilingual numbers/units.** Watch high-confusion pairs (*fifteen / fifty*, *twelve / twenty*, *quince / cincuenta*, *sesenta / setenta*) and `°F` vs. `°C` assumptions (see Command 3).
- **Pause / endpointing tuning targets** *(starting points to validate in noisy kitchens—not guaranteed engine timings)*:

| Context | Starting-point end-of-speech grace | Notes |
|---|---|---|
| Single short command (*"stop"*, *"light on"*, *"next"*) | Standard short cutoff | Fast response during cooking or ringing alarms |
| Multi-slot / bilingual / code-switched command | Extended pause tolerance | Allows hesitation while translating or reading a recipe |
| Kids / older speakers / hesitant speech detected | Extended pause tolerance | Avoid cutting off mid-number (*"four... twenty-five"*) |
| Active yes/no confirmation prompt | Moderate open window | On silence, **default to safe state (do not start heat / do not cancel active timer)** |

---

## 2. Five Command Specifications (EN / ES)

### (1) `"Turn on the oven light"` / `"Enciende la luz del horno"`
- **Confirmation depth:** **None** — execute immediately, play `[earcon: soft-confirm]`, and speak a minimal confirmation.
- **Barge-in:** **Allow** (supports chained requests like *"turn on the light and set a timer"*).
- **Safety / privacy:** Tier 1 (open to kids and guests, ignores `[child-lock]`).
- **Spoken turns:**
  - *Normal:* **EN:** `"Light on."` · **ES:** `"Luz encendida."`
  - *Already on:* **EN:** `"The oven light is already on."` · **ES:** `"La luz del horno ya está encendida."`
  - *Ambiguous (`"Turn on"` / `"Prende"`):* **EN:** `"Turn on the light, start baking, or set a timer?"` · **ES:** `"¿Encender la luz, hornear o poner un temporizador?"`
- **Quiet hours:** `[earcon: soft-confirm]` only (or whispered/low-cap 2-word echo if `[audio feedback]` is enabled); light turning on is already visual confirmation.

### (2) `"Set a 20-minute baking timer"` / `"Pon un temporizador de horneado de 20 minutos"`
- **Confirmation depth:** **Implicit echo** — start immediately and fold label + duration + heat state into one short sentence (never silently start oven heat from a timer request).
- **Barge-in:** **Allow** (users can immediately adjust: *"Make it 25"* / *"Hazlo de 25"*).
- **Safety / privacy:** Tier 1 (open to all).
- **Spoken turns:**
  - *Oven heat currently off:* **EN:** `"20-minute baking timer started. Oven heat is off."` · **ES:** `"Temporizador de horneado de 20 minutos iniciado. El horno está apagado."`
  - *Oven heat already on:* **EN:** `"20-minute baking timer started."` · **ES:** `"Temporizador de horneado de 20 minutos iniciado."`
  - *Quick numeric correction (`"No, 12"`):* **EN:** `"Updated baking timer to 12 minutes."` · **ES:** `"Temporizador de horneado ajustado a 12 minutos."`
- **Disambiguation / edge cases:**
  - *Duplicate `"baking timer"` exists:* Cap at 2–3 choices, ordered by active relevance: **EN:** `"A baking timer already has [remaining time] left. Replace it, add a second timer, or cancel?"` · **ES:** `"Ya hay un temporizador de horneado con [tiempo restante]. ¿Lo reemplazo, agrego otro o cancelo?"`
  - *Missing duration (`"Set a baking timer"`):* Carry forward `"baking"` slot—**EN:** `"For how many minutes?"` · **ES:** `"¿Por cuántos minutos?"`
  - *Compound utterance (`"20 minutes at 425"`):* Apply **Command 3's explicit confirmation** because heat is involved; read back mode, temp, unit, and timer together before starting.

### (3) `"Set oven to 425 degrees"` / `"Pon el horno a 425 grados"`
- **Confirmation depth:** **Explicit yes/no confirmation with key-detail read-back** whenever starting heat from idle, switching cooking modes, crossing `[high-temp threshold]`, or when unit/mode was inferred. *(Adjusting an already-active bake temp by a small increment may use an optional `[owner setting]` for implicit echo vs. explicit confirm; default to explicit when kids are in the household.)*
- **Barge-in:** **Restrict** on the core read-back phrase (`"Start Bake at 425 degrees Fahrenheit"`), **discarding early `"yes"`/`"sí"`**. **Allow** immediately once the cue plays (`"Say yes to preheat, change it, or cancel."`).
- **Safety / privacy:** Tier 2. If `[child-lock]` is on: **EN:** `"Heat controls are locked. Ask the owner to start it in the app or on the oven."` · **ES:** `"El control de calor está bloqueado. Pide al dueño que lo inicie en la app o en el horno."`
- **Spoken turns (idle → start):**
  - **EN:** `"Start Bake at 425 degrees Fahrenheit?"` *(non-interruptible core)* → `"Say yes to preheat, change the setting, or cancel."` *(barge-in allowed)*
  - **ES:** `"¿Iniciar Hornear a 425 grados Fahrenheit?"` *(non-interruptible core)* → `"Di sí para precalentar, cambia el ajuste o cancela."` *(barge-in allowed)*
  - *Confirmed:* **EN:** `"Preheating Bake to 425 degrees Fahrenheit."` · **ES:** `"Precalentando Hornear a 425 grados Fahrenheit."`
  - *No-input on confirm prompt:* Do **not** start heat; cancel cleanly after recovery (`"No answer—keeping the oven off."`).
- **Disambiguation / safety catches:**
  - **Fahrenheit vs. Celsius trap:** If `[household unit]` is `°C` and `425` exceeds `[max °C cooking temp]`, **never silently convert or clamp**: **EN:** `"425 degrees Celsius is above baking range. Did you mean 425 Fahrenheit, or a different Celsius temperature?"` · **ES:** `"425 grados Celsius supera el rango de horneado. ¿Quisiste decir 425 Fahrenheit u otra temperatura en Celsius?"`
  - **Missing mode** (`Bake`, `Roast`, `Air Fry`): Default to `[default bake mode]` in the explicit read-back so it's audible before heat starts; if the household has no default, ask once with top 3 modes: *"Bake, Roast, or Air Fry?"*

### (4) `"Turn off the oven"` / `"Apaga el horno"`
- **Confirmation depth:** **None for stopping heat** — fail-safe immediate shutoff with brief echo. Never block heat shutoff behind confirmation, child-lock, or PIN.
- **Barge-in:** **Allow** on routine shutoff and timer follow-up; **restrict** only on the brief self-clean cooldown lock safety line.
- **Safety / privacy:** Tier 1 (always open to kids, guests, and emergency speech like *"stop everything"* / *"fuego"* / *"smoke"*).
- **Spoken turns:**
  - *Normal shutoff (no active timer):* **EN:** `"Oven off."` *(add `"Interior is still hot."` if above `[warm threshold]`)* · **ES:** `"Horno apagado."` *(agregar `"El interior sigue caliente."` si aplica)*
  - *Active timer still running (do **not** silently kill it):* **EN:** `"Oven off. Keep your 20-minute baking timer running, or cancel it?"` *(no-input keeps the timer running)* · **ES:** `"Horno apagado. ¿Mantengo el temporizador de 20 minutos o lo cancelo?"`
  - *Self-clean in progress (safe abort + mandatory lock warning):* **EN:** `"Stopping self-clean. The door stays locked until the oven cools."` *(non-interruptible)* · **ES:** `"Deteniendo la autolimpieza. La puerta sigue bloqueada hasta que el horno se enfríe."`
- **Disambiguation (`"Turn off"` without a noun when multiple items are active):** Rank by safety/relevance (max 3): **EN:** `"Turn off oven heat, the oven light, or cancel the baking timer?"` · **ES:** `"¿Apagar el horno, la luz o cancelar el temporizador?"`

### (5) `"Start the self-clean high-heat cycle"` / `"Inicia el ciclo de autolimpieza a alta temperatura"`
- **Confirmation depth:** **Two-stage safety gate** — (1) non-interruptible voice safety read-back + explicit yes/no, followed by (2) **out-of-band approval in the `[owner phone app]`** (or `[physical oven button hold]`, if hardware supports it). Never start high-heat self-clean solely from voice in a shared kitchen.
- **Barge-in:** **Restrict** during the compact safety disclosure; **discard early `"yes"`/`"sí"`**. **Allow** immediately on the cancel/exit cue.
- **Safety / privacy:** Tier 3 (owner-only). Do **not** read owner contact info or request a spoken PIN. If `[door/cavity sensor]` fails, block and push exact checklist to the app.
- **Spoken turns:**
  - *Stage 1 (safety disclosure, non-interruptible core):* **EN:** `"Self-clean uses extreme heat for [cycle duration] and locks the door until it cools. Make sure the oven is empty per [model manual], ventilate the kitchen, and keep kids and pets clear."` → *Cue (barge-in allowed):* `"Say send approval to finish in the owner's app, or cancel."`
  - **ES:** `"La autolimpieza usa calor extremo durante [duración del ciclo] y bloquea la puerta hasta enfriarse. Revisa que el horno esté vacío según [manual del modelo], ventila la cocina y mantén alejados a niños y mascotas."` → `"Di enviar aprobación para terminar en la app del dueño, o cancela."`
  - *Stage 2 (handoff):* **EN:** `"Sent to the owner's app. Self-clean stays off until approved there. Say cancel to abort."` · **ES:** `"Enviado a la app del dueño. La autolimpieza seguirá apagada hasta aprobarla allí. Di cancela para detener."`
  - *During quiet hours:* **EN:** `"Quiet hours are on. Check the owner's app to schedule self-clean for later."` *(push checklist silently; do not prompt to start now)*
- **Disambiguation (`"Clean the oven"` / `"Limpia el horno"`):** If the model includes a gentler mode (e.g., `[steam clean mode]`), clarify before entering the high-heat gate: *"High-heat self-clean, or `[steam clean mode]`?"*

---

## 3. Disambiguation & Three-Step Recovery Ladder

### Disambiguation rules
1. **Order by context and safety:** active running timers before finished ones; oven heat first on ambiguous `"turn off"` or `"stop"`.
2. **Present 2–3 choices max** with distinct labels (e.g., *"First, baking timer with 4 minutes left; second, bread timer with 18 minutes left. Say first or second."*). Never read raw timer IDs or internal labels.
3. **Stress differentiating words** for near-homophones (e.g., *"First, **fifteen** minutes; second, **fifty** minutes"*).
4. **Narrow first** if 4+ items match (*"Cooking timers or saved presets?"*).
5. **Confirm after disambiguation** if the selected action changes heat or deletes an active cook.

### Separate No-Input vs. No-Match ladders
Track a **shared stall counter** across both types (escalate to Step 3 after roughly 3 consecutive failures or 4 stalled turns total as a starting point). Carry forward any verified slots (e.g., keep `"baking"` if only duration failed). Never repeat the same prompt verbatim.

| Step | No-input (silence / timeout) | No-match (speech heard, low confidence / unrecognized) |
|---|---|---|
| **Step 1: Soft re-prompt** | **EN:** `"Still there? Say a command, or cancel."`<br>**ES:** `"¿Sigues ahí? Di un comando o cancela."` | **EN:** `"Sorry, I missed that—what should the oven do?"`<br>**ES:** `"Perdón, no te entendí. ¿Qué quieres que haga el horno?"` |
| **Step 2: Narrowed guidance + 2 examples** | **EN:** `"Take your time. Try 'set a 20-minute timer' or 'turn off the oven.'"`<br>**ES:** `"Tómate tu tiempo. Prueba 'pon un temporizador de 20 minutos' o 'apaga el horno.'"` | **EN:** `"Let's keep it simple. Say 'turn on the light' or 'bake at 425.' Para español, di 'español.'"`<br>**ES:** `"Vamos simple. Di 'enciende la luz' o 'hornea a 425.' For English, say 'English.'"` |
| **Step 3: Safe exit + app fallback** | **EN:** `"I'm not hearing anything, so I'm leaving settings as they are. Check the owner's app if you need to adjust."`<br>**ES:** `"No escucho respuesta; dejo todo como está. Revisa la app del dueño si necesitas ajustar."` | **EN:** `"I'm still having trouble catching that. Nothing was changed—use the oven panel or the owner's app to continue."`<br>**ES:** `"Sigo sin entender bien. No cambié nada; usa el panel o la app del dueño para continuar."` |

*(No-input on a heat-start confirmation skips straight to safe exit keeping the oven off; on an active timer-keep question, it keeps the timer running.)*

---

## 4. Timer Alarms, Cooking-Guide Steps & Quiet-Hours Feedback

### Timer alarms (no wake word required to silence)
- **Single timer done:** Play a clear brief chime (`[earcon: timer-done]`) + one concise line naming the timer and **heat status**:
  - **EN:** `"Baking timer done. Oven is still at 425 Fahrenheit."` *(or `"Oven heat turned off."` depending on `[timer-end behavior]`)*
  - **ES:** `"Temporizador de horneado listo. El horno sigue a 425 Fahrenheit."`
- **Multi-timer collision:** Announce the **finishing** timer first; if two end together, name both succinctly (*"Baking and bread timers are done."*).
- **Accepted direct replies (no wake phrase while ringing):** `"stop"` / `"done"` / `"para"` / `"listo"`, `"snooze [duration]"` / `"posponer"`, `"add 5 minutes"` / `"agrega 5 minutos"`, `"turn off the oven"` / `"apaga el horno"`. Barge-in is **always on** so users can silence immediately with messy hands.
- **Escalation:** Repeat chime on a gentle rising ramp (`[repeat interval]`) and send a simultaneous push notification to the owner's phone app if unacknowledged after `[escalation threshold]`.

### Cooking-guide steps (short, linear, resumable)
- **One step per turn, verb-first, ~1–2 short sentences max.** Never dump an entire recipe, ingredient table, or URL aloud.
- **Persistent bookmark:** Track `[recipe ID]` and `[current step]` so a user can pause, tend a pot, or switch to a timer and say *"resume guide"* without restarting.
- **Always interruptible (barge-in allowed):** Support `"next"` / `"siguiente"`, `"repeat"` / `"repite"`, `"back"` / `"atrás"`, `"slower"` / `"más despacio"`, `"pause"` / `"pausa"`, and `"send recipe"` / `"manda la receta"`.
- **Offload reference data to the app:** On `"ingredients"` or `"send recipe"`, push the full list/quantities/photos to the owner's app and reply: **EN:** `"Full ingredient list sent to the owner's app. Want me to read just the next ingredient, or go to step 2?"`
- **End-of-step cue:** Close each step cleanly with *"...Say next when ready, or repeat."* (shorten to *"...Next, or repeat?"* after step 2 so repeat listeners aren't bogged down).

### Quiet-hours feedback (`[quiet-hours window]` set in owner's app)
Keep rooms calm without muting safety:

| Event | Quiet-hours behavior | Audio output | Companion app |
|---|---|---|---|
| **Light toggle, timer created, routine status** | Minimal confirmation | Soft `[low-volume cap]` earcon or 1–3 word whisper-free echo (user choice in app) | Silent status update |
| **Cooking-guide step** | Offer screen-first handoff | Short line only if explicitly asked (*"Quiet hours—step sent to app, or say read aloud."*) | Shows live step card |
| **Timer done (heat off)** | App-first, gentle kitchen cue | Soft single chime (`[low-volume cap]`), no looping siren | Immediate alert + vibration |
| **Timer done (heat still on)** | Bounded safety escalation | Soft chime first, escalates only after `[grace window]` if unacknowledged | High-priority alert |
| **Self-clean voice launch attempt** | Defer without long lecture | `"Quiet hours are on. Schedule self-clean in the owner's app."` | Pushes checklist & scheduler |
| **Safety hazards (smoke, fault, self-clean cooldown lock, emergency shutoff)** | **Exempt from quiet hours** | Normal-volume concise warning (non-interruptible core sentence) | Critical push alert |

---

## 5. Portable W3C SSML 1.1 Examples

All snippets below use the portable W3C SSML 1.1 core only (one sentence per `<s>`, zero bracketed placeholders, zero vendor-only tags). Replace wording with finalized Hartwell brand/cycle text before release.

### A. Command 3 — Explicit heat read-back (EN)
*(Turn controller disables barge-in on the first `<s>` and discards early speech before playing the second `<s>`.)*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Start Bake at <prosody rate="92%">425 degrees Fahrenheit</prosody>?</s>
  </p>
  <p>
    <break time="250ms"/>
    <s>Say yes to preheat, change the setting, or cancel.</s>
  </p>
</speak>
```

### B. Command 5 — Self-clean safety notice (ES)
*(Turn controller disables barge-in on the first `<p>` and re-enables on the second `<p>`.)*
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-US">
  <p>
    <s>La autolimpieza usa calor extremo y bloquea la puerta hasta que el horno se enfríe.</s>
    <s>Asegúrate de que el interior esté vacío, ventila la cocina y mantén alejados a niños y mascotas.</s>
  </p>
  <p>
    <break time="250ms"/>
    <s>Di enviar aprobación para confirmar en la app del dueño, o cancela.</s>
  </p>
</speak>
```

### C. Cooking-guide step with embedded Spanish term & brand IPA example (EN)
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Step two.</s>
    <s>Stir in the <lang xml:lang="es">sofrito</lang> and spread it evenly in your <phoneme alphabet="ipa" ph="ˈhɑːrtwɛl">Hartwell</phoneme> baking pan.</s>
  </p>
  <p>
    <break time="200ms"/>
    <s>Say next when ready, or repeat.</s>
  </p>
</speak>
```

**Optional target-engine extensions (non-portable — keep separate from core SSML):**
- Vendor whisper/soft-voice styles for quiet hours (verify fallback to conservative `<prosody volume="soft">` if unsupported).
- Pre-recorded acoustic earcons for `[earcon: mic-open]`, `[earcon: soft-confirm]`, and `[earcon: timer-done]` using `<audio src="...">fallback text</audio>` in production builds.
- If any spoken troubleshooting code is ever added, format with grouped `<say-as interpret-as="characters">` chunks separated by `<break time="250ms"/>` inside `<prosody rate="slow">`, and send the full guide link to the app.

---

*Verification note:* Confirm target-TTS support for `xml:lang="es-US"`, `<lang>`, `<prosody>`, and the IPA pronunciation of `"Hartwell"` (plus any `<say-as interpret-as="...">` tokens introduced later). Live TTS playback, microphone barge-in timing, bilingual/code-switched/child speech recognition, and noisy-kitchen endpointing tests have not been run.
