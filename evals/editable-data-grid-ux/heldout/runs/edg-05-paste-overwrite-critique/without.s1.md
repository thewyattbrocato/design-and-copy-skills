### Risk Ranking

These five bugs compound into a single failure loop: a bad paste silently corrupts formulas and inputs, drops overflow shifts, resists clean rollback, and breaks the round-trip back to Excel. Ranked by **severity × silence × reversibility × clinical/payroll impact**:

| Rank | Failure | Severity | Why it ranks here |
| --- | --- | --- | --- |
| **1** | **Locked formula columns overwritten** (`Weekly Cap`, `Overtime Calc` in F–G) | **Critical** | Destroys **calculation logic**, not just data. Static text silently replaces live formulas, so future edits stop updating caps and overtime—creating payroll errors, labor-compliance exposure, and unflagged shift fatigue/patient-safety risk. Hardest to notice and hardest to repair after the fact. |
| **2** | **Invalid values saved** (`'TBD'`, `'-4'` in `Shift Hours`) | **High** | Silently corrupts source inputs that feed downstream formulas. Even after F–G are locked, `'TBD'` breaks numeric sums (`NaN`/ignored rows, hiding unscheduled coverage) and `'-4'` actively subtracts hours, masking overtime. Ranked below #1 because fixing the input restores correct math immediately. |
| **3** | **Silent boundary truncation** (past last visible row or rightmost column) | **High** | Causes **silent partial writes / dropped shifts**. Coordinators walk away believing the full paste succeeded, risking unfilled clinic shifts and out-of-sync rosters. Ranked below #1–#2 because existing grid records and formulas remain intact. |
| **4** | **Per-cell undo stack** (20 `Ctrl+Z` presses for one 4×5 paste) | **Medium** *(risk multiplier)* | Doesn't corrupt data on its own, but breaks recovery when #1–#3 happen. Coordinators often stop mid-undo, leaving a partially reverted hybrid schedule that is harder to audit than either before or after. |
| **5** | **Display-formatted copy strings** (`'$42.50 / hr'` pasted into Excel) | **Low–Medium** | Doesn't corrupt the grid's own database directly, and Excel makes text formatting visible (left-aligned). Still causes manual cleanup and quiet Excel risk (`SUM()` silently skips text cells, undercounting totals). |

---

### Behavioral Specification

#### 1. Copy (Grid → Clipboard / Excel)

- **Separate display from clipboard/storage:** Format symbols and unit suffixes (`$`, `,`, `/ hr`, `hrs`) only in the UI renderer. Put units in column headers (e.g., `Hourly Rate ($/hr)`), never inside copied cell text.
- **`text/plain` as raw TSV:**
  - Delimit columns with `\t` and rows with `\r\n` (standard Excel line endings).
  - Emit raw unformatted numbers at full stored precision (`42.5`, not `$42.50 / hr`; `7.5`, not `7.5 hrs`).
  - Emit dates in unambiguous ISO `YYYY-MM-DD`, booleans as `TRUE`/`FALSE`, and empty/null values as `""` (never `"—"` or `"N/A"`).
  - Quote cells containing tabs, newlines, or quotes (RFC 4180 style).
- **Clean `text/html` payload (critical for Excel):** Excel **prefers `text/html` over `text/plain`** when both are present. If `text/html` renders `<td>$42.50 / hr</td>`, Excel still imports plain text even if `text/plain` is clean. Every `<td>` must contain the raw numeric value (optional `mso-number-format` style hint only, no unit labels).
- **Optional internal payload:** Attach a custom MIME type (e.g., `application/x-alderbrook-grid+json`) carrying `colId`, data type, and read-only flags for lossless in-app copy/paste without affecting external apps.
- **Locked formula columns on copy:** Include their **computed raw numeric values** (not internal formula syntax).
- **Shortcuts & feedback:**
  - `Ctrl/Cmd+C`: raw values without headers.
  - `Ctrl/Cmd+Shift+C`: include header row (with unit labels in headers).
  - Toast: `"Copied 20 cells (4 cols × 5 rows)."`

---

#### 2. Paste (Excel / Internal → Grid)

Run paste as a **pre-flight → confirm if overflow → atomic commit → recompute** pipeline. Do not mutate any cell until classification finishes.

1. **Parse & normalize clipboard:**
   - Read `text/plain` TSV (handle `\r\n`, `\n`, `\r`, quoted multiline cells). Strip the single trailing newline Excel appends so it never creates a phantom blank row.
   - Determine paste dimensions `(rows × cols)` from anchor cell `(startRow, startCol)`.
   - Never evaluate pasted strings starting with `=` as formulas; treat them as plain text (or reject in numeric columns).
