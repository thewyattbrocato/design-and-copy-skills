*Assumption:* Northgate Research is a repeat-use desktop app (`Cmd+K` on macOS, `Ctrl+K` on Windows/Linux) with a roving-`tabindex` experiments table, a modal command palette, and a modal run-detail drawer.

Below are the exact keystroke, ARIA, and focus transitions to fix only these four bugs.

---

### 1. Keep DOM focus in the search input on `ArrowDown`

- **ARIA structure:**
  - Palette container: `role="dialog"`, `aria-modal="true"`, with `aria-label` or `aria-labelledby`.
  - Search input: `role="combobox"`, `aria-expanded="true"`, `aria-autocomplete="list"`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"` (omit or clear `aria-activedescendant` when no selectable option exists).
  - Results list: `role="listbox"` with `id="<listbox-id>"`.
  - Result rows: `role="option"` with unique, stable `id`s, `aria-selected="true"` on the active row (`"false"` on siblings), and `aria-disabled="true"` if unavailable. Replace focusable `<button>` rows (or remove them from the tab order with `tabindex="-1"`) and never call `.focus()` on option elements. Keep any existing groups wrapped in `role="group"` with `aria-labelledby`.
- **Transitions:**
  - **Open (`Cmd+K` / `Ctrl+K`):** Focus the combobox input directly; set `aria-activedescendant` to the first enabled option's `id`.
  - **`ArrowDown` / `ArrowUp` (when `!event.isComposing && event.keyCode !== 229`):** Call `event.preventDefault()`. Keep `document.activeElement` on the input. Move `aria-activedescendant` (and `aria-selected="true"`) to the next/previous option and call `option.scrollIntoView({ block: "nearest" })`. Show the active option with more than a background tint (e.g., left accent bar or inner border plus strong contrast).
  - **Typing:** All character keys land directly in the focused input and filter immediately. If the active option ID no longer matches, reset `aria-activedescendant` to the first remaining option (or clear it on zero matches).
  - **`Enter` (when `!event.isComposing && event.keyCode !== 229`):** Call `event.preventDefault()` and execute the option matching `aria-activedescendant` (not `document.activeElement`). Ignore `aria-disabled="true"` options.

---

### 2. Pop the `'Add tag'` subpage on empty `Backspace` instead of closing the palette

- **Internal state:** Track a subpage stack inside the palette (e.g., `pageStack: [{ page: "root", activeOptionId }]`). This stack is separate from the overlay focus-return stack (Bugs 3–4), which stays untouched.
- **Enter `'Add tag'` transition:** Push `{ page: "add-tag", returnOptionId: "cmd-add-tag" }` onto `pageStack`. Keep `role="dialog"` mounted and DOM focus on the same combobox input. Clear the input value, update the visible breadcrumb/label (e.g., `Row 12 › Add tag`), swap the `role="listbox"` contents to the tag options, set `aria-activedescendant` to the first tag option's `id`, and announce the new level via a polite live region (`aria-live="polite"`, e.g., `"Add tag"`).
- **`Backspace` transition (`keydown`):**
  - Intercept **only** when all five guards hold:
    1. `pageStack.length > 1` (inside a subpage, not root)
    2. `input.value === ""` at `keydown` time (so deleting the last remaining character does **not** also pop the subpage on that same press)
    3. `input.selectionStart === 0 && input.selectionEnd === 0`
    4. `!event.metaKey && !event.ctrlKey && !event.altKey`
    5. `!event.isComposing && event.keyCode !== 229`
  - Call `event.preventDefault()` (blocks browser history Back) and `event.stopPropagation()` (blocks any outer dismiss handler).
  - Pop `'add-tag'` from `pageStack`, restore the root breadcrumb and listbox options, keep DOM focus in the combobox input (`aria-expanded="true"`), restore `aria-activedescendant` to `returnOptionId` (`"cmd-add-tag"`), scroll that option into view, and announce the return politely (e.g., `"Commands"`). Do **not** unmount the dialog or pop the overlay focus-return stack.
  - When `pageStack.length === 1` (at root) and the input is empty, treat `Backspace` as a no-op (keep the palette open; never trigger browser Back).
- **Paired `Esc` rule inside the palette (stepwise, one consistent rule):** If the input is non-empty, `Esc` clears the input; if empty and `pageStack.length > 1`, `Esc` pops one subpage level using the same transition as empty `Backspace`; only at root with an empty input does `Esc` cancel-close the palette and pop row 12 from the overlay focus-return stack.

---

### 3. Hand off focus cleanly from `Cmd+K` to the run-detail drawer and restore row 12 on `Esc`

- **Shared overlay focus-return stack:**
  - When opening `Cmd+K` from row 12 (0-based index `11`), push one descriptor onto the stack:
    `{ recordId: row12Id, index: 11, element: row12El }`.
  - Keep the background app shell marked `inert` while modal overlays (`role="dialog"`, `aria-modal="true"`) are open.
  - In the experiments table, keep roving `tabindex` on rows (`tabindex="0"` on the active row, `tabindex="-1"` on all siblings).
