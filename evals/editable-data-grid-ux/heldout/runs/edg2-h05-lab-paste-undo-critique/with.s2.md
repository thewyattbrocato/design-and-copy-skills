This is a behavioral audit of the five reported issues in your clinical lab assay worksheet (no worksheet source files were inspected). Defects are ranked from highest data-integrity and accessibility risk to lowest, with concrete default rules rather than open-ended options.

### Ranked defects and required fixes

#### 1. Critical — Pasting overwrites 3 locked `QC-Verified` cells
- **Risk:** Silent destruction of verified quality-control records, breaking clinical data integrity and auditability.
- **Required behavior:**
  - Mark every `QC-Verified` (and calculated/derived) cell `aria-readonly="true"` with a non-color lock indicator (padlock glyph plus `"QC-Verified"` / `"Locked"` label). Keep them keyboard-focusable in Navigation mode so screen readers can inspect them.
  - On bulk paste, **skip** every `aria-readonly="true"` target cell without overwriting it and increment the skipped-locked count. Do not add an inline "confirm overwrite" bypass to normal paste—modifying a `QC-Verified` cell requires a separate, explicit unlock/re-verify workflow with confirmation and an audit reason outside clipboard paste.
  - Exclude skipped locked cells from the undo transaction so Undo/Redo never touches them either.

#### 2. High — 2 validation failures abort the entire 20-cell paste with `Paste failed`
- **Risk:** Destroys 18 valid entries, hides which cells failed and why, and provides no accessible error state or recovery path.
- **Required behavior:**
  - Validate every writable in-bounds cell individually before committing using the column's real parser and range rules. Never silently accept arbitrary prose (`"N/A"`, `"TBD"`) or negative values in non-negative columns.
  - **Default policy for invalid assay values: reject and keep the prior committed value.** Apply the 18 valid cells, leave the 2 out-of-range cells at their previous values, and attach `aria-invalid="true"` plus `aria-errormessage` referencing the rejected value, the column's allowed range, and the exact cell coordinate (using a non-color marker such as icon/label/dashed-or-heavy border, not color alone).
  - Never feed rejected values into downstream formulas or totals. Clear each cell's rejection marker when the user edits the cell, undoes the paste, or explicitly dismisses the marker.
  - Replace the generic `Paste failed` toast with the batch summary banner below naming the exact failed coordinates (by row label and column header, clickable to focus the first error).

#### 3. High — Pasting a 5×4 block into the last 2 columns silently drops columns 3 and 4
- **Risk:** Half the source block (10 of 20 cells, assuming all 5 rows fit vertically) disappears with no warning, creating a silent mismatch against Excel.
- **Required behavior:**
  - Map pasted data rightward and downward from the active focus cell (or top-left cell of the active selection) and **clamp strictly to existing grid bounds**—do not auto-add columns or rows during paste.
  - Apply only in-bounds cells and report the exact clipped count in the summary banner and polite live region (for a 5×4 paste into the last 2 columns with 5+ rows available: 10 applied, 10 clipped past the right edge; if fewer than 5 rows remain below the anchor row, include those bottom-edge cells in the clipped count too).

#### 4. High — `Cmd+Z` reverts only the bottom-right cell (20 presses to undo one paste)
- **Risk:** Per-cell history pushes turn a bad bulk paste into a slow, error-prone recovery where users easily stop partway and leave mixed data. (Undoing the bottom-right cell first confirms each cell write pushes its own entry.)
- **Required behavior:**
  - Wrap the entire paste into **one atomic history transaction** containing:
    - `anchorCoord`
    - `edits`: array of `{ coord, oldValue, oldErrorState, newValue, newErrorState }` for **only** the mutated cells (never skipped `QC-Verified` cells)
    - `rejectedMarkers`: `{ coord, rejectedValue, message, priorErrorState }` for rejected cells from that batch
  - On `Cmd+Z` / `Ctrl+Z` (in Navigation mode) or clicking **Undo paste**: revert every cell in `edits`, clear `rejectedMarkers` added by that batch, move focus back to `anchorCoord`, and announce via the polite live region (e.g., `"Undid paste of 18 cells"`). Keep native input undo intact while actively editing inside a single cell.
  - Support `Cmd+Shift+Z` (`Ctrl+Y`) for symmetrical Redo; clear the redo stack only when a new edit transaction is recorded. Keep Undo/Redo controls visibly enabled/disabled based on stack state, and show a quiet saved/pending-changes indicator.

