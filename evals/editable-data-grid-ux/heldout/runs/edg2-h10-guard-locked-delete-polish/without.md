### Exact Minimal Behavioral Fix

Apply a single lock-filter step inside the existing range-clear handler shared by **`Delete`** and **`Backspace`** (in range-selection mode—leave in-cell text editing unchanged). Keep keyboard navigation, paste, and undo architecture as-is.

1. **Filter before mutating (partial clear, do not block the whole range)**
   - Partition the selected cells using the grid's existing read-only/`Finalized` predicate (the same single source of truth used to disable editing).
   - Clear **only editable cells** in the range. Leave all `Finalized` cells completely untouched (value, metadata, lock flag, and dirty state).
   - For your 4×2 example: clear the **6** editable homework cells; keep the **2** `Finalized` cells unchanged.
   - Do **not** reject the entire `Delete` action just because locked cells are inside the selection.

2. **Exact `Delete` and `Backspace` parity**
   - Route both `Delete` and `Backspace` to the same filtered range-clear path when no cell editor is open (retaining existing `preventDefault()`).
   - **Important edge case:** If the **active/anchor cell** is one of the locked `Finalized` cells, `Backspace` must **not** enter edit mode or clear it—it still clears the 6 editable cells and skips the 2 locked ones.

3. **Zero-change / all-locked selection = strict no-op**
   - Collect `cellsToClear` = selected cells that are **editable AND non-empty** (actually changing).
   - If `cellsToClear.length === 0` (e.g., all selected cells are `Finalized`, or all editable cells are already empty while locked cells remain):
     - Perform no state write.
     - Push **no** undo entry.
     - Emit no dirty/save/persistence event.

4. **Single scoped undo entry (reusing existing undo)**
   - Push **one** undo transaction containing **only `cellsToClear`** (never the locked cells and never unchanged empty cells).
   - Undoing restores only those modified editable cells; the 2 `Finalized` cells remain untouched (even if unlocked later).
   - Drive UI state update, undo record, dirty flag, and any save payload from that same `cellsToClear` list so locked cells are never emitted as cleared.

5. **Preserve selection and give minimal non-blocking feedback**
   - Keep the full 4×2 selection and active cell/focus unchanged after clearing (do not shrink the selection or move focus).
   - If at least one locked cell was skipped, optionally show a brief non-blocking status message/toast/`aria-live` notice rather than a modal dialog:
     - Mixed clear: `"Cleared 6 cells; skipped 2 Finalized cells."`
     - All locked: `"No cells cleared; selected cells are Finalized."`

*(Note: If clears sync to a backend, keep an independent server-side guard rejecting clears on `Finalized` cells so client filtering isn't the sole boundary.)*

---

### Minimal Patch Shape

```ts
function handleRangeClearKey(): void {
  if (isEditingCell) return; // keep normal in-cell Delete/Backspace

  const selected = getSelectedCells();
  const locked = selected.filter(isFinalizedOrLocked);
  const cellsToClear = selected.filter(
    (cell) => !isFinalizedOrLocked(cell) && !isEmpty(cell)
  );

  if (cellsToClear.length === 0) {
    if (locked.length > 0) {
      announce?.("No cells cleared; selected cells are Finalized.");
    }
    return; // strict no-op: no mutation, no undo entry, no dirty/save event
  }

  applyClearTransaction(cellsToClear); // single undo entry + mutation + save payload

  if (locked.length > 0) {
    announce?.(
      `Cleared ${cellsToClear.length} cells; skipped ${locked.length} Finalized cells.`
    );
  }
  // selection and active cell remain unchanged
}
```

---

### Acceptance Checks

- **4×2 mixed range + `Delete`:** 6 editable cells cleared; 2 `Finalized` cells unchanged; selection stays 4×2; one `Undo` restores only the 6 cleared cells.
- **4×2 mixed range + `Backspace` (with active cell on a `Finalized` cell):** Same result; does not open the editor on the locked cell.
- **All-`Finalized` selection + `Delete`/`Backspace`:** No state change, no undo entry pushed, no save/dirty event fired.
- **Mixed range where the 6 editable cells are already empty:** Same strict no-op (no undo entry, 2 `Finalized` cells untouched).
- **All-editable selection + `Delete`/`Backspace`:** Identical to existing behavior.
