Below is the minimal keystroke, ARIA, and focus-transition spec to fix **only** these four bugs—using the WAI-ARIA Combobox (`aria-activedescendant`) pattern, a page-stack pop guard, and a single focus-handoff origin record—without redesigning the rest of the palette or table.

---

### 1. `Down` Arrow in `Cmd+K` Moves Focus Out of Search Input

Replace DOM-focusing result buttons with **virtual focus** (`aria-activedescendant`) so DOM focus never leaves the search `<input>`.

**ARIA contract**
- Dialog shell: `role="dialog"`, `aria-modal="true"`, `aria-label` or `aria-labelledby`.
- Search `<input>`:
  - `role="combobox"`
  - `aria-autocomplete="list"`
  - `aria-expanded="true"` (while the palette list is open)
  - `aria-controls="<listbox-id>"`
  - `aria-activedescendant="<active-option-id>"` — **remove the attribute** (do not leave `""` or a stale ID) when there are 0 results or no active option.
- Results container: `role="listbox"`, `id="<listbox-id>"`, `aria-label` (or `aria-labelledby` pointing to the current page label, e.g., `"Commands"`). Do not put `aria-live` on the listbox.
- Each result item: use a non-focusable element (`<div role="option">` or `<li role="option">`), **not** a `<button>` receiving DOM focus (and do not nest a `<button>` inside `role="option"`). Give each item a unique stable `id`, `tabindex="-1"`, and `aria-selected="true"` on the item matching `aria-activedescendant` (`"false"` on all others). Group headings (if any) use `role="group"` with `aria-labelledby` and never `role="option"`.

**Keystroke & focus transitions**
- **`ArrowDown`** (ignore when `event.isComposing`):
  - `event.preventDefault()` (prevents moving the input caret to the end).
  - DOM focus stays on `<input>`.
  - If there are no visible enabled options, leave `aria-activedescendant` unset and return.
  - Otherwise, if no option is active, select index `0`; else advance to the next enabled option (match existing wrap or clamp rule at the end of the list).
  - Update `aria-activedescendant` and `aria-selected`, and call `activeEl.scrollIntoView({ block: 'nearest' })`.
- **`ArrowUp`** (required companion for virtual focus; ignore when `event.isComposing`):
  - `event.preventDefault()`, keep DOM focus on `<input>`, move `aria-activedescendant` / `aria-selected` to the previous enabled option (mirroring boundary rule), and scroll into view.
- **Typing / paste / IME input**:
  - Because DOM focus remains on `<input>`, typing immediately filters results at the current caret position.
  - On filter update: keep the previous active option if it still exists in the filtered list; otherwise set `aria-activedescendant` to the first rendered option's `id`, or remove the attribute if 0 results.
- **`Enter`** (ignore when `event.isComposing`):
  - `event.preventDefault()` (prevents enclosing `<form>` submission). Execute the option referenced by `aria-activedescendant` if it is present and enabled.
- **`Left`/`Right`, `Home`/`End`**: Leave native input-caret behavior untouched.
- **Pointer clicks on options**: Call `event.preventDefault()` on `pointerdown` so clicking an option does not blur the `<input>` before `click` executes.
- **Visual highlight**: Style the active row with `[aria-selected="true"]` (not `:focus`); keep `:focus-visible` on `<input>`.

---

### 2. Empty `Backspace` in `'Add tag'` Closes the Palette Instead of Returning to Root

Maintain a palette navigation stack (e.g., `[{ page: 'root', query, activeOptionId }, { page: 'add-tag', query: '' }]`) and pop only on an explicit, fresh `Backspace` in an already-empty subpage input.

