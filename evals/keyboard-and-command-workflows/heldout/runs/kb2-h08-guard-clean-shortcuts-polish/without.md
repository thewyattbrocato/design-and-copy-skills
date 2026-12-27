Your current baseline is strong for a calm prose app—don’t overhaul it into an IDE-style keymap. The right move is to **preserve your restraint**, fix the **P0 Japanese IME bug**, resolve the **`Cmd/Ctrl+K` mode split**, and fill in the missing edge cases (focus, layouts, menus, and save behavior).

Below is a polished version of the spec, plus rationale you can take back to the stakeholder.

---

# Alderwood Notes — Keyboard Shortcut Spec (Polished)

## 1. Goal & Stakeholder Positioning

**Goal:** Give prose writers a small, predictable, zero-surprise set of shortcuts that respects OS conventions, never misfires while typing, and works cleanly across languages and keyboard layouts.

**Non-goal:** Matching the shortcut count of power-user IDEs or task trackers.

**Why we are not doing a broad overhaul:**
- People spend almost all their time in Alderwood Notes *writing prose*, not dispatching commands.
- A sprawling keymap increases mode errors, conflicts with typing/accent keys/OS shortcuts, widens the QA matrix across layouts and IMEs, and works against the app’s calm feel.
- Quality here is measured by **reliability and muscle-memory confidence**, not shortcut volume.

---

## 2. Hard Invariants

1. **Zero bare single-character shortcuts globally** (`a`–`z`, `0`–`9`, `/`, `?`, `[`, `]`, etc., plus bare `Shift+<key>`). This protects prose typing, voice-control/dictation users, and **WCAG 2.1 SC 2.1.4 (Character Key Shortcuts)**.
2. **Avoid `Option/Alt+<letter>` and `Ctrl+Alt+<letter>` for global bindings.** On macOS, `Option` produces characters and dead keys for accents; on Windows/Linux, `Ctrl+Alt` acts as `AltGr` on many European layouts.
3. **Use `Mod` (`Cmd` on macOS, `Ctrl` on Windows/Linux).** Never hijack `Ctrl+K` on macOS, where Cocoa text views expect Emacs-style “kill to end of line.”
4. **One canonical shortcut per action.** No two menu items claim the same chord at the same time (see Decision §4).
5. **IME input always wins.** While an input method or dead-key composition is active, navigation and confirmation keys belong strictly to the IME.
6. **Single source of truth.** Menus, tooltips, key dispatch, and any shortcut reference read from one declarative binding manifest so labels cannot drift.

---

## 3. Core Shortcuts

