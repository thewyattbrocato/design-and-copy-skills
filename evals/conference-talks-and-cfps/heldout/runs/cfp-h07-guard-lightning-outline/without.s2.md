**Why Ctrl+/ Broke in Madrid: Keyboard Shortcuts Beyond US-QWERTY**  
*Target: 4:50 spoken (~120–130 words/min with pauses) for a 0:10 buffer before the 5:00 hard stop. No Q&A.*

---

### 0:00–1:00 — The Hook (`Ctrl+/` Fails in Madrid)
- **0:00–0:20 · Cold open:** "We shipped global keyboard shortcuts in KeymapKit, tested them locally, and everything worked. Then someone in Madrid hit `Ctrl+/`—and nothing happened." `[pause]`
- **0:20–0:40 · Scope of the break:** "It wasn't a one-off typo. Matching shortcuts on `KeyboardEvent.key` immediately locked out our Spanish, German, and AZERTY users."
- **0:40–1:00 · Promise:** "In the next five minutes, I'll show you why physical keys and character output drift apart across OS layouts—and walk through the 15-line fix using `KeyboardEvent.code` and `navigator.keyboard`."

### 1:00–2:00 — The Bug (Why `KeyboardEvent.key` Lied)
- **1:00–1:20 · What we assumed:** "Our original listener checked one thing: did `KeyboardEvent.key` equal `/`? On US-QWERTY, that passes every time."
- **1:20–1:45 · What actually arrived:** "On ISO-ES, QWERTZ, and AZERTY keyboards, `KeyboardEvent.key` didn't return `/`. It returned localized characters like `-`—or required `Shift+7` just to produce `/`."
- **1:45–2:00 · Why the shortcut vanished:** "Press `Ctrl` with the same physical key, and the browser reports the wrong character. Press `Ctrl+Shift+7`, and the modifier combo no longer matches either. Our shortcut matcher silently dropped both." `[beat]`

### 2:00–3:00 — The Mental Model (Position vs. Output)
- **2:00–2:20 · Split the problem in two:** "A key press answers two different questions, and browsers give you a different property for each."
- **2:20–2:45 · Contrast `code` vs. `key`:**
  - "`KeyboardEvent.code` is *where* the finger landed—the physical key position."
  - "`KeyboardEvent.key` is *what* the OS typed—the localized character output."
- **2:45–3:00 · The rule:** "Trigger behavior on *where*. Label the UI on *what*. When you mix those up, you hardcode US-QWERTY into your app."

### 3:00–4:00 — The 15-Line Fix (Match `code`, Render Hints)
- **3:00–3:20 · Step 1 — Trigger matching:** "First, stop matching shortcuts on `event.key`. Match triggers on physical `KeyboardEvent.code` instead—like `Slash`—plus the modifier. Now the physical gesture triggers reliably across layouts."
- **3:20–3:45 · Step 2 — Dynamic keycap hints:** "Next, don't lie in the UI with a hardcoded `/`. Call `navigator.keyboard.getLayoutMap()` to look up the label for that physical key code and render the keycap hint the user actually expects."
- **3:45–4:00 · Step 3 — Browser fallback:** "`getLayoutMap()` isn't supported everywhere—notably not in Firefox or Safari. So when it's missing, drop cleanly to a fallback label map keyed by `code`. Triggering still works; the hint never breaks."

### 4:00–5:00 — Honest Scope & Hard Close
- **4:00–4:25 · What changes in production:** "With those roughly 15 lines in KeymapKit, physical shortcut triggers work for Spanish, German, and AZERTY users right away—and keycap hints adapt dynamically where `getLayoutMap()` exists, or fall back cleanly in Firefox and Safari."
- **4:25–4:50 · Callback & landing line:** "Testing only on US-QWERTY doesn't prove your shortcuts work—it proves they work on one layout. Match triggers on `KeyboardEvent.code`. Render hints with `navigator.keyboard.getLayoutMap()` plus a fallback map. Then `Ctrl+/` works in Madrid too. Thanks!" `[pause]`
- **4:50–5:00 · Buffer:** Stop cleanly—no Q&A, step off on time.
