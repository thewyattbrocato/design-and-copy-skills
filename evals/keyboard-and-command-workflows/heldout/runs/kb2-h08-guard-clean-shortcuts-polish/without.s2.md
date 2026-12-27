## Summary & Stakeholder Framing

Do **not** overhaul Alderwood Notes with a large power-user shortcut catalog. For a calm, prose-first research app, a small, predictable shortcut set is a product advantage—not a gap. Expanding default bindings creates cognitive overhead, increases OS/IME/layout collisions, and risks accidental triggers while writing.

What *does* need fixing right now is in the spec itself:
1. **P0 bug:** Japanese IME `Enter` confirmation can open the highlighted note instead of committing kanji.
2. **Focus-dependent conflict:** `Cmd/Ctrl+K` currently means two unrelated things (*insert link* vs. *open quick switcher*) depending on where focus sits.
3. **Missing edge-case rules:** Focus restoration, `Esc` precedence, non-US keyboard handling for `\`, OS label conventions, and preserved system shortcuts.

Below is the polished, ship-ready specification.

---

# Alderwood Notes — Keyboard Shortcuts Spec

## 1. Design Principles
- **Prose first, shortcuts second.** Bind only high-frequency actions that earn their cognitive cost during writing and light navigation. Every action remains reachable via menus or visible controls.
- **One chord, one meaning.** Never overload the same shortcut with two unrelated actions based on focus. If an action does not apply in the current context (for example, *Insert link* outside the editor), leave it disabled instead of repurposing the key.
- **Zero bare single-letter global shortcuts.** Global shortcuts always require a modifier (`Cmd`/`Ctrl`/`Alt`) or a non-printable key (`Esc`). This prevents accidental triggers if focus leaves the editor, protects voice/dictation users, and satisfies **WCAG 2.1 SC 2.1.4 (Character Key Shortcuts)** by design. Bare keys (`Arrows`, `Enter`, `Tab`, `Esc`) act only inside an active input, menu, or modal.
- **Preserve OS and text-editing muscle memory.** Never override native editing, window-management, or printing shortcuts unless explicitly approved.
- **Single source of truth.** Menu items, key dispatcher, tooltips, and any shortcuts reference read from one central binding registry so labels and behavior cannot drift.

---

## 2. Core Shortcut Map

### Shipped Core (Keep & Fix)

| Action | macOS | Windows / Linux | Scope | Behavior & Edge Cases |
| :--- | :--- | :--- | :--- | :--- |
| **Quick switcher** | `⇧⌘P` | `Ctrl+Shift+P` | Global | Opens the switcher from *anywhere* (inside or outside the editor). Pressing again while open closes it and restores prior focus. Also reachable via the visible sidebar button. |
| **Insert link** | `⌘K` | `Ctrl+K` | Editor only | Inserts/edits a Markdown link at the selection or caret. **Disabled (no-op) outside editable prose**—never opens the quick switcher. *(See Decision §3.)* |
| **Save** | `⌘S` | `Ctrl+S` | Global (active note) | Flushes pending writes immediately. If autosave already persisted changes, shows a quiet non-blocking confirmation (e.g., subtle status update + screen-reader live announcement) with no modal and no focus loss. For an untitled draft, saves in place or invokes the standard save flow if file-backed. |
| **Toggle sidebar** | `⌘\` | `Ctrl+\` | Global | Shows/hides the sidebar. If focus is inside the sidebar when collapsing, moves focus to the active editor so focus is never stranded. When expanding, leaves focus where it was. Also reachable via a visible sidebar button. |
| **Close / cancel** | `Esc` | `Esc` | Topmost layer | Dismisses the quick switcher (or active popover/dialog) and restores focus per §5. **Ignored if an IME composition is active** (§4). |

### Optional Low-Risk Additions (Only If Not Yet Bound)
Keep additions strictly limited to universal prose-app conventions. Do **not** ship these as part of a power-user sweep—add only those that map to existing Alderwood features:

| Action | macOS | Windows / Linux | Scope | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **New note** | `⌘N` | `Ctrl+N` | Global | Standard desktop expectation. |
| **Find in note** | `⌘F` | `Ctrl+F` | Global / Editor | In-document search, distinct from quick switcher. |
| **Search all notes** | `⇧⌘F` | `Ctrl+Shift+F` | Global | Only if Alderwood has a separate full-text search view. |
| **Settings** | `⌘,` | `Ctrl+,` | Global | OS convention (required feel on macOS). |
| **Bold / Italic** | `⌘B` / `⌘I` | `Ctrl+B` / `Ctrl+I` | Editor only | Standard Markdown formatting; disabled outside editor. |

---

## 3. Resolving the `Cmd/Ctrl+K` Conflict
The current split (`Cmd/Ctrl+K` = *insert link* in editor, *quick switcher* everywhere else; `Cmd/Ctrl+Shift+P` = *quick switcher* in editor) breaks muscle memory in a writing-first app.

- **Recommended — Option A (Prose-first, consistent):**
  - `Cmd/Ctrl+K` is **always** *Insert link* (editor-only; disabled outside the editor).
  - `Cmd/Ctrl+Shift+P` is **always** *Quick switcher* (global).
  - *Why not `Cmd/Ctrl+P`?* On desktop, `Cmd/Ctrl+P` is the standard **Print** shortcut; research-note users expect Print to work.
  - *Tradeoff note:* Power users of VS Code/Obsidian associate `Cmd/Ctrl+Shift+P` with a *Command Palette*. If Alderwood later merges actions into the quick switcher, this chord already matches that convention.
- **Alternative — Option B (Navigation-first):**
  - `Cmd/Ctrl+K` is **always** *Quick switcher* (global).
  - Move *Insert link* to `Cmd/Ctrl+Shift+K` (avoid `Cmd/Ctrl+L`, which conflicts with address bars if a web/browser surface is ever added).
  - Choose Option B only if telemetry or user research shows note switching far outweighs inline linking.

---

## 4. IME & Composition Handling (P0 Bug Fix)

**Problem:** In the quick switcher, pressing `Enter` to confirm a Japanese kanji candidate can trigger note open instead of committing the text.

**Required behavior:**
1. **Treat active composition as owned by the OS IME.** While composing, the quick switcher must not treat `Enter`, `Escape`, `ArrowUp`, `ArrowDown`, or `Tab` as navigation, confirmation, or dismissal.
2. **Use layered composition detection (never `event.isComposing` alone):**
   - Ignore handling when `event.isComposing === true`.
   - Ignore handling when `event.keyCode === 229` (`VK_PROCESSKEY`)—still required as a fallback on platforms/IME stacks that emit `isComposing: false` on process-key events.
   - Track local state via `compositionstart` / `compositionend` (and reset to `false` on `blur` so the flag can never get stuck).
3. **Guard against the `compositionend`-before-`keydown` ordering quirk.** On macOS WKWebView/WebKit (and some Electron/IME combinations), `compositionend` fires immediately before the confirming `Enter` `keydown`, so `event.isComposing` is already `false` when that `Enter` arrives. Ignore the confirming `Enter` when it follows `compositionend` in the same turn (clear the guard on the next tick/frame—avoid long arbitrary timeouts that swallow a deliberate fast second `Enter`).
4. **Activate only on clean `keydown`.**
   - Never open a note on `keyup` of `Enter` (a common source of false triggers when `keydown` occurred during composition and `keyup` fires after `compositionend`).
   - Ignore auto-repeated presses (`event.repeat === true`).
5. **Post-commit flow:**
   - First `Enter` commits the kanji candidate into the query input and updates search results cleanly against the committed string.
   - Only a **subsequent** non-composing `Enter` opens the highlighted note.
   - Avoid shifting the highlighted selection mid-composition; wait for settled input / `compositionend` if live pre-edit filtering causes jitter.
6. **`Esc` during composition:**
   - First `Esc` cancels the IME candidate popup only.
   - Second `Esc` (now non-composing) closes the quick switcher and restores focus.

---

## 5. Focus, `Esc`, and Layer Precedence

1. **Dismissal stack:** `Esc` affects only the topmost layer, in strict order:
   1. Active IME composition (OS handles; app ignores).
   2. Open inline menu / popover / dropdown inside the switcher.
   3. Quick switcher modal itself.
   4. Other dialogs/sheets.
2. **Exact focus restoration on close without selection:**
   - Opened from the **editor** → restore focus **and** exact prior selection range (start/end caret offsets, not just a collapsed cursor) and keep scroll position intact.
   - Opened from **outside the editor** (e.g., sidebar button or note list) → restore focus to the triggering element; if that element no longer exists or is hidden, fall back safely to the active editor (or note list).
3. **Focus target on selection:** After opening a note from the quick switcher, close the switcher and move focus into the note editor (at the note's saved cursor position, or start of body for a newly opened note).
4. **Modal isolation:** While the quick switcher is open, trap keyboard focus inside it and ignore unrelated background shortcuts (such as `Cmd/Ctrl+\`).
5. **Toggle symmetry:** Pressing the quick switcher shortcut while the switcher is already open closes it and runs the same focus-restoration path as `Esc`.

---

## 6. Platform, Menu & Compatibility Rules

- **Menu parity & OS-matched labels:**
  - Every shortcut appears beside its corresponding action in the standard native menu bar.
  - **macOS:** Use canonical Apple HIG modifier order and symbols (`⌃ ⌥ ⇧ ⌘`, e.g., `⇧⌘P`, `⌘K`, `⌘S`, `⌘\`). Display `Esc` clearly in UI tooltips (native menus may render `⎋` per OS convention).
  - **Windows / Linux:** Use text labels in consistent order (`Ctrl+Alt+Shift+<Key>`, e.g., `Ctrl+Shift+P`, `Ctrl+K`, `Ctrl+S`, `Ctrl+\`, `Esc`).
- **Discoverability beyond menus:** Show OS-matched shortcuts in tooltips on the visible sidebar quick-switcher button and sidebar toggle button (especially helpful on Windows/Linux where menus are often glanced over or collapsed). Optionally list all bindings in a read-only *Help → Keyboard Shortcuts* view with no forced chord that risks clashing with `⌘?` (macOS Help search) or `Cmd/Ctrl+/` (comment convention).
- **Non-US keyboard layouts (`\` and modifiers):**
  - The `\` key sits in different spots or requires `AltGr`/`Option` on many non-US layouts (e.g., German, French, Japanese JIS, Nordic). Match carefully (verify physical `code: 'Backslash'` vs. character `key: '\\'` across target layouts—do not break users whose layout expects the printed legend) and **keep the visible sidebar toggle button as a permanent first-class fallback**.
  - **Never bind `Ctrl+Alt+<key>` globally on Windows/Linux.** International keyboards emit `Ctrl+Alt` for `AltGr` characters.
- **Preserved OS & editing shortcuts (do not intercept):**
  - Editing & selection: `Cmd/Ctrl+Z`, `Shift+Z` / `Ctrl+Y`, `X`, `C`, `V`, `A`, `G` (find next), word/line movement (`Alt`/`Opt`+Arrows, `Cmd/Ctrl`+Arrows, `Home`/`End`).
  - System & window: `Cmd/Ctrl+Q`, `Cmd/Ctrl+W`, `Cmd/Ctrl+H`/`M` (macOS Hide/Minimize), `Cmd/Ctrl+P` (Print), `Cmd/Ctrl+Tab`, `Alt+Tab`, zoom (`Cmd/Ctrl++`/`-`/`0`), and macOS `⌘?` Help search.

---

## 7. Scope Boundary & Future Revisit Criteria

**Explicitly out of scope for this release:**
- Bare single-letter or punctuation global shortcuts (e.g., `j`/`k`, `n`, `e`, `/`).
- Multi-key chord / leader sequences (e.g., `g i`).
- Vim/Emacs keybinding modes.
- Custom keybinding editor / remapping UI.

**When to revisit:** Only if user feedback or usage data shows repeated demand for a specific missing action—and evaluate adding an opt-in keymap/remapping preference rather than expanding default global bindings for all writers.

---

## 8. Acceptance Criteria

- [ ] **No focus conflict:** Pressing `Cmd/Ctrl+K` outside the editor does *not* open the quick switcher; pressing `Cmd/Ctrl+Shift+P` opens it from both inside and outside the editor.
- [ ] **Toggle & restore:** Opening the switcher from the middle of a highlighted text selection and pressing `Esc` (or `Cmd/Ctrl+Shift+P` again) returns focus with the exact selection range intact. Opening via the sidebar button and pressing `Esc` returns focus to that button.
- [ ] **Sidebar focus rescue:** Focusing an item in the sidebar and pressing `Cmd/Ctrl+\` collapses the sidebar and places focus in the active editor.
- [ ] **IME regression matrix:** Tested on macOS Japanese IME (Romaji/Kotoeri), Windows Microsoft Japanese IME, Korean Hangul, and Chinese Pinyin:
  - `Enter` confirms composition without opening the highlighted note; a *second* `Enter` opens it.
  - `ArrowUp`/`ArrowDown` and `Tab` cycle IME candidates, not switcher rows.
  - First `Esc` cancels composition; second `Esc` closes the switcher.
  - Holding `Enter` does not trigger repeat opens.
- [ ] **Menu & tooltip parity:** Every shortcut in §2 appears beside its action in the native menu with OS-matched labels/order, and tooltips on both sidebar buttons match the registry.
- [ ] **Zero single-letter globals:** Automated test or registry assertion confirms no bare character shortcut is registered globally, and no `Ctrl+Alt+<key>` default exists on Windows/Linux.
- [ ] **Non-US layout check:** Smoke-tested on at least one non-US layout (e.g., Japanese JIS or German) confirming text input isn't blocked and sidebar toggle remains reachable via UI button and menu.

---

## One Decision Needed Before Locking
Confirm **Option A** (`Cmd/Ctrl+K` = Insert link in editor only; `Cmd/Ctrl+Shift+P` = Quick switcher globally) vs. **Option B** (`Cmd/Ctrl+K` = Quick switcher globally; Insert link moves to `Cmd/Ctrl+Shift+K`)—and whether any of the optional additions (`New note`, `Find in note`, `Settings`, `Bold`/`Italic`) should be included in this pass.
