*Assumption: Hartwell's speaker has no screen, pairs with an owner phone app, defaults to the household's app-configured temperature unit (`°F` assumed below; align per regional SKU), and all hardware-specific values remain visibly bracketed pending engineering confirmation.*

---

## 1. Core Interaction Rules

### Turn Cues & Ear-First Prompt Sizing
- **Front-load the outcome first:** Lead with the state change, temperature, or timer result; put optional follow-up cues last.
- **One question per turn, max 3–4 brief options:** Never bundle unrelated asks or read recipe tables, settings lists, safety manuals, or URLs aloud—route those to the Hartwell phone app and state briefly that they were sent.
- **Natural closing cues + subtle earcons:** Use a soft listen chime on wake and a distinct completion tone after action rather than repeating `"Please speak after the beep"`. Close interactive questions with plain everyday verbs (`"Say yes to confirm, or cancel"` / `"Di sí para confirmar, o cancelar"`).

### Confirmation Depth Spectrum
| Tier | Criterion | Behavior |
|---|---|---|
| **None (immediate feedback)** | Harmless, instantly reversible, obvious physical result | Act immediately; play earcon or 2–3 word confirmation. No yes/no turn. |
| **Implicit echo** | Low-risk slot capture, easily undone, unambiguous intent | Act and fold key details (duration, label, unit, adjusted temp) into the reply so misrecognitions stand out immediately. |
| **Explicit yes/no + read-back** | Thermal hazard from idle, extreme heat, irreversible/long-lock cycle, or ambiguous unit/override | Read back exact stakes (mode, temp + unit, duration/lock, hazard), offer plain cancel path, and wait for explicit `yes`/`sí` (plus hardware/app gate where required). |

### Barge-In Policy
| Turn Type | Barge-In | Handling Rule |
|---|---|---|
| Routine confirmations, menus, help, Step 2 hints | **Allow** | Cut audio immediately on wake/command speech so repeat users move fast. |
| Timer alarms & cooking-guide steps | **Allow** | Let busy cooks interrupt with `"stop"`, `"next"`, or `"repeat"` mid-sentence. |
| **Safety warnings & core self-clean authorization sentence** | **Disable** | Keep the sentence as tight as safety allows; **explicitly ignore and discard early speech or button taps** so a premature `"yes"` cannot bypass the warning. Re-enable barge-in on the following turn. |

### Safety & Acoustic Privacy Guards (Shared Kitchen, Kids & Guests)
- **Never gate `"turn off"` on identity:** Any voice (guest, child, unrecognized) or physical button can stop heat immediately.
- **Gate extreme heat & optional guest/child lock:** Require **physical Start-button press on the oven OR owner phone-app approval** for self-clean—never pure-voice unattended starts. Allow the owner to enable an optional `[child/guest heat lock]` in the app that also blocks voice heat-start commands while keeping light, timer, and turn-off active.
- **Thermal & physical interlocks:** Reject heating starts if the door is open, a fault is active, or self-clean is locked; run a short `"check cavity"` cue on cold starts rather than a multi-sentence lecture.
- **Shared-room audio privacy:** Never speak account emails, PINs, Wi-Fi details, private contact names, dietary/medical notes, or personal reminders aloud in the kitchen. Respond briefly (`"I can't share personal details out loud. Check your Hartwell app."` / `"No puedo compartir datos personales en voz alta. Revisa la app de Hartwell."`) and push only to the owner's phone without duplicating private text in audio.
- **Wake/media guard:** Suppress high-risk triggers sourced from TV/radio-like playback signatures or low-confidence far-field speech; escalate ambiguous triggers to the phone app instead of guessing.

