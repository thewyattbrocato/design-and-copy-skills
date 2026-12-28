**Keep the setup lean—do not overhaul it.** Alderwood Notes is a calm, prose-first desktop app, so a small, predictable shortcut set is a feature, not a gap. Everything below is already well-chosen; the spec needs **one real bug fix** (the Japanese IME `Enter` race), **two precision checks** (browser/layout collisions on `Cmd/Ctrl+Shift+P` and `Cmd/Ctrl+\`), and clear guardrails to hold off unnecessary power-user sprawl.

---

### Polished Shortcut Spec — Alderwood Notes

**Guiding rule:** Shortcuts are optional fast paths beside visible controls (WCAG 2.1.1). Do not add a chord dump, bare single-letter global hotkeys, or `role="application"` on `<body>` or around the app. Keep future, infrequent commands inside the quick switcher with no dedicated hotkey.

#### 1. Shipped Bindings

| Action | macOS | Windows / Linux | Scope | Matching & notes |
| --- | --- | --- | --- | --- |
| Quick switcher | `⌘K` | `Ctrl+K` | Everywhere **except** focused Markdown editor | Also triggered by the visible sidebar switcher button. Match `event.key` (`k`, case-insensitive). On macOS, leaving `Ctrl+K` unbound preserves native kill-to-end-of-line text editing. |
| Insert link | `⌘K` | `Ctrl+K` | Focused Markdown editor only | Takes precedence over quick switcher while the editor has focus. |
| Quick switcher (from editor) | `⌘⇧P` | `Ctrl+Shift+P` | Focused Markdown editor (and safe globally) | Match `event.key` (`p`, case-insensitive). Safe in packaged desktop builds; **if Alderwood Notes also runs in a browser**, test and offer a remappable fallback (`Cmd/Ctrl+Shift+P` opens a Private Window or the system Print dialog in major browsers). |
| Save | `⌘S` | `Ctrl+S` | Universal (including editor) | Match `event.key` (`s`, case-insensitive). |
| Toggle sidebar | `⌘\` | `Ctrl+\` | Universal | Test on non-US and JIS layouts (where `\` moves or needs `AltGr`/Shift); match via `event.code` (`Backslash`) if positional placement is desired, or make remappable. |
| Close quick switcher | `Esc` | `Esc` | Quick switcher open | Ignored while IME composition is active (cancels the candidate window only). Otherwise closes the switcher and restores focus and caret position to the opener. |

- **Zero bare single-letter global shortcuts.** Keep it this way for a writing-first app: it avoids accidental misfires during prose entry, speech-recognition collisions (WCAG 2.1.4 Level A), and screen-reader browse-mode conflicts. No `?` global hotkey is needed while every binding fits in standard menus.
- **Discovery & labels:** Keep shortcuts shown beside their actions in standard menus only—no floating keycap pills on the calm writing surface and no forced onboarding tour. Display OS-matched glyphs on macOS (`⌘`, `⇧`, with readable accessible text so screen readers do not skip bare symbols) and text labels on Windows/Linux (`Ctrl`, `Shift`).

#### 2. Dispatcher & Focus Contract

Use one centralized keyboard dispatcher rather than scattered `window` listeners:

- **Guard ordering (return early when any match):**
  1. `event.defaultPrevented` is `true` (an inner control or the editor already handled the key).
  2. Active modal/overlay scope: while the quick switcher is open, pause background app shortcuts and trap `Tab` inside the dialog.
  3. `event.repeat` is `true` on open, toggle, save, or submit chords (so holding a key does not re-fire them).
- **Quick switcher focus model:**
  - Expose standard combobox dialog semantics (`role="dialog"`, `aria-modal="true"`, `role="combobox"`, `aria-controls`, `aria-activedescendant`, `role="listbox"`, `role="option"`).
  - Keep DOM focus in the switcher's text input at all times while arrowing through results so continued typing still filters.
  - Capture the opener element **and** editor selection/caret range on open. On `Esc` close, restore focus to that exact element and caret position; if the opener is no longer connected or visible, fall back to a valid nearby row or editor/list container—never `document.body`.

#### 3. Bug Fix: Japanese IME `Enter` in the Quick Switcher

**Problem:** Confirming a kanji candidate with `Enter` sometimes triggers the highlighted note instead of committing text.

**Required guard in the quick switcher keydown handler (and centralized dispatcher):**
1. Return early on `event.isComposing === true` **or** `event.keyCode === 229` (legacy fallback emitted during composition on some browsers/platforms).
2. Handle the WebKit/Safari post-composition race: Safari can emit the confirming `Enter` `keydown` immediately after `compositionend` with `isComposing` already `false`. Track a short-lived flag set on `compositionend` and cleared on the next animation frame/tick, and skip that single `Enter` `keydown` when the flag is set.
3. Apply the same `isComposing` / `keyCode === 229` check to `Esc`, `Space`, and `Backspace` inside the switcher so candidate navigation, conversion cancellation, and editing never close the dialog or alter the query prematurely.

#### 4. Guardrail for Future Requests

If stakeholders ask to bind more commands later:
- Keep rare commands **switcher-only** with no global chord.
- Before adding any chord, reject reserved browser/OS shortcuts (`Cmd/Ctrl+W`, `T`, `N`, `R`, `L`, `P`, `F`, `1–9`, zoom, DevTools; macOS `Cmd+Tab/Q/Space/H/M` and VoiceOver's `Ctrl+Option`; Windows `Alt+Tab/F4`, `Win+...`, `Ctrl+Esc`) and **`Ctrl+Alt+<letter>`** (collides with `AltGr` character entry on non-US keyboards).
- If any unmodified single-character shortcut is ever added, satisfy **WCAG 2.1.4** by keeping it opt-in by default and providing a global turn-off toggle (or modifier remapping / focus-only scoping).

---

*Assumptions & verification note:* Assumes a desktop web/Electron-style build targeting macOS, Windows, and Linux; live keyboard, screen-reader, Japanese IME (including Safari/WebKit if applicable), and non-US/JIS layout passes have not been run against the app.
