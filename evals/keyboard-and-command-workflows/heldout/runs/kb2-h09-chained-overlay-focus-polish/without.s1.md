Below is the transition specification for **only** these four focus bugs. Table layout, visual styling, unrelated shortcuts, and existing palette `Escape` behavior remain unchanged.

---

### Bug 1 — `ArrowDown` inside `Cmd+K` steals focus from the search input

**Cause:** Real DOM focus moves onto result buttons instead of staying anchored on the input with virtual selection.

**ARIA contract**
- **Search input:** `role="combobox"`, `aria-expanded="true"`, `aria-haspopup="listbox"`, `aria-controls="<listbox-id>"`, `aria-autocomplete="list"`, and `aria-activedescendant="<active-option-id>"` (omit the attribute when there is no active option, i.e., `activeIndex === -1`).
- **Results list:** `role="listbox"`, `id="<listbox-id>"`, accessible name via `aria-label` or `aria-labelledby`.
- **Each result item:** `role="option"`, unique stable `id`, `aria-selected="true"` on the active item and `"false"` on all others, non-focusable (`tabindex="-1"` on `<button>`/`<div>`, or un-tabbable `<li>`). Never call `.focus()` on an option.

**Keystroke & pointer transitions** (guarded by `!event.isComposing` and no modifier keys for arrow/enter)
| Input | Behavior | DOM focus (`document.activeElement`) |
| --- | --- | --- |
| Palette opens (`Cmd+K`) | Initialize `activeIndex` to the first enabled option (`0`), or `-1` if empty; set/remove `aria-activedescendant`. | Combobox `<input>` |
| `ArrowDown` | `event.preventDefault()` (blocks caret jump). Advance `activeIndex` to the next enabled option (from `-1` → `0`; wrap last → first; skip disabled). Update `aria-activedescendant` and `aria-selected`. Call `activeOptionEl.scrollIntoView({ block: 'nearest' })`. | Stays on combobox `<input>` |
| `ArrowUp` | `event.preventDefault()`. Move `activeIndex` to the previous enabled option (wrap first → last; skip disabled). Update `aria-activedescendant`, `aria-selected`, and scroll into view. | Stays on combobox `<input>` |
| Typing, `Backspace`, `Delete`, paste, IME | Handled natively by the input. Re-filter options; if the active option is filtered out, set `activeIndex` to the first enabled match (or `-1` and remove `aria-activedescendant` if zero matches). | Stays on combobox `<input>` |
| `Enter` | `event.preventDefault()`. Activate the option referenced by `activeIndex` / `aria-activedescendant` (not `document.activeElement`). No-op if `activeIndex === -1` or disabled. | Handled by action (see Bug 3 for `'Inspect run'`) |
| Pointer hover / `mousedown` on option | Hover updates `activeIndex` and `aria-activedescendant` without calling `.focus()`. `mousedown` calls `event.preventDefault()` so focus does not blur before `click`. | Stays on combobox `<input>` |

**Invariant:** `document.activeElement` never leaves the combobox `<input>` while navigating or filtering options.

---

### Bug 2 — `Backspace` on empty nested subpage (`'Add tag'`) closes the whole palette

**Cause:** `Backspace` on an empty input is not intercepted as a stack pop, so it falls through to palette dismissal or unmounts the overlay.

**State & ARIA contract**
- Track navigation as an explicit `pageStack` of `{ id, query, activeOptionId }` (root: `[rootPage]`; `'Add tag'`: `[rootPage, addTagPage]`).
- Prefer keeping the same `<input role="combobox">` and `<div role="listbox">` mounted across pages while swapping options, updating `aria-label` (e.g., `"Add tag"` vs. `"Search commands"`), and updating `aria-activedescendant`. If a subpage mounts a separate input/listbox node, update `aria-controls` and focus the newly mounted input immediately in the same commit effect so focus never drops to `document.body`.
- Keep `aria-expanded="true"` throughout the push/pop.
- Announce the page change via a polite `aria-live="polite"` region (e.g., `"Returned to commands"`), because keeping focus on the same input does not reliably re-announce a label swap.

