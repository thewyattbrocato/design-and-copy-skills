### Risk ranking (highest to lowest)

| Rank | Failure | Risk | Why it ranks here |
| --- | --- | --- | --- |
| **1** | **Overwriting locked formula columns** (`Weekly Cap` in F, `Overtime Calc` in G) | Critical — permanent logic corruption | Silently destroys live formulas and replaces them with static pasted text. Every future shift edit stops recalculating totals, with no visual sign that formula ownership was lost. |
| **2** | **Accepting invalid values in `Shift Hours`** (`TBD`, `-4`) | High — silent data corruption | Persists unusable values directly into the schedule and poisons downstream `Weekly Cap` and `Overtime Calc` formulas (`NaN`, dropped hours, or subtracted overtime) without flagging errors or restoring prior values. |
| **3** | **Silently dropping out-of-bounds overflow** | High — silent data loss | Truncates rows or columns past the right or bottom edge with no notice. Existing formulas stay intact, but coordinators assume the full Excel block landed, creating missing shifts or incomplete records. |
| **4** | **One undo entry per pasted cell** (20× `Ctrl+Z` for one 4×5 paste) | Medium — broken recovery | Multiplies the cost of fixing mistakes and encourages partial rollbacks (pressing `Ctrl+Z` 12 times leaves a half-pasted hybrid schedule) or accidentally undoing earlier unrelated edits. |
| **5** | **Polluted copy output** (`$42.50 / hr` trailing label) | Low–Medium — export/round-trip break | Breaks Excel math (`SUM` ignores text cells) and forces manual re-typing on paste-back, but does not corrupt stored records or live formulas inside Alderbrook Health's grid. |

**Preserve:** Direct multi-cell Excel paste into writable shift columns, read-only access to `Weekly Cap` and `Overtime Calc` (so coordinators can still focus and copy them for exports), and formatted on-screen display strings like `$42.50 / hr` (keep display formatting strictly visual, separate from raw values and clipboard text).

---

### How copy, paste, validation, and undo should work

#### 1. Copy (clean round-trip serialization)
- Write **two clipboard MIME flavors** on every copy (`Ctrl/Cmd+C`):
  - `text/plain`: **TSV** (`\t` between columns, `\n` between rows) containing **raw unformatted values** for numeric and currency cells (e.g., `42.5` or `42.50`, not `$42.50 / hr`), preserving numeric precision with no unit suffixes or trailing labels. Quote cells containing tabs, newlines, or double quotes using standard quoted-cell rules.
  - `text/html`: minimal semantic `<table><tr><td>...</td></tr></table>` carrying display strings without heavy inline layout markup, preserving grid shape for rich paste targets.
- **Include locked/calculated columns** (`Weekly Cap`, `Overtime Calc`) in copy output using their evaluated numeric values in `text/plain` so exported rows stay complete. Copying never modifies cells.
- Announce copied dimensions through one polite `aria-live="polite" aria-atomic="true"` region (e.g., `"Copied 4 rows by 5 columns"`).

#### 2. Paste (bounded, formula-safe, atomic)
- **Parse incoming data:** Prefer `text/html` table cells when present; otherwise parse `text/plain` TSV. Normalize `\r\n`, `\n`, and Excel's trailing newline so a 4×5 copy never creates a blank 5th row.
- **Anchor deterministically:** Map row 0, column 0 of the pasted block to the active cell (or top-left corner of the active selection), flowing rightward and downward. If a single copied value is pasted onto a multi-cell selection, fill every editable cell in that selection (skipping locked cells) and report exact counts.
- **Evaluate all four checks before writing any cell:**
  1. **Protect locked columns:** Check every target cell for formula/lock ownership (`aria-readonly="true"` on `Weekly Cap` in F and `Overtime Calc` in G). **Skip** locked cells—never overwrite formulas with pasted literals and never attach validation errors to them. Keep locked cells visually muted with a non-color lock marker (e.g., padlock glyph or `"Locked"` label).
  2. **Bound to existing grid dimensions:** Map only into valid `(row, col)` coordinates. Do **not** silently drop overflow and do **not** auto-expand rows/columns unannounced. Count every out-of-bounds cell as **clipped** and name the edge(s) crossed (right, bottom, or both).
  3. **Validate every writable in-bounds cell** using the column rules in section 3 below.
  4. **Apply valid writes and recalculate once:** Commit valid values together, then run a single recalculation pass for `Weekly Cap` and `Overtime Calc`.
- **Show one batch summary banner + live announcement:** After any multi-cell paste, show a dismissible banner (mirrored to the polite live region) with only non-zero clauses, exact cell coordinates for errors (clicking jumps focus to the first error), and a direct **Undo paste** button. Highlight the in-bounds target rectangle briefly until the next selection change or banner dismissal so coordinators can inspect applied, skipped, and failed cells immediately.
- **Keep counts mutually exclusive and arithmetically exact** so `applied + locked skipped + clipped + rejected = R × C`:
  - *Example A (grid extends through column H, 4 rows available at anchor `D2`, `TBD` in `D3`, `-4` in `E4`):* `10 applied + 8 locked skipped (F2:G5) + 2 rejected (D3, E4) = 20 cells`. Banner: `"Pasted 10 cells · 8 locked cells skipped (F2:G5) · 2 errors in D3, E4"` + **Undo paste**.
  - *Example B (grid ends at column G, same inputs):* `6 applied + 8 locked skipped (F2:G5) + 4 clipped (past column G) + 2 rejected (D3, E4) = 20 cells`. Banner adds `"4 cells past right edge ignored"`.
  - *Clean paste:* Omit zero-count clauses (e.g., `"Pasted 12 cells"` + **Undo paste**).