**Keystroke guards (evaluated on `keydown`, before input mutation)**
Trigger pop-to-parent **only when all** of these hold:
1. `event.key === 'Backspace'`
2. `!event.isComposing` (and `event.keyCode !== 229` for legacy WebKit IME)
3. `!event.repeat` (prevents holding `Backspace` to clear text from immediately popping the page)
4. No modifiers (`!event.metaKey && !event.ctrlKey && !event.altKey && !event.shiftKey`)
5. Palette page stack depth `> 1` (currently on a nested subpage such as `'Add tag'`)
6. Input was empty **before** this keystroke: `input.value.length === 0 && input.selectionStart === 0 && input.selectionEnd === 0`

When all 6 hold:
- Call `event.preventDefault()` and `event.stopPropagation()` (blocks any outer dismiss/back shortcut).
- Pop `'Add tag'` from the stack; **keep the palette open**.

Other `Backspace` cases:
- Deleting the last character (e.g., `value` is `"a"` at `keydown`): do **not** pop; let the browser erase `"a"` to `""`. Only a **subsequent** fresh `Backspace` pops.
- Stack depth `=== 1` (root command list): empty `Backspace` is a no-op and **never** closes the palette.

**Focus & ARIA transitions on pop**
- **DOM focus**: Keep focus on the persistent `<input role="combobox">`. If the subpage currently mounts a separate `<input>` element, focus the root `<input>` in the post-commit flush so focus never drops to `document.body`.
- **Restored root state**: Restore the saved root `query` (caret at end) and saved root `activeOptionId` if it still exists in the filtered root list; otherwise fall back to the first rendered root option (or remove `aria-activedescendant` if empty). Never leave an unmounted subpage option ID in `aria-activedescendant`, even for one render.
- **ARIA updates**:
  - Switch the `<input>` accessible name (`aria-label` / `aria-labelledby`) back from `'Add tag'` to the root label (e.g., `"Search commands"`).
  - Switch the `<listbox>` `aria-label` / `aria-labelledby` back from the subpage label (e.g., `"Tags"`) to `"Commands"`.
  - Keep `aria-expanded="true"` and `aria-controls` pointing to the mounted `<listbox>` ID.
  - Set `aria-selected="true"` on the restored root option (`"false"` on all others).
- **Screen-reader announcement**: If the `<input>` element is reused (no blur/refocus occurs), emit one polite message via a `role="status" aria-live="polite"` node inside the dialog (e.g., `"Returned to commands"`). If the root `<input>` is remounted and refocused, skip the live message to avoid double announcement.

---

### 3. `Cmd+K` → `'Inspect run'` → Drawer Focus Snap-Back & `Esc` Drop to `document.body`

Fix the overlay focus-ownership race with an explicit **origin descriptor** and a **`restoreFocus: false` handoff flag**, plus strict **`inert` teardown order**.

**Step A — Opening `Cmd+K` (capture origin context)**
Capture and store on the palette session:
- `originElement`: `document.activeElement` (row 12's focusable row or cell)
- `originRowId`: stable run ID for row 12 (e.g., `data-run-id`)
- `originRowIndex`: 0-based index in the currently visible filtered/sorted table list (`11` for 1-based row 12)
- `originColumnKey`: active column/cell key (only if the table uses cell-level roving focus)

**Step B — `Enter` on `'Inspect run'` (palette → drawer handoff)**
1. `event.preventDefault()` and `event.stopPropagation()` so `Enter` does not fire on the newly focused drawer control or underlying row.
2. Transfer `originContext` (`{ originElement, originRowId, originRowIndex, originColumnKey }`) into the drawer's `returnFocusOrigin` state. *(Do not capture the palette `<input>` or the `'Inspect run'` option as the drawer's return target—both unmount.)*
3. Close the palette with `restoreFocus: false` (e.g., `reason: 'handoff-to-drawer'`). This **must cancel** any deferred palette focus-restore timers, `requestAnimationFrame` callbacks, exit-animation `onExitComplete` handlers, or dialog-library auto-return hooks (e.g., `onCloseAutoFocus` / `returnFocusOnDeactivate`). Normal palette dismissal (`Esc` / cancel) keeps restoring focus to `originElement`.
4. Ensure the palette's focus trap is deactivated before the drawer takes focus.