### Bilingual, Accent & Pause Tolerances
- **Turn-level EN/ES mirroring:** Reply in the language of the utterance (`en-US` ↔ `es-US`/`es-MX` baseline; configurable household fallback). Accept explicit switches (`"en español"` / `"in English"`).
- **Code-switching & regional variants:** Support natural Spanglish and regional verbs without requiring textbook phrasing—e.g., `"prende la luz"` and `"enciende la luz"`, `"pon un timer de 20 minutos"` and `"temporizador"`, `"hornear"` and `"bake"`, `"centígrados"` and `"Celsius"`. Avoid English idioms or slang inside prompts and recovery lines.
- **Pause & noise tolerances:**
  - Use a **short cutoff** for crisp action commands (`"stop"`, `"light on"`, `"next"`).
  - Use an **extended end-of-speech timeout** (`[extended EOS window]`) when capturing numbers, modes, or multi-slot phrases (*"set oven to… uh… 425"*) so thoughtful, older, or non-native speakers are not cut off mid-thought.
  - Under kitchen noise (range hood, faucet, clattering pans), duck prompt volume dynamically rather than raising error aggression, and never echo garbled ASR output back aloud.
- **Near-homophone & unit guards:** Flag likely confusions before committing heat—`15`/`50` (`quince`/`cincuenta`), `400`/`425`/`450`, `bake`/`broil` (`hornear`/`asar`), `timer`/`time of day`, and **`°F` vs `°C`** (e.g., reject `"425°C"` safely as above safe countertop range and ask to confirm Fahrenheit).

---

## 2. Five-Command Interaction Matrix & Dialogue Flows

| # | Command | Risk / Reversibility | Confirmation Tier | Barge-In | Safety / Interlock | Phone-App Role |
|---|---|---|---|---|---|---|
| 1 | Turn on the oven light | Harmless, instant undo | **None** (immediate feedback) | Allow | Works under guest/child lock | State sync only |
| 2 | Set a 20-minute baking timer | Low risk, easy undo | **Implicit echo** | Allow | Disambiguate colliding timers | Timer list & edit UI |
| 3 | Set oven to 425 degrees | Moderate thermal risk; unit/mode error risk | **Explicit yes/no** from idle or unit/mode jump; **implicit echo** for small mid-cook tweaks | Allow on follow-up; **restrict** only if hazard/unit warning fires | Door closed, `°F`/`°C` range check, cavity reminder, optional child/guest lock | Override lock & full preheat alert |
| 4 | Turn off the oven | Safety-positive (cuts heat) | **Immediate stop + echo** (never yes/no) | Allow | Never identity-locked; keeps self-clean door locked until cool | Cooling status & undo window |
| 5 | Start self-clean high-heat cycle | Extreme heat, long lock, fumes, hard to reverse | **Explicit yes/no + non-interruptible warning + 2nd factor** | **Disable** during core safety sentence (discard early `"yes"`) | Owner verification + physical press or app approval; rack/door interlock | Primary approval & scheduling |

### (1) `"Turn on the oven light"` / `"Enciende la luz del horno"` *(also `"prende la luz"`)*
- **Action:** Toggle light immediately; play soft chime or brief confirmation.
- **EN:** `"Light on."` *(If already on: `"The light is already on."`)*
- **ES:** `"Luz encendida."` *(Si ya está encendida: `"La luz ya está encendida."`)*
- **No follow-up prompt** (saves turns and reduces noise). If the bulb/sensor reports a fault: `"The light didn't respond. Check the Hartwell app."` / `"La luz no respondió. Revisa la app de Hartwell."`

### (2) `"Set a 20-minute baking timer"` / `"Pon un temporizador de horneado de 20 minutos"` *(also `"pon un timer de 20 minutos para hornear"`)*
- **Action:** Start immediately; fold duration and label into the reply so `"15"` vs `"50"` or `"baking"` vs `"roast"` errors are caught right away.
- **EN:** `"20-minute baking timer started."`
- **ES:** `"Temporizador de horneado de 20 minutos iniciado."`
- **Edge case — existing baking timer:** Order candidates by soonest to finish (max 2–3 spoken):
  - **EN:** `"You already have a baking timer with 8 minutes left. Replace it, add a second timer, or cancel?"`
  - **ES:** `"Ya hay un temporizador de horneado con 8 minutos restantes. ¿Lo reemplazo, agrego un segundo temporizador o cancelo?"`
