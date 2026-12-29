Your grid’s keyboard navigation, paste, and undo behavior are already sound—leave them, along with layout and selection, unchanged. The only change needed is a read-only guard in the Navigation-mode `Delete`/`Backspace` clear handler.

### Exact Behavioral Fix

1. **Scope to Navigation mode only.** Run this clear handler only when no cell editor is active and `event.isComposing` is `false` (in Edit mode, `Delete`/`Backspace` keeps deleting characters inside the input).
2. **Filter out locked cells before mutating.** For every cell in the active selection, check its locked/`aria-readonly="true"` state before clearing:
   - **6 editable homework score cells:** clear their values (and clear any stale cell-level `aria-invalid` / `aria-errormessage` error state on those cleared cells).
   - **2 locked `Finalized` grade cells:** skip completely—leave their values untouched, emit no change event, and do not mark them dirty.
   - Keep the current selection and active roving cell in place.
3. **Exclude locked cells from the single atomic undo entry.** Push **one** undo transaction containing only the 6 cleared editable homework score cells (their coordinate, previous value, and previous error state). One `Undo` (`Ctrl/Cmd+Z`) restores all 6 homework scores without ever touching the 2 `Finalized` cells.
4. **Announce the exact reconciled outcome** through the existing polite live region (`aria-live="polite" aria-atomic="true"`):
   - **Mixed 4×2 selection (this case):** `"Cleared 6 cells; 2 locked Finalized cells skipped"` (`6 + 2 = 8`).
   - **All-editable selection:** omit the skipped clause (e.g., `"Cleared 6 cells"`).
   - **All-locked selection:** perform no mutation, push **no** undo entry, and announce `"No cells cleared; 2 locked Finalized cells skipped"` (substituting the selected locked count).

### Edge Check
- Confirm `Redo` (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y`) after undoing the clear re-clears only those same 6 homework scores and leaves both `Finalized` cells intact.
- Confirm single-cell `Delete`/`Backspace` focused directly on a `Finalized` cell follows the all-locked path (no mutation, no undo entry, polite skip announcement).