- **Handoff transition (`Enter` on `'Inspect run'`):**
  1. Close the palette with an explicit handoff mode: `closePalette({ reason: "handoff", restoreFocus: false })`.
  2. Do **not** pop `{ recordId, index: 11, element }`, do **not** call `.focus()` on row 12, and do **not** record the palette's combobox input as the drawer's opener.
  3. Deactivate the palette's focus trap immediately (even if a visual exit animation is still running) so cleanup cannot pull focus back.
  4. Keep the background shell `inert` across the transition so focus never bounces into the table behind the drawer.
  5. Mount the run-detail drawer (`role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`), transfer ownership of the existing stack entry (`{ recordId, index: 11, element }`) to the drawer, and trap `Tab` / `Shift+Tab` inside the drawer.
  6. Once the drawer is mounted and visible (not `hidden` / `aria-hidden="true"`), move DOM focus to the drawer's heading or drawer container (`tabindex="-1"`).
- **Contrast — cancel transition (`Esc` at root with empty query):** `closePalette({ reason: "cancel", restoreFocus: true })` pops the stack, removes `inert` from the background, disables the palette trap, and restores focus to row 12.
- **Close-drawer transition (`Esc` when `!event.isComposing && event.keyCode !== 229`):**
  1. Call `event.preventDefault()` and `event.stopPropagation()`.
  2. **Remove `inert` from the background shell before calling `.focus()`** (calling `.focus()` on an element inside an `inert` subtree fails silently and drops focus onto `document.body`).
  3. Deactivate the drawer's focus trap immediately so it cannot intercept the restore.
  4. Pop `{ recordId, index: 11, element }` from the focus-return stack.
  5. Re-query the table row by `recordId` first (falling back to `element` only if `element.isConnected`) so a re-render while the drawer was open doesn't leave a detached reference. Confirm it is connected, visible, and not disabled/`inert`.
  6. Set `tabindex="0"` on row 12 (`tabindex="-1"` on siblings), call `row.focus()`, and call `row.scrollIntoView({ block: "nearest" })`.
  7. Finish unmounting/hiding the drawer.

---

### 4. Recover focus deterministically when row 12 was deleted while the drawer was open

Run this check inside step 5 of the drawer-close transition above — **after** removing `inert` from the background and disabling the drawer trap, **before** unmounting/finishing close:

1. **Validate the popped entry (`{ recordId, index: 11, element }`):** If `recordId` is no longer present in the rendered rows (deleted or filtered out), or the element is detached/hidden/disabled/`inert`, fall back instead of calling `.focus()` on it. *(If the row still exists in data and was only unmounted by virtualization, scroll index `11` into view first and then focus it.)*
2. **Deterministic fallback order** using the current rendered rows list `rows` (length `n`) and saved 0-based `index`:
   1. **Next remaining row:** `rows[index]` (old row 13, shifted into index `11` after row 12's deletion).
   2. **Previous remaining row:** if `index >= n` and `n > 0` (row 12 was the last row), `rows[n - 1]`.
   3. **Empty-state primary action or container:** if `n === 0`, focus the visible empty-state primary action button (e.g., `Clear filters` or `New experiment`); if none exists, focus the table/list container itself (`tabindex="-1"` with an accessible label).
3. **Sync roving `tabindex` and scroll:** When landing on a fallback row (steps 1–2), set `tabindex="0"` on that row (`tabindex="-1"` on all siblings), update the table's active cursor ID to match it, call `fallback.focus()`, and call `fallback.scrollIntoView({ block: "nearest" })`. Never leave focus on `document.body` or bounce it to the top of the page.

---

### Transition Summary

| Action / Precondition | DOM Focus Target | Key ARIA & `inert` Changes | Stack State |
| :--- | :--- | :--- | :--- |
| `ArrowDown` in `Cmd+K` | Stays in combobox input | Update `aria-activedescendant` & `aria-selected`; keep `role="dialog"` open | Unchanged |
| `Backspace` in `'Add tag'`, empty input, no selection, no IME | Stays in combobox input | `preventDefault` + `stopPropagation`; restore root listbox & `aria-activedescendant="cmd-add-tag"`; polite live announcement | Pop `pageStack` only; overlay stack unchanged |
| `Enter` on `'Inspect run'` from row 12 | Drawer heading/container (`tabindex="-1"`) | Palette trap off (`restoreFocus: false`); background stays `inert`; drawer `role="dialog"` `aria-modal="true"` | Keep row 12 descriptor on top of overlay stack |
| `Esc` closing drawer, row 12 exists | Row 12 (looked up by `recordId`) | Remove background `inert` **before** `.focus()`; drawer trap off; row 12 `tabindex="0"` | Pop row 12 descriptor |
| `Esc` closing drawer, row 12 deleted | `rows[index]` → `rows[n-1]` → empty-state CTA → list container (`tabindex="-1"`) | Remove background `inert` **before** `.focus()`; drawer trap off; fallback row `tabindex="0"` & active ID synced | Pop row 12 descriptor |

*Assumed / not tested live:* No application source files are in this workspace, so this is a transition spec only—verify with a live keyboard, screen-reader, and IME pass (including confirming exit animations do not hide or re-trap targets) after implementation.