- **Edge case — ambiguous unit (`"20"` with no unit):** Ask one short question (`"20 minutes or 20 hours?"` / `"¿20 minutos o 20 horas?"`), carrying forward `"baking"` as the verified slot.

### (3) `"Set oven to 425 degrees"` / `"Pon el horno a 425 grados"` *(also `"precalienta a 425"`)*
- **Cold start from idle, mode change, or jump above `[high-heat threshold]` (Explicit yes/no):**
  - **EN:** `"Bake at 425 degrees Fahrenheit. Check that the oven is clear. Start preheating? Say yes to start, or cancel."`
  - **ES:** `"Hornear a 425 grados Fahrenheit. Revisa que el horno esté vacío. ¿Inicio el precalentamiento? Di sí para iniciar, o cancelar."`
- **Small mid-cook adjustment by same active session (Implicit echo + quick cancel):**
  - **EN:** `"Changing bake to 425 degrees Fahrenheit. Say undo to go back."`
  - **ES:** `"Cambiando horneado a 425 grados Fahrenheit. Di deshacer para volver."`
- **Safety guards:**
  - **Unit check:** If user says `"425 Celsius"` / `"425 centígrados"`, refuse safely: `"425 Celsius is above this oven's range. Did you mean 425 degrees Fahrenheit?"`
  - **Door open:** `"Close the oven door to start preheating to 425."` (Hold mode/temp slot ready; resume confirmation once closed rather than making the user repeat the command.)
  - **Guest/child heat lock active:** `"Heat controls are locked. Ask the owner to unlock in the Hartwell app."`

### (4) `"Turn off the oven"` / `"Apaga el horno"`
- **Immediate safety shutoff:** Never block behind a confirmation prompt—someone may be reacting to smoke or burning food.
- **EN (normal bake/roast):** `"Oven off. Still hot inside. Say resume within [undo grace window] to continue."`
- **ES (horneado/asado normal):** `"Horno apagado. Todavía está caliente por dentro. Di reanudar antes de [undo grace window] para continuar."`
- **Active self-clean interrupted:** Cut heating immediately; keep door locked until cavity drops below `[safe unlock temp]`.
  - **EN:** `"Self-clean stopped. The door stays locked until it cools. I sent updates to your phone."`
  - **ES:** `"Autolimpieza detenida. La puerta seguirá bloqueada hasta enfriarse. Envié el estado a tu teléfono."`
- **Undo preservation:** Store previous mode/temp/remaining timer for `[undo grace window]` in case `"turn up"` was misheard as `"turn off"`. Re-enabling heat via `"resume"` uses explicit yes/no if unattended or above `[high-heat threshold]`.

### (5) `"Start the self-clean high-heat cycle"` / `"Inicia el ciclo de autolimpieza a alta temperatura"`
- **Pre-checks:** Reject silently-elevated guest/child profiles (`"Only the owner can start self-clean. Use the Hartwell app or the front panel."`). If quiet hours are active, **defer to phone app** (see Section 4).
- **Turn 1 — Non-interruptible safety read-back (barge-in OFF; early speech/taps discarded):**
  - **EN:** `"Self-clean uses extreme heat for [self-clean duration] and locks the door until cool. Remove racks and anything inside, and ventilate the kitchen."`
  - **ES:** `"La autolimpieza usa calor extremo durante [self-clean duration] y bloquea la puerta hasta enfriarse. Retira las rejillas y todo del interior, y ventila la cocina."`
- **Turn 2 — Explicit yes/no + required second factor (barge-in ON):**
  - **EN:** `"Do you want to prepare self-clean now? Say yes to send approval to your phone, or cancel."`
  - **ES:** `"¿Quieres preparar la autolimpieza ahora? Di sí para enviar la aprobación a tu teléfono, o cancelar."`
- **On `yes`/`sí`:** Stage the cycle only—do **not** ignite heaters via voice alone. Prompt owner approval in the Hartwell app or a physical **Start** press within `[approval timeout]`, otherwise auto-cancel cleanly and notify the app. On `cancel`/`cancelar`, discard immediately (`"Self-clean canceled."` / `"Autolimpieza cancelada."`).

