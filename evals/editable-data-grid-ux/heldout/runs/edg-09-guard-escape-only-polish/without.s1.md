### Root cause

Both symptoms come from the same unmount transition when leaving Edit mode:

1. **Commits half-typed text:** Either `onBlur` commits unconditionally when the `<input>` unmounts during `Escape`, or `onChange` / type-to-edit writes directly into committed row state before confirmation (which also pollutes the undo stack and derived Line Totals).
2. **Drops focus to `document.body`:** Removing the focused `<input>` causes the browser to fall back to `document.body` unless the grid explicitly moves focus back to the owning `<td role="gridcell">` after Edit mode exits.

---

### Exact behavioral fix

Keep the grid markup, roving `tabindex`, navigation/edit triggers, range selection, TSV paste, and undo/redo design unchanged. Change only the Edit-mode cancel path:

1. **Keep edits in an isolated draft buffer.**
   Seed `draftValue` when entering Edit mode (including the triggering character for **type-to-edit**). Never write to row state, trigger Line Total recalculation, mark the row dirty, or push an undo entry until a real commit.

2. **Use a synchronous exit-reason guard (not React state).**
   Because `blur` fires synchronously as the `<input>` unmounts, store `exitReasonRef` (`'pending' | 'commit' | 'cancel'`) in a ref/mutable field. Reset it to `'pending'` only inside `enterEdit()`, never before unmount completes.

3. **Handle `Escape` in Edit mode only:**
   - **IME guard first:** If `event.nativeEvent.isComposing || event.nativeEvent.keyCode === 229`, return without cancelling so the first `Escape` cancels only the active composition string.
   - **Contain the event:** Call `event.preventDefault()` and `event.stopPropagation()` *only* while cancelling an active edit, so enclosing modals/drawers stay open on the first `Escape` and still close on `Escape` in Navigation mode.
   - **Cancel atomically:** If `exitReasonRef.current !== 'pending'`, return. Set `exitReasonRef.current = 'cancel'`, set a one-shot `restoreFocusRef.current = true`, discard `draftValue` and any draft-level validation error, and set `editingCell = null` while leaving `activeCell` (and its roving `tabindex="0"`) on the same coordinate. Do **not** touch row state or the undo/redo stack.

4. **Guard `onBlur` and commit paths with the same ref:**
   - In `onBlur`: if `exitReasonRef.current !== 'pending'`, return immediately. Otherwise run the normal commit flow (leaving `restoreFocusRef.current = false` so clicking outside does **not** steal focus back to the cell).
   - In `Enter` / `Tab` commit handlers: guard on `'pending'` and set `'commit'` before unmounting so the unmount `blur` cannot double-commit. If validation rejects the draft and keeps Edit mode open, reset `exitReasonRef.current = 'pending'` so a subsequent `Escape` still cancels cleanly.

5. **Restore focus *after* the `<input>` leaves the DOM, gated by `restoreFocusRef`:**
   After the Navigation-mode DOM commits (`useLayoutEffect` in React; right after `input.remove()` in vanilla DOM, or `nextTick` in Vue), check and clear `restoreFocusRef.current`, then call `cellEl?.focus({ preventScroll: true })` on the owning `<td role="gridcell">`. Calling `.focus()` after unmount avoids focus-event ordering quirks while keeping zero frames stuck on `document.body`.

---

### Minimal reference patch (React / TS)

```tsx
const exitReasonRef = useRef<'pending' | 'commit' | 'cancel'>('pending');
const restoreFocusRef = useRef(false);
const cellRefs = useRef(new Map<string, HTMLTableCellElement>());

const cellKey = (rowId: string, colId: string) => `${rowId}:${colId}`;

function enterEdit(rowId: string, colId: string, initialDraft: string) {
  exitReasonRef.current = 'pending';
  restoreFocusRef.current = false;
  setActiveCell({ rowId, colId });
  setEditingCell({ rowId, colId });
  setDraftValue(initialDraft); // type-to-edit char goes here, never into row state
}

function cancelEdit() {
  if (exitReasonRef.current !== 'pending') return;
  exitReasonRef.current = 'cancel';
  restoreFocusRef.current = true;
  setDraftValue('');
  setDraftError(null);
  setEditingCell(null); // keeps activeCell and its tabindex="0" on this cell
}

function handleInputKeyDown(e: React.KeyboardEvent<HTMLInputElement>) {
  if (e.nativeEvent.isComposing || e.nativeEvent.keyCode === 229) return;

  if (e.key === 'Escape') {
    e.preventDefault();
    e.stopPropagation();
    cancelEdit();
    return;
  }

  // Existing Enter / Tab commit paths share the same guard:
  // if (exitReasonRef.current !== 'pending') return;
  // exitReasonRef.current = 'commit';
  // const closed = commitDraft();
  // if (!closed) exitReasonRef.current = 'pending'; // validation kept Edit mode open
}

function handleInputBlur() {
  if (exitReasonRef.current !== 'pending') return;
  exitReasonRef.current = 'commit';
  const closed = commitDraft(); // leave restoreFocusRef false on blur/click exits
  if (!closed) exitReasonRef.current = 'pending';
}

useLayoutEffect(() => {
  if (editingCell !== null || !restoreFocusRef.current) return;
  restoreFocusRef.current = false;
  const cell = cellRefs.current.get(cellKey(activeCell.rowId, activeCell.colId));
  cell?.focus({ preventScroll: true });
}, [editingCell, activeCell]);
```

*(If not using React, perform the exact same sequence imperatively: set `exitReason = 'cancel'`, remove the `<input>`, restore `activeTd.focus({ preventScroll: true })`, and reset `exitReason = 'pending'` only when entering the next edit.)*

---

### Verification checks

- **All four entry paths:** Enter Edit mode via `Enter`, `F2`, double-click, and **type-to-edit**, type partial text, press `Escape` → cell reverts to its prior committed value (for type-to-edit, reverting past the triggering character too) and the `aria-readonly` Line Total stays unchanged with no flicker.
- **Undo/redo integrity:** Immediately press `Ctrl/Cmd+Z` after `Escape` → undoes the previous real edit, not the cancelled draft.
- **Focus restoration:** `document.activeElement` immediately after `Escape` is the same `<td role="gridcell">` with `tabindex="0"`, never `document.body`. Arrows, `Shift+Arrow`, `Enter`/`F2`, and `Tab` work without re-clicking.
- **No blur regression:** Clicking outside commits once (no double-commit) and does not pull focus back to the previous cell. `Enter`/`Tab` commit once without firing a duplicate commit on unmount `blur`.
- **IME:** First `Escape` cancels active composition only; second `Escape` cancels the cell edit and focuses the `<td>`.
- **Parent containers:** Inside a modal/drawer, `Escape` in Edit mode cancels only the edit; a second `Escape` in Navigation mode propagates normally.
