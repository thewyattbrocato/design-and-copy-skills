*Assumption: Meadowbrook Media is a high-frequency desktop editing workspace where bare single-key shortcuts (`m`, `s`) are non-destructive/undoable and enabled by default, paired with an immediate global off switch. (If most users are occasional or speech-recognition users, default single-key shortcuts to off/opt-in.)*

---

## 1. Passive Shortcut Teaching (Without Clutter)

Every shortcut should act as a quiet secondary route next to its visible, focusable pointer control—never as floating badges scattered across editing canvases or a forced launch tour.

### Where to show shortcuts
- **Menus & context menus:** Show right-aligned, muted trailing keycaps on the 18 bound actions using OS-adapted labels (e.g., `Mute Track` … `M`, `Split Clip` … `S`). Leave the trailing column **blank** for the 15 palette-only commands—never print `None`.
- **Toolbar & icon-button tooltips (hover *and* keyboard focus):** Trigger on both hover and `:focus-visible` (not mouse-only `title` attributes), using plain action-plus-key text: e.g., `Mute track (M)`, `Split at playhead (S)`, `Command palette (⌘K)` on macOS / `(Ctrl+K)` on Windows & Linux. Keep the button's accessible label as the action name itself rather than reading symbols verbatim.
- **Command palette rows (`⌘K` / `Ctrl+K`):** Render a right-aligned muted keycap pill *only* beside the 18 bound commands. Leave the 15 palette-only rows clean so searching by name passively teaches direct hotkeys for repeat actions without visual noise.
- **Primary transport/timeline controls (optional, strictly capped):** Inline keycaps may sit next to a few high-frequency transport actions (`M`, `S`) only if the bar stays visually calm. Never attach single-key hints to destructive buttons (e.g., permanent clip or episode deletion).

### Where to stay quiet
- **Episode List rows:** Zero floating keycaps stamped onto every row or card. Expose bindings only inside the row's context/overflow menu, tooltips, or focused action button.
- **Transcript Editor text flow:** Keep transcript paragraphs completely free of keycap badges, inline pills, or hover banners over words. Teach transcript shortcuts only through the selection menu, toolbar tooltip, and command palette.
- **No forced onboarding tour or toast nags:** Do not interrupt first launch with a shortcut walkthrough modal. Use **one** persistent entry point for the reference dialog (`Help > Keyboard Shortcuts` or a single footer `?` button—not duplicate `?` buttons in multiple corners).

### Honest state in passive cues
- When **Single-key shortcuts** is paused (off), either omit or dim single-key hints in tooltips and menus (e.g., `Mute track — M paused`) so the UI never advertises a key that will not fire.
- Leave `Preferences > General > Advanced` behind: promote the synced settings view to `Preferences > Keyboard Shortcuts` and drop the 33-row `'None'` table there too so there is only one source of truth.

---

## 2. `?` Shortcut Reference Dialog Spec

### Exact Layout

