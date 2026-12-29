Everything else in the Tamarack Print invoice line-item grid is already sound—no redesign is needed. The `Escape` bug comes from a single blur-on-unmount race: removing the `<input>` fires `blur` unconditionally (which commits the half-typed draft), and nothing restores focus to the host `<td role="gridcell">`, so focus falls to `document.body`.

### Narrow fix for `Escape` and `blur`

1. **Track a synchronous per-edit cancel flag (`cancelling`).**
   Initialize `cancelling = false` when entering Edit mode using a synchronous mutable flag or ref (not batched/async UI state) so the `blur` listener sees `true` immediately during teardown.

2. **Handle `Escape` in the editor's `keydown` handler:**
   - Return early if `event.isComposing` is `true` so cancelling an IME composition does not exit Edit mode.
   - Call `event.preventDefault()` and `event.stopPropagation()` so the keystroke neither closes an enclosing dialog/panel nor bubbles into the grid's Navigation-mode `Escape` handler (which collapses range selection).
   - Set `cancelling = true`.
   - Discard the draft buffer and restore the cell's pre-edit value without mutating the row model, recalculating the `Line Total` cell, or pushing an undo entry.
   - Exit Edit mode (unmount/hide the `<input>`), restore `tabindex="0"` exclusively on the host `<td role="gridcell">`, and synchronously call `.focus()` on that `<td>`. If your UI framework unmounts asynchronously, restore `tabindex="0"` and call `.focus()` on the host `<td>` right before triggering the unmount so the `<input>` loses focus while `cancelling` is `true` and is no longer `document.activeElement` when removed.
   - Announce the cancellation through your existing single polite live region (`aria-live="polite" aria-atomic="true"`), naming the row and column header and the reverted value—for example: `"Edit cancelled on <row label>, <column label>; reverted to <previous value>"`.

3. **Guard the editor's `blur` handler:**
   - Check `if (cancelling) return;` as the very first line, before validation, commit, undo recording, or exiting Edit mode.
   - Reset `cancelling = false` only after teardown completes (or start the next Edit session with a fresh `false` flag).
   - When `cancelling` is `false` (ordinary click-outside blur), validate and commit once, then exit Edit mode as before.

### Narrow QA checks for this fix

- Pressing `Escape` mid-edit (with either valid or invalid text) leaves the pre-edit value unchanged, does not recalculate `Line Total`, does not add an undo entry, and leaves `document.activeElement` on the host `<td role="gridcell">` with `tabindex="0"`—never `document.body`.
- Pressing `Arrow` keys immediately after `Escape` navigates to adjacent cells, and pressing `Tab` exits the grid cleanly in one stop.
- Pressing `Escape` a second time (now in Navigation mode) still collapses any multi-cell range selection as expected.
- Clicking outside the active `<input>` without pressing `Escape` still commits the edit once.
- Pressing `Escape` during active IME composition cancels composition without closing the cell editor.
- The polite live region announces the cancellation once with the restored value.