| Command | macOS Label | Windows / Linux Label | Scope | Menu Home | Behavior |
|---|---|---|---|---|---|
| Quick Switcher | `⇧⌘P` *(see §4)* | `Ctrl+Shift+P` *(see §4)* | Global (incl. editor) | `Go` or `File` → `Quick Switcher…` | Opens note switcher modal/popover. Also reachable via visible sidebar button. |
| Insert Link | `⌘K` | `Ctrl+K` | Focused Markdown editor only | `Edit` / `Format` → `Insert Link…` | Inserts/edits Markdown link at caret or selection. Disabled outside editable note context. |
| Save | `⌘S` | `Ctrl+S` | Global (active note) | `File` → `Save` | Persists current note immediately (see §5.2). |
| Toggle Sidebar | `⌘\` | `Ctrl+\` | Global | `View` → `Toggle Sidebar` | Shows/hides sidebar; preserves editor scroll & caret (see §5.3). |
| Dismiss Quick Switcher | `Esc` | `Esc` | Quick Switcher (when IME inactive) | *(Not in menu bar; contextual)* | Closes switcher and restores prior focus, selection, and scroll (see §5.1). |

*Note on OS notation:* macOS menus use Apple’s canonical symbol order (`⌃` `⌥` `⇧` `⌘`, e.g., `⇧⌘P`); Windows/Linux menus use `Ctrl+Shift+P`. Avoid writing `Cmd/Ctrl+…` in shipping UI.

---

## 4. Decision Needed: Resolving `Cmd/Ctrl+K`

Right now, `Cmd/Ctrl+K` means **Quick Switcher** outside the editor and **Insert Link** inside it. That creates two real problems:
1. **Mode errors:** If focus drifts out of the editor (or the user toggles the sidebar) and they press `Cmd/Ctrl+K`, the wrong feature opens.
2. **Menu ambiguity:** Under your own rule (“every shortcut shown beside its action in the standard menus”), two different menu items cannot cleanly advertise `Cmd/Ctrl+K` at once—and native menu accelerators typically route `Cmd/Ctrl+K` to a single menu command.

Choose one path before shipping:

| Option | Rule | Pros | Trade-off |
|---|---|---|---|
| **Option A (Recommended)** | Bind `Cmd/Ctrl+Shift+P` (or another single conflict-free chord) to Quick Switcher **everywhere**. Reserve `Cmd/Ctrl+K` **strictly for Insert Link** (disabled outside the editor). | Zero mode errors; 1:1 menu labels; deterministic native dispatch. | Existing users who press `Cmd/Ctrl+K` outside the editor to switch notes must switch to `Cmd/Ctrl+Shift+P` (or the sidebar button). Consider a one-time, dismissible inline hint if needed. |
| **Option B (Retain dual-binding)** | Keep `Cmd/Ctrl+K` dual-bound, **but** make `Cmd/Ctrl+Shift+P` work **everywhere** (not just inside the editor), list `Cmd/Ctrl+Shift+P` as the primary menu accelerator for Quick Switcher and `Cmd/Ctrl+K` for Insert Link, and strictly define focus scopes (title, body, sidebar filter, modal inputs). | Preserves current muscle memory outside the editor. | Still carries mode-error risk and subtle native-menu accelerator complexity; harder to explain clearly in UI/docs. |

*Chord note:* Don’t automatically grab `Cmd/Ctrl+P` (conflicts with **Print**) or `Cmd/Ctrl+O` (conflicts with **Open File**) unless you confirm Alderwood Notes doesn’t offer those actions. Also note that power users from VS Code/Obsidian sometimes expect `Cmd/Ctrl+Shift+P` to mean *command palette*; if Alderwood Notes doesn’t have a command palette, documenting it simply as **Quick Switcher** is fine, just be consistent in labels.

---

## 5. Detailed Behavior Rules

### 5.1 Quick Switcher & `Esc` Restoration
- **Trigger parity:** Keyboard shortcut, menu item, and the visible sidebar button all open the same switcher state.
  - The sidebar button needs a clear accessible name (e.g., `Quick switcher`), `type="button"` semantics, and a tooltip showing the OS-matched primary shortcut.
  - When the sidebar is hidden (`Cmd/Ctrl+\`), the switcher remains reachable via menu bar and shortcut.
- **When already open:** Pressing the switcher shortcut again is a no-op (or toggles closed—pick one and apply consistently; keeping focus inside the query input or toggling closed both work, avoid stacking a second modal).
- **Focus & caret restoration on `Esc` (and cancel):**
  - On open, snapshot the active element, exact text selection/caret offset (if editable), and scroll position.
  - On dismiss (via `Esc` or clicking outside), restore focus, caret/selection range, and scroll position.
  - **Fallback:** If the previously focused element was unmounted, deleted, or hidden while the switcher was open (e.g., note deleted), fall back cleanly to the active editor (or main content region)—never to `<body>`.
  - If the switcher has an active inner layer (e.g., sub-filter popover), decide explicitly whether the first `Esc` dismisses that inner layer or the whole switcher.
- **Opening a note:** Moves focus to the chosen note’s editor cleanly (specify whether caret restores to last position in that note or start of body).

### 5.2 Save (`Cmd/Ctrl+S`)
- **If autosave is enabled:** `Cmd/Ctrl+S` flushes pending writes immediately without stealing focus or popping a modal. Confirm quietly (e.g., subtle status update) and surface save **failures** prominently with a retry path.
- **If manual-save:** Maintain a clear dirty indicator, prompt before closing/quitting with unsaved changes, and keep crash-recovery behavior documented.
- **Untitled / unbacked notes:** Explicitly define whether `Cmd/Ctrl+S` saves into the library immediately or opens a Save dialog.

### 5.3 Toggle Sidebar (`Cmd/Ctrl+\`)
- **Why `\`:** Keeps `Cmd/Ctrl+B` free for Bold in prose editing.
- **Focus safety:** If focus is *inside* the sidebar when it collapses, move focus to the active editor/main region. Never trap keyboard focus inside hidden UI.
- **Layout stability:** Preserve editor scroll position and caret; respect `prefers-reduced-motion` for open/close transitions; persist open/closed state (decide: per-window vs. global).
- **International keyboard caveat:** On German ISO, French AZERTY, Nordic, and several other non-US layouts, `\` is not a primary unshifted key (often behind `AltGr`/`Option`). Test physical `code` vs. produced `key` matching on US ANSI, ISO-DE, AZERTY, and JIS layouts, and verify the visible menu label and shortcut don’t produce an unusable chord. Keep the menu item and UI toggle always accessible.

### 5.4 Menus, Labels & Accessibility
- **Scope of “in the menu”:** Every *global / app-level* shortcut appears beside its action in the standard OS menu bar. Switcher-internal keys (`↑`/`↓`, `Enter`, `Esc`) don’t clutter the menu bar; show them at most as a quiet, single-line footer hint inside the switcher (and in an optional `Help → Keyboard Shortcuts` sheet generated from the same manifest).
- **Screen readers:** Ensure assistive tech receives human-readable shortcut names (standard native menus do this automatically on macOS/Windows). Tooltips and docs shouldn’t expose raw ambiguous glyph strings without text equivalents where needed.
- **Reserved OS shortcuts:** Never override system-reserved chords (e.g., macOS `Cmd+Q`, `Cmd+W`, `Cmd+H`, `Cmd+M`, `Cmd+Tab`, `Cmd+Space`, `Cmd+,` for Settings; Windows `Alt+F4`, `Ctrl+W`, `Ctrl+Tab`, `Alt+Tab`, `Win+*`).

### 5.5 Bug Fix (P0): IME Composition in the Quick Switcher
**Bug:** Typing Japanese in the quick switcher and pressing `Enter` to confirm a kanji candidate sometimes opens the highlighted note instead of committing the text.

**Why it happens intermittently:**
- Pressing `Enter` to commit a candidate shouldn’t count as “submit/open,” *and* checking `event.isComposing` alone is not always sufficient.
- On some platforms/runtimes—notably **Safari / WKWebView** and certain macOS/CJK IMEs—`compositionend` fires **before** the confirming `keydown` for `Enter`, so `event.isComposing` is already `false` when the `keydown` handler runs (while `event.keyCode === 229` still identifies the IME-processed key).
- Using `keyup` to trigger note opening, or wrapping the input in a `<form>` with native implicit submission on `Enter`, also bypasses `isComposing` checks.

**Required behavior:**
1. While an IME composition is active—including the confirming `Enter`, canceling `Esc`, candidate-navigation `ArrowUp`/`ArrowDown`/`Tab`, and `Backspace`—the quick switcher **must not** open a note, move the highlighted result row, close the switcher, or clear the query.
2. Pressing `Enter` *after* composition finishes opens the highlighted note normally (including a fast confirm-then-open double-tap).
3. Pressing `Esc` during composition cancels the IME candidate **only**; a *second* `Esc` (outside composition) closes the switcher and restores focus.
4. Search filtering during composition must not hijack the highlight or cause a stale async result to open the wrong note when the user presses `Enter` immediately after committing.

**Implementation guidance (match to your stack):**
- **If WebView / Electron / Tauri / Chromium:**
  - Trigger open/close actions on `keydown`, **never** `keyup`.
  - Do not rely on native HTML `<form>` submit (call `preventDefault()` if a `<form>` wraps the input).
  - Guard `Enter`, `Esc`, and arrow-key handlers using **both** `event.isComposing === true` **and** `event.keyCode === 229` (plus `event.key === 'Process'`), alongside explicit `compositionstart`/`compositionend` tracking. Document in code why the deprecated `keyCode === 229` check is intentionally retained for WebKit/IME ordering compatibility.
  - Avoid arbitrary long `setTimeout` cooldowns after `compositionend`—they break legitimate fast double-taps (`Enter` to commit, `Enter` to open).
- **If native (AppKit / Win32 / Qt):**
  - Check native marked-text / composition state (e.g., `hasMarkedText` on macOS, `WM_IME_COMPOSITION` state on Windows) before intercepting `Return`, `Escape`, or arrow keys.

---

## 6. Admission Bar & Optional Future Additions

To give the stakeholder a clear “yes, when warranted” framework without bloating defaults:

**A new shortcut earns a default slot only if it:**
1. Covers an action used frequently during writing or navigation.
2. Has zero conflicts with OS defaults, Markdown typing, `Ctrl+K` (macOS), `Option`/`AltGr` characters, or IME composition.
3. Uses a primary modifier (`Cmd/Ctrl`, or `Cmd/Ctrl+Shift`)—never bare single characters.
4. Has a natural menu home and appears in the single-source-of-truth manifest.
5. Passes macOS, Windows/Linux, non-US layout, IME, and screen-reader checks.

**Optional Phase 2 candidates (only if requested by real writers and not already shipped):**
- Standard prose basics: `Cmd/Ctrl+B` (Bold), `Cmd/Ctrl+I` (Italic), `Cmd/Ctrl+F` (Find in note), `Cmd/Ctrl+N` (New note), `Cmd/Ctrl+Z` / `Shift+Cmd+Z` (`Ctrl+Y` on Win) (Undo/Redo), `Cmd+,` (macOS Settings).
- Switcher-internal only: `↑` / `↓` to move selection (yielded to IME during composition), `Enter` to open (post-composition only).
- **Explicitly deferred / out of scope:** Vim/Emacs modal layers, single-letter global commands (`j`, `k`, `e`, `/`), and multi-chord leader sequences (`Cmd+K Cmd+S`). If a power-user segment emerges later, evaluate **user-configurable keybindings** in Settings as a separate project instead of complicating defaults.

---

## 7. Acceptance Criteria / QA Matrix

- **Japanese IME (P0):** On target OSes with Apple Japanese (Romaji/Live Conversion), Microsoft IME, and Google Japanese Input:
  - Pressing `Enter` to confirm a single kanji or multi-clause conversion commits text and does **not** open a note.
  - Pressing `Enter` immediately a *second* time opens the highlighted note (no swallowed key).
  - Pressing `Esc` during composition cancels the candidate only; pressing `Esc` again closes the switcher and restores caret.
- **Other IMEs & dead keys (P0/P1):** Verify Simplified Chinese (Pinyin), Korean (Hangul 2-Set—final syllable committed cleanly), and European dead keys (`é`, `ü`, `ñ`).
- **Focus & selection restore:** Open switcher from mid-paragraph selection, from a scrolled-down note, and from the sidebar button → press `Esc` → verify exact focus target, selection range, and scroll position return. Repeat after deleting/unmounting the prior element → verify safe fallback.
- **Sidebar focus safety:** Tab into the sidebar → press `Cmd/Ctrl+\` → sidebar hides and focus lands cleanly inside the editor/main region.
- **Menu & label parity:** Verify exact OS-native labels/symbols on macOS and Windows/Linux; verify no two menu items display the same shortcut; verify sidebar switcher tooltip matches the menu label.
- **Non-US layouts:** Smoke-test `Cmd/Ctrl+\` and all other chords on US ANSI, German ISO (`DE`), French AZERTY (`FR`), and Japanese (`JIS`).
- **No bare single-letter triggers:** Confirm typing any letter, number, or punctuation outside/inside inputs never triggers a global command.
- **Keyboard-only & screen reader:** Open switcher, navigate, dismiss, toggle sidebar, and save with keyboard only; confirm accessible names and menu shortcuts read clearly via VoiceOver / NVDA.

---

## 8. Open Questions to Confirm Before Building

1. **Runtime stack:** Is Alderwood Notes WebView-based (Electron / Tauri) or native? (Determines exact IME guard implementation.)
2. **Save model:** Is it autosave-first or manual-save? How should `Cmd/Ctrl+S` behave on an untitled note?
3. **Reserved dialogs:** Does the app support Print (`Cmd/Ctrl+P`) or Open File (`Cmd/Ctrl+O`)?
4. **Option A vs. B for `Cmd/Ctrl+K`:** Are we willing to decouple `Cmd/Ctrl+K` strictly to Insert Link (recommended), or retain the dual-binding with tightened rules?
5. **Tier-1 OSes & layouts:** Which platforms (macOS, Windows, Linux) and keyboard layouts must pass release gating?
6. **Evidence for stakeholder ask:** Are there specific actions users have asked to reach from the keyboard, or is the request purely comparative against power-user apps?
