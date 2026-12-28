**Pacing target:** 5:00 hard cap (no Q&A) · ~570 words spoken over 4:45 (~120 WPM, leaving room for API names and pauses) · 15s finish cushion.

- **`0:00–1:00` (~120 words) — Hook: Madrid breaks `Ctrl+/`**
  - Open directly inside the failure—no bio, no agenda: KeymapKit shipped global shortcuts backed by `KeyboardEvent.key`, worked fine on US-QWERTY, and immediately locked out Spanish, German, and AZERTY users.
  - Anchor on the concrete moment in the title: pressing `Ctrl+/` in Madrid silently failed to trigger the shortcut.
  - *Transition:* "Our shortcut handler wasn't broken—we just asked the browser the wrong question."

- **`1:00–2:00` (~120 words) — Root cause: Physical key vs. localized character**
  - Contrast the two things a keyboard event reports: `KeyboardEvent.key` (the character the OS layout outputs) vs. `KeyboardEvent.code` (the physical key position that moved).
  - Trace why listening for `/` in `KeyboardEvent.key` fails across ISO-ES, QWERTZ, and AZERTY: those layouts return localized characters (`-` or `Shift+7`) instead of a plain `/`.
  - *Transition:* "Once you stop asking one property to do two jobs, the fix fits in about 15 lines."

- **`2:00–3:00` (~120 words) — The 15-line fix: Split matching from labeling**
  - Trigger matching: match shortcut triggers on physical `KeyboardEvent.code` so the shortcut stays bound to the same physical position across OS layouts.
  - UI keycap hints: stop hardcoding `/` in hints and menus; read labels from `navigator.keyboard.getLayoutMap()` so the displayed keycap reflects the layout the user actually has.
  - *Cut checkpoint (at `2:00`):* If past `2:10`, skip stepping through individual pieces of the 15-line mapping—state the two-part split (`code` for triggers, `getLayoutMap()` for labels) and move straight to `3:00`.
  - *Transition:* "That keeps triggers and labels aligned where the API exists—which brings us to the browsers where it doesn't."

- **`3:00–4:00` (~120 words) — Browser support & fallback label map**
  - Call out the gap plainly: `navigator.keyboard.getLayoutMap()` isn't supported everywhere, including Firefox and Safari.
  - Show the fallback rule: feature-detect `navigator.keyboard`, and when it is missing, render UI hints from a fallback label map while keeping trigger matching on `KeyboardEvent.code`.
  - Name the honest trade-off: triggers remain reliable across layouts, while unsupported browsers fall back to static label hints instead of live OS keycaps.
  - *Cut checkpoint (at `3:00`):* If past `3:10`, skip the trade-off elaboration and keep only the feature check plus fallback map for Firefox and Safari, then jump to `4:00`.
  - *Transition:* "Even with that fallback, the rule that saved us takes one sentence to remember."

- **`4:00–4:45` (~90 words) — Closing callback: Back to Madrid**
  - Return straight to the opening: when someone hits `Ctrl+/` in Madrid—or on QWERTZ or AZERTY—don't make `KeyboardEvent.key` carry both the trigger and the label.
  - Land the single rule cleanly: match shortcuts on `KeyboardEvent.code`, label them with `navigator.keyboard.getLayoutMap()`, and keep a fallback label map ready for browsers that lack it.
  - *Cut checkpoint (at `4:00`):* If past `4:10`, deliver only the one-sentence Madrid callback and stop by `4:45`.

- **`4:45–5:00` (0 words) — Finish cushion**
  - 15 seconds of buffer before the hard 5:00 cutoff (no Q&A).

**Protected core (never cut):** Matching triggers on `KeyboardEvent.code` and rendering UI keycap hints via `navigator.keyboard.getLayoutMap()` with a fallback label map where unsupported (such as Firefox and Safari).
