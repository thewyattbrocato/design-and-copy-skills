The root cause across all five bugs is the same: **the grid couples display formatting to stored values and writes pasted cells one by one without a transaction boundary.** Fixes should replace ad hoc cell writes with a single paste pipeline: **Parse → Map → Validate → Confirm/Abort → Atomic Commit (1 Undo Entry) → Feedback**.

---

## 1. Risk Ranking

| Rank | Failure | Severity | Why it ranks here |
| --- | --- | --- | --- |
| **1** | **Silently overwriting locked formula columns (`Weekly Cap`, `Overtime Calc`)** | **Critical** | Destroys the *guardrail/calculation layer* itself, not just a single input. Pasted text looks like a real value, so payroll errors, missed overtime, and staffing-cap/fatigue violations persist invisibly—and later valid edits stop recalculating. |
| **2** | **Saving invalid values (`'TBD'`, `'-4'`) into `Shift Hours`** | **High** | Silently poisons source-of-truth scheduling math. Negative hours (`'-4'`) can erase overtime or create fake weekly-cap headroom; non-numeric strings (`'TBD'`) cause `NaN`, skipped sums, or broken payroll exports. Ranks just below #1 because intact formulas still work on valid rows and bad tokens are easier to detect in audits. |
| **3** | **Silent truncation past row/column boundaries** | **High** | Causes invisible data loss and split-brain schedules: coordinators believe the entire Excel block landed while extra shifts or rightmost days/columns vanish, risking unstaffed clinic slots. Ranks below #1–#2 because untouched cells keep valid prior state instead of turning into corrupted formulas/values. |
| **4** | **Per-cell undo history (20 `Ctrl+Z` presses for one paste)** | **Medium–High** | Doesn't corrupt data alone, but **amplifies Ranks 1–3 into partial-corruption outages**. Coordinators press `Ctrl+Z` once, think undo failed or only fixed one cell, stop, and leave a half-reverted schedule—while a few large pastes evict earlier history. |
| **5** | **Copying display strings (`'$42.50 / hr'`) breaks Excel parsing** | **Medium** | Fails *loudly* in Excel (text-aligned, `#VALUE!` or ignored in `SUM`) and never corrupts the Alderbrook source grid. Still drives painful manual retyping and hacky spreadsheet formulas, which indirectly re-introduces paste errors. |

---

## 2. Target Behavioral Specification

### A. Copy (Excel Round-Trip Fidelity)

**Rule:** Store raw typed data separately from display formatting. Render units (`$`, `/ hr`, `hrs`, warning badges) in cell UI—ideally putting units in the column header (`Hourly Rate ($/hr)`)—never in the copied value string.

Write multiple representations on copy:

| Clipboard Channel | Content | Purpose |
| --- | --- | --- |
| `text/plain` (TSV) | Raw values, tab-delimited, `\r\n` rows: `42.50`, `8`, `2026-12-28`, `""` for empty. No `$`, `/ hr`, `OT`, icons, or non-breaking spaces. | Excel, Sheets, and text editors parse numbers and dates natively. |
| `text/html` | Clean `<table>` with raw numeric text and Excel format hints (e.g., `style="mso-number-format:'\$#,##0.00'"`). | Gives Excel both visual currency/date formatting *and* true numeric cells for `SUM`/multiplication. |
| Internal metadata (e.g., `data-alderbrook-grid` attribute or in-memory token tied to clipboard hash) | `colKey`, `dataType`, `sourceType` (`input` vs `formula`), full unrounded precision. | Lets grid-to-grid pastes detect formula columns and preserve precision without relying on restricted custom OS MIME types. |

Additional copy rules:
- **Formula columns on copy:** Emit the **computed numeric value** (not internal formula syntax), tagged `sourceType: "formula"` in internal metadata.
- **Headers:** Default `Ctrl/Cmd+C` copies data cells only. Expose **Copy with headers** (`Ctrl/Cmd+Shift+C` or context menu) so re-pasting rows doesn't shift headers into data.
- **Blank cells & shape:** Preserve empty strings so rectangular TSV alignment survives round-trips.
- **Untrusted text exports:** For free-text cells (e.g., notes—*not* numeric columns), neutralize leading `=`, `+`, `@` (and dangerous non-numeric `-` strings) during CSV/Excel export to prevent spreadsheet formula injection, while leaving actual negative numbers raw.

---

### B. Paste & Boundary Handling

**Parsing (before mapping):**
- Parse Excel TSV from `text/plain` (handling quoted cells with embedded newlines), normalize `\r\n`/`\n`, and **strip Excel's single trailing newline** so copying 5 rows doesn't trigger a phantom 6th-row overflow.
- Single copied cell pasted across a selected multi-cell range fills the selection (standard spreadsheet behavior); otherwise anchor at the active cell (`top-left`).
- **Virtualization rule:** Resolve targets against the **logical dataset**, never currently mounted DOM rows—off-screen scrolled rows are *not* past the end of the grid.

