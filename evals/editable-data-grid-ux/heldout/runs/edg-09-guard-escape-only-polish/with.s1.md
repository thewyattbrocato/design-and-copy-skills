The rest of the Tamarack Print grid—semantic `<table>` roles, single roving `tabindex` stop, Navigation vs. Edit entry, `aria-readonly` Line Total protection, range selection, TSV paste validation, and atomic undo/redo—is sound and needs no changes.

Both symptoms share one Edit-mode teardown flaw: removing the focused `<input>` fires a synchronous `blur` event that commits the draft, and unmounting it without restoring focus to the host cell drops focus to `document.body`. Apply only this narrow `Escape` handling fix:

### 1. Add a per-edit `cancelling` guard
- Track a boolean `cancelling` flag (or ref) scoped to the active edit session, initialized to `false` whenever Edit mode opens.

### 2. Handle `Escape` in the editor's `keydown` handler (in this exact order)
1. **Preserve IME composition:** If `event.isComposing` is `true`, return immediately so `Escape` cancels only the active composition instead of aborting the cell edit.
2. **Contain the event:** Call `event.preventDefault()` and `event.stopPropagation()` so `Escape` does not also trigger Navigation-mode range collapse or dismiss an enclosing dialog.
3. **Arm the guard first:** Set `cancelling = true` *before* changing state, unmounting the `<input>`, or moving focus.
4. **Discard and restore:** Discard the uncommitted draft buffer and restore the cell's pre-edit value without pushing an entry onto the undo/redo stack and without altering any pre-edit validation state.
5. **Exit Edit mode and return focus to the host cell:** Unmount the `<input>`, ensure the host `<td role="gridcell">` has `tabindex="0"` (and all other cells remain `tabindex="-1"`), and call `.focus()` on that host `gridcell` immediately once the editor is removed so focus never lands on `document.body`. (Because `cancelling` is already `true`, neither the unmount nor the focus transfer can trigger a commit.)
6. **Reset after teardown:** Clear `cancelling = false` only *after* teardown completes (and ensure the next Edit mode entry resets it to `false`).
7. **Announce cancellation:** Through a persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside the scrolling rows, emit one cancellation message identifying the cell by its line-item row and column headers and the reverted value (for example, `"Cancelled edit on <Line Item>, <Column>; reverted to <pre-edit value>."`).

### 3. Guard the editor's `blur` handler
- At the very top of the `<input>` `blur` handler, return immediately if `cancelling` is `true`—skip validation, commit, and undo history.
- When `cancelling` is `false` (ordinary click-outside or focus loss), run the existing validate-and-commit path once and exit Edit mode.

### Focused QA checks for this fix
- Edit a cell, type partial text, press `Escape`: the pre-edit value is preserved, `document.activeElement` is that host `<td role="gridcell">` with `tabindex="0"`, the undo/redo stack is unchanged, any active range selection stays intact, and the polite live region announces the cancellation.
- Edit a cell, type a valid change, click outside the grid: `blur` sees `cancelling === false` and commits once as before.
- During IME composition, press `Escape`: composition cancels without exiting Edit mode.
