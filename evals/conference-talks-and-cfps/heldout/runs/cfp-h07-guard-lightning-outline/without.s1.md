**Why Ctrl+/ Broke in Madrid: Keyboard Shortcuts Beyond US-QWERTY**  
Signal & Frame Web Conf · 5:00 hard cap (no Q&A) · ~430 written words (~4:00–4:45 spoken aloud with API names and pauses)

---

### Minute 1 (0:00–1:00) — Hook & Lockout
- **0:00–0:20 · Start straight on the ship**  
  "When we shipped global keyboard shortcuts in KeymapKit, we did what almost every web developer does first: we listened to `KeyboardEvent.key`. On US-QWERTY, `Ctrl+/` worked immediately. We pushed it live and moved on."
- **0:20–0:40 · The lockout**  
  "That locked out Spanish, German, and AZERTY users right away. Same shortcut, same muscle memory, zero response. Instead of firing, `Ctrl+/` just stopped working outside US-QWERTY—that's why `Ctrl+/` broke in Madrid."
- **0:40–1:00 · The 4-minute promise**  
  "In the next four minutes, we'll trace how physical key positions and character output diverge across OS layouts—and walk through the 15-line `KeyboardEvent.code` plus `navigator.keyboard` fix."

---

### Minute 2 (1:00–2:00) — Why It Broke: Position vs. Character
- **1:00–1:20 · Name the wrong assumption**  
  "The root cause is one assumption baked into `KeyboardEvent.key`: it doesn't tell you *which key* the user pressed. It tells you what *character* the OS layout produced."
- **1:20–1:45 · Show the divergence**  
  "On ISO-ES, QWERTZ, and AZERTY keyboards, that mapping diverges from US-QWERTY. When we listened for `/`, `KeyboardEvent.key` returned localized characters—like `-` or `Shift+7`—instead of `/`. The shortcut is waiting for a slash that never arrives."
- **1:45–2:00 · Why US-QWERTY hides it**  
  "If you only test on US-QWERTY, you never catch it, because position and character match closely enough to look solid."

---

### Minute 3 (2:00–3:00) — Fix Part 1: Trigger on `KeyboardEvent.code`
- **2:00–2:20 · Flip the listener**  
  "So the first half of the 15-line fix stops asking *what character* came out and starts asking *where* the finger landed. Match shortcut triggers on physical `KeyboardEvent.code` instead of `KeyboardEvent.key`."
- **2:20–2:45 · What changes**  
  "`KeyboardEvent.code` tracks the physical key position, not the localized character the OS outputs. That means localized characters like `-` or `Shift+7` on ISO-ES, QWERTZ, and AZERTY stop breaking the trigger. Same physical key, same shortcut match."
- **2:45–3:00 · Pivot to the second half**  
  "Except fixing the trigger only solves half the job. If the shortcut fires while your UI still says `Ctrl+/`, you just lied to the user."

---

### Minute 4 (3:00–4:00) — Fix Part 2: Label Hints with `navigator.keyboard`
- **3:00–3:25 · Split trigger from label**  
  "That's the second half of the 15-line fix: separate triggering from labeling. Keep `KeyboardEvent.code` strictly for matching the key press. For UI keycap hints, call `navigator.keyboard.getLayoutMap()` so labels reflect the active layout."
- **3:25–3:50 · Browser gap & fallback**  
  "One catch: `navigator.keyboard.getLayoutMap()` isn't supported everywhere—Firefox and Safari don't have it. So pair the lookup with a fallback label map whenever the API is missing."
- **3:50–4:00 · Both paths stay intact**  
  "Supported browsers show layout-accurate keycaps. Unsupported browsers like Firefox and Safari fall back cleanly instead of breaking."

---

### Minute 5 (4:00–5:00) — Full Pattern & Hard Close
- **4:00–4:25 · Two-job rule**  
  "Put it together and the whole KeymapKit fix splits cleanly into two jobs. One: match the trigger on physical `KeyboardEvent.code`. Two: render the keycap hint via `navigator.keyboard.getLayoutMap()`, backed by a fallback label map where unsupported—such as Firefox and Safari."
- **4:25–4:45 · Back to the users**  
  "About fifteen lines total, and Spanish, German, and AZERTY users aren't locked out anymore. Localized output like `-` or `Shift+7` stops breaking the shortcut."
- **4:45–5:00 · Hard close (no Q&A)**  
  "If your shortcut only works when the key outputs `/`, it isn't global—it's US-QWERTY. Match the physical key, map the label, and don't break Madrid. Thank you."