**Locked / Formula Columns (`Weekly Cap`, `Overtime Calc`):**
- **Hard invariant:** Paste **never** overwrites a locked or formula column's definition or value.
- **Skip in place—never compact/shift:** When a 4-column paste starts at `D` and spans locked `F–G`, map source columns positionally (`D→D`, `E→E`, `F→skipped`, `G→skipped`). Never shift source column `F` into `H`, which silently misaligns schedule data.
- **All target cells locked:** Block completely (`0` changes) with message: `"Can't paste here: 'Weekly Cap' and 'Overtime Calc' are calculated columns."`
- **Mixed span (editable + locked):** Show a lightweight pre-commit confirmation showing column mapping (`D–E: update` · `F–G: skip (calculated)`), with **`Paste editable only`** (primary, `Enter`) and **`Cancel`**. *(Keep this prompt on by default so accidental column offsets are caught before write; if frequent intentional round-trips create friction, add a separate explicit "Paste editable columns" mode later—never silent skipping.)*
- **Recalculation:** After editable inputs commit, recalculate `Weekly Cap` and `Overtime Calc` immediately from the live formulas.
- **Visual signifiers:** Lock icon + distinct background on formula column headers and cells; subtle hatch/highlight on skipped cells in paste preview.

**Row & Column Boundaries (Zero Silent Truncation):**
- **Horizontal overflow (past rightmost column):** Block the entire paste by default (`0` changes)—never auto-create columns in a typed staffing schema and never silently drop trailing days/roles. Show exact dimensions: `"Paste is 4 columns wide, but only 2 columns remain from column D ('Thu'–'Fri'). Nothing was changed."` Offer **`Paste fitting columns (D–E)`** only as an explicit user choice.
- **Vertical overflow (past last row):** Never silently drop extra rows or silently append orphan shift rows.
  - If the schema supports adding rows (e.g., open-shift slots): prompt with **`Add N rows & paste`**, **`Paste first M rows only`**, or **`Cancel`**.
  - If rows are fixed (e.g., clinician roster): block by default with exact overflow count and offer explicit **`Paste first M rows only`** confirmation.
- **Filters & Pagination:** Target **visible rows only** when filtered (never mutate hidden filtered-out rows invisibly) and stop at the page boundary when paginated rather than mutating off-page records. Exclude hidden columns from silent writes; warn if the paste range spans hidden columns.

---

### C. Validation & Error Handling

Define validation once per column schema (`type`, `min`, `max`, `precision`, `allowNull`, `parser`, `formatter`), enforced **identically on client and server** (batch paste endpoint runs inside a DB transaction and returns structured `{ rowId, colKey, rawValue, code, message }` errors).

| Tier | Examples | Action |
| --- | --- | --- |
| **Hard error** (reject write) | `'TBD'`, `'N/A'`, `NaN`/`Infinity`, negative hours (`'-4'`), out-of-range shift (e.g., `> 24` hrs; configurable per clinic rule), excess decimal precision, locked cell, boundary overflow | Never save raw text or invalid numbers. Preserve previous valid value. |
| **Soft warning** (allow write + flag) | Valid numeric shift exceeding operational policy (e.g., `14` hrs, weekly total over `Weekly Cap`, triggers `Overtime Calc`) | Commit numeric value, recalculate formulas, display amber badge/tooltip—do not block legitimate emergency coverage edits. |
| **Benign normalization** | Leading/trailing whitespace, `$` and thousands commas in currency columns, `"8.00"` → `8` | Parse to canonical typed value. Define `blank` (`""`) explicitly per column (`null`/unassigned vs required error—never silently coerce blank to `0`). |