Target a compact modal dialog that fits comfortably inside `1280×800` with no page scrolling required for 18 rows. Replace the flat 33-row table with a balanced **2-column grouped grid** of the **18 bound shortcuts only**. *(Bracketed placeholders below represent Meadowbrook's unlisted bindings; do not invent rows for the 15 palette-only commands.)*

```text
┌──────────────────────────────────────────────────────────────────────┐
│ Keyboard Shortcuts                                        [ × Close ]│
├──────────────────────────────────────────────────────────────────────┤
│ [●] Single-key shortcuts                                   [Filter…] │
│     Pauses bare keys (M, S, ?) everywhere. ⌘ / Ctrl chords stay on.  │
├──────────────────────────────────┬───────────────────────────────────┤
│ GLOBAL                           │ TRANSCRIPT EDITOR                 │
│ Command palette            ⌘ + K │ [Bound action]         [Shortcut] │
│ [Bound action]        [Shortcut] │ [Bound action]         [Shortcut] │
│ Shortcut reference             ? │ …                                 │
│ …                                │                                   │
│                                  │ TIMELINE                          │
│ EPISODE LIST                     │ Mute track                  M     │
│ [Bound action]        [Shortcut] │ Split at playhead           S     │
│ [Bound action]        [Shortcut] │ [Bound action]         [Shortcut] │
│ …                                │ …                                 │
├──────────────────────────────────┴───────────────────────────────────┤
│ 15 more commands are available via [⌘K / Ctrl+K] (Command Palette).  │
│ Single-key shortcuts pause in text inputs.   [Remap in Preferences →]│
└──────────────────────────────────────────────────────────────────────┘
```

*(Example above illustrates macOS glyphs; Windows/Linux renders `Ctrl + K` and `Ctrl chords stay on.`)*

- **Header:** `<h2>Keyboard Shortcuts</h2>` (`aria-labelledby` target) and a labeled `Close` button (`aria-label="Close keyboard shortcuts"`).
- **Control strip (top of body):**
  - Left: **Single-key shortcuts** toggle switch—applies and persists immediately (no Save button) with one short line explaining what pauses and what stays active.
  - Right: Compact **Filter** input (`type="search"`, optional for 18 rows) matching action name, context label, or key label in real time. Show a clear zero-match line with a button to run the query in `⌘K` / `Ctrl+K`.
- **Body (grouped 2-column grid, collapses to 1 column at narrow window widths):**
  - Semantic headings + `<dl>` term/keycap pairs (not a rigid 33-row `<table>`), keeping reading order logical across screen readers.
  - Row height stays light and open: action label left, keycap(s) right, subtle hairline divider or spacing—no heavy cell borders or zebra striping.
  - **Simultaneous chords vs. sequences vs. shifted keys:**
    - Held together (chord): paired keycaps joined by `+` (e.g., `⌘ + K` on macOS, `Ctrl + K` on Windows/Linux).
    - Pressed in order (sequence, if any of the 18 use two-key navigation): muted lowercase `then` between keycaps (e.g., `G` *then* `E`)—never `+`.
    - Single keys: bare keycap (`M`, `S`, `?`).
  - **Paused visual state:** When `Single-key shortcuts` is toggled **Off**, keep single-key rows visible (so users can see what the switch affects) but reduce emphasis and append a plain `Paused` tag beside their keycap—do not rely on dimmed color alone. Modifier chords stay at full contrast.
- **Footer:**
  - Left: **One** honest line for the 15 palette-only commands, linking directly to the command palette (`⌘K` / `Ctrl+K`) as an interactive button. No expandable `'None'` table.
  - Right: Link to `Remap in Preferences →` (opens the promoted `Preferences > Keyboard Shortcuts` panel) plus a short note that bare keys always pause while typing in inputs.

### Grouping & Ordering
- Use the **4 workspace contexts**, ordered from broadest scope to localized editing:
  1. **Global** (left column, top)
  2. **Episode List** (left column, below Global)
  3. **Transcript Editor** (right column, top)
  4. **Timeline** (right column, below Transcript Editor)
  *(Balance the split if one context holds noticeably more of the 18 shortcuts so columns finish near the same height.)*
- Order rows **within** each group by daily editing frequency, not alphabetically.
- Omit the 15 palette-only commands from the list entirely—no blank cells, dashes, or `None`.

### Entry, Exit & Focus Handoff Behavior
- **Open triggers:**
  - `?` anywhere **outside** `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, `role="textbox"` / `"searchbox"` / `"combobox"`, active modals, and active IME composition (`event.isComposing` or legacy `keyCode === 229`). Ignore `event.repeat` so holding `?` does not flicker the dialog. Match `event.key === "?"` (not hardcoded `Shift + Slash`) so non-US keyboard layouts work.
  - **When `Single-key shortcuts` is Off:** Pause `?` along with `m`, `s`, and any sequential character chords (strict WCAG 2.1.4 behavior so no global bare-character shortcut silently stays live). Reopen via the visible `Help > Keyboard Shortcuts` menu item, the single footer `?` button, or `⌘K` / `Ctrl+K` → *Keyboard Shortcuts*.
- **While open:**
  - Modal dialog (`role="dialog"`, `aria-modal="true"`, `aria-labelledby`), with the background marked `inert` and all background page/timeline/transcript shortcuts paused.
  - Trap `Tab` / `Shift+Tab` inside the dialog controls (Close, Single-key toggle, Filter, Command Palette button, Preferences link).
  - **Initial focus:** Place focus on the `Single-key shortcuts` toggle (or the dialog container `tabindex="-1"` / `Close` button—avoid auto-focusing the Filter input on open so screen readers announce the dialog cleanly and pressing `?` again immediately closes it).
- **Close triggers:**
  - `Esc` (if the Filter input contains text, first `Esc` clears the filter and second `Esc` closes; otherwise closes immediately).
  - A second `?` (only when focus is **not** inside the Filter input, where `?` types literally).
  - `Close` button or backdrop click.
- **Focus-return stack & chained handoffs:**
  - Push the opener element (plus row/segment ID if opened from the Episode List or Transcript Editor) onto a return stack when `?` opens.
  - **Cancel/dismiss:** Remove `inert` from the background *before* calling `.focus()` on the popped opener (avoid restoring while an exit animation still hides the element). If the opener element was removed or filtered out, fall back deterministically: next remaining row → previous row → list container (`tabindex="-1"`) or empty-state primary action—never `document.body`.
  - **Handoff to Command Palette or Preferences:** Clicking the footer `⌘K` / `Ctrl+K` button or `Remap in Preferences →` closes `?` with a handoff flag (skipping focus restore to the opener), opens the target overlay with focus moved cleanly inside it, and **keeps the original opener on the stack** so dismissing the palette or Preferences returns focus to where the user started before pressing `?`.

### OS Adaptation (macOS, Windows, Linux)
Detect platform from desktop host OS metadata (fallback to `navigator.userAgentData?.platform` / `navigator.platform`). Never show macOS glyphs on Windows or Linux.

| Key role | macOS visual | Windows / Linux visual | Screen-reader text (visually hidden or `aria-label`) |
| --- | --- | --- | --- |
| Primary modifier | `⌘` | `Ctrl` | `Command` / `Control` |
| Alternate modifier | `⌥` | `Alt` | `Option` / `Alt` |
| Shift modifier | `⇧` | `Shift` | `Shift` |
| Secondary Control | `⌃` | — *(or `Ctrl`)* | `Control` |
| Confirm / Delete | `↩` / `⌫` | `Enter` / `Backspace` | `Return` / `Backspace` |
| Chord separator | `+` | `+` | `plus` |
| Sequence separator | `then` | `then` | `then` |

- Also swap platform wording in the control-strip helper copy and footer CTA (`⌘ chords` / `⌘K` vs. `Ctrl chords` / `Ctrl+K`).
- **Accessible symbols:** Mark raw glyphs (`⌘`, `⌥`, `⇧`, `⌃`, `↩`, `⌫`) with `aria-hidden="true"` inside `<kbd>` and supply explicit visually hidden words (or an `aria-label` on the shortcut phrase) so screen readers never skip bare Unicode symbols.
- **International layouts:** Match `event.key` (case-normalized) for mnemonic letters (`m`, `s`, `⌘/Ctrl+K`) and `?`, and avoid assigning `Ctrl+Alt+<letter>` combos so Windows `AltGr` character entry (`@`, `€`, `{`, `}`, `[`, `]`) is never blocked.

### Accessibility Controls & Safeguards
- **WCAG 2.1.4 — Turn off (primary control):** The `Single-key shortcuts` `<button role="switch" aria-checked="true|false">` (keyboard-operable via `Space`/`Enter`) sits at the top of `?`, mirrors and persists to the same setting in `Preferences > Keyboard Shortcuts`, and disables **all** unmodified character shortcuts (single letters, punctuation like `?`, and sequential character chords) across the app while keeping modifier chords active.
- **Live announcement (no focus steal):** Announce toggle changes via an `aria-live="polite"` status region (e.g., `"Single-key shortcuts paused. Modifier shortcuts stay active."` / `"Single-key shortcuts enabled."`).
- **WCAG 2.1.4 — Remap link:** Link to `Preferences > Keyboard Shortcuts` so users who want specific keys active alongside speech recognition can add a non-printable modifier (`Ctrl`, `Alt`, or `Cmd`—note `Shift` alone still produces a printable character and does not clear conflicts).
- **Scoping & composition guards:** Centralize key dispatch so bare shortcuts pause inside all editable fields, inside the Transcript Editor when text editing has focus, inside any modal dialog, when `event.defaultPrevented` is true, and mid-IME composition (`event.isComposing` or `keyCode === 229`, plus guarding the single trailing `Enter` after `compositionend` in WebKit/Safari).
- **Assistive-tech coexistence:** Never place `role="application"` on `<body>` or around the dialog—preserve standard screen-reader browse-mode navigation, heading jumps, and reading order. Every action behind the 18 shortcuts must remain reachable via standard focusable buttons, links, or menu items (WCAG 2.1.1).
- **Visual accessibility:** Clear `:focus-visible` rings on all dialog controls, readable contrast on muted keycaps and `Paused` tags, zoom-safe reflow to 1 column without horizontal clipping, and `prefers-reduced-motion` support on dialog open/close.