2. **Preserve column alignment & protect locked columns:**
   - Map source columns **1:1** to grid columns by offset from the anchor cell (`src col 0 → D`, `1 → E`, `2 → F`, `3 → G`). **Never shift** pasted columns around locked columns—that silently writes values into the wrong fields.
   - **Mixed block (editable + locked):** Skip locked formula columns (`Weekly Cap`, `Overtime Calc`) in-place, preserving their formulas intact, and commit valid editable cells.
   - **All-locked target:** Block completely (0 writes, no undo entry) and show an error toast: `"Can't paste into locked formula columns (Weekly Cap, Overtime Calc)."`
3. **Handle out-of-bounds & hidden rows explicitly:**
   - **Strip trailing all-empty rows/columns** before checking bounds so sloppy Excel selections don't trigger false warnings.
   - **Virtualized (off-screen) rows** that still exist in the dataset: write normally; do not clip at the viewport edge.
   - **Active filters / collapsed groups:** Target **only visible rows**—never silently overwrite filtered-out staff records. Report skipped hidden rows explicitly if any.
   - **Non-empty cells past the rightmost column or last dataset row:** Never silently discard them. Pause **before committing** with a confirmation modal:
     - *Example (fixed roster):* `"Paste has 7 rows, but only 5 fit below row 12. 2 rows (10 cells) will be skipped."` → Actions: **`Cancel`** (default) | **`Paste fitting cells`**.
     - *Example (rightmost column):* `"Paste is 2 columns wider than the grid. Columns beyond G won't be pasted."` → Actions: **`Cancel`** (default) | **`Paste fitting columns`**.
     - If ops enables dynamic row creation for shift blocks, add an explicit **`Add 2 rows and paste`** option rather than auto-appending silently.
4. **Trace of the reported 4×5 paste starting at column D** (`D:G`, 20 cells, with `'TBD'` and `'-4'` in D–E):
   - `10` cells in `F–G` → skipped (locked formulas preserved).
   - `2` cells in `D–E` (`'TBD'`, `'-4'`) → rejected (previous valid values kept, flagged for review).
   - `8` valid cells in `D–E` → committed atomically as **1 undo entry**.
   - `Weekly Cap` and `Overtime Calc` recalculate synchronously on the affected rows.
   - Notice (stays visible 8–10s or until dismissed): `"Updated 8 cells. Skipped 10 locked cells (Weekly Cap, Overtime Calc). Rejected 2 invalid cells (kept previous values). [Review] [Undo]"`
5. **Single-cell fill & read-only periods:**
   - If clipboard is `1×1` and multiple cells are selected, fill all editable cells in the selection as **1 undo entry** (same lock and validation rules).
   - If the target period/week is finalized/locked for payroll, block the entire paste with zero writes.

---

#### 3. Validation (Parse → Validate → Flag)

Enforce every rule in **both the client grid and the server API/DB** (never trust client-only checks).

- **Two-step parsing per column type:**
  - Trim leading/trailing whitespace.
  - **Currency (`Hourly Rate`):** Accept `42.5`, `42.50`, `$42.50`, `$1,200.00` → store numeric `42.5` / `1200`. Reject ambiguous trailing unit text (e.g., `"/ hr"`, `"/ day"`) rather than guessing units.
  - **Numeric (`Shift Hours`):** Accept finite numbers (`0`, `7.5`, `8.00`). Reject non-numeric tokens (`"TBD"`, `"N/A"`, `"open"`), `NaN`, and `Infinity`.
  - **Operational note on `"TBD"`:** If coordinators genuinely need to track unestimated/unassigned shifts, add a separate **Shift Status** enum (`Confirmed`, `Open`, `TBD`) rather than storing text inside numeric `Shift Hours`.
  - **Blank cell `""`:** Define explicitly as clearing an editable cell to `null` (included in Undo). Never coerce `null` to `NaN` in sums; treat as `0` only where business rules allow.
- **Domain constraints (confirm exact thresholds with Alderbrook ops):**
  - **Hard errors (reject value, preserve previous valid cell):**
    - `Shift Hours < 0` (e.g., `-4`).
    - `Shift Hours > 24` per single shift (or clinic max, e.g., `16`).
    - Non-numeric text in numeric/currency columns.
  - **Soft warnings (save value, flag for review):**
    - Shift duration `> 12` hours.
    - Row total exceeding `Weekly Cap` (legitimate overtime can exist—show amber warning on `Overtime Calc` instead of blocking entry).
    - Non-quarter-hour decimals (e.g., `7.33`) if payroll rounds to `0.25`-hr increments.