*(Workflow note: If coordinators actually need to mark shifts as `'TBD'`, give them a dedicated `Shift Status` enum column—don't overload numeric `Shift Hours`.)*

**Validation Atomicity (Default = All-or-Nothing):**
- Validate every writable cell *before* modifying state.
- If **any** cell has a hard error, commit **zero** cells by default and keep all prior values intact.
- Show an actionable error summary naming offending cells and reasons (e.g., `"Paste blocked — 2 invalid values in 'Shift Hours': D4 ('TBD'), E5 ('-4'). Nothing was changed."`).
- Offer one explicit escape hatch for large pastes: **`Paste valid cells only (keep old values for 2 invalid)`**. If chosen, valid cells commit as **1 atomic undo transaction** while invalid cells retain their previous values and are highlighted.

---

### D. Undo & Redo (Atomic Transactions)

**Rule:** **1 user paste action = 1 undo history entry**, regardless of whether it touches 1 cell or 200 cells. Apply the same rule to drag-fill, multi-cell delete, and committed single-cell edits (while native text undo handles keystrokes inside an active inline editor prior to commit).

**Delta record schema:**
```json
{
  "id": "tx_01J...",
  "label": "Paste 6 cells (D2:E4)",
  "changes": [
    { "rowId": "shift_104", "colKey": "thu_hours", "before": 8, "after": 6, "baseVersion": 12 }
  ]
}
```

Key requirements:
- **Stable keys:** Store deltas by `(rowId, colKey)`, never visual `(rowIndex, colIndex)`, so sorting or filtering after a paste can't undo values onto the wrong clinician.
- **Minimal diff:** Record *only* cells that actually changed (`before !== after`). Exclude locked/skipped cells, invalid rejected cells, and derived formula outputs (`Weekly Cap`, `Overtime Calc` re-derive automatically on undo/redo).
- **No-ops & aborted pastes:** Blocked pastes (overflow, all-locked, validation failure) and pastes changing 0 cells push **nothing** onto the undo stack and do **not** clear the redo stack.
- **One-press reversal:** `Ctrl/Cmd+Z` reverts all `changes` together, recalculates formula columns, highlights the restored range, and shows a toast (`"Undid paste of 6 cells (D2:E4)"`). `Ctrl/Cmd+Y` / `Ctrl/Cmd+Shift+Z` re-applies the batch.
- **Toast parity:** Every successful paste shows a summary toast with an inline **`Undo`** button wired to that exact transaction: `"Updated 6 cells · Skipped 8 locked (F–G) · Kept old values for 2 invalid (D4, E5) [Undo]"`.
- **Single-batch server sync & concurrency:** Undo dispatches one batch patch request (never 20 separate PATCH calls). Check `baseVersion`/ETag per row—if another coordinator edited a cell in the meantime, surface the conflict instead of silently clobbering their change.
- **Bounded by memory/transactions:** Cap by transaction count (e.g., 50–100 actions) or byte budget, not cell count, so big pastes don't wipe recent history.
- **Filtered rows on undo:** Still revert rows by `rowId` and note in the toast if any restored cells are currently hidden by an active filter.

---

## 3. Worked Walkthrough (Ops' Exact Bug Scenario)

Suppose a coordinator copies a `4×5` block from Excel (`D2:G6`) where `D–E` are `Shift Hours`, `F–G` are locked `Weekly Cap` / `Overtime Calc`, `D4 = 'TBD'`, `E5 = '-4'`, and row 6 sits 1 row past the last row (row 5):

1. **Parse:** Trailing Excel `\r\n` stripped; block measures `4 columns × 5 rows`.
2. **Boundary check:** Flags row 6 overflowing by 1 row → **0 cells changed**, exact message shown; user must trim source or explicitly choose **`Paste first 4 rows only`**.
3. **Map & Validate (`D2:G5`):**
   - `F2:G5` (8 cells) classified as **Protected (formula — skip in place)**.
   - `D4 ('TBD')` and `E5 ('-4')` flagged as **Hard errors**.
   - **0 cells changed**; summary shows both issues together in one preview.
4. **Commit (after fixing `D4`/`E5`, or clicking `Paste valid cells only`):** Writes only valid editable cells in `D2:E5`, leaves `F2:G5` formulas intact and recalculates them, records **1 undo transaction** keyed by `(rowId, colKey)`, and displays the summary toast with `[Undo]`.
5. **Undo:** A single `Ctrl+Z` restores all updated `D–E` cells and recalculates `F–G` back to their exact prior values.
6. **Copy back to Excel:** Copying an hourly rate cell puts `42.50` in `text/plain` (and styled `mso-number-format` `42.50` in `text/html`), so Excel immediately recognizes a numeric cell.

---

## 4. Rollout Verification Checklist

- [ ] Pasting a `4×5` block spanning `D:G` never alters formulas in `F` or `G` and never shifts column `F` data into `H`.
- [ ] Pasting past the rightmost column or last row blocks by default with exact dimensions; scrolling virtualized rows does not falsely trigger overflow.
- [ ] Filtered-out rows and off-page rows are never modified by paste.
- [ ] Pasting `'TBD'` or `'-4'` into `Shift Hours` fails client- **and** server-side validation, preserves prior values, and never stores raw strings.
- [ ] One paste of 20 cells reverts completely on a **single** `Ctrl+Z` (and re-applies on a single redo), issuing one batch API request.
- [ ] Aborted/no-op pastes do not add undo entries or wipe redo history.
- [ ] Concurrent edit conflict during Undo warns instead of overwriting a coworker's change.
- [ ] Copying `$42.50 / hr` cells and pasting into Excel yields a numeric cell usable directly in `=SUM()` and multiplication.
- [ ] Excel's trailing `\r\n` on copied ranges never triggers a false overflow row.
