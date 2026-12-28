Target finishing your last sentence at **4:45** to leave a 15-second buffer for the hard 5:00 stop (no Q&A).

### 0:00–1:00 — Hook & Promise
- **Beat:** Open cold on the failure. You shipped global keyboard shortcuts in KeymapKit, tested `Ctrl+/` on US-QWERTY, and immediately locked out Spanish, German, and AZERTY users.
- **Anchor line:** *"We shipped `Ctrl+/` in KeymapKit. On US-QWERTY, it worked immediately. In Madrid—and for German and AZERTY users—it locked people out."*
- **Transition (~0:50):** *"Here's how physical keys and character output drift apart across OS layouts—and the 15-line fix."*
- **Checkpoint:** Move off setup by **1:00**. Don't linger on backstory.

### 1:00–2:00 — The Bug (`KeyboardEvent.key`)
- **Beat:** Name the mistake: matching triggers on `KeyboardEvent.key`.
- **Verified proof:** On ISO-ES, QWERTZ, and AZERTY keyboards, `KeyboardEvent.key` returned localized characters—like `-` or `Shift+7`—instead of `/`.
- **Pause beat:** Give `Shift+7` a half-second to land. Point out why it stays invisible during development: if you build and test on US-QWERTY, your listener never hits the mismatch.
- **Transition (~1:55):** *"The bug comes from asking one value to do two different jobs."*

### 2:00–3:00 — Mental Model: Position vs. Character
- **Beat:** Split shortcuts into two jobs:
  1. **Triggering** the action: which *physical key position* was pressed.
  2. **Labeling** the UI hint: which *character* belongs on that user's keycap.
- **Contrast:** `KeyboardEvent.key` gives the localized character output after the OS layout runs; `KeyboardEvent.code` gives the physical key position across layouts.
- **Catch:** Fixing only triggers stops locking users out, but hardcoded hints still lie about what's printed on their keyboard.
- **Transition (~2:55):** *"The 15-line fix handles both jobs cleanly."*

### 3:00–4:00 — The 15-Line Fix
- **3:00–3:20 — Trigger:** Match shortcut triggers on physical `KeyboardEvent.code`, not `KeyboardEvent.key`, so shortcuts fire reliably across ISO-ES, QWERTZ, and AZERTY.
- **3:20–3:45 — Label:** Render UI keycap hints using `navigator.keyboard.getLayoutMap()` to map physical codes to the user's actual layout labels.
- **3:45–4:00 — Fallback:** Where `navigator.keyboard.getLayoutMap()` is unsupported—such as Firefox and Safari—fall back to a label map so hints still degrade cleanly.
- **Checkpoint:** Narrate what each piece does in plain speech; skip reading syntax punctuation out loud so you stay on clock.

### 4:00–5:00 — Tight Recap & Hard Stop
- **4:00–4:30 — One-breath recap:** Trigger on `KeyboardEvent.code`, render hints from `navigator.keyboard.getLayoutMap()`, and keep a fallback label map where unsupported (Firefox, Safari).
- **4:30–4:45 — Callback & close:** *"Before shipping your next shortcut, check whether you wired it to a physical key or a localized character—because US-QWERTY isn't the default everywhere. Thank you."*
- **4:45–5:00 — Buffer:** Finish cleanly on the hard 5:00 limit (no Q&A).

---

**Out-loud rehearsal check:** If you pass **2:00** still explaining localized characters, trim the explanation of why US-QWERTY hid the bug so you still enter the 15-line fix right at **3:00**.