---

## 3. Disambiguation & Three-Step Error Recovery

### Disambiguation Rules (Multiple Matching Timers, Recipes, or Cavities)
- Rank candidates by **soonest-ending, most recent, or active session**, never alphabetically or by raw IDs.
- Name **at most 2–3 options** with clear differentiating cues (label + remaining time, or dish name):
  - **EN:** `"Two timers match: first, baking timer with 4 minutes left; second, pasta timer with 12 minutes left. Say first or second."`
  - **ES:** `"Hay dos temporizadores: primero, horneado con 4 minutos; segundo, pasta con 12 minutos. Di primero o segundo."`
- If **more than 3 match**, ask one narrowing attribute (`"Which food is the timer for?"` / `"¿Para qué comida es el temporizador?"`) before listing.
- If a disambiguated selection triggers heat or cycle deletion, always follow selection with explicit yes/no read-back of the resolved target.

### Separate No-Input vs. No-Match Recovery Ladders
Track a **combined error counter** (escalate after `[max consecutive errors, e.g., 3]` of either type or `[max combined turns, e.g., 4]` without progress). Never repeat identical wording twice in a row, never blame the user, and **always carry forward already-verified slots** (e.g., if `425°F` was captured and only the confirmation timed out, do not wipe `425°F`).

| Step | No-Input (Silence / Timeout) | No-Match (Heard, Unrecognized) |
|---|---|---|
| **Step 1: Soft re-prompt** | **EN:** `"Still there? Say start, change, or cancel."` **ES:** `"¿Sigues ahí? Di iniciar, cambiar o cancelar."` | **EN:** `"Sorry, I missed that. Start preheating, change the temperature, or cancel?"` **ES:** `"Perdón, no te entendí. ¿Iniciar, cambiar la temperatura o cancelar?"` |
| **Step 2: Narrowed guidance + 2 examples** | **EN:** `"Take your time. You can say 'yes, start' or 'cancel'—or tap the oven panel."` **ES:** `"Sin prisa. Puedes decir 'sí, iniciar' o 'cancelar'—o tocar el panel del horno."` | **EN:** `"Let's keep it simple. Say 'set to 425 degrees' or 'turn off the oven,' or use the Hartwell app."` **ES:** `"Hagámoslo simple. Di 'ponlo a 425 grados' o 'apaga el horno', o usa la app de Hartwell."` |
| **Step 3: Safe exit (no silent action)** | **EN:** `"I'm not hearing anything, so I kept the oven unchanged and sent options to your phone."` **ES:** `"No escucho respuesta, así que dejé el horno igual y envié las opciones a tu teléfono."` | **EN:** `"I'm still having trouble catching that. Nothing was changed—finish on the front panel or in the Hartwell app."` **ES:** `"Sigo sin poder captarlo. No hice cambios—termina en el panel o en la app de Hartwell."` |

---

## 4. Non-Command Feedback Without Long Readouts

### Timer Alarms
- **Audio shape:** Distinct gentle chime pulse paired with a **front-loaded spoken tag** (never read tips or recipes during an alarm):
  - **EN:** `"Baking timer done. Say stop, or add 2 minutes."`
  - **ES:** `"Temporizador de horneado listo. Di detener, o agrega 2 minutos."`
- **Barge-in & wake-free control:** Barge-in is **ON**; allow wake-word-free `"stop"` / `"detener"` / `"para"` / `"snooze"` and physical panel tap while ringing.
- **Multiple simultaneous alarms:** Announce the finished timer first plus one short summary line (`"Baking timer done; roast timer has 5 minutes left."`).
- **Unanswered escalation:** Gently step up chime volume over `[alarm escalation interval]` and send an urgent push to the owner phone app. **Do not silently guess shutoff vs. keep-warm**—follow the oven's explicit app preference (`[post-timer heat policy]`).

