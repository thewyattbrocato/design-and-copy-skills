All five behaviors stem from missing pre-write integrity checks, display-coupled serialization, and per-cell history entries. Below they are ranked from highest clinical/data-integrity and accessibility risk to lowest, with concrete defaults (no open forks) and exact reconciliation math for a `5 × 4` (`20`-cell) paste.

### 1. Overwriting `3` locked `QC-Verified` cells without protection *(Critical — Data & Audit Integrity)*
- **Impact:** Bulk paste silently mutates signed-off clinical records, breaking audit traceability and downstream assay outputs with zero warning.
- **Fix (concrete default):** Mark every `QC-Verified` cell `aria-readonly="true"` and **skip locked cells automatically** during paste (and `Delete`/`Backspace`). Do **not** offer a casual overwrite confirmation dialog inside paste; changing a verified value must go through an explicit unlock/re-verify workflow outside direct paste. Exclude skipped locked cells from the undo transaction so undo can never touch verified data.
- **Visual & ARIA cue:** Keep the original value untouched with a muted background and a non-color lock marker (padlock icon + `"Locked"` / `"QC-Verified"` label placed to the left of right-aligned figures so tabular alignment holds). Report `"3 locked QC-Verified cells skipped"` in the batch banner and live region.

### 2. `Cmd+Z` undoes only the bottom-right cell of a `20`-cell paste *(High — Recovery & Consistency)*
- **Impact:** Pushing one history entry per pasted cell leaves the worksheet in a partially reverted, inconsistent state after one `Cmd+Z` and forces 20 manual presses to recover from a single mis-paste.
- **Fix (concrete default):** Wrap every user intent—each single-cell edit commit, entire multi-cell paste, range `Delete`/`Backspace`, or fill—into **one atomic history transaction**:
  - Store `{ coord, oldValue, oldErrorState, newValue, newErrorState }` only for cells actually written (never skipped locked or clipped cells).
  - One `Cmd+Z` / `Ctrl+Z` (or **Undo paste** button click) reverts every written cell, removes only the error flags introduced by that batch, restores focus to the **paste anchor** (top-left of the pasted range, not bottom-right), and announces e.g. `"Undid paste of 18 cells"` via the polite live region.
  - Pair with symmetrical Redo (`Cmd+Shift+Z` / `Ctrl+Y`), clear the redo stack only when a new edit transaction is recorded, and enable/disable Undo and Redo controls from stack state with a quiet save/dirty indicator in the status bar. Keep native input undo inside active Edit mode, switching to grid undo after commit or cancel.

### 3. Generic `"Paste failed"` abort when `2` of `20` cells fail range validation *(High — Data Loss & Accessibility)*
- **Impact:** All-or-nothing rejection discards 18 valid values, forces error-prone manual re-entry, hides which 2 cells failed and why, and provides no screen-reader-accessible coordinate or rule feedback.
- **Fix (concrete default):** Parse and validate **every writable target cell individually** against the column's numeric/enum/range rules before writing. Apply valid writable cells atomically and use a **reject-and-keep-previous-value** policy on the 2 failing cells (safest clinical default so out-of-range or unparseable values such as `"N/A"` never enter calculations, QC checks, or exports).
- **Visual & ARIA cue:** Replace the generic auto-dismissing `"Paste failed"` toast with a **persistent, dismissible batch summary banner** docked directly below the toolbar (keeping any formula/detail bar immediately above column headers), mirrored to a single persistent visually hidden `aria-live="polite" aria-atomic="true"` region outside the scrolling rows. Mark each failed cell `aria-invalid="true"` with `aria-errormessage` pointing to readable copy naming the cell's row/column header and violated constraint, using a non-color marker (heavy/dashed border + warning icon/tag, not red tint alone). Make error coordinates in the banner clickable to jump focus straight to the first failing cell, and keep an inline **Undo paste** button visible. Flag downstream derived/summary cells stale rather than recalculating from rejected or corrupted inputs.