**Step C — Drawer opens (ARIA, `inert`, and initial focus)**
- Drawer ARIA: `role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`.
- Apply `inert` (and `aria-hidden="true"` only if supporting older AT) to the background app subtree containing the experiments table and row 12. Ensure the drawer portal itself is **outside** the `inert` subtree.
- Trap `Tab` / `Shift+Tab` inside the drawer while it is open.
- After the drawer DOM commits (and is neither `hidden` nor `inert`), move DOM focus **inside the drawer** once: focus the drawer title heading (`<h2 id="<drawer-title-id>" tabindex="-1">`) so screen readers immediately announce the run name, or the drawer's `Close` button if matching an existing drawer convention. Focus must never fall back to row 12 behind the drawer.

**Step D — `Esc` closes the drawer (teardown order)**
- On `keydown` `Escape` (`!event.isComposing`): handle **only** if the drawer is the topmost active overlay (if an inner popover/confirmation dialog is open inside the drawer, `Esc` closes only that inner layer first). Call `event.preventDefault()` and `event.stopPropagation()`.
- **Strict order:**
  1. Remove `inert` (and `aria-hidden="true"`) from the background app/table subtree **before** calling `.focus()` (calling `.focus()` inside an `inert` subtree silently fails and lands on `document.body`).
  2. Close/unmount the drawer and deactivate its focus trap without letting any library auto-focus the detached palette trigger.
  3. After the DOM commits without `inert`, look up the live row matching `originRowId` (using `data-run-id`, not a stale cached DOM node, in case the table re-rendered).
  4. For Bug 3 (row 12 still exists): if the table uses roving `tabindex`, set `tabindex="0"` on row 12 (or its saved `originColumnKey` cell) and `tabindex="-1"` on the previously active row/cell. Call `targetEl.focus()` (scrolling into view first if needed). Confirm `document.activeElement === targetEl` and is not `document.body`.

---

### 4. Row 12 Deleted While Drawer Is Open → Focus Stranded at Top of Page

**While the drawer remains open**
- Do **not** steal focus back to the table when row 12 is deleted. Focus stays inside the open drawer until the drawer closes.

**When the drawer closes (after `inert` is removed and the post-deletion table DOM commits)**
Resolve the return-focus target from the saved `returnFocusOrigin` against the **live filtered/sorted visible rows** (`rows`, 0-indexed), in strict order:

1. **Original row (`originRowId`)**: If still present in `rows` and connected, focus it (Bug 3 path).
2. **Clamped slot (`originRowIndex`)**: If `rows.length > 0`, select:
   ```ts
   nextIndex = Math.max(0, Math.min(originRowIndex, rows.length - 1))
   ```
   - Example (middle deletion): 20 rows (`0..19`), row 12 (`index 11`) deleted → 19 rows (`0..18`) → `nextIndex = 11` (former row 13, which slid into slot 12).
   - Example (last-row deletion): 12 rows (`0..11`), row 12 (`index 11`) deleted → 11 rows (`0..10`) → `nextIndex = 10` (former row 11, now the last row).
   - *(Optional guard if the table can re-sort while open)*: record `nextRowId` / `prevRowId` when opening the drawer and try them before falling back to the clamped `originRowIndex`.
   - If the table uses cell-level roving focus, match `originColumnKey` on the fallback row; otherwise focus the row's focusable element.
3. **Empty table (`rows.length === 0`)**: Focus the table's empty-state container (`tabindex="-1"`, with readable text such as `"No experiments remaining"`) or, if absent, the table wrapper/section region (`tabindex="-1"`). **Never** drop focus to `document.body` or top-of-page navigation.