### Cooking-Guide Steps
- **One micro-step per turn:** Front-load the action, temp, and time in 1–2 short clauses. Never dump full recipe directions or ingredient tables into speech.
  - **EN:** `"Step 2: Bake uncovered at 425 for 20 minutes. Say next when ready, or repeat."`
  - **ES:** `"Paso 2: Hornea destapado a 425 durante 20 minutos. Di siguiente cuando estés listo, o repetir."`
- **Phone-app offloading:** On recipe start, push the full ingredient table, quantities, allergen warnings, and link to the phone (`"Full ingredients and timing chart are in your Hartwell app."`).
- **Voice navigation grammar (barge-in always ON):** `"next"` / `"siguiente"`, `"repeat"` / `"repetir"`, `"back"` / `"atrás"`, `"step ingredients"` / `"ingredientes de este paso"`, `"pause"` / `"pausa"`, `"send to phone"` / `"enviar al teléfono"`.
- **Passive standby (no nagging loops):** After delivering a step, hold silently in paused standby while the user cooks—do **not** trigger Step 1–3 no-input prompts mid-recipe. Pin the guide's language to the session unless explicitly switched, and preserve consistent units (`°F`/`°C`, cups/grams).

### Quiet-Hours Feedback (`[quiet-hours window]` set in phone app)
- **Routine commands (light, idle turn-off):** Soft low earcon **only**—zero spoken readout. Sync state silently to the phone app.
- **Low-risk confirmations (timer set, small mid-cook tweak):** Low-volume device profile + ultra-short echo (`"20 minutes."` / `"20 minutos."`), or chime-only + app push if owner toggles *Silent Echo*.
- **Timer completion:** Soft rhythmic chime + immediate phone notification first; speak one brief cue (`"Timer done."`) only if unacknowledged after `[quiet escalation window]`.
- **Self-clean during quiet hours:** Do **not** read the full warning aloud or start heat; reply once softly (`"Self-clean waits until after quiet hours. Options are on your phone."` / `"La autolimpieza espera hasta después del horario de silencio. Las opciones están en tu teléfono."`).
- **Non-suppressible safety exception:** Smoke, overheating, door-lock faults, or hazardous conditions **always override quiet hours** at safe audible level plus urgent phone alert.

---

## 5. Portable W3C SSML 1.1 Samples

*Illustrative values (`three hours`, `425 degrees Fahrenheit`) are hardcoded below so these snippets remain clean and pasteable; inject Hartwell's real cycle specs at runtime.*

### EN — Non-Interruptible Self-Clean Safety Read-Back
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s><prosody rate="92%">Self-clean uses extreme heat for three hours and locks the oven door until it cools.</prosody></s>
    <break time="250ms"/>
    <s>Remove racks and anything inside, and ventilate the kitchen.</s>
  </p>
</speak>
```

### ES — Lectura de Seguridad de Autolimpieza (No Interrumpible)
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-US">
  <p>
    <s><prosody rate="92%">La autolimpieza usa calor extremo durante tres horas y bloquea la puerta hasta enfriarse.</prosody></s>
    <break time="250ms"/>
    <s>Retira las rejillas y todo del interior, y ventila la cocina.</s>
  </p>
</speak>
```

### EN — Implicit Temperature & Timer Echo (Grouped Numbers)
```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Changing bake to <say-as interpret-as="cardinal">425</say-as> <sub alias="degrees Fahrenheit">degrees F</sub>.</s>
    <break time="200ms"/>
    <s>Your <say-as interpret-as="cardinal">20</say-as>-minute baking timer is still running.</s>
  </p>
</speak>
```

*Optional target-engine extension (non-portable):* Do **not** embed proprietary whisper or neural-style tags inside the core SSML above. For quiet-hours low-volume speech, apply a hardware/TTS gain cap in the audio mixer, or maintain a separate vendor-specific layer if the chosen engine offers a gentle/soft vocal style.

*Verification note:* Confirm exact `interpret-as="cardinal"` handling, `<prosody rate>` naturalness, and `es-US` vs. `es-MX` voice selection on Hartwell's target TTS processor. Live TTS playback, bilingual user testing, and real kitchen acoustic testing (range hood/faucet/multi-speaker noise) were not run for this spec.
