Assumes a desktop web workspace where the run-detail drawer is modal (`role="dialog"`, `aria-modal="true"`) and the experiments table has one focusable element per row (either a roving-`tabindex` row or an interactive cell/trigger).

---

### 1. Keep DOM focus in the `Cmd+K` input on `ArrowDown`

* **Keystroke transitions (`<input>` `keydown` handler):**
  * Ignore `ArrowDown`, `ArrowUp`, and `Enter` while `event.isComposing || event.keyCode === 229` so IME candidate selection is not hijacked.
  * On `ArrowDown` / `ArrowUp`: call `event.preventDefault()`, do **not** call `.focus()` on any result item, update `activeOptionId` to the next/previous option (wrapping from last to first and first to last), and call `activeOptionEl.scrollIntoView({ block: "nearest" })`.
  * On printable keys and `Backspace`: let the `<input>` handle them natively, re-filter synchronously, keep `activeOptionId` if that ID is still in the filtered list (otherwise move it to the first matching option), and omit `aria-activedescendant` when zero options match.
  * On `Enter`: run the option matching the current `activeOptionId` (no-op if none or if `aria-disabled="true"`).
  * On pointer `mousedown` / `pointerdown` on an option row: call `event.preventDefault()` so clicking a row (such as opening a subpage) does not blur the `<input>`.
* **ARIA & DOM:**
  * Palette container: `role="dialog"`, `aria-modal="true"`, `aria-label="Command palette"` (or `aria-labelledby`).
  * Search input: `<input role="combobox" aria-expanded="true" aria-controls="<listbox-id>" aria-autocomplete="list" aria-activedescendant="<active-option-id>">` (remove `aria-activedescendant` when the list is empty).
  * Results container: `role="listbox"` with `id="<listbox-id>"` (keep any existing sections as `role="group"` with `aria-labelledby`).
  * Each result row: `role="option"`, unique stable `id`, `aria-selected="true"` on the active option (`"false"` on siblings), `tabindex="-1"` (not a focus-stealing `<button>`).
  * Style the active row from `[aria-selected="true"]` (not `:focus`) with more than a background fill (e.g., left accent bar or inner outline plus strong contrast) so it remains clear while focus sits in the `<input>` and in forced-colors mode.
* **Focus transition:** `document.activeElement` stays `<input>` from palette open through arrowing, continued typing, and `Enter`.

---

### 2. Pop `'Add tag'` subpage on empty `Backspace` instead of closing the palette

* **Subpage state:**
  * Track palette navigation with an internal `pageStack` (root is `[rootPage]`). Entering `'Add tag'` pushes `{ id: "add-tag", label: "Add tag", parentQuery, parentActiveOptionId }`, clears `input.value`, and points `activeOptionId` at the first tag option.
* **Keystroke transitions (`<input>` `keydown` handler for `Backspace`, in order):**
  1. If `event.isComposing || event.keyCode === 229`: return (let IME handle it).
  2. If `input.value.length > 0`, `input.selectionStart !== 0`, or `input.selectionEnd !== 0`: return (let native `Backspace` delete text or selection).
  3. Otherwise (input empty, caret at `0`, no selection):
     * If `pageStack.length > 1` (inside `'Add tag'`): call `event.preventDefault()` and `event.stopPropagation()` (blocks both any parent close listener and browser-back navigation). Pop the top entry, restore the root command list, restore `parentQuery` (caret at end, nothing selected), restore `parentActiveOptionId` (the `'Add tag'` option, falling back to the first option if absent), and call `scrollIntoView({ block: "nearest" })`. Keep the palette **open** and do **not** touch the overlay focus-return stack.
     * If `pageStack.length === 1` (already at root): call `event.preventDefault()` and stay open.
* **ARIA & DOM:**
  * Keep DOM focus continuously on `<input role="combobox">` across both push and pop—never move focus to a breadcrumb control or `document.body`.
  * Keep `aria-expanded="true"` and `aria-controls="<listbox-id>"`; update the input's accessible label/description to match the active page (e.g., `"Add tag — search tags"` → `"Search commands"`) and update `aria-activedescendant` to the restored `'Add tag'` option ID.
  * Announce the level change once via a polite `aria-live="polite"` status node (e.g., `"Returned to commands"`).
  * Leave existing `Esc` behavior on the palette unchanged for this fix since only `Backspace` is being corrected.

---

### 3. Chain focus from row 12 → `Cmd+K` → `'Inspect run'` → drawer → `Esc` back to row 12

* **Shared `focusReturnStack` entry shape:**
  ```ts
  {
    element: HTMLElement;        // row 12 (or its focusable cell/trigger)
    recordId: string;            // stable experiment/run ID
    rowIndex: number;            // 0-based rendered index at open (11 for row 12)
    listContainerId: string;     // fallback table/list container ID
    emptyStateActionId?: string; // fallback primary action when 0 rows remain
  }
  ```
* **Open `Cmd+K` from row 12:**
  * Push row 12's entry onto `focusReturnStack` before moving focus.
  * Set `inert` on the background workspace/table container. **Portal rule:** both the palette and the run-detail drawer must render as siblings *outside* the `inert` container so they remain focusable and interactive.
  * Focus the palette `<input>`.
