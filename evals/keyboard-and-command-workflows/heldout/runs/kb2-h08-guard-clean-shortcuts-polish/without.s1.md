## Recommendation to the Stakeholder

**Don't overhaul Alderwood Notes with a pile of new shortcuts.** For a calm prose-writing app, the current small footprint is a strength, not a gap—every added default binding competes with typing flow, OS conventions, international layouts, and assistive tech.

What *does* need work before considering anything new is **tightening three weak spots in what ships today**:
1. **P0 bug:** Japanese IME `Enter` intermittently opening a note instead of committing the kanji candidate.
2. **Focus-mode ambiguity:** `Cmd/Ctrl+K` doing two different things depending on cursor focus, forcing `Cmd/Ctrl+Shift+P` inside the editor—which also makes standard menu labels awkward.
3. **Underspecified edge cases:** save behavior (`Cmd/Ctrl+S` vs. autosave), `Esc` behavior during active IME composition and focus restoration, and non-US keyboard layout handling for `Cmd/Ctrl+\`.

Below is a polished, engineering-ready spec reflecting those fixes and keeping the surface intentionally calm.

---

# Alderwood Notes — Keyboard Shortcut Behavior Spec

## 1. Principles & Guardrails (Hard Invariants)

1. **Calm by default; shortcuts are accelerators only.** Every action bound to a shortcut must remain discoverable and executable via the standard menu bar and/or a visible UI control (e.g., the sidebar switcher button).
2. **Zero bare character-key global shortcuts.** No unmodified letters, digits, punctuation, `Space`, or `Shift`-only character keys may be bound globally—including multi-key chord sequences (e.g., `g` then `i`). This protects prose writing and aligns with WCAG 2.1 SC 2.1.4 (Character Key Shortcuts).
3. **No text-producing modifier collisions.**
   - Do not bind `Option+<key>` on macOS (produces diacritics, dashes, and symbols).
   - Do not bind `Ctrl+Alt+<key>` on Windows/Linux (conflicts with `AltGr` character entry on non-US layouts).
4. **Preserve native platform editing shortcuts untouched.** Standard OS/editor bindings (`Undo/Redo`, `Cut/Copy/Paste`, `Select All`, word/line caret navigation, window management, `Quit`) are delegated to the platform/editor and never overridden.
5. **Single action per chord (target state).** Avoid overloading the same shortcut to mean different actions depending on focus state.
6. **IME input always wins.** While an input method is composing text, composition and candidate keys (`Enter`, `Escape`, `Tab`, `ArrowUp`, `ArrowDown`, digit candidate selectors) belong to the IME—never to app shortcuts or list navigation.
7. **Single source of truth.** Menu labels, key dispatch, and any future shortcut reference read from one command registry so displayed bindings cannot drift from actual behavior.

---

## 2. Shipped Shortcut Map (Current vs. Proposed Cleanup)

| Action | Scope | Proposed Primary Shortcut | Current State / Cleanup Note | Visible UI / Menu Fallback |
| :--- | :--- | :--- | :--- | :--- |
| **Quick Switcher** | Global (every focus context) | `Cmd/Ctrl+Shift+P` *(see Open Decision #1)* | **Today:** `Cmd/Ctrl+K` outside editor; `Cmd/Ctrl+Shift+P` inside editor. **Fix:** make one chord work identically everywhere so users never hit the wrong command on focus change. | Sidebar switcher button + `Go`/`File` menu item |
| **Insert Link** | Markdown editor focused only | `Cmd/Ctrl+K` | Unchanged. Disabled in menus when the Markdown editor does not have focus. | Editor/Format menu item (and toolbar control, if present) |
| **Save** | Global (active note) | `Cmd/Ctrl+S` | **Clarify:** if autosave is enabled, `Cmd/Ctrl+S` acts as a quiet manual flush/checkpoint (no modal). If manual save, pair with a visible dirty indicator, unsaved-change prompt on quit, and explicit write-failure feedback. | `File` menu item |
| **Toggle Sidebar** | Global | `Cmd/Ctrl+\` | Unchanged on US/ANSI. **Verify non-US layouts** (German, French, Nordic, Japanese JIS) where `\` may be shifted or behind `AltGr`/`Option`; confirm whether physical-code mapping or an alternate fallback is warranted. | Visible sidebar toggle button + `View` menu item |
| **Close Quick Switcher** | Quick Switcher open *(no active IME composition)* | `Esc` | Dismisses immediately and restores focus, caret/selection range, and scroll position (see §4). | Clicking outside / close affordance |

> **Why not `Cmd/Ctrl+P` for Quick Switcher?** In a prose and research-notes app, `Cmd/Ctrl+P` is strongly reserved for **Print / Export PDF**. Don't claim it without verifying users don't expect Print there.
>
> **Note on transition for `Cmd/Ctrl+K`:** If telemetry shows heavy existing muscle memory for `Cmd/Ctrl+K` outside the editor, it can stay temporarily as an *undocumented* secondary alias outside the editor—while keeping standard menu labels pinned to the single global primary shortcut—with a plan to evaluate removal after measuring usage.

---

## 3. Menu Presentation & OS-Matched Labels

- **Every bound action appears in a standard OS menu** with its single primary shortcut rendered beside it using native formatting and modifier order:
  - **macOS:** Apple symbol order — `⌃` `⌥` `⇧` `⌘` (e.g., `⇧⌘P`, `⌘K`, `⌘S`, `⌘\`).
  - **Windows / Linux:** Text order — `Ctrl+Alt+Shift+<Key>` (e.g., `Ctrl+Shift+P`, `Ctrl+K`, `Ctrl+S`, `Ctrl+\`).
- **One shortcut shown per menu item.** Context-scoped actions (e.g., `Insert Link`) appear disabled when their scope is inactive rather than swapping the same shortcut label onto a different item.
- **No hidden duplicate labels.** If any transitional alias exists, it is not crammed into the menu accelerator column.

---

## 4. Quick Switcher Focus & Dismissal Behavior

When the Quick Switcher opens:
- Capture the **prior focus target**, and if it is a text input or the Markdown editor, capture its **exact selection/caret range** (and scroll offset if not already visible).
- Trap/contain `Tab` focus cycling within the switcher while open; clicking outside or pressing `Esc` (when not composing) closes it.

When `Esc` is pressed inside the Quick Switcher:
1. **If an IME composition is active:** cancel the composition only; **keep the Quick Switcher open** and preserve focus in its input field.
2. **If no IME composition is active:** close the Quick Switcher immediately (even if query text is non-empty—no double-`Esc` required) and restore the captured focus target and exact caret/selection range.
3. **If the prior focus target no longer exists** (e.g., note was deleted or sidebar was collapsed while open): fall back to the active editor (if open) or the main content container without losing keyboard focus to `body`/window chrome.

---

## 5. P0 Bug Fix — IME Composition Safety (Japanese `Enter` & Cross-IME)

### Problem
In the Quick Switcher, pressing `Enter` to confirm a Japanese kanji candidate intermittently opens the highlighted note instead of committing the text.

### Root Cause
Checking only `isComposing` is insufficient across runtimes/IMEs (notably WebKit/Safari and certain Electron/WebView + OS IME combinations): the confirming `Enter` event can arrive with `isComposing === false` while `keyCode === 229`, or immediately after `compositionend` for the same physical key press—which explains the *"sometimes"* behavior.

### Required Fix
Apply one shared IME guard across **all** text inputs and list-overlay handlers (Quick Switcher, Markdown editor shortcuts, inline link dialog, search/filter boxes)—not just the Quick Switcher's `Enter` handler:

- **Web / WebView / Electron runtimes:**
  - Ignore shortcut activation and switcher confirmation/navigation keys (`Enter`, `Escape`, `Tab`, `ArrowUp`, `ArrowDown`) when **any** of the following holds:
    - `event.isComposing === true`
    - `event.keyCode === 229` (IME-processed sentinel)
    - The key event belongs to the same confirming gesture as an immediately preceding `compositionend` (guard specifically against the `compositionend`-before-`keydown` ordering without adding a coarse delay that swallows a fast, deliberate second `Enter`).
  - Do not open the highlighted note on `keyup` unless tied to a verified non-IME `keydown`.
- **Native desktop runtimes (if applicable):**
  - Let the platform text-input / IME pipeline process key events first; only dispatch switcher confirmation, `Esc` dismissal, or app shortcuts when no active marked/composed text range exists and the IME did not consume the key.

### Required Verification Matrix
Test on every shipped OS with:
- **Japanese IME** (macOS Japanese IM, Windows Microsoft IME, plus Google Japanese Input if commonly used): single candidate, multi-candidate dropdown, `Enter` to commit, `Esc` to cancel, `ArrowUp`/`ArrowDown`/`Tab` to cycle candidates, rapid commit-then-open (`Enter`, `Enter`).
- **Chinese Pinyin:** `Enter` commits, digits `1–9` pick candidates without triggering shortcuts.
- **Korean Hangul:** active Jamo syllable commits cleanly on open/dismiss/navigation.
- **Dead-key Latin layouts** (e.g., `´` + `e` → `é` on French/Spanish/German keyboards).

---

## 6. Acceptance Criteria

- [ ] **IME commit (Japanese):** Typing romaji in the Quick Switcher, converting to kanji, and pressing `Enter` commits the text into the query input, re-filters results, and **leaves the Quick Switcher open** across 100% of test matrix runs.
- [ ] **IME confirm then open:** Pressing `Enter` a second time (with no active composition) opens the highlighted note.
- [ ] **IME cancel:** Pressing `Esc` during active composition cancels the composition and leaves the Quick Switcher open; pressing `Esc` again closes it and restores the prior focus target and exact caret/selection range.
- [ ] **Single quick-switcher chord:** The primary Quick Switcher shortcut opens the switcher from the sidebar, empty state, and focused Markdown editor alike, with no focus-dependent meaning swap on `Cmd/Ctrl+K`.
- [ ] **No bare character keys:** Automated check against the command registry verifies zero global bindings use unmodified characters, `Shift`-only characters, macOS `Option+<char>`, or Windows/Linux `Ctrl+Alt+<char>`.
- [ ] **Menu parity:** Every registered shortcut renders identically in OS-native format beside its menu item; `Insert Link` disables cleanly outside the Markdown editor.
- [ ] **Stale focus fallback:** Dismissing the Quick Switcher after the prior focus target disappears returns focus to a valid visible region (never dropped).
- [ ] **Save contract:** `Cmd/Ctrl+S` matches the app's save model with explicit behavior on write failure (no silent data loss).

---

## 7. Non-Goals & Bar for Future Shortcuts

**Out of scope for this pass:**
- Broad power-user shortcut overhaul or large default keymap expansion.
- Custom keybinding remapping UI.
- Vim/Emacs modal editing or multi-key chord sequences.
- Adding a separate Command Palette before user need justifies splitting it from Quick Switcher.

**Criteria to add any future default shortcut:**
Only promote a new default binding when the action is (1) frequent during prose writing, (2) already available via visible UI/menu, (3) free of OS, WebView, screen-reader, and IME/`AltGr` conflicts, and (4) backed by observed user friction rather than competitor feature-count parity.

*(If future evidence justifies evaluating a small set of prose defaults, the natural candidates to test—not ship yet—are standard expectations like `Cmd/Ctrl+N` for New Note, `Cmd/Ctrl+F` for Find in Note, and editor-scoped `Cmd/Ctrl+B` / `Cmd/Ctrl+I` for Bold/Italic, plus an optional Help-menu shortcuts sheet auto-generated from the command registry.)*

---

## 8. Open Decisions Needed to Freeze This Spec

1. **Quick Switcher chord & future roadmap:** Are we committed to promoting `Cmd/Ctrl+Shift+P` globally now (leaving `Cmd/Ctrl+K` solely for Insert Link), or do you expect a separate Command Palette later? *(If a Command Palette is planned, pick a distinct switcher chord now—e.g., `Cmd/Ctrl+O` if no external-file Open dialog competes for it—so you don't reassign it twice.)* Also confirm whether to keep `Cmd/Ctrl+K` outside the editor temporarily as an undocumented alias.
2. **Save model:** Does Alderwood Notes autosave continuously or require manual saves?
3. **Runtime / UI framework:** Native desktop toolkit or Electron/WebView/Tauri? *(Determines exact IME hook and accelerator API.)*
4. **Supported OSes & keyboard layouts:** macOS only or cross-platform (Windows/Linux), and which non-US layouts are first-class targets for `Cmd/Ctrl+\`?
5. **User evidence behind the request:** Are there specific missing-shortcut requests from writers (e.g., New Note, Find, Bold/Italic), or is the feedback strictly about visual parity with power-user tools?
