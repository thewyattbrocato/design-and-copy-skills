### 1. Risk ranking (highest to lowest)

Ranked from highest data-integrity and operational risk to lowest:

| Rank | Severity | Reported failure | Why it ranks here |
| --- | --- | --- | --- |
| **1** | Critical | **Pasting overwrites locked `Weekly Cap` (F) and `Overtime Calc` (G) formulas** | Silent, structural corruption. Replacing formulas with pasted literals permanently breaks automatic overtime and cap tracking for those rows, even after coordinators later fix shift hours. |
| **2** | High | **Pasting `'TBD'` or `'-4'` into numeric `Shift Hours` saves raw garbage** | Silent data corruption that immediately poisons downstream `Weekly Cap` and `Overtime Calc` results (e.g., negative hours masking overtime, text breaking sums) with no error state or rollback. Ranked below #1 because formulas remain intact once bad values are corrected. |
| **3** | High | **Overflow cells past the last row or rightmost column vanish silently** | Silent partial write / data loss. Coordinators believe the full 4×5 block landed while trailing shifts or columns were dropped with no warning, creating hidden coverage gaps. Ranked below #1–#2 because in-bounds cells stay valid. |
| **4** | Medium-High | **Undo records 1 entry per cell (20 `Ctrl+Z` presses for one 4×5 paste)** | Breaks error recovery. Coordinators lose count mid-undo and leave behind half-reverted schedules or accidentally undo earlier unrelated edits—amplifying failures #1–#3 without corrupting data on its own. |
| **5** | Medium | **Copy emits `'$42.50 / hr'`, which Excel treats as plain text** | Breaks round-trip Excel workflows and downstream spreadsheet formulas. Ranked lowest because it does not silently corrupt Alderbrook's source-of-truth grid, and Excel surfaces text parsing problems visibly (left alignment / ignored `SUM` cells). |

**Preserve:** Direct Excel multi-cell paste, read-only cells staying keyboard-focusable in Navigation mode and readable in Copy output, and keeping human-readable formatting in the UI layer (moving `$/hr` once into the column header) decoupled from raw stored numbers.

---

### 2. Behavioral specification

Commit to one concrete default for every decision below so engineering, QA, and ops have a single contract.

#### Copy (dual-MIME clipboard serialization)
- Write two clipboard flavors on `Ctrl/Cmd+C` (never mutate read-only cells):
  - `text/plain`: Clean TSV (`\t` between columns, `\n` between rows) containing **raw unformatted model values** for numeric columns—for example `42.5`, not `'$42.50 / hr'`. Quote/escape values containing tabs, newlines, or double quotes using standard TSV/CSV quoting rules.
  - `text/html`: Minimal semantic `<table><tr><td>...</td></tr></table>` without heavy layout wrappers, carrying display values and preserving exact row/column shape.
- Display the unit or currency **once in the column header** (e.g., `Hourly Rate ($/hr)`) rather than repeating trailing labels inside each cell.
- Include locked calculated columns (`Weekly Cap`, `Overtime Calc`) in copied selections as evaluated numeric values so coordinators can export clean snapshots to Excel.
- Announce copied dimensions through a single persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside scrolling rows (e.g., `"Copied 4 rows by 5 columns"`). Do not spam routine arrow-key movement.

#### Paste (bounded, non-destructive, summarized)
- **Parse:** Read `text/html` table structure when present, otherwise `text/plain` TSV. Normalize `\r\n`, `\n`, and trailing empty newlines appended by Excel/Sheets so phantom blank rows are not created.
- **Anchor:** Map incoming rows and columns rightward and downward starting at the active focus cell (or top-left corner of the active contiguous selection) using the clipboard block's exact `R × C` shape.
- **Protect locked columns:** Mark every cell in `Weekly Cap` (F), `Overtime Calc` (G), and any other calculated/locked column with `aria-readonly="true"`, a muted surface, and a non-color lock marker (padlock icon plus `"Locked"` note in the column header or detail/formula bar). Keep them focusable in Navigation mode so assistive tech reads their value and formula, block edit triggers (`Enter`, `F2`, printable keys, double-click, `Delete`/`Backspace`), and **skip them during paste** without overwriting formulas.
- **Bound to grid dimensions (fixed bounds):** Never auto-expand rows or columns silently during paste. Map only to existing `(row, col)` coordinates; leave out-of-bounds trailing values unapplied and count them as clipped.
- **Summarize in one batch banner (mirrored to the polite live region):**
  - Show a single dismissible banner covering mutually exclusive counts that sum strictly to the pasted block's `R × C` total: `applied + skipped locked + clipped + rejected = R × C`.
  - Omit zero-count clauses on clean pastes (e.g., `"Pasted 8 cells"` plus **Undo paste**).
  - When errors occur, list exact coordinates (e.g., `"2 rejected in D3, E4"`), clickable to move focus directly to the first flagged cell.
  - Include a direct **Undo paste** button in the banner.
  - Briefly highlight the in-bounds pasted rectangle (tint plus subtle outer outline) until the next selection change or banner dismissal so coordinators can distinguish applied cells, untouched locked cells, and error flags at a glance.

