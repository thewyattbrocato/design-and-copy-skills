Both symptoms come from the same edit-exit sequence:

1. **Half-typed text commits on Escape** because exiting Edit mode unmounts/blurs the `<input>` while the `blur` handler still treats any exit as a commit (or because draft typing mutates the cell model directly with no rollback).
2. **Focus drops to `document.body`** because the active `<input>` unmounts before focus is moved back to its owning `<td role="gridcell">`.

### Narrow Escape Contract (Edit Mode Only)

When the grid is in **Edit mode** and `Escape` is pressed on the active `<input>`:

1. **Ignore IME cancellation:** If `event.isComposing || event.keyCode === 229`, return immediately so the IME cancels its composition without closing the cell editor.
2. **Consume the event only in Edit mode:** Call `event.preventDefault()` and `event.stopPropagation()` so the browser (e.g., native input clearing) and any enclosing modal/drawer or grid-level shortcut don't react to the same keypress. Leave `Escape` unconsumed in **Navigation mode**.
3. **Arm a synchronous cancel guard before blur/unmount:** Set a synchronous mutable flag (`exitReasonRef.current = 'cancel'`), **not** async component state, so the `blur`/`focusout` handler triggered by moving focus reads `'cancel'` immediately and skips committing.
4. **Discard the draft without mutating model or history:** Clear transient draft text and any in-edit validation error, leave the committed cell value (and calculated `aria-readonly` `Line Total`) unchanged, push **no** undo entry, and leave the redo stack intact.
   - If the grid currently writes to the row model live on `onChange`, restore the pre-edit snapshot captured when Edit mode started (without pushing history) so derived `Line Total` values revert too.
   - For **type-to-edit** entry, ensure that pre-edit value is the cell's original committed value—not `""` and not the first typed character.
5. **Return focus to the `gridcell` before unmounting:** Call `cellRef.focus()` on the owning `<td role="gridcell" tabindex="0">` *before* clearing edit state. Focus transfers directly `<input>` → `<td>` without ever touching `document.body`. Keep the same active row/column, roving `tabindex="0"` single Tab stop, and selection state.
6. **Exit Edit mode and reset the guard safely:** Unmount the `<input>` to return to Navigation mode. Guard `onBlur` with `!editingCell || exitReasonRef.current !== null`, and reset `exitReasonRef.current = null` when *entering* Edit mode (so no delayed blur/unmount can slip past the guard).

*(Note: If the `<td>` drops `tabIndex` while editing, keep `tabIndex={0}` on the active cell during Edit mode—or restore focus in the post-commit flush such as `useLayoutEffect` while keeping `exitReasonRef.current = 'cancel'` armed until unmount completes.)*

### Minimal Reference Handler

```ts
// Mutable ref (not React state) so blur reads the exit reason synchronously
const exitReasonRef = useRef<'commit' | 'cancel' | null>(null);

function startEdit(rowId: string, colKey: string, initialDraft: string) {
  exitReasonRef.current = null;
  // Snapshot committed value if you mutate live on change; otherwise keep row state untouched
  setEditingCell({ rowId, colKey });
  setDraft(initialDraft);
  setDraftError(null);
}

function cancelEdit() {
  if (!editingCell) return;
  exitReasonRef.current = 'cancel';

  // Discard draft (and any transient validation state); do not push undo/redo
  setDraft('');
  setDraftError(null);
  // If editing mutates the row model live: restore preEditSnapshotRef.current silently here

  // Move focus directly <input> -> <td role="gridcell"> BEFORE unmount
  // (triggers blur synchronously, which bails because exitReasonRef.current === 'cancel')
  activeCellRef.current?.focus();

  setEditingCell(null);
}

function handleInputKeyDown(e: React.KeyboardEvent<HTMLInputElement>) {
  if (e.key === 'Escape') {
    if (e.nativeEvent.isComposing || e.keyCode === 229) return;
    e.preventDefault();
    e.stopPropagation();
    cancelEdit();
  }
}

function handleInputBlur() {
  if (!editingCell || exitReasonRef.current !== null) return;
  exitReasonRef.current = 'commit';
  commitDraft(); // existing commit + validation + single undo entry path
  setEditingCell(null);
}
```

### Targeted QA Checks

- **All four entry paths:** Enter Edit mode via `Enter`, `F2`, double-click, and type-to-edit; type partial text; press `Escape`. Original committed value is intact (not the typed text or `""`).
- **Focus & roving Tab stop:** Immediately after `Escape`, `document.activeElement` is the edited `<td role="gridcell" tabindex="0">` (never `document.body`). Arrow keys move from that cell, `Tab` exits the grid in one step, and `Enter`/`F2` re-opens the unchanged value.
- **Invalid draft & derived total:** Type an invalid value (e.g., negative or non-numeric quantity/price) and press `Escape`. No validation error remains, and the `aria-readonly` `Line Total` matches the pre-edit value.
- **Undo/redo integrity:** Perform one committed edit, edit another cell, press `Escape`. Undo count stays `1` (undoes the prior committed edit, not a ghost cancel), and redo stays intact.
- **IME & parent Escape:** Pressing `Escape` during active IME composition cancels only composition; pressing `Escape` in Edit mode inside a modal does not close the modal; pressing `Escape` in Navigation mode still bubbles normally.
- **Commit regression check:** `Enter`, `Tab`, and clicking another cell still commit **once** (guarding `exitReasonRef` also prevents accidental double-commits on `Enter` + unmount blur).