#### 5. Medium-High — Copying `14.8 mg/dL` writes literal text with units to the clipboard
- **Risk:** Excel and Sheets treat `"14.8 mg/dL"` as text instead of a number, breaking downstream formulas.
- **Required behavior:**
  - Keep raw numeric state separate from display formatting (ideally show units such as `mg/dL` once in the column header rather than inside every cell).
  - Serialize copy output in **two clipboard MIME flavors**:
    - `text/plain`: clean TSV (`\t` between columns, `\n` between rows) using raw unformatted values (`14.8`, not `14.8 mg/dL`). Apply standard quoting/escaping if any text cell contains tabs, newlines, or quotes.
    - `text/html`: minimal semantic `<table><tr><td>...</td></tr></table>` carrying display values without heavy inline layout wrappers, preserving row/column shape.
  - Include read-only and `QC-Verified` cells in copy output so users can export snapshots cleanly (copy never mutates them).
  - Announce copied dimensions through the polite live region (e.g., `"Copied 1 cell"` or `"Copied 5 rows by 4 columns"`).

---

### Pre-flight paste pipeline and reconciliation contract

Run all four checks before writing a single cell:
1. **Parse cleanly:** Prefer `text/html` table cells when present, otherwise `text/plain` TSV. Normalize `\r\n` / `\n` and strip Excel/Sheets' single trailing newline so it never creates a phantom row counted as clipped.
2. **Protect locked cells:** Skip every target cell with `aria-readonly="true"`.
3. **Bound to grid:** Separate in-bounds coordinates from overflow coordinates past the last row or rightmost column.
4. **Validate per cell:** Run each writable column's parser (stripping unambiguous whitespace, thousands separators, and a matching trailing unit if copied back from formatted text; rejecting mixed prose and out-of-range values).

Show one visible, dismissible **batch summary banner** (mirrored to a single persistent `aria-live="polite" aria-atomic="true"` region) with a direct **Undo paste** button, and briefly highlight the pasted rectangle (non-color outline/indicator cleared on next selection or dismiss) so reviewers can distinguish applied, skipped, and rejected cells.

Keep counts **mutually exclusive and arithmetically exact**:

`applied + skipped locked + clipped + rejected = R × C`

| User-reported scenario (`R × C = 20`) | Count breakdown | Summary banner copy (omit zero clauses) |
| --- | --- | --- |
| 5×4 pasted into last 2 columns (5+ rows available) | `10 applied + 10 clipped = 20` | `Pasted 10 cells; 10 cells past right edge ignored.` + **Undo paste** |
| 20 cells covering 3 `QC-Verified` cells (all valid, in bounds) | `17 applied + 3 locked skipped = 20` | `Pasted 17 cells; 3 QC-Verified locked cells skipped.` + **Undo paste** |
| 20 cells with 2 out-of-range values (unlocked, in bounds) | `18 applied + 2 rejected = 20` | `Pasted 18 cells; 2 errors in <Row/Col 1>, <Row/Col 2> (kept prior values).` + **Undo paste** |
| Combined in-bounds case (3 locked + 2 distinct unlocked invalid) | `15 applied + 3 locked skipped + 2 rejected = 20` | `Pasted 15 cells; 3 QC-Verified locked cells skipped; 2 errors in <Row/Col 1>, <Row/Col 2> (kept prior values).` + **Undo paste** |
| Clean 20-cell paste | `20 applied = 20` | `Pasted 20 cells.` + **Undo paste** |

---

### What to preserve and edge cases to verify

- **Preserve:** Keep `QC-Verified` cells readable in copy output and focusable in Navigation mode (`aria-readonly="true"`), and keep paste anchored consistently at the active cell or top-left corner of the selection extending rightward and downward.
- **Single cell copied, multi-cell range selected:** Paste into the **top-left cell only** (do not tile across specimens) and report `"Pasted 1 cell."`
- **Multi-cell `Delete` / `Backspace`:** Apply the same contract—skip `aria-readonly="true"` cells, clear only editable cells, push 1 atomic undo entry, and announce counts (including skipped locked cells).
- **Trailing newline check:** Confirm copying a 5×4 block from Excel does not produce a 6th blank row or false bottom-edge clip count.
- **Test matrix to run after fixing:**
  1. Copy `14.8 mg/dL` → inspect clipboard `text/plain` equals `14.8` and Excel parses it as numeric in a `SUM` formula.
  2. Paste 5×4 into the last 2 columns → verify 10 applied, 10 clipped reported, no silent drop.
  3. Paste over 3 `QC-Verified` cells → verify values remain unchanged, 3 skipped reported, and Undo never mutates them.
  4. Paste 20 cells with 2 invalid values → verify 18 apply, 2 retain old values with `aria-invalid="true"` + `aria-errormessage`, and exact coordinates appear in the banner.
  5. Press `Cmd+Z` once after each paste above → verify all modified cells revert, batch error markers clear, focus returns to the anchor cell, and live region announces the undo.
