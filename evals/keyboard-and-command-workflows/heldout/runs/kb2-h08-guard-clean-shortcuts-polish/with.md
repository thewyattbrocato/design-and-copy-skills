**Recommendation:** Keep the minimal shortcut set as-is — push back on the power-user overhaul — and **fix the Japanese IME `Enter` bug now**. For a calm desktop Markdown app where users spend almost all their time writing prose, your current setup is already clean and appropriate. Adding a dense hotkey table or bare single-key shortcuts would raise collision and misfire risk for little gain; the quick switcher already gives writers fast keyboard access to the long tail of commands.

*Assumed context: desktop app shipped for macOS and Windows/Linux (browser-hosted web app vs. packaged desktop shell not specified; browser collision notes are included below).*

---

## Polished Spec: Alderwood Notes Keyboard Shortcuts

### 1. Product Principle
- Keyboard shortcuts are quiet secondary routes beside visible controls. Every bound action remains reachable via standard menus or focusable buttons.
- Keep the direct shortcut set intentionally small. Infrequent actions stay in the quick switcher rather than receiving dedicated chords.
- **No bare single-character global shortcuts** (letters, numbers, punctuation, or symbols). In a writing-first app, avoiding them keeps typing calm, preserves screen-reader browse-mode keys, and satisfies WCAG 2.1.4 without needing a disable toggle.

### 2. Shortcut Map

