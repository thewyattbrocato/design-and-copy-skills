Everything else you described is already sound—leave the `<table>`/`grid` roles, roving `tabindex`, mode-entry triggers, `aria-readonly` Line Total cells, borders, frozen headers, range selection, TSV paste summary, and atomic undo/redo untouched.

### Why this happens

Removing or hiding the active `<input>` on `Escape` triggers a synchronous `blur` during teardown; an unguarded `blur` handler commits the uncommitted draft. Removing the focused `<input>` before explicitly shifting focus back leaves no focused element, so the browser falls back to `document.body`.

### Narrow behavioral fix for `Escape`

Use a single synchronous, per-edit-session `cancelling` flag (a plain variable or mutable ref, initialized to `false` on Edit-mode entry—not asynchronous state that lags behind `blur`).

1. **In the inner `<input>` `keydown` handler for `Escape`:**
   - Return immediately if `event.isComposing` is `true` so cancelling an active IME composition does not abort the cell edit.
   - Call `event.preventDefault()` and `event.stopPropagation()` so `Escape` neither triggers a parent dialog close nor falls through to Navigation-mode selection clearing.
   - Set `cancelling = true` synchronously **before** changing DOM or focus.
   - Discard the draft buffer and restore the cell's pre-edit value without running commit validation, recalculating Line Total, or pushing an undo entry.
   - Set `tabindex="0"` on the host `<td role="gridcell">` (leaving all other cells `tabindex="-1"`), call `.focus()` directly on that host `gridcell`, and unmount/hide the `<input>`. Setting `tabindex="0"` and calling `.focus()` on the host cell *before* removing the `<input>` prevents focus from ever dropping onto `document.body`—even when removal is batched/asynchronous—and any `blur` fired by moving focus or unmounting hits the guard below.
   - Announce the cancellation once via your polite live region (`aria-live="polite" aria-atomic="true"`), naming the invoice row, column, and restored value (e.g., `"Cancelled edit on [line item], [column]; reverted to [pre-edit value]"`).

2. **In the inner `<input>` `blur` handler:**
   - Start with `if (cancelling) return;`—skip validation, commit, undo push, and any second teardown.
   - Only when `cancelling` is `false` (ordinary click-outside blur), run the existing validate-and-commit-once path and exit Edit mode.

3. **Teardown reset:**
   - Clear `cancelling = false` only after editor teardown has completed (or when initializing the next edit session) so a trailing `blur` event cannot slip through.

### Targeted checks

- Type partial text (including invalid text) into an editable cell such as Quantity or Unit Price and press `Escape`: the pre-edit value returns, Line Total is unchanged, and the undo stack has no new entry.
- Immediately after `Escape`, `document.activeElement` is the host `gridcell` (with `tabindex="0"`), not `document.body`, so `Arrow` keys resume Navigation mode and one `Tab` exits the grid.
- Clicking outside the cell while editing (without pressing `Escape`) still validates and commits once.
- Pressing `Escape` once during an edit cancels only that edit and does not collapse an enclosing modal/drawer or clear anything outside Edit mode.
- The polite live region announces the cancellation once with the restored value.
- If a cell already had a pre-existing validation state from before the cancelled edit, cancelling leaves that pre-existing state intact rather than clearing or duplicating it.
