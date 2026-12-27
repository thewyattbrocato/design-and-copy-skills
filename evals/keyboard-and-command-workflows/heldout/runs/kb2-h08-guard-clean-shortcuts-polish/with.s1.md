Alderwood Notes’ current shortcut layer is already clean, safe, and well-matched to a calm, prose-first desktop app. Push back on overhauling it with a large hotkey map or bare single-letter shortcuts: leave the existing bindings alone and make **one** change—add an IME composition guard to the quick switcher so confirming kanji never opens a note.

*Assumption: Alderwood Notes ships as a desktop app (Electron/Tauri/native shell) across macOS, Windows, and Linux where users spend most sessions writing prose inside the Markdown editor.*

---

## Alderwood Notes — Keyboard Shortcut Spec

### Principles
- **Quiet, minimal surface:** Keep dedicated shortcuts limited to the universal actions below. Infrequent and long-tail commands stay inside the standard menus and quick switcher rather than earning dedicated chords.
- **No bare single-letter global shortcuts:** Zero unmodified letter/symbol shortcuts are bound globally, keeping prose input, speech recognition, and screen-reader browse mode clear. While this remains true, no WCAG 2.1.4 character-key disable toggle is required.
- **Visible route for every action:** Every shortcut stays paired with a standard focusable control or menu item showing OS-matched labels (`⌘`/`⇧` on macOS; `Ctrl`/`Shift` on Windows/Linux). Do not scatter keycap badges over the writing surface.
- **No `role="application"`:** Do not place `role="application"` on `<body>` or around the app chrome.

### Current bindings (unchanged)

| Action | Shortcut | Scope | Visible route & menu label |
| --- | --- | --- | --- |
| Open quick switcher | `Cmd/Ctrl+K` outside editor; `Cmd/Ctrl+Shift+P` inside focused Markdown editor | Global (context-split) | Sidebar switcher button + menu item (OS-matched label) |
| Insert link | `Cmd/Ctrl+K` | Inside focused Markdown editor | Editor/menu action (OS-matched label) |
| Save | `Cmd/Ctrl+S` | Global (including editor) | Menu item (OS-matched label) |
| Toggle sidebar | `Cmd/Ctrl+\` | Global | Sidebar toggle + menu item (OS-matched label) |
| Close quick switcher | `Esc` | When quick switcher is open (and not mid-IME composition) | Closes switcher and restores focus to the prior cursor position |

### Event matching
- Match mnemonic letter chords (`K`, `P`, `S`) using `event.key` (case-normalized) rather than physical key position, so AZERTY, QWERTZ, and Dvorak users press the printed letter they expect.
- Skip global dispatch when `event.defaultPrevented` is already `true` so inner controls that consume a keystroke do not double-fire.

### Required fix (only change): Quick switcher IME composition guard
When composing Chinese, Japanese, or Korean text in the quick switcher, `Enter` confirms the active candidate—it must not open the highlighted note (and `Esc` must cancel composition, not dismiss the switcher).

- Guard the quick switcher’s `keydown` handler (for `Enter` and `Esc`) to return early when **either**:
  - `event.isComposing === true`, **or**
  - `event.keyCode === 229` (legacy fallback emitted by some browsers during composition).
- Handle Safari’s post-composition ordering: set a short-lived flag on `compositionend` (cleared on the next frame/tick) and ignore the single `Enter` `keydown` fired immediately after `compositionend` even though `isComposing` is already `false`.

### Deliberately out of scope (stakeholder pushback)
- No bare single-letter global shortcuts or sweeping hotkey additions for rare commands (they add collision risk and noise without helping prose writing).
- No separate `?` shortcut reference dialog needed while only these four bindings exist; the standard menus already list every bound shortcut.

---

*Not verified live:* Run a live Japanese IME pass across macOS/Windows (including Safari/WebKit if used), a screen-reader check, and a non-US keyboard check for `Cmd/Ctrl+\`. If Alderwood Notes also runs inside a standard browser tab, double-check `Cmd/Ctrl+Shift+P` against browser collisions (system Print in Chrome/Edge; Private Window in Firefox) before keeping it as the secondary trigger.
