# Clipboard copy, paste, validation, and atomic undo

Load this reference when designing, building, or critiquing copy/paste interoperability with spreadsheet apps, formula/locked cell protection during bulk paste, per-cell paste validation, batch feedback banners, or undo/redo history.

## Copy serialization (interoperability first)

- Serialize the selected rectangle as **two clipboard MIME flavors**:
  - `text/plain`: clean **TSV** (tab `\t` between columns, newline `\n` between rows) using **raw unformatted values** for numeric columns (e.g., `18.75`, `-940`, not `"$18.75 / kg"` or `"(940)"`). Strip trailing unit suffixes and display labels so Excel and Sheets parse numbers directly as numbers.
  - `text/html` (optional enhancement): minimal semantic `<table><tr><td>...</td></tr></table>` without heavy inline layout wrappers, carrying display values and preserving row/column shape.
- Escape values containing tabs, newlines, or quotes according to standard quoted-cell rules when serializing TSV.
- Include read-only calculated cells in copy output so users can export snapshots cleanly (copying never modifies them).
- Announce copied dimensions via the polite live region (e.g., `"Copied 4 rows by 3 columns"`).

## Bounded, non-destructive paste

Parse incoming `text/html` table cells or `text/plain` TSV (handle `\r\n`, `\n`, and trailing newline from Excel/Sheets cleanly). Map parsed rows and columns rightward and downward starting from the active focus cell (or top-left corner of the active selection).

Apply four integrity rules before writing a single cell:

1. **Protect locked and calculated cells:** Check every target cell for `aria-readonly` / formula ownership. **Skip** locked cells rather than overwriting formulas or replacing derived totals with pasted literals. Count every skipped locked cell.
2. **Bound to grid dimensions (no silent clipping):** Map only into valid `(row, col)` coordinates inside the grid. If the pasted rectangle extends past the last row or rightmost column, do **not** drop trailing values silently—either keep them unapplied and report the exact clipped count (`"6 cells outside grid bounds skipped"`), or, only when the workflow supports row creation, explicitly ask/declare row expansion with a clear undoable result.
3. **Validate every pasted cell individually:** Run the column's real parser and validation rules (numeric type, min/max bounds, allowed enum, required format) on every writable cell in the paste.
   - Never accept arbitrary text (like `"N/A"` or `"TBD"`) silently into a numeric column.
   - Decide one explicit policy per column: either reject-and-keep-old-value with an inline error note, or accept-draft-and-flag `aria-invalid="true"` (with `aria-errormessage`) so the user fixes it before save/export. Either way, record the exact cell coordinate and never treat bad data as valid.
   - Do not recalculate downstream totals from silently corrupted values; mark affected totals stale or exclude invalid drafts according to the app's calculation policy, and make that state visible.
4. **Emit one concise batch summary:** After any multi-cell paste, show a visible, dismissible status banner near the top or bottom of the grid (and mirror it to the polite live region) covering:
   - Cells applied (`"Pasted 12 cells"`).
   - Locked/calculated cells skipped (`"2 locked cells skipped"`), if > 0.
   - Overflow/clipped cells (`"3 cells past right edge ignored"`), if > 0.
   - Validation errors with exact cell coordinates (`"2 errors in D5, F8"`), clickable to jump focus to the first error when interactive.
   - A direct **Undo paste** button.

Keep counts **mutually exclusive and arithmetically exact**: if a pasted block covers `R × C` cells visually highlighted on the grid, then `applied + skipped locked + clipped + rejected/error` must equal `R × C` (or state plainly if error cells are included inside applied drafts rather than counted separately). Never show a visual highlight spanning 12 cells while the banner claims 14, and never include cells outside the actual pasted rectangle. Omit zero-count clauses on a clean paste (e.g., `"Pasted 6 cells"` plus Undo is enough when nothing failed or got skipped).

## Atomic undo and redo transactions

- Wrap each user intent as **one history entry**:
  - A single committed cell edit (`Enter`, `Tab`, click-away).
  - An entire multi-cell paste (all modified cells + previous values/error states captured in one transaction object).
  - A range `Delete` / `Backspace` clear.
  - A fill-handle drag or bulk transform.
- Never push one undo entry per individual cell modified during a paste—reverting a 20-cell paste must take **one** `Undo` click or `Ctrl/Cmd+Z`.
- Each transaction stores `(coord, oldValue, oldErrorState, newValue, newErrorState)` for every cell touched, excluding skipped locked cells so undo never clobbers derived formulas either.
- On undo, restore values, clear paste error flags that belonged to the reverted batch, move focus back to the paste anchor cell, and announce concisely (`"Undid paste of 12 cells"`).
- Support `Redo` (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y`) with symmetrical state restoration, clearing the redo stack only when a new edit transaction is recorded.
- Keep undo/redo controls visibly enabled/disabled based on stack availability (no dead clicks), and show a quiet save/dirty state so users know whether reverted changes are saved or pending.

## Paste hygiene edge cases

- **Single cell copied, multi-cell range selected:** Either paste into the top-left corner or tile across the selection if that matches product convention—be consistent and report exact count applied.
- **Currency/thousands formatting pasted in:** Strip harmless currency symbols, spaces, and thousands separators during numeric parsing when unambiguous, while rejecting mixed prose or negative signs in non-negative columns.
- **Partial failure recovery:** Highlight the pasted rectangle briefly (subtle tint/border that clears on next selection or dismiss) so reviewers can spot immediately which cells came from the paste, which locked cells stayed untouched, and which cells carry errors.