### 4. Silent right-edge clipping of a `5 × 4` block into the last 2 columns *(High — Silent Data Loss)*
- **Impact:** Columns 3 and 4 (`10` of `20` cells) vanish with no indication, creating silent partial records when analysts paste from Excel.
- **Fix (concrete default):** Map pasted rows and columns rightward and downward from the active focus cell (or top-left cell of the active selection), strictly bounded to existing grid dimensions—do **not** silently drop overflow and do **not** auto-append schema columns in a fixed assay worksheet. Apply only the in-bounds `5 × 2 = 10` cells (assuming all 5 rows fit vertically), leave the `10` out-of-bounds cells unapplied, visually highlight only the in-bounds pasted rectangle (quiet tint/outline that clears on next selection or dismiss), and explicitly report the clipped count: `"Pasted 10 cells; 10 cells past right edge ignored"`. If row overflow also occurs, count each out-of-bounds corner cell once so counts never double-count.

### 5. Copying `14.8 mg/dL` emits display text instead of raw numeric `14.8` *(Medium — Interoperability)*
- **Impact:** Pasting into Excel or Sheets treats `14.8 mg/dL` as text, breaking arithmetic formulas (`#VALUE!`) or causing `SUM`/`AVERAGE` ranges to silently omit the value.
- **Fix (concrete default):**
  - Write **two clipboard MIME flavors** on copy:
    - `text/plain`: clean **TSV** (`\t` between columns, `\n` between rows, standard quoting if values contain tabs, newlines, or quotes) containing **raw unformatted numbers** (`14.8`, no `mg/dL` suffix).
    - `text/html`: minimal semantic `<table><tr><td>…</td></tr></table>` (no heavy inline layout wrappers) carrying display values and preserving grid shape.
  - Display the unit (`mg/dL`) once in the column header (or caption if uniform) rather than repeating it inside every cell, right-align numeric values in `tabular-nums`, and keep Edit mode displaying raw `14.8` inside `<input type="text" inputmode="decimal">` (avoid `<input type="number">` scroll-wheel mutations and spin buttons).
  - Announce copied dimensions via the polite live region (e.g., `"Copied 1 cell"` or `"Copied 5 rows by 4 columns"`).

---

### Exact Paste Reconciliation (All `R × C = 20` Scenarios)

Use mutually exclusive counts so `applied + skipped locked + rejected errors + clipped === R × C` and omit zero-count clauses on clean pastes (e.g., `"Pasted 20 cells"` + **Undo paste**):

| Scenario (`5 × 4` = 20 cells) | Applied | Locked skipped | Rejected errors | Clipped | Banner & polite live-region summary |
| --- | ---: | ---: | ---: | ---: | --- |
| Pasted into last 2 columns (all rows fit, editable & valid) | 10 | 0 | 0 | 10 | `Pasted 10 cells; 10 cells past right edge ignored` |
| In bounds, `3` `QC-Verified` cells (writable cells valid) | 17 | 3 | 0 | 0 | `Pasted 17 cells; 3 locked QC-Verified cells skipped` |
| In bounds, `2` cells fail range validation (none locked) | 18 | 0 | 2 | 0 | `Pasted 18 cells; 2 errors (previous values kept) in <row/col 1>, <row/col 2>` |
| Combined in bounds (`3` locked + `2` invalid) | 15 | 3 | 2 | 0 | `Pasted 15 cells; 3 locked QC-Verified cells skipped; 2 errors (previous values kept) in <row/col 1>, <row/col 2>` |

*(Always identify error coordinates by the row and column headers unless a spreadsheet column-letter bar is rendered.)*

### Additional Paste Hygiene Checks
- **Excel/Sheets line endings:** Parse both `text/html` tables and `text/plain` TSV, normalizing `\r\n` and stripping a single trailing newline so a 5-row Excel copy never counts a phantom 6th row as overflow.
- **Single-cell copy pasted onto a multi-cell selection:** Default to pasting once into the **top-left cell** of the selection and reporting `"Pasted 1 cell"` rather than tiling one patient/assay value across multiple rows.
- **Formatted inbound text & units:** Strip unambiguous spaces and thousands separators during numeric parsing, but **reject mixed prose or mismatched unit suffixes** so a value from a different unit column is never coerced into `mg/dL` silently.

### What to Preserve
- Keep `QC-Verified` cells **focusable in Navigation mode** and **included in copy output** (read-only for edits/pastes, never hidden from screen readers or snapshot exports).
- Keep strict per-column range validation active rather than weakening rules to make bulk pastes succeed.
- Keep spreadsheet-compatible TSV/HTML paste ingestion and formatted display presentation (numeric precision, unit clarity via headers) separate from stored raw values.