- **Error UX (never silently fail, never pollute saved state):**
  - **Keep the previous valid value** in storage and downstream formulas.
  - Mark each rejected cell with a **non-color-only error indicator** (red border + alert icon + `aria-live="polite"` announcement).
  - Tooltip/popover explains **(1) rejected value, (2) rule violated, (3) value preserved**:
    - `"Shift Hours must be 0–24. Rejected 'TBD'; kept 8.0."`
    - `"Shift Hours can't be negative. Rejected '-4'; kept 6.5."`
  - Clicking **`[Review]`** on the post-paste banner steps through every rejected cell (or lists `Row · Column · Rejected → Reason · Kept`).
  - Error markers clear on the next valid edit, **Undo**, or explicit dismiss.
  - Soft warnings use a distinct amber border + warning triangle icon with tooltip (e.g., `"Exceeds 40 hr Weekly Cap by 4.5 hrs."`).

---

#### 4. Undo & Redo (Atomic Paste Transactions)

- **1 paste = 1 history entry:** Group all mutations from a paste into a single command (`batchId`) storing only cells where `beforeValue !== afterValue`.
  - `Ctrl/Cmd+Z` reverts **all** committed cells in that paste in a single step (1 press, not 20).
  - `Ctrl/Cmd+Shift+Z` / `Ctrl+Y` reapplies the full batch in a single step.
- **Key by stable IDs, not viewport coordinates:** Store `{ rowId, colId, beforeValue, afterValue }`—never `(rowIndex, colIndex)`—so sorting, filtering, or inserting a row before pressing Undo never reverts the wrong clinician's shift.
- **Recompute derived columns on Undo/Redo:** Never snapshot/restore cached `Weekly Cap` or `Overtime Calc` values; always recalculate from the restored source cells so formulas stay consistent.
- **Keep the history stack clean (do NOT record):**
  - Fully blocked pastes (0 cells written—all locked, cancelled overflow, or all invalid).
  - Unchanged no-op cells (`beforeValue === afterValue`).
  - Skipped locked columns or rejected invalid cells.
  - Non-mutating actions (copy, selection, sort, filter, scroll).
- **UI cleanup & visual confirmation:**
  - Undoing a paste clears any lingering rejected-cell badges created by that paste and re-selects the reverted range so the coordinator can see everything snap back.
  - Toast: `"Undid paste (8 cells restored) · Redo"`.
- **Persistence & concurrency:**
  - Send both paste and undo as a **single atomic backend transaction** (with `batchId` and row/cell version check)—never 20 separate PATCH requests.
  - If another coordinator edited a cell in that batch before Undo, **do not silently overwrite their change**; skip the conflicted cell and alert the user (`"1 cell was updated by another user; reverted 7 of 8 cells."`).
  - Retain 50–100 commands per session and attach `batchId`, actor, and timestamp to the audit log so payroll reviews can trace bulk edits.

---

### Paste Outcome Matrix

| Scenario | Grid write | Undo entry | Derived formulas (`F–G`) | Feedback |
| --- | --- | --- | --- | --- |
| Clean editable block (all valid, in bounds) | Commit all changed cells | **1 batch** | Recompute affected rows | Toast: `"Updated N cells · Undo"` |
| Mixed block spanning locked `F–G` | Commit valid editable; skip `F–G` in-place | **1 batch** (editable diffs only) | Preserved; recompute affected rows | Persistent toast with skipped column names + `Undo` |
| Contains invalid values (`'TBD'`, `'-4'`) | Commit valid cells; keep prior values on invalid cells | **1 batch** (valid diffs only) | Recompute from valid values only | Persistent toast + cell error badges + `[Review] [Undo]` |
| Target is exclusively locked columns | **None** | None | Unchanged | Error toast naming locked columns |
| All pasted cells fail validation | **None** | None | Unchanged | Error toast + cell badges + `[Review]` |
| Non-empty overflow past row/column edge | Wait for user confirmation (`Cancel` default) | 1 batch only if confirmed | Recompute only if confirmed | Modal stating exact dropped rows/cols & cell count |
| Empty trailing cells from Excel newline | Strip before checks | Only if valid cells change | Recompute affected rows | No overflow warning |
| Soft-warning threshold hit (`>12h`, overtime) | Commit cell | **1 batch** | Recompute affected rows | Amber badge + tooltip; no block |
| Identical values pasted (no-op) | **None** | None | Unchanged | Subtle notice: `"No cells changed"` |

---

### Recommended Build Order

1. **Block writes to locked formula columns** (Rank 1) + enforce server-side immutability on `F–G`.
2. **Add atomic batch undo/redo** (Rank 4) alongside **server-side + client parse/validate** (Rank 2)—building validation and undo on the same `PasteBatch` pipeline prevents double work.
3. **Add pre-flight boundary & filter checks** (Rank 3) with the overflow confirmation dialog.
4. **Strip display formatting from `text/plain` and `text/html` copy payloads** (Rank 5) and add header-copy (`Ctrl/Cmd+Shift+C`).
