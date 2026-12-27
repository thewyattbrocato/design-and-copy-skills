# Cursoring, focus handoff and discovery

Load when designing keyboard-driven list or split-pane triage, separating active cursor from multi-selection, managing focus stacks across overlays, handling removed trigger rows, teaching shortcuts inline, or laying out a `?` shortcut reference dialog. Examples below are invented starting patterns.

## Active cursor vs multi-selection

In triage lists, inboxes and split views, **where the user is looking** and **which rows they checked for a batch action** are two separate states. Merging them into one highlight breaks both workflows.

- **Active cursor row (one at a time):** Moved with `j`/`k` or `↑`/`↓` (with `Home`/`End` jumping to first/last when useful). In a split view, the active row stays synced with the adjacent detail pane (or updates after a brief pause if fetching heavy records, keeping the cursor snappy). Style it with more than a background tint — pair a crisp left focus bar or outline with high contrast.
- **Checked multi-selection (zero or many):** Toggled on the active row with `x` (and extended with `Shift+x` or `Shift+↑`/`↓` if helpful), plus visible checkboxes so checked state survives scrolling. Style checked rows with a checked box and a softer secondary fill that looks clearly different from the active cursor. When a row is **both** active and checked, both cues remain readable together.
- **Opening vs moving:** Moving the cursor scrolls the active row smoothly into view (`scrollIntoView({ block: "nearest" })`) with scroll margin clearing any sticky header or bulk bar, and **never** clears existing checkboxes. Pressing `Enter` opens the active row or moves focus into its detail pane; `Esc` exits the detail pane or clears checked selection in a predictable order.
- **Bulk bar and actions:** While one or more rows are checked, surface a compact bar stating the count (plus an indeterminate "select all" checkbox when a subset is checked, rather than listing truncated ID chips that crowd the bar), safe batch actions and a `Clear` control (full bulk-action rules live in `interface-behavior`, if installed). Keep any permanent-delete control separated visually and with **no** single-key shortcut hint.

## Focus management and overlay handoff stacks

Focus loss is the fastest way to break trust in a keyboard workflow. Track openers explicitly instead of letting the browser fall back to `document.body`.

- **Single focus model per widget:**
  - Use **`aria-activedescendant`** on the input for typing-plus-list widgets (command palettes, searchable pickers) so DOM focus stays in the text field and typing always keeps filtering while arrows update the active option ID (scroll the active option into view inside its list container).
  - Use **roving `tabindex`** (`tabindex="0"` on the active item, `tabindex="-1"` on all siblings) for non-typing composite widgets (triage lists, toolbars, menus, tabs, grids) so tabbing moves cleanly *past* the whole list in one stop instead of forcing hundreds of `Tab` presses, and returning lands back on the last active row.
- **Focus-return stack for chained overlays:**
  1. When opening Overlay A (for example a command palette from a list row), push that row's stable element reference **and** record ID onto a return stack.
  2. **Cancel / dismiss path (`Esc`, backdrop click, Close):** Pop the stack and restore focus to the saved element. If the palette holds a query or sits inside a nested subpage, clear the query or pop the subpage first (stepwise `Esc`) so one accidental press does not discard context; pressing `Backspace` on an empty subpage input pops one subpage level without closing the palette.
  3. **Action / handoff path (Overlay A opens Overlay B, such as a detail drawer or confirmation modal):** Mark the close of Overlay A with an explicit handoff flag (for example skipping `restoreFocus`) so closing Overlay A does **not** snap focus back to the background row. Move focus intentionally into Overlay B (its heading, container with `tabindex="-1"`, or primary meaningful control, and mark the background `inert` while Overlay B is modal), while **keeping** the original row reference on top of the return stack. When Overlay B later closes, remove `inert` from the background **before** calling `.focus()` on the popped return target (and do not fire restore while an element is still hidden during an exit transition).
- **Removed or archived opener fallback:** Before calling `.focus()`, verify the saved element is still connected in the DOM and visible. If the row was archived, deleted or filtered out while the overlay was open (or via an action just run), move focus deterministically using the saved list index:
  1. The next remaining row (same index after removal),
  2. Else the previous remaining row (if the removed row was last),
  3. Else the list container (`tabindex="-1"`) or the empty-state primary button.
  Never leave focus stranded on `document.body`.
- **Keep one shortcut scope active:** While a drawer is non-modal beside a list, define clearly whether `j`/`k` moves the list or scrolls the drawer (default: keep list navigation active until focus enters the drawer, and provide `Esc` to step back to the active row). While a modal dialog or palette is open, trap `Tab` inside it and block background single-key shortcuts.

## Passive inline discovery

Most people never read a settings page to memorize shortcuts. Let normal pointer use teach them gradually without adding visual noise.

- **Show shortcuts beside the slow route:**
  - Right-aligned muted keycaps inside dropdown and context menus.
  - Hover **and** keyboard-focus tooltips on toolbar or icon buttons (for example `Archive (E)`).
  - Trailing keycaps beside bound rows inside the command palette (so searching by name quietly teaches the direct hotkey).
- **Keep quiet surfaces quiet:** Do not glue floating keycap badges onto every visible table row, card or button across a crowded page, and do not force a blocking onboarding tour of hotkeys on day one. On a detail pane's primary action bar, a few subtle inline keycaps work only when the screen is explicitly a repeat triage desk; leave unbound or destructive buttons without keycaps.

## The `?` shortcut reference overlay

- **Entry and exit:** Open from `?` (when not focused inside an editable field) **and** from one discoverable trigger in the footer, help menu or header utility area (do not duplicate identical `?` buttons or shortcut toggles in multiple corners of the same screen). Close on `Esc`, a second `?`, the Close button, or clicking the backdrop; trap focus while open and return focus to the opener on close.
- **List only real shortcuts:** Do not pad the guide with rows for unbound palette-only commands (blank shortcut cells or repeated `None` labels create noise). Instead, add one short footer line noting that extra commands are searchable via `Cmd/Ctrl+K` (or include a link/button that opens the palette).
- **Group by context, ordered by frequency:** Organize into clear, compact sections matching where the shortcuts work (`Global`, `List`, `Detail`, `Editor`) rather than one unsorted table. If the set is large, use a balanced multi-column grid or a lightweight filter input at the top.
- **Adapt to the user's OS and show sequence vs chord clearly:**
  - Render `⌘`, `⌥`, `⇧`, `⌃` on macOS (or full labels when accessibility clarity warrants it, with readable accessible text via `aria-label` or visually hidden words so screen readers do not skip bare symbols) and `Ctrl`, `Alt`, `Shift` on Windows/Linux. Never ship Mac-only glyphs to Windows/Linux users.
  - Visually distinguish **simultaneous chords** (keys held together: `⌘` `+` `K` or tight pair) from **sequential presses** (keys pressed one after another: `G` *then* `I`), and distinguish `Shift`-shifted keys consistently.
- **Put the safety switch inside the guide:** Include a clear, immediately active toggle (for example `Single-key shortcuts`) right at the top or bottom of the `?` dialog, synced with account/device settings, so anyone hitting accidental triggers can pause them in one step without hunting through settings. Link to remapping or accessibility preferences beside it if supported.
