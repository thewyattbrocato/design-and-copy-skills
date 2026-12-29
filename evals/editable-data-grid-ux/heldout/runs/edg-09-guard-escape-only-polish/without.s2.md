### Why Both Symptoms Happen

1. **Half-typed text commits:** Pressing `Escape` unmounts the focused `<input>`, which fires `blur` (or runs a shared `closeEditor()` path / effect cleanup) that commits the current draft unconditionally.
2. **Focus drops to `document.body`:** The `<input>` is `document.activeElement` when it unmounts, and focus is not explicitly moved back to its owning `<td role="gridcell">` after exiting Edit mode.

---

### Exact Behavioral Fix (Escape in Edit Mode)

Keep everything else in the grid untouched and change only the Edit-mode `Escape` transition:

1. **Confirm draft isolation (precondition):** Typing in `<input>` must update local editor draft state only—never row data, `Line Total`, or the undo/redo stack—until commit.
2. **Ignore IME composition:** If `e.nativeEvent.isComposing` (or `e.keyCode === 229` for older Safari/IME), return immediately so the first `Escape` dismisses the IME candidate menu without discarding the cell edit.
3. **Consume the key event:** Call `e.preventDefault()` and `e.stopPropagation()` so `Escape` neither triggers native `<input>` clearing nor bubbles to an enclosing modal, drawer, or page shortcut while editing. (In Navigation mode, let `Escape` behave/bubble as it already does.)
4. **Disarm `blur`-commit synchronously before unmounting:** Set a mutable ref (not React state, which batches too late for synchronous `blur`) to mark this edit session as cancelled **before** exiting Edit mode or moving focus.
5. **Discard draft with zero side effects:** Leave the committed cell value (including when entered via type-to-edit), calculated `Line Total`, validation state, and both undo and redo stacks completely untouched. Do not advance the active cell or alter selection.
6. **Guard `onBlur` (and any unmount cleanup):** Return immediately if the cancel flag is set. Leave normal click-outside / click-another-cell `blur` committing untouched when the flag is not set.
7. **Restore focus to the exact `<td role="gridcell">` once, after DOM commit:** Arm a one-shot focus-restore ref **only** on `Escape` (not on blur-to-outside, so clicking a button outside the grid still keeps focus there). In `useLayoutEffect` (before paint, avoiding any visible flash on `document.body`), clear that ref and call `cellEl.focus()` on the owning cell with `tabIndex={0}` so roving tabindex and Arrow/Enter/Shift+Arrow navigation immediately resume.

---

### Minimal Implementation Pattern (React-style; adapt to your framework)

```tsx
// Grid-level refs (or put isCancellingRef inside the <CellEditor> so it resets per mount)
const isCancellingRef = useRef(false);
const restoreFocusCellRef = useRef<{ row: number; col: number } | null>(null);

function beginEdit(row: number, col: number, initialDraft: string) {
  isCancellingRef.current = false; // reset on every entry: Enter, F2, dblclick, type-to-edit
  setEditingCell({ row, col });
  setDraft(initialDraft);
}

function cancelEdit(row: number, col: number) {
  isCancellingRef.current = true;             // 1. synchronously block blur-commit
  restoreFocusCellRef.current = { row, col }; // 2. arm one-shot focus restore
  setEditingCell(null);                       // 3. exit Edit mode (unmount <input>)
  setDraft('');                               // 4. discard draft; no data/undo/total changes
}

function handleInputKeyDown(
  e: React.KeyboardEvent<HTMLInputElement>,
  row: number,
  col: number,
) {
  if (e.key === 'Escape') {
    if (e.nativeEvent.isComposing || e.keyCode === 229) return;
    e.preventDefault();
    e.stopPropagation();
    cancelEdit(row, col);
    return;
  }
  // existing Enter / Tab handlers unchanged
}

function handleInputBlur(row: number, col: number) {
  if (isCancellingRef.current) return; // block commit fired by Escape unmount/refocus
  commitEdit(row, col, draft);         // existing blur-commit path unchanged
}

useLayoutEffect(() => {
  if (editingCell !== null || !restoreFocusCellRef.current) return;
  const { row, col } = restoreFocusCellRef.current;
  restoreFocusCellRef.current = null; // clear first so future renders never steal focus
  getCellElement(row, col)?.focus();  // owning <td role="gridcell" tabIndex={0}>
}, [editingCell]);
```

*(If your grid is vanilla DOM instead of React: set `isCancelling = true`, call `td.focus()`—which safely triggers the guarded `blur`—and then remove the `<input>`.)*

**Two narrow gotchas to check:**
- If an enclosing modal listens with a **native capture-phase** `keydown` listener on `document`/`window`, guard that listener when the grid is in Edit mode (`e.stopPropagation()` only blocks bubbling listeners).
- Avoid calling `focus({ preventScroll: true })` unless you know the cell cannot have scrolled beneath a frozen header while editing; plain `.focus()` keeps the restored cell visible (and honors any `scroll-margin-top` matching your frozen header height).
- If any `useEffect` cleanup inside the editor currently calls `commitEdit`, gate it with `if (isCancellingRef.current) return;` as well—or remove commit-on-cleanup in favor of `onBlur`.

---

### Targeted QA Checks for This Fix

1. **Mid-edit revert:** Edit `12` → `999`, press `Escape` → cell shows `12`, `Line Total` unchanged, `document.activeElement` is that `<td role="gridcell">`.
2. **Type-to-edit revert:** Select a cell holding `12`, type `50`, press `Escape` → reverts to `12` (not `5` or empty).
3. **Invalid draft:** Type `abc` into a numeric cell, press `Escape` → reverts cleanly with no validation error or `NaN`.
4. **Undo/redo untouched:** Commit an edit on cell A, edit cell B and press `Escape` → first Undo still reverts cell A, and any existing Redo stack stays intact.
5. **Immediate navigation:** Right after `Escape`, Arrow keys move from that cell, `Enter`/`F2` re-opens it, `Shift+Arrow` extends selection from it, and `Tab` exits the grid in one stop.
6. **Normal blur preserved:** Edit a cell and click outside the grid (or click a Save button) → still commits and leaves focus where you clicked.
7. **IME & modal safety:** Confirm `Escape` cancels an active IME composition first (staying in Edit mode), and if the grid sits inside a modal, the first `Escape` cancels only the cell edit without closing the modal.