#### 3. Validation (reject-and-keep-old-value)
Use **reject-and-keep-old-value** as the single policy for `Shift Hours` (and other numeric scheduling columns) so invalid inputs never enter live totals or corrupt `Weekly Cap` / `Overtime Calc`:
- **Normalize before checking:** Trim whitespace and strip unambiguous formatting (currency symbols, thousands commas, edge spaces). Do **not** guess past mixed text or invalid symbols.
- **Column rules for `Shift Hours`:** Require a finite numeric value `>= 0` (plus any configured clinic maximum shift limit if defined). Reject text strings like `'TBD'` or `'N/A'`, mixed prose like `'8 hrs?'`, and negatives like `'-4'`.
- **On invalid value (paste or single-cell edit):**
  - Keep the cell's **previous valid value** intact (or empty if it was previously blank). Do not write the rejected string to the backing store and do not trigger formula recalculation from it.
  - Mark the cell `aria-invalid="true"` linked via `aria-errormessage` to concise copy naming the cell, rejected value, and rule (e.g., `"D3: rejected 'TBD' — enter hours >= 0; kept previous value 8"`).
  - Render a **non-color error cue** (dashed/heavy border plus error icon/badge), never red tint alone.
  - Clear the error flag when the coordinator enters/pastes a valid number, dismisses/clears the notice, or runs **Undo paste**.
- **Distinguish locks from errors:** Skipped locked cells (`F2:G5`) keep their normal locked state and never receive `aria-invalid="true"`.

#### 4. Undo and redo (one atomic transaction per intent)
- **One history entry per user action:**
  - One committed single-cell edit (`Enter`, `Tab`, click-away).
  - One entire multi-cell paste (all 20 cells of a 4×5 paste revert in **1** `Ctrl/Cmd+Z` press or **Undo paste** click).
  - One range `Delete` / `Backspace` clear or bulk fill.
- **Transaction payload:** Store `(coord, oldValue, oldErrorState, newValue, newErrorState)` for:
  - Every writable cell whose value changed.
  - Every rejected cell whose **error state** changed (so undoing a paste clears `TBD` / `-4` error flags cleanly even though `oldValue === newValue`).
  - **Exclude skipped locked cells** so Undo can never touch or overwrite formulas in F or G.
- **Undo behavior (`Ctrl/Cmd+Z` in Navigation mode or **Undo paste**):** Restore `oldValue` and `oldErrorState` in one batch, recalculate `Weekly Cap` and `Overtime Calc` once, clear the paste highlight/banner, return focus to the paste anchor cell (e.g., `D2`), and announce concisely via the polite live region (e.g., `"Undid paste of 10 cells; cleared 2 errors"`).
- **Redo behavior (`Ctrl/Cmd+Shift+Z` or `Ctrl+Y`):** Symmetrically reapply `newValue` and `newErrorState` as one transaction; clear the redo stack only when a new committed transaction is recorded.
- **Edit-mode scoping:** While actively typing inside a cell editor, `Ctrl/Cmd+Z` uses the input's native text undo; once committed or cancelled, it targets the grid's transaction stack.
- **Controls and state:** Keep toolbar Undo/Redo visibly enabled/disabled based on stack availability, paired with a quiet saved/unsaved state indicator so coordinators know whether a revert still needs saving.

---

### Verification checklist for QA

1. **Formula lock:** Paste a 4×5 Excel block at `D2`; confirm `Weekly Cap` (F) and `Overtime Calc` (G) retain their formulas, report `8 locked cells skipped`, and recalculate from accepted writes in D/E (and H if present).
2. **Overflow reporting:** Paste a block extending past the rightmost column and/or bottom row; confirm in-bounds writable cells apply, no hidden rows are created, and the banner reports the exact clipped count and edge(s).
3. **Validation:** Paste `'TBD'` and `'-4'` into `Shift Hours`; confirm prior values remain unchanged, downstream totals stay clean, cells expose `aria-invalid="true"` + `aria-errormessage` with a non-color marker, and coordinates appear in the banner.
4. **Atomic undo/redo:** Press `Ctrl+Z` once after a partial/mixed 4×5 paste; confirm all applied values revert, paste error flags clear, formulas remain intact, focus returns to `D2`, and one `Ctrl+Shift+Z` reapplies the batch.
5. **Copy round-trip:** Copy rows including `$42.50 / hr` and formula cells, paste into Excel, and confirm numeric columns arrive as numbers usable in `=SUM(...)` without text-conversion warnings.