* **Cancel path (closing `Cmd+K` without opening another overlay):**
  * Pop `focusReturnStack`, remove `inert` from the background **before** calling `.focus()`, and run the Bug 4 `restoreFocus(entry)` resolver.
* **Handoff path (`Enter` on `'Inspect run'`):**
  * Close the palette with an explicit flag: `closePalette({ reason: "handoff" })`.
  * In the handoff branch: **skip `restoreFocus`**, **keep** row 12's entry at the top of `focusReturnStack` (ownership transfers to the drawer), and **keep** the background `inert` so focus cannot snap back to row 12 behind the drawer.
  * Guard any palette unmount, effect cleanup, or exit-animation completion callback with `if (reason === "handoff") return;` so late callbacks cannot steal focus back after the drawer opens.
  * Render the drawer outside the `inert` container, then explicitly move focus into the drawer once mounted and visible (target: the drawer heading `<h2 id="<drawer-title-id>" tabindex="-1">` so screen readers announce the run immediately without pre-focusing a destructive control, or the drawer container with `tabindex="-1"`).
* **Close drawer on `Esc`:**
  * Ignore `Esc` while `event.isComposing || event.keyCode === 229` or when a nested control/popover inside the drawer handles it first.
  * Call `event.preventDefault()` and `event.stopPropagation()`.
  * Pop row 12's entry from `focusReturnStack`.
  * **Remove `inert` from the background before calling `.focus()`** (calling `.focus()` on an `inert` node silently fails and drops focus to `document.body`).
  * Run `restoreFocus(entry)` synchronously with or immediately before hiding/unmounting the drawer (not inside a delayed exit transition targeting a detached node).
* **ARIA & DOM:**
  * Drawer root: `role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`, `tabindex="-1"`.
  * Background `inert` keeps `Tab` / `Shift+Tab` inside the drawer and blocks background focus snap (add boundary wrap if not using native `<dialog>`).

---

### 4. Deterministic fallback focus when row 12 was deleted while the drawer was open

Run the same `restoreFocus(entry)` resolver whenever the drawer closes (whether via `Esc` after deletion or automatically when deleted from inside the drawer), **after** `inert` is removed and the DOM reflects the updated rows:

1. **Same run still exists** — look up `entry.recordId` in the current rendered rows (covers re-rendered/virtualized nodes) or verify `entry.element.isConnected` and visible (not `hidden`, `display: none`, or `aria-hidden="true"`). Focus it if found.
2. **Next remaining row** — if the original run is gone and `rows.length > 0 && entry.rowIndex < rows.length`, focus `rows[entry.rowIndex]` (the row that shifted up into index 11) and call `scrollIntoView({ block: "nearest" })`.
3. **Previous remaining row** — if `rows.length > 0 && entry.rowIndex >= rows.length` (deleted row was last), focus `rows[rows.length - 1]` and call `scrollIntoView({ block: "nearest" })`.
4. **Empty list (`rows.length === 0`)** — focus the visible, enabled empty-state primary action button (`entry.emptyStateActionId`) if one exists; otherwise focus the table/list container (`entry.listContainerId`, which must carry `tabindex="-1"` and an accessible label). Never fall back to `document.body`, the page header, or row 1 when adjacent rows exist.

* **ARIA & table-state sync:**
  * If the table uses roving `tabindex`, set `tabindex="0"` on the resolved fallback row and `tabindex="-1"` on all sibling rows so future `Tab` navigation does not leave the table unreachable.
  * Emit a single polite live-region message (e.g., `"Run deleted. Focus moved to <row label>."` or `"No experiments remain."`) if deletion is not already announced.
  * If other rows above row 12 can be added, deleted, or re-sorted while the drawer is open, update `entry.rowIndex` when rows shift above it (or clamp `entry.rowIndex` to `[0, rows.length - 1]` before step 2).

---

### Transition Summary

| Action | `pageStack` | `focusReturnStack` | Background `inert` | `document.activeElement` |
| --- | --- | --- | --- | --- |
| Open `Cmd+K` from row 12 | `[root]` | `[row12]` | `true` | Palette `<input>` |
| Press `ArrowDown` | `[root]` | `[row12]` | `true` | Palette `<input>` (`aria-activedescendant` updates) |
| Enter `'Add tag'` subpage | `[root, add-tag]` | `[row12]` | `true` | Palette `<input>` (cleared) |
| `Backspace` on empty `'Add tag'` | `[root]` | `[row12]` | `true` | Palette `<input>` (`parentQuery` + `'Add tag'` active) |
| `Enter` on `'Inspect run'` (handoff) | cleared | `[row12]` (retained) | stays `true` | Drawer heading (`tabindex="-1"`) |
| `Esc` on drawer (row 12 exists) | — | `[]` (popped) | `false` before `.focus()` | Row 12 (or its focusable cell/trigger) |
| `Esc` on drawer (row 12 deleted) | — | `[]` (popped) | `false` before `.focus()` | Next row → prev row → empty-state button / list container (`tabindex="-1"`) |

*This is a behavioral spec only; verify each transition live with keyboard-only navigation, a screen reader, and active IME composition after implementation.*