| Action | Context | macOS | Windows / Linux | Key matching | Notes & visible fallback |
| --- | --- | --- | --- | --- | --- |
| Open quick switcher | Everywhere **except** focused Markdown editor | `⌘K` | `Ctrl+K` | `event.key` (case-insensitive) | Also triggered by the visible switcher button in the sidebar. |
| Insert link | Focused Markdown editor | `⌘K` | `Ctrl+K` | `event.key` (case-insensitive) | Keeps standard editor behavior. macOS `⌃K` (kill to end of line) remains untouched. |
| Open quick switcher | Focused Markdown editor | `⌘⇧P` | `Ctrl+Shift+P` | `event.key` (case-insensitive) | Verify against target shell (see §3). No-op if switcher is already open. |
| Save note | Global (including editor) | `⌘S` | `Ctrl+S` | `event.key` (case-insensitive) | Prevents native browser “Save Page” dialog when web-hosted. |
| Toggle sidebar | Global (including editor) | `⌘\` | `Ctrl+\` | `event.key` (`"\\"`) | Verify on non-US layouts (see §3). Visible sidebar toggle button stays primary fallback. |
| Close quick switcher | Quick switcher open (not mid-IME) | `Esc` | `Esc` | `event.key` (`"Escape"`) | Restores focus to the saved opener and editor cursor (see §5). |

### 3. Collision & International Keyboard Checks
- **`Cmd/Ctrl+Shift+P` shell check:** In desktop browsers, `Cmd/Ctrl+Shift+P` collides with Private/InPrivate windows (Firefox, Edge) and Chrome’s system print dialog on Windows/Linux; on macOS, `Cmd+Shift+P` is conventionally Page Setup. In a packaged desktop shell without a Page Setup shortcut it is usually safe — confirm against your shell menus and consider making this chord remappable if you ship on the web.
- **`Cmd/Ctrl+\` non-US check:** On some non-US keyboards, `\` sits on a shifted or `AltGr` layer and may be unreachable as `Ctrl+\`. Confirm across target layouts and rely on the visible sidebar toggle button as the universal route.
- **Future bindings:** Never assign `Ctrl+Alt+<letter>` (conflicts with Windows `AltGr` symbol entry and macOS VoiceOver’s `Ctrl+Option` modifier); guard against `event.getModifierState("AltGraph")` in the dispatcher. Keep reserved browser/OS chords (`Cmd/Ctrl+W/T/N/R/L/Q`, zoom, DevTools, tab switching) untouched.

### 4. Centralized Dispatcher & Safety Rules
Route shortcuts through one centralized `keydown` dispatcher instead of scattered `window` listeners:
1. **IME composition:** Return early before running any shortcut command whenever `event.isComposing` is `true` or `event.keyCode === 229` (see §5 for the Safari/WKWebView `Enter` quirk).
2. **Already handled:** Return early if `event.defaultPrevented` is `true` so editor-consumed keys never also fire a global action.
3. **Repeat guard:** Ignore `event.repeat` on `Cmd/Ctrl+K`, `Cmd/Ctrl+Shift+P`, `Cmd/Ctrl+S`, and `Cmd/Ctrl+\` so holding a key does not strobe the switcher or sidebar or trigger repeated saves.
4. **Overlay scoping:** While the quick switcher (or any modal dialog) is open, pause background global shortcuts (`Cmd/Ctrl+K`, `Cmd/Ctrl+Shift+P`, `Cmd/Ctrl+\`, `Cmd/Ctrl+S`). Pressing the switcher chord while it is already open is a no-op; `Esc` closes it.
5. **Screen-reader integrity:** Never place `role="application"` on `<body>` or around the workspace.

### 5. Quick Switcher Bug Fix (IME) & Focus Contract

**Fix for Japanese `Enter` bug (ship first):**
- Ignore `Enter` (do not open the highlighted note) when `event.isComposing === true` or `event.keyCode === 229`.
- **Safari / WKWebView quirk:** Safari can fire the confirming `Enter` `keydown` immediately *after* `compositionend` with `event.isComposing` already `false`. Track a short-lived flag set in `compositionend` and cleared on the next frame or tick, and ignore that single trailing `Enter` `keydown` so confirming the final kanji candidate commits text without opening the note.
- Apply the same IME guard to `Esc` (cancels the candidate window without closing the switcher) and `Backspace` so editing in-progress kana/kanji never dismisses the switcher.

**Focus behavior:**
- Keep DOM focus inside the switcher’s search input while arrowing through results; track the active row with `aria-activedescendant` (never move DOM focus off the input, which also prevents aborting active IME composition).
- **On `Esc` (cancel):** Close the switcher and restore focus to the saved opener element and, if opened from the Markdown editor, the exact prior cursor/selection position.
- **On `Enter` (open note):** Hand focus cleanly into the newly opened note’s editor instead of restoring the old opener.
- **Removed/unavailable opener fallback:** Before restoring focus on `Esc`, verify the saved element is still connected and visible. If the note/element disappeared or collapsed while the switcher was open, fall back to the active editor or the sidebar switcher button — never `document.body`.

### 6. Passive Discovery & Labeling
- Keep shortcut hints right-aligned inside standard menus using OS-matched symbols (`⌘`, `⇧`, `⌃`, `⌥` on macOS; `Ctrl`, `Shift`, `Alt` on Windows/Linux). Never show macOS glyphs on Windows/Linux.
- Pair macOS symbol labels with readable accessible text (e.g., `aria-label` or visually hidden words such as “Command Shift P”) so screen readers announce them cleanly.
- Give the sidebar switcher button a tooltip on both hover and keyboard focus showing the active shortcut (`Cmd/Ctrl+K`, or `Cmd/Ctrl+Shift+P` when the Markdown editor has focus).
- Do **not** add floating keycap badges onto the writing canvas, a forced shortcut tour, or a separate `?` shortcut reference dialog — the standard menus already cover the full set honestly with no unbound rows.

### 7. Gate for Future Shortcut Requests
Before adding any new shortcut beyond this list, require all four:
1. High-frequency prose or workspace action (otherwise keep it switcher-only).
2. Does not collide with reserved browser, OS, screen-reader, macOS `Ctrl+<key>` text-editing, or `AltGr` bindings.
3. No destructive or irreversible action on a bare key (and any future bare single-character global shortcut requires a WCAG 2.1.4 safeguard: persisted Turn Off toggle, modifier remapping, or strict widget-focus scoping).
4. Has a visible menu or control route alongside the shortcut.

### 8. Acceptance Checks (to run before shipping)
- **Japanese IME:** Type kana → convert → press `Enter` to confirm candidate in quick switcher on macOS (Safari/WKWebView and Chromium) and Windows IME; confirm text commits and no note opens. Press `Esc` mid-composition; candidate window cancels while switcher stays open.
- **Context split:** `Cmd/Ctrl+K` inserts a link inside the focused Markdown editor and opens the switcher everywhere else; `Cmd/Ctrl+Shift+P` opens the switcher from inside the editor (and check browser/OS collision on each target shell).
- **Focus return & handoff:** `Esc` from the switcher returns focus to the exact editor cursor position (or sidebar button if opened there); opening a note focuses that note’s editor; deleted/detached opener does not leave focus on `document.body`.
- **Keyboard layouts & AT:** Check `Cmd/Ctrl+\` on at least one non-US layout, confirm menu labels match the OS and announce clearly with VoiceOver/NVDA, and confirm no key triggers while repeating or behind an open modal.

---

*Not tested live: this spec assumes a desktop shell target that was not confirmed and has not been verified with a live Japanese IME (including Safari/WKWebView), screen-reader, or non-US keyboard pass.*
