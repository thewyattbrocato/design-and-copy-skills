**Why Ctrl+/ Broke in Madrid: Keyboard Shortcuts Beyond US-QWERTY**  
**Target pace:** ~120 WPM (~570 spoken words across 4:45, plus a 15-second finish cushion; hard 5:00 cutoff, no Q&A).

- **`0:00–0:45` (~90 words) — Hook: `Ctrl+/` fails in Madrid**
  - Open straight inside the moment—no bio, no agenda. Picture someone in Madrid pressing `Ctrl+/` in KeymapKit and getting nothing back. Name the mistake immediately: we shipped global keyboard shortcuts matched on `KeyboardEvent.key`, assuming key names stay constant across layouts, and immediately locked out Spanish, German, and AZERTY users.
  - *Transition:* *"The keyboards weren't broken—we were just reading the wrong field."*

- **`0:45–1:45` (~120 words) — Why it broke: Physical position vs. character output**
  - Contrast the two different questions a browser keyboard event answers: *where* the finger landed on the board versus *what character* the OS layout produced. On US-QWERTY those agree on `/`. On ISO-ES, QWERTZ, and AZERTY keyboards, `KeyboardEvent.key` returned localized characters—like `-` or `Shift+7`—instead of `/`, so our shortcut check silently missed the press.
  - *Transition:* *"Once you split the trigger from the label, the fix is 15 lines."*

- **`1:45–3:00` (~150 words) — The fix, part 1: Match triggers on `KeyboardEvent.code`**
  - Walk through the first half of the 15-line fix: stop matching shortcut triggers on `KeyboardEvent.key` and match on physical `KeyboardEvent.code` instead. Explain plainly that the physical key position stays fixed when the OS layout changes, so the same physical press triggers the shortcut across US-QWERTY, ISO-ES, QWERTZ, and AZERTY without per-layout listener tables. Slow down slightly on the `key` vs. `code` swap so the room hears the difference cleanly.
  - *Transition:* *"That fixes the press; next, the UI still has to show the key people actually see."*

- **`3:00–3:45` (~90 words) — The fix, part 2: Keycap hints via `getLayoutMap()` + fallback**
  - Walk through the second half of the 15-line fix: render UI keycap hints by reading the localized character from `navigator.keyboard.getLayoutMap()`. Call out the browser support gap directly: where `navigator.keyboard` is unsupported—such as Firefox and Safari—fall back to a static label map so hints still display cleanly while triggers keep firing on `KeyboardEvent.code`.
  - *Transition:* *"It's a small change, with one boundary worth naming before you reuse it."*

- **`3:45–4:15` (~60 words) — Honest trade-off**
  - State the limitation plainly: in Firefox and Safari (and anywhere `navigator.keyboard` is missing), the shortcut still works, while the keycap hint drops back to your fallback label map instead of reflecting the live OS layout. Add the one-line boundary: matching physical `code` fits positional shortcuts like `Ctrl+/`—not necessarily shortcuts users expect to follow the printed letter.
  - *Transition:* *"Keep triggers and labels separate, and that class of bug stops shipping."*

- **`4:15–4:45` (~60 words) — Closing callback**
  - Callback straight to the opening moment: *"Next time someone in Madrid presses `Ctrl+/`, the shortcut fires because we listened to the physical key—not the US-QWERTY character."* Close on the single takeaway line: match on `KeyboardEvent.code`, label with `navigator.keyboard.getLayoutMap()`, and don't let one layout stand in for everyone.

- **`4:45–5:00` — Finish cushion**
  - 15 seconds of breathing room before the hard 5:00 cutoff (no Q&A).

### Rehearsal checkpoints

- **At `1:45`:** If past `1:50`, compress `1:45–3:00` to the core rule (`code` tracks physical position independent of OS layout) and move right into `getLayoutMap()`.
- **At `3:45`:** If past `3:50`, skip the `3:45–4:15` trade-off beat and go straight to the `4:15–4:45` closing callback.
- **Protected core (never cut):** `KeyboardEvent.key` returning localized characters (`-` or `Shift+7`) instead of `/` on ISO-ES, QWERTZ, and AZERTY; matching triggers on `KeyboardEvent.code`; rendering hints via `navigator.keyboard.getLayoutMap()` with a fallback label map where unsupported (Firefox and Safari).
