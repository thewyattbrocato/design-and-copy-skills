### Exact Minimal Behavioral Fix (`Delete` / `Backspace` on Mixed Ranges)

Apply a **per-cell writability filter** inside the existing selection-clear handler (shared by both `Delete` and `Backspace`), leaving keyboard navigation, paste, selection, and undo architecture untouched.

#### 1. Selection-Clear Rules
- **Guard only in grid/range mode:** If a cell is actively in inline text-edit mode, leave `Delete`/`Backspace` unchanged.
- **Partial clear (do not block the whole range):** For a mixed selection, clear only the editable cells and skip locked `Finalized` cells—do not abort the entire action.
- **Use the existing writability predicate:** Filter with the same check already used for inline editing (e.g., `isEditable(cell)` covering `Finalized` / locked state). Do not add a separate lock flag.
- **Skip no-op cells:** Exclude editable cells that are already empty (using the grid's existing empty-value check).
- **Zero mutation on locked cells:** Do not write, clear, mark dirty, or fire change/save callbacks for skipped `Finalized` cells. Preserve their values, `Finalized` status, and metadata as-is.
- **Preserve selection and focus:** Keep the exact 4×2 selection range and active cell unchanged after clearing.

#### 2. Undo / Redo Integration
- Record **only the actually cleared cells** (`cellsToClear`) in the **single** undo transaction produced by the keypress.
- If `cellsToClear.length === 0` (e.g., all selected cells are `Finalized`, or all editable cells are already empty), **do not push an undo entry**.
- `Undo` restores only those cleared editable cells; `Redo` clears only those same cells again. The 2 `Finalized` cells never enter the undo/redo diff.

#### 3. Minimal Non-Blocking Feedback
Whenever at least one locked cell is skipped (`skippedLocked.length > 0`), emit a non-blocking status/toast notice (and `aria-live="polite"` announcement)—never a modal dialog:
- **Mixed range (6 populated editable + 2 `Finalized`):** `"Cleared 6 cells; skipped 2 locked Finalized cells."`
- **Nothing cleared (0 mutated + 2 `Finalized`):** `"No cells cleared; skipped 2 locked Finalized cells."`
- **All-editable range (`skippedLocked.length === 0`):** No new notice; behavior stays identical to today.

#### 4. Minimal Handler Logic
```ts
function handleRangeClear(selectedCells: Cell[]) {
  if (isInlineEditing()) return; // keep normal text deletion inside editor

  const cellsToClear: Cell[] = [];
  let skippedLockedCount = 0;

  for (const cell of selectedCells) {
    if (!isCellEditable(cell)) { // existing check (returns false for Finalized)
      skippedLockedCount += 1;
      continue;
    }
    if (!isCellEmpty(cell)) {
      cellsToClear.push(cell);
    }
  }

  if (cellsToClear.length > 0) {
    // Existing batched clear + single undo entry, scoped strictly to cellsToClear
    clearCellsInSingleTransaction(cellsToClear);
  }

  if (skippedLockedCount > 0) {
    const lockedLabel = skippedLockedCount === 1 ? "locked Finalized cell" : "locked Finalized cells";
    const message =
      cellsToClear.length > 0
        ? `Cleared ${cellsToClear.length} ${cellsToClear.length === 1 ? "cell" : "cells"}; skipped ${skippedLockedCount} ${lockedLabel}.`
        : `No cells cleared; skipped ${skippedLockedCount} ${lockedLabel}.`;
    showNonBlockingNotice(message);
  }
  // Leave selection range and active cell unchanged
}
```

#### 5. Expected Results (Verification Matrix)
| Selection | Key | Mutated | Undo Entry | Selection/Focus | Notice |
| --- | --- | --- | --- | --- | --- |
| 4×2: 6 non-empty editable + 2 `Finalized` | `Delete` or `Backspace` | 6 editable cleared; 2 `Finalized` untouched | 1 entry (those 6 cells only) | Unchanged (4×2) | `"Cleared 6 cells; skipped 2 locked Finalized cells."` |
| 4×2: 4 non-empty editable + 2 empty editable + 2 `Finalized` | `Delete` or `Backspace` | 4 editable cleared; 2 empty & 2 `Finalized` untouched | 1 entry (those 4 cells only) | Unchanged (4×2) | `"Cleared 4 cells; skipped 2 locked Finalized cells."` |
| 4×2: 6 empty editable + 2 `Finalized` | `Delete` or `Backspace` | None | None | Unchanged | `"No cells cleared; skipped 2 locked Finalized cells."` |
| Only `Finalized` cells | `Delete` or `Backspace` | None | None | Unchanged | `"No cells cleared; skipped N locked Finalized cell(s)."` |
| Only editable cells | `Delete` or `Backspace` | Existing behavior | Existing behavior | Unchanged | None |
| Inline edit active in an editable cell | `Delete` or `Backspace` | Normal text edit | Existing editor behavior | Unchanged | None |

- After the 4×2 mixed clear, pressing **Undo** once restores all 6 editable scores while leaving the 2 `Finalized` cells untouched; **Redo** clears only those 6 again.

*(If you want this patched directly into your source file, share the path to your grading grid keydown/clear handler—directory listing wasn't permitted in this session.)*
