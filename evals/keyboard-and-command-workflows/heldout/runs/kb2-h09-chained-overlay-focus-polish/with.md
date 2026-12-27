*Assumption:* Northgate Research is a repeat-use desktop web app (`Cmd+K` on macOS; `Ctrl+K` on Windows/Linux) where the experiments table uses roving `tabindex` and both the command palette and run-detail drawer act as modal overlays.

### State & transition overview

| Trigger / Bug | Starting focus | Action | Ending DOM focus | Stack / ARIA change |
| --- | --- | --- | --- | --- |
| 1. `Down` in palette | Palette `<input>` | `ArrowDown` (not composing) | Palette `<input>` (unchanged) | `aria-activedescendant` → next option ID; `aria-selected="true"` moves |
| 2. `Backspace` in `'Add tag'` | Subpage `<input>` (empty) | `Backspace` (not composing) | Root palette `<input>` | Pop subpage stack only; palette stays open; `returnStack` unchanged |
| 3. `Enter` on `'Inspect run'` | Palette `<input>` (from row 12) | Palette closes with `handoff` flag | Drawer heading/container (`tabindex="-1"`) or primary control | `returnStack` keeps `{ element, recordId, rowIndex: 11 }`; background stays `inert` |
| 3. `Esc` in drawer (row 12 exists) | Inside run-detail drawer | Drawer closes; remove `inert` first | Row 12 (live node) | Pop `returnStack`; roving `tabindex="0"` on row 12 |
| 4. `Esc` in drawer (row 12 deleted) | Inside run-detail drawer | Drawer closes; remove `inert` first | Row at index `11`, else `len - 1`, else table container / empty-state action | Pop `returnStack`; roving `tabindex="0"` on fallback row |

---

### 1. `Down` arrow inside `Cmd+K` palette

- **ARIA structure:**
  - Palette shell: `role="dialog"`, `aria-modal="true"`, accessible name (`aria-label` or `aria-labelledby`).
  - Search `<input>`: `role="combobox"`, `aria-expanded="true"`, `aria-controls="<listbox-id>"`, `aria-autocomplete="list"`, `aria-activedescendant="<active-option-id>"` (remove/clear `aria-activedescendant` when zero selectable options exist).
  - Results container: `role="listbox"`, `id="<listbox-id>"`. Preserve existing groups using `role="group"` + `aria-labelledby`.
  - Result rows: `role="option"` with stable unique `id` values (keyed by item ID, not array index), `aria-selected="true"` on the active option and `"false"` on siblings. Keep options out of DOM focus (`tabindex="-1"` if rendered as buttons, or non-focusable rows) and call `event.preventDefault()` on `mousedown` so clicks do not pull focus off `<input>` before executing. Keep unavailable options marked `aria-disabled="true"`.
- **Keystroke & focus transitions:**
  - **`ArrowDown` (and `ArrowUp`):**
    1. If `event.isComposing || event.keyCode === 229`, ignore.
    2. Call `event.preventDefault()` so the text caret does not move inside `<input>`.
    3. Do **not** call `.focus()` on any option; `document.activeElement` stays the `<input>`.
    4. Move the active option ID to the first/next enabled option (or last/previous on `ArrowUp`), update `aria-activedescendant` on `<input>` and `aria-selected` on the old and new options, and call `activeOptionEl.scrollIntoView({ block: "nearest" })`.
  - **Typing characters after `ArrowDown`:** Goes directly into the still-focused `<input>` and refilters immediately. Keep the active highlight keyed by item ID if it remains in the filtered list; otherwise highlight the first enabled match (or clear `aria-activedescendant` on no matches).
  - **`Enter` (when not composing):** Activate the option referenced by `aria-activedescendant` (ignore if `aria-disabled="true"`).
  - **Visual cue tied to the ARIA change:** Because DOM `:focus` no longer lands on the option, drive the highlight style from `[aria-selected="true"]` with a non-color cue (e.g., left accent bar or inner border) rather than `:focus`.

### 2. `Backspace` on empty input in nested `'Add tag'` subpage

- **State & ARIA structure:**
  - Track palette navigation with a separate subpage stack (e.g., `[{ level: "root" }, { level: "add-tag", parentActiveId }]`), independent of the overlay focus-return stack.
  - Keep the palette dialog mounted (`role="dialog"`, `aria-modal="true"`) and DOM focus inside the combobox `<input>`.
  - Sync the input's accessible label/breadcrumb (`Add tag` vs. root), `aria-controls`, and `aria-activedescendant` to the active level's rendered listbox so no ID dangles during transition.