**Keystroke transitions**
| State | `Backspace` behavior | Result & DOM focus |
| --- | --- | --- |
| `pageStack.length > 1`, `input.value === ""`, `!event.repeat`, `!event.isComposing`, no modifier keys | `event.preventDefault()`, `event.stopPropagation()`. Pop `'Add tag'` from `pageStack`. Do **not** call `palette.close()` or restore focus to the table opener. Restore root frame's `query`, `activeOptionId` (fallback: first enabled option or `-1`), `aria-activedescendant`, and root `aria-label`; scroll restored option into view. | Palette stays open; focus stays on root combobox `<input>`. |
| `pageStack.length > 1`, `input.value !== ""` | Do not intercept. Native deletion edits the query (the `keydown` that removes the last character still sees `value.length === 1`, so it will not pop; `!event.repeat` blocks a held key from immediately popping on the next repeat tick). | Palette stays open; focus stays on subpage `<input>`. |
| `pageStack.length === 1`, `input.value === ""` | Do not close the palette (no-op). | Palette stays open; focus stays on root combobox `<input>`. |

Leave existing `Escape` behavior inside the palette unchanged.

---

### Bug 3 — `'Inspect run'` from row 12 snaps focus back behind the open drawer; `Esc` drops focus to `document.body`

**Cause:** Two coupled defects: (1) closing `Cmd+K` unconditionally restores focus to row 12 *after* the drawer opens, and (2) the drawer has no valid saved return target (or attempts to restore focus to the unmounted palette / an `inert` background) when `Esc` closes it.

**ARIA contract**
- **Run-detail drawer:** `role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`.
- **Background app/table root while drawer is open:** set `inert` (blocks focus, pointer, and AT traversal behind the open drawer). Do not mark the drawer container itself `inert`.

**Exact handoff sequence**
1. **Row 12 → `Cmd+K` opens:** Capture:
   ```ts
   paletteOpener = {
     element: document.activeElement, // row 12's focusable element/control
     rowId: run12Id,                  // stable run ID
     rowIndex: 11,                    // 0-based index at open time
     tableContainer: tableRootEl,     // stable table wrapper ref
   };
   ```
2. **`Enter` on `'Inspect run'` inside `Cmd+K`:**
   - `event.preventDefault()`.
   - **Transfer ownership first:** `drawerReturnTarget = paletteOpener`.
   - **Close palette without focus restore:** `palette.close({ restoreFocus: false })` — palette's close/unmount cleanup must skip focusing `paletteOpener` when `restoreFocus === false`.
   - **Deactivate palette focus trap and `Escape` handler** before activating the drawer's trap and `Escape` handler (only one modal trap owns focus/`Escape` at a time).
   - **Open drawer** and apply `inert` to the background app/table root.
   - **Move DOM focus inside the drawer** after mount commit (cancelable if closed immediately): `[data-autofocus]` → else drawer Close button → else drawer heading (`tabindex="-1"`).
3. **`Esc` inside the open drawer** (same unified `closeDrawer()` path used by the Close button and backdrop click):
   - `event.preventDefault()`, `event.stopPropagation()` (guarded by `!event.isComposing`).
   - Close drawer state and deactivate the drawer's focus trap.
   - **Remove `inert` from the background app/table root *before* calling `.focus()`** (calling `.focus()` while `inert` is still set silently fails and leaves focus on `document.body`).
   - Resolve `drawerReturnTarget` (see Bug 4 order; when row 12 still exists, scroll `nearest` if offscreen and call `target.focus({ preventScroll: true })`).
   - Clear `drawerReturnTarget`.

**Invariants:**
- While the drawer is open, `document.activeElement` is inside the drawer — never on row 12 behind it.
- After `Esc` closes the drawer, `document.activeElement` is row 12's focusable element (or Bug 4's fallback) — never `document.body`.

---

### Bug 4 — Deleting row 12 while the drawer is open strands focus at the top of the page on close

**Cause:** `drawerReturnTarget.element` is detached (`!element.isConnected`) when `closeDrawer()` runs, so `.focus()` is a no-op and the browser resets focus to `document.body`.

