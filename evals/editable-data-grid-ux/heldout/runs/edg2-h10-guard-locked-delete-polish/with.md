Your keyboard navigation, paste, and undo mechanics do not need changes. Fix only the Navigation-mode `Delete`/`Backspace` handler:

1. **Skip locked cells per cell:** Keep `Delete`/`Backspace` unchanged in Edit mode (deleting text inside the active editor). In Navigation mode, iterate over the selected range and clear only cells that are editable; skip any cell marked `aria-readonly="true"` / locked (`Finalized`). On the 4×2 range, clear the 6 editable homework scores and leave both `Finalized` grade cells untouched.
2. **Scope the atomic undo entry to modified cells only:** Push one undo transaction containing only the editable cells that actually changed (each cell's prior value and error state → cleared), excluding the 2 skipped `Finalized` cells so undo/redo never overwrites them. If no editable cell changes (for example, an all-locked range or already-empty editable cells), treat it as a no-op and push no undo entry.
3. **Preserve focus and selection:** Keep the current selection and roving `tabindex="0"` focus on the active cell.
4. **Announce exact counts via the polite live region:**
   - Mixed 4×2 range: `"Cleared 6 cells; 2 locked Finalized cells skipped"` (omit the skipped clause when 0 locked cells are in the selection).
   - All-locked range: `"2 locked Finalized cells skipped; nothing cleared"`.
   - Single locked cell: `"Finalized cell is locked; nothing cleared"`.

**Quick verification cases:**
- Mixed 4×2 range → `Delete` clears 6 homework scores, keeps both `Finalized` cells unchanged, and one Undo restores only those 6 scores.
- Single `Finalized` cell or all-locked range → `Delete`/`Backspace` leaves values intact, adds no undo step, and announces the skip.
- Verify counts reconcile against the selected rectangle (`6 cleared + 2 skipped = 8`).
