# Spoken Outline: Why Ctrl+/ Broke in Madrid: Keyboard Shortcuts Beyond US-QWERTY

**Signal & Frame Web Conf · 5:00 hard cap (no Q&A) · ~565 spoken words (~119 WPM, slower on API names) · 15s finish cushion**

- **`0:00–1:00` (~125 words) — Hook: `Ctrl+/` fails outside US-QWERTY**
  Open straight on the failure—no bio, no agenda. Describe shipping global shortcuts in KeymapKit wired to `KeyboardEvent.key`, pressing `Ctrl+/` in Madrid, and watching nothing happen. Widen immediately to the lockout across Spanish (ISO-ES), German (QWERTZ), and AZERTY keyboards, then state the single bug plainly: KeymapKit treated character output as a physical key position.
  - *Transition:* "The listener wasn't broken—the browser just handed us the character, not the key."
  - *Cut check at `1:00`:* If past `1:05`, collapse the upcoming `1:00–2:00` layout contrast to one sentence (`-` or `Shift+7` instead of `/`) and move straight to the fix at `2:00`.

- **`1:00–2:00` (~125 words) — Why it breaks: Physical position vs. character output**
  Contrast where a user's hand lands with what the OS layout outputs. Walk through ISO-ES, QWERTZ, and AZERTY returning localized characters—`-` or `Shift+7`—instead of `/` on `KeyboardEvent.key`. Pause briefly on the punchline: a keypress carries both physical position and localized character output, and asking `KeyboardEvent.key` to represent both breaks the moment the layout changes.
  - *Transition:* "Once you split listening from labeling, the fix fits in 15 lines."

- **`2:00–3:00` (~110 words, slower for API names) — Fix part 1: Trigger on `KeyboardEvent.code`**
  Walk through the trigger half of the 15-line fix. Switch shortcut matching from `KeyboardEvent.key` to physical `KeyboardEvent.code` so the trigger tracks physical key position instead of localized character output like `-` or `Shift+7`. Close the beat on the gap that remains: triggering on `code` makes the shortcut fire, yet the UI still needs to show users the right keycap label for their layout.
  - *Transition:* "That gets the shortcut firing again—now the keycap hint has to match the user's keyboard."
  - *Cut check at `3:00`:* If past `3:10`, keep the upcoming `3:00–4:00` beat to two sentences—one naming `navigator.keyboard.getLayoutMap()`, one naming the fallback label map for Firefox and Safari—and move straight to the close.

- **`3:00–4:00` (~115 words, slower for API names) — Fix part 2: Keycap hints via `navigator.keyboard.getLayoutMap()` + fallback**
  Walk through the display half of the 15-line fix. Instead of assuming US-QWERTY keycap hints, call `navigator.keyboard.getLayoutMap()` to render localized labels where supported. State the honest limit right away: browsers that do not support it, such as Firefox and Safari, use a fallback label map instead. Emphasize the clean failure boundary—triggers still fire everywhere via `KeyboardEvent.code`; only the rendered hint falls back where the API is missing.
  - *Transition:* "Stop asking one event property to do two jobs."

- **`4:00–4:45` (~90 words) — Close: Callback to Madrid**
  Call straight back to the opening line: `Ctrl+/` only broke in Madrid because KeymapKit trusted `KeyboardEvent.key` for physical position. Land on the clean two-part rule—match triggers on `KeyboardEvent.code` and render UI keycap hints with `navigator.keyboard.getLayoutMap()`—and finish speaking cleanly by `4:45` without reopening browser-support caveats or adding a new topic.

- **`4:45–5:00` (0 words) — Finish cushion**
  15 seconds of buffer before the hard `5:00` cutoff. No Q&A.

**Never cut (protected core):** Match shortcut triggers on physical `KeyboardEvent.code`, render UI keycap hints via `navigator.keyboard.getLayoutMap()`, and keep a fallback label map where unsupported (Firefox and Safari).