**State, virtualization & ARIA rules on fallback**
- **Roving `tabindex`**: Move `tabindex="0"` onto the fallback row/cell (and `tabindex="-1"` elsewhere) so the next `Tab` / arrow key continues from that position rather than resetting to the page header. Do **not** leave `tabindex="-1"` on the table's only active target if it is a data row.
- **Keep selection separate from focus**: Moving focus to the fallback row does **not** select/check that row for bulk actions.
- **Virtualized or paginated tables**: Compute `nextIndex` from the full visible/filtered row array (current page if paginated), scroll that index into view first, wait for the row element to mount, then call `.focus()`.
- **Conditional announcement**: Only when `originRowId` was missing (fallback used), announce the shift once via a polite `role="status" aria-live="polite"` message (e.g., `"Run deleted. Focus moved to <row name>."` or `"Run deleted. No experiments remaining."`). Skip `"Run deleted"` if a status toast already announced deletion while the drawer was open. Do not emit this message when returning normally to row 12.

---

### Transition Summary

| Bug | Trigger | Precondition | DOM Focus Before | DOM Focus After | Key ARIA Update |
| --- | --- | --- | --- | --- | --- |
| 1 | `ArrowDown` / `ArrowUp` / typing | Palette open, `role="combobox"` focused | Palette `<input>` | Palette `<input>` (unchanged) | Update `aria-activedescendant` + `aria-selected` (remove attr if 0 results) |
| 2 | `Backspace` | Stack depth `> 1`, input `value === ""`, caret `0/0`, `!repeat`, `!isComposing`, no mods | Subpage `<input>` | Root `<input>` (same node if persistent) | Restore root labels on input/listbox, valid root `aria-activedescendant`, polite `role="status"` if input reused |
| 3 | `Enter` on `'Inspect run'` | `Cmd+K` opened from row 12 (`originRowId` saved) | Palette `<input>` | Drawer heading (`tabindex="-1"`) or Close button | Palette closes with `restoreFocus: false`; background set `inert`; drawer `role="dialog" aria-modal="true"` |
| 3 | `Esc` on drawer | Drawer is topmost overlay; row 12 still exists | Inside drawer | Live row 12 (or saved column cell) | Remove `inert` **before** `.focus()`; update roving `tabindex="0"` |
| 4 | Close drawer (`Esc` or Close) | `originRowId` missing (deleted while open) | Inside drawer | Clamped row `Math.min(originRowIndex, rows.length - 1)`, or empty-state container (`tabindex="-1"`) | Remove `inert` **before** `.focus()`; update roving `tabindex="0"`; polite `role="status"` notice |

---

### Out of Scope (Preserved As-Is)
- `Escape` behavior inside nested palette subpages (only empty `Backspace` is specified here).
- Palette ranking, visual layout, shortcuts outside `ArrowDown`/`ArrowUp`/`Enter`/`Backspace`, and normal `Esc`-to-cancel palette focus return to row 12.
- Table sorting, filtering, selection semantics, and non-modal behavior outside these four transitions.

### Verification Checklist
1. Open `Cmd+K`, press `ArrowDown` twice, type `"foo"` → `document.activeElement` remains the `<input role="combobox">`, `aria-activedescendant` matches a live `[aria-selected="true"]` option, and typing filters immediately.
2. Open `'Add tag'`, type `"x"`, press `Backspace` once → input becomes `""` and stays on `'Add tag'`. Hold `Backspace` → still on `'Add tag'`. Release and press `Backspace` again → palette stays open, returns to root with root labels and valid `aria-activedescendant`. Empty `Backspace` on root does not close the palette.
3. Focus row 12, press `Cmd+K`, run `Enter` on `'Inspect run'` → focus lands and stays inside the drawer after any exit animation/timer (not row 12); `Tab` stays inside the drawer; pressing `Esc` sets `document.activeElement` to live row 12 (not `document.body`).
4. Repeat step 3 and delete row 12 while the drawer is open, then close the drawer:
   - Middle row (12 of 20): focus lands on former row 13 (slot 12), `tabindex="0"` updated, `document.activeElement !== document.body`.
   - Last row (12 of 12): focus lands on row 11.
   - Only row (1 of 1): focus lands on the table empty-state container (`tabindex="-1"`).
