Your existing keyboard navigation, paste, selection, and undo behavior are already sound—only the Navigation-mode `Delete`/`Backspace` range-clear handler needs this targeted fix.

### Minimal behavioral fix

1. **Apply the lock guard before clearing (both keys, Navigation mode only)**
   - Handle `Delete` and `Backspace` identically in Navigation mode (leave Edit mode untouched so they delete text inside the active editor, and ignore `event.isComposing`).
   - Filter the selected cells using the same lock check that already protects edit and paste (model lock flag / `aria-readonly="true"`).
   - Never clear, mutate, or re-evaluate locked `Finalized` grade cells—clear only the editable homework score cells.

2. **Expected result on the 4×2 mixed range**
   - Clear the 6 editable homework score cells (and clear any `aria-invalid` error state on those cleared cells).
   - Leave the 2 locked `Finalized` grade cells completely unchanged.
   - Keep the current 4×2 selection and active roving cell focus intact after the clear.

3. **Record a single atomic undo entry for touched cells only**
   - Push **1** undo transaction containing only the 6 modified homework score cells (`coord`, `oldValue`, `oldErrorState`, `newValue`, `newErrorState`).
   - Exclude the 2 skipped `Finalized` cells from the transaction so `Undo`/`Redo` never writes to or clobbers locked values.
   - If a selection contains no writable cells that change (for example, only locked `Finalized` cells, or only locked cells plus already-empty editable cells), perform a no-op and push **no** undo entry.

4. **Announce the partial clear politely**
   - Send one announcement to the existing `aria-live="polite"` region reporting the exact counts:
     - On the 4×2 mixed range: `"Cleared 6 cells; 2 locked cells skipped"` (use singular `"1 locked cell skipped"` when applicable, and omit the locked clause when `0` cells are skipped).
     - On an all-locked selection: `"No cells cleared; 2 locked cells skipped"` (matching the actual locked count).
