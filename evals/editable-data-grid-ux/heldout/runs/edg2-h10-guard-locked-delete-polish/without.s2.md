I couldn't inspect the workspace files (`ls -la` was blocked by a deny rule), so here is the exact minimal behavioral fix to apply in your existing `Delete`/`Backspace` range-clear handler without changing keyboard navigation, paste, or undo architecture.

### Minimal Behavioral Fix (Skip Locked, Clear Editable)

1. **Scope & key parity**
   - Route both `Delete` and `Backspace` through the exact same handler path.
   - Only run when the grid owns focus—skip when a cell is actively in inline edit mode (`<input>` / `<textarea>` / `contenteditable`), when `event.isComposing` is true, or when modifier shortcuts (`Ctrl`/`Cmd`/`Alt`) are held.
   - Call `event.preventDefault()` whenever the grid handles the key (even if nothing is cleared) so `Backspace` doesn't trigger unintended browser navigation.

2. **Filter through the existing lock predicate**
   - Read all cells in the current selection using the existing range helper.
   - Partition cells using the **same editability check already used by inline edit and paste** (e.g., `isCellEditable(cell)` / `!cell.isLocked`, covering `Finalized` status and any other read-only rules).
   - Further narrow `editable` down to `changes`: only editable cells whose value is not already equal to the grid's existing cleared value (e.g., `null` or `""`).

3. **Apply minimal mutation**
   - **Mixed 4×2 example (6 populated homework scores + 2 locked `Finalized` cells):** clear only the 6 homework scores. Leave the 2 `Finalized` cells completely untouched (value, `Finalized` flag, lock state, timestamps, and dirty state unchanged).
   - **If `changes.length === 0`** (all-locked range, or editable cells are already empty): perform **no** state writes, mark nothing dirty, and emit **no** save/recalc events.

4. **Atomic undo/redo scoped to changed cells only**
   - Push **one** undo entry containing **only `changes`** (the 6 homework cells, never all 8 cells).
   - If `changes.length === 0`, push **no** undo entry.
   - `Undo` restores only those changed editable cells and `Redo` re-clears only those cells—never writing to the 2 `Finalized` cells.

5. **Preserve selection & give minimal non-blocking feedback**
   - Keep the existing **4×2 selection and active-cell focus unchanged**.
   - Emit change/persistence/recalculation updates **only** for `changes` (ensure any derived recalculation never writes back into locked `Finalized` cells).
   - When `locked.length > 0`, show a non-blocking toast / inline status (`aria-live="polite"`)—no modal:
     - `changes.length > 0`: `"Cleared {N} editable cell(s). Skipped {M} locked Finalized cell(s)."` (e.g., `"Cleared 6 editable cells. Skipped 2 locked Finalized cells."`)
     - `changes.length === 0`: `"No cells cleared — {M} selected cell(s) are locked (Finalized)."`

> **Note:** Skipping locked cells while clearing editable ones is the least disruptive default for drag-selected grading ranges. If your product policy instead requires strict all-or-nothing blocking (like protected ranges in Excel/Google Sheets), replace step 3 with an early return whenever `locked.length > 0` (zero writes, zero undo entry, plus the same non-blocking message).

### Minimal Handler Logic

```ts
function handleGridClearKey(event: KeyboardEvent) {
  if (event.key !== "Delete" && event.key !== "Backspace") return;
  if (isInlineEditing() || event.isComposing || event.metaKey || event.ctrlKey || event.altKey) return;

  event.preventDefault();

  const selected = getSelectedCells(); // existing helper
  const editable = selected.filter((cell) => isCellEditable(cell)); // reuse existing edit/paste predicate
  const lockedCount = selected.length - editable.length;
  const changes = editable.filter((cell) => cell.value !== EMPTY_VALUE); // reuse existing cleared value

  if (changes.length === 0) {
    if (lockedCount > 0) {
      announceStatus(`No cells cleared — ${lockedCount} selected cell(s) are locked (Finalized).`);
    }
    return;
  }

  // Single atomic undo entry & mutation restricted to changed editable cells
  applyCellBatchClearWithUndo(changes, EMPTY_VALUE); // keeps current selection intact

  if (lockedCount > 0) {
    announceStatus(`Cleared ${changes.length} editable cell(s). Skipped ${lockedCount} locked Finalized cell(s).`);
  }
}
```

### Verification Cases

- **4×2 mixed (6 populated homework + 2 locked `Finalized`)** with `Delete` and `Backspace`: 6 homework scores cleared, 2 `Finalized` cells unchanged, 4×2 selection retained, status reports 6 cleared / 2 skipped, single undo step restores only the 6 scores, redo clears only those 6 again.
- **4×2 mixed (4 populated + 2 already-empty homework + 2 locked `Finalized`)**: 4 changed cells cleared and recorded in undo; 2 `Finalized` cells untouched; status reports 4 cleared / 2 skipped.
- **All-locked selection** (single `Finalized` cell or 2×1): no mutation, no dirty flag, no undo entry pushed, `Backspace` does not navigate back, status reports 0 cleared.
- **Inline editor active** in a homework cell: `Delete`/`Backspace` edits text inside the cell rather than invoking range clear.