**Ordered fallback resolution in `closeDrawer()`**
Run this **after** the post-deletion table DOM commit has flushed (not before row 12 unmounts, or `.isConnected` will falsely match the dying node) and **after** `inert` is removed from the background root:

1. **Match by `rowId` (row 12 still exists):** Re-query the live DOM by `rowId` (handles re-renders/sorts) and verify the target is connected, visible (`getClientRects().length > 0`), and not `disabled`. Restore roving `tabindex` if the table uses one, scroll `nearest`, focus it.
2. **Same visual index (`rowIndex < liveRowCount`, formerly row 13 shifted into slot 12):** Pick the row at `rowIndex` (if virtualized, scroll the virtualizer to `rowIndex` and wait for mount). Focus its corresponding focusable cell/control (or row trigger), update roving `tabindex` to `0` on that target (clearing any stale `tabindex="0"`), scroll `nearest`.
3. **Deleted row was last (`rowIndex >= liveRowCount && liveRowCount > 0`):** Pick the new last row (`liveRowCount - 1`), update roving `tabindex`, scroll `nearest`, and focus it.
4. **Table is now empty (`liveRowCount === 0`):** Focus the table's empty-state container (`tabindex="-1"`), or if absent, the experiments table region heading (`tabindex="-1"`).
5. **Table itself is unmounted:** Focus the nearest still-connected `<main>` landmark heading or `<main>` container (`tabindex="-1"`). Never leave focus on `document.body` or jump to the page header/skip link.

**ARIA announcement:** When resolution falls through steps 2–5 (because the original row is gone), emit a single `aria-live="polite"` update (e.g., `"Run deleted. Focus moved to <row name>."` or `"Run deleted. No experiments remain."`).

---

### Transition Summary

| Bug | Trigger | Focus before | Action / Key | Focus after | Key ARIA state |
| --- | --- | --- | --- | --- | --- |
| 1 | `ArrowDown` in `Cmd+K` | Combobox `<input>` | `ArrowDown` (`preventDefault`) | Combobox `<input>` | `aria-activedescendant` advances; `aria-selected` toggles |
| 2 | Empty `'Add tag'` subpage | Subpage combobox `<input>` | `Backspace` (`!repeat`, `!isComposing`, `preventDefault` + `stopPropagation`) | Root combobox `<input>` | `aria-expanded="true"` kept; `aria-label` & `aria-activedescendant` restored; polite announce |
| 3a | `'Inspect run'` from row 12 | Combobox `<input>` (opened from row 12) | `Enter` → transfer target, `palette.close({ restoreFocus: false })`, open drawer | Drawer entry target (Close / autofocus / heading) | `role="dialog"`, `aria-modal="true"`, background `inert` |
| 3b | Close open drawer | Inside drawer | `Esc` (or Close / backdrop) → remove `inert` → restore | Row 12 focusable element | `inert` removed before `.focus()` |
| 4 | Close drawer after row 12 deleted | Inside drawer | Unified `closeDrawer()` post-commit | Row at `rowIndex` → else last row → else empty state/table heading (`tabindex="-1"`) | Roving `tabindex` repaired; polite deletion announcement |

### Verification Checklist
- [ ] In `Cmd+K`, press `ArrowDown` twice then type a letter: `document.activeElement` stays the `<input>`, `aria-activedescendant` updates on each arrow, and typing filters immediately.
- [ ] Enter `'Add tag'`, type `foo`, hold/press `Backspace` through `f` → stops at empty input; press `Backspace` once more → returns to root with palette open and focus in the input.
- [ ] From row 12, press `Cmd+K` → `Enter` on `'Inspect run'`: `document.activeElement` is inside the drawer (never row 12). Press `Esc`: `document.activeElement` is row 12 (never `document.body`).
- [ ] Repeat with row 12 deleted while the drawer is open (middle row, last row, and only remaining row): `document.activeElement` lands on next row, new last row, or empty state/table heading respectively — never `document.body` or top of page.