- **Keystroke & focus transitions:**
  - **`Backspace` inside `<input>`:**
    1. **IME guard:** If `event.isComposing || event.keyCode === 229`, return without intercepting.
    2. **Text-editing guard:** If `input.value !== ""` or `input.selectionStart !== 0 || input.selectionEnd !== 0`, allow native deletion; do not pop or close.
    3. **Empty input inside `'Add tag'` (subpage stack depth > 1):** Call `event.preventDefault()` and `event.stopPropagation()` (blocks outer close handlers and browser history back). Pop `'Add tag'` from the subpage stack—do **not** close the palette and do **not** pop the overlay `returnStack`. Return to the root command list (restore the saved parent query and reset `aria-activedescendant` to `parentActiveId` for `'Add tag'` if present, else the first enabled option), keeping DOM focus inside `<input>`.
    4. **Empty input at root (subpage stack depth === 1):** Do not close the palette (`Backspace` at root is a no-op; prevent navigation only if an outer handler listens for it).
  - **Consistent `Esc` rule inside the palette:** Use stepwise `Esc`—if the input has text, clear it; else if inside `'Add tag'`, pop back to root (same state/focus transition as empty `Backspace`); only close the palette when at root with an empty input.

### 3. Row 12 → `Cmd+K` → `'Inspect run'` → drawer `Esc`

- **Focus-return stack:**
  - Maintain one explicit `returnStack` shared across overlays. Each entry stores `{ element, recordId, rowIndex }`, where `recordId` is the run's stable ID and `rowIndex` is its 0-based visible index at open (`11` for row 12). Never push the palette's `<input>` onto the drawer's return target.
- **Step-by-step ARIA & focus transitions:**
  1. **Open `Cmd+K` from row 12:** Push `{ element: row12El, recordId, rowIndex: 11 }` onto `returnStack`. Mark everything outside the palette `inert`, render the palette (`role="dialog"`, `aria-modal="true"`), and move DOM focus to `<input>`.
     - *Cancel path (`Esc` at root with empty input):* Pop `returnStack`, remove `inert`, and focus row 12.
  2. **`Enter` on `'Inspect run'` (handoff path):**
     - Set an explicit handoff flag (`closeReason = "handoff"` / `skipRestoreFocus = true`) **before** unmounting or closing the palette.
     - Close the palette **without** popping `returnStack`, **without** removing background `inert` prematurely (or immediately handing `inert` scope to the drawer), and **without** calling `restoreFocus()`—also cancel any focus-trap deactivation or deferred (`requestAnimationFrame`/timeout) restore inside the palette so nothing snaps focus back to row 12.
     - Open the run-detail drawer (`role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`). Keep everything outside the drawer `inert` and trap `Tab`/`Shift+Tab` inside the drawer.
     - Move DOM focus intentionally into the drawer once mounted and visible (its heading with `tabindex="-1"`, the drawer container with `tabindex="-1"`, or its primary meaningful control).
  3. **`Esc` to close the run-detail drawer:**
     - Call `event.preventDefault()` (and `event.stopPropagation()` if needed).
     - Close the drawer and wait until any exit transition stops hiding the return target.
     - **Remove `inert` from the background container before calling `.focus()`** (calling `.focus()` while `inert` is still applied fails silently and drops focus onto `document.body`).
     - Pop `{ element, recordId, rowIndex }` from `returnStack`.
     - Resolve the live row (check `recordId` first in case the table re-rendered/virtualized the node; otherwise check `element.isConnected` and visible), set roving `tabindex="0"` on it (`tabindex="-1"` on siblings), call `target.scrollIntoView({ block: "nearest" })`, and call `target.focus()`.

### 4. Closing the drawer after row 12 was deleted

- Run this exact fallback sequence on drawer close **after** removing `inert` from the background container and **before** calling `.focus()`, using the popped `{ element, recordId, rowIndex }` (here `rowIndex = 11`) and the current list of visible rows `rows`:
  1. **Original row still present:** If a row matching `recordId` exists in `rows` (or `element.isConnected` and visible), focus it.
  2. **Next remaining row:** Else if `rows.length > 0` and `rowIndex < rows.length`, focus `rows[rowIndex]` (the row that shifted up into row 12's slot).
  3. **Previous remaining row:** Else if `rows.length > 0` (deleted row was the last visible row), focus `rows[rows.length - 1]`.
  4. **Empty table:** Else (`rows.length === 0`), focus the table/list container (`tabindex="-1"`) or the existing empty-state primary action button.
- **Post-condition invariants:**
  - When focusing a fallback row (steps 1–3), set `tabindex="0"` on the chosen row (`tabindex="-1"` on all other rows) and call `scrollIntoView({ block: "nearest" })` before `.focus()`.
  - Never call `.focus()` on a detached, hidden, or `inert` node, and never allow `document.activeElement` to fall back to `document.body` or the top of the page.

---

*Not verified live:* No Northgate Research source files were inspected, so exact attribute/handler wiring depends on your palette and drawer library (e.g., suppressing its built-in return-focus prop on handoff). Verify all four paths with a live keyboard, screen-reader, and IME/non-US-layout pass after implementing.