> **Worked arithmetic example** — A 4-row × 5-column paste (20 cells total) anchored at `D2` in a grid whose rightmost column is `G` (`D`–`E` editable, `F`–`G` locked), with `'TBD'` landing on `D3` and `'-4'` on `E4`:
> - `6` applied (writable cells in `D2:E5` excluding the 2 rejected cells)
> - `8` skipped locked (`F2:G5`, formulas untouched)
> - `4` clipped past right edge (overflow column `H` ignored)
> - `2` rejected (`D3` `'TBD'`, `E4` `'-4'` — prior values restored and flagged)
> - **Check:** `6 + 8 + 4 + 2 = 20`. Banner reads: `"Pasted 6 cells · 8 locked cells skipped · 4 cells past right edge ignored · 2 rejected in D3, E4"` with **Undo paste**.

#### Validation (reject-and-restore before recalculation)
Apply a single four-step pre-write pipeline for every cell before mutating grid state or running formulas:

1. **Normalize harmless formatting:** For numeric columns, trim whitespace and strip unambiguous leading currency symbols (`$`) and thousands separators (`,`) before parsing.
2. **Validate strictly per column schema:** Enforce type, non-negativity, and any column-configured min/max bounds or allowed enums on every writable cell individually. For `Shift Hours`, reject mixed prose (`'TBD'`), strings with unparseable unit suffixes, and negative numbers (`'-4'`).
3. **Reject-and-restore policy:** Do **not** persist invalid values into the grid or feed them into formulas. Restore the cell's prior valid value (or leave blank if previously empty), set `aria-invalid="true"`, and link `aria-errormessage` to concise text stating what was rejected, the rule violated, and what was kept (e.g., `"D3: Rejected 'TBD' — enter a non-negative number (kept 8)"`). Use a non-color error indicator (dashed/heavy border plus icon or badge text) rather than red tint alone.
4. **Recalculate atomically from clean data only:** Recompute `Weekly Cap` (F) and `Overtime Calc` (G) once at the end of the paste commit using only accepted values and restored prior values. Clear a cell's paste-rejection flag automatically when the coordinator edits the cell, pastes a valid replacement, dismisses the error, or clicks **Undo paste**.

*(Single-cell manual edit alignment: keep numeric editors as `<input type="text" inputmode="decimal">` showing raw unformatted values, and guard `Escape` with a `cancelling` flag so blur-on-unmount never commits a cancelled draft and focus returns to the host `gridcell`.)*

#### Atomic undo and redo
- **One transaction per user intent:** Push a single history entry for each committed single-cell edit, entire multi-cell paste, range `Delete`/`Backspace` clear, or bulk fill—never one entry per cell. Reverting the 4×5 paste takes **1** `Ctrl/Cmd+Z` (or 1 click on **Undo paste**).
- **Transaction payload:** Record `{ coord, oldValue, oldErrorState, newValue, newErrorState }` strictly for **touched writable cells** (cells whose values or error flags changed). Exclude skipped locked cells (`F`, `G`) and clipped out-of-bounds cells so undo can never touch formulas or invalid coordinates.
- **Undo behavior:** Restore every touched cell's `oldValue` and `oldErrorState` in one batch, clear rejection flags added by the reverted paste, recalculate `Weekly Cap` and `Overtime Calc` once, return focus to the paste anchor cell, and announce via the polite live region (e.g., `"Undid paste of 6 cells"`).
- **Redo behavior:** Support `Ctrl/Cmd+Shift+Z` and `Ctrl+Y` with symmetrical restoration and recalculation. Clear the redo stack only when a new committed transaction is pushed.
- **Controls & state:** Keep Undo/Redo buttons visibly enabled/disabled based on stack availability (no dead clicks), alongside a quiet dirty/save indicator so coordinators know whether reverted changes are saved or pending.

---

### 3. Verification checklist (bug → fix)

| Reported bug | Post-fix acceptance check |
| --- | --- |
| 4×5 paste at D overwrites F & G formulas | `F` and `G` stay `aria-readonly="true"` with formulas intact; banner reports skipped locked count; totals recalculate only from accepted writable cells. |
| Overflow cells vanish silently | No out-of-bounds rows/cols added or silently dropped; banner and live region report exact clipped count and edge direction. |
| `'TBD'` / `'-4'` saved to `Shift Hours` | Prior valid values (or blank) stay in place; affected cells carry `aria-invalid="true"`, `aria-errormessage`, non-color error marker, and exact coordinate in banner. |
| 20 `Ctrl+Z` presses to revert one paste | Single `Ctrl/Cmd+Z` or **Undo paste** reverts the entire batch, clears its error flags, updates formulas, and returns focus to the anchor cell. |
| Copy emits `'$42.50 / hr'` as text in Excel | `text/plain` TSV emits raw `42.5` (parses as numeric in Excel/Sheets); header shows `($/hr)` once; live region announces copied dimensions. |
