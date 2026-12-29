### 1. Risk Ranking

Ranked from highest silent data-integrity risk to lowest:

| Rank | Failure | Severity | Why it ranks here |
| --- | --- | --- | --- |
| **1** | **Overwriting locked `Weekly Cap` (F) and `Overtime Calc` (G) formulas** | Critical | Destroys calculation logic itself, not just a value. Replacing live formulas with pasted text silently turns dynamic cap and overtime math into stale literals across all future edits, creating plausible-looking compliance and payroll errors that are hard to spot until audited. |
| **2** | **Saving `'TBD'` or `'-4'` into numeric `Shift Hours` cells** | High | Persists invalid data directly into live schedules with no warning or rollback. `'TBD'` breaks numeric rollups; `'-4'` actively *subtracts* hours, quietly masking over-cap shifts and skewing overtime even while the formulas remain intact. |
| **3** | **Silently clipping cells past the last row or rightmost column** | High | Drops shifts or columns without notice, leaving coordinators confident a full block landed when the schedule is actually incomplete and out of sync with Excel. |
| **4** | **One undo entry per pasted cell (20 `Ctrl+Z` presses for a 4×5 block)** | Medium-High | Does not corrupt data on its own, but breaks recovery from Ranks 1–3. Partial rollbacks (stopping early or overshooting prior edits) leave the grid inconsistent. |
| **5** | **Copying formatted strings like `'$42.50 / hr'` instead of raw numbers** | Medium | Breaks numeric round-trips into Excel (cells paste as plain text, disabling `SUM`/rate formulas until manually cleaned), adding rework and re-entry error risk, though it does not silently corrupt stored grid data. |

**Preserve:** Direct Excel paste anchored at the active cell, formatted on-screen display (e.g., `$42.50 / hr`), read-only cells remaining focusable and copyable for inspection and export, and existing navigation between editable and calculated cells.

---

### 2. Copy Specification

Copying a single cell or contiguous selection writes **two clipboard MIME formats** while leaving UI display formatting untouched:

- **`text/plain` (interoperability primary):** Clean TSV (`\t` between columns, `\n` between rows) using **raw unformatted values** for numeric and currency columns.
  - Display `'$42.50 / hr'` serializes as `42.5` (strip currency symbols, thousands separators, and trailing unit labels such as `/ hr`). Keep unit context once in the column header rather than inside cell copy output.
  - Quote cells containing `\t`, `\n`, or `"` using standard quoted-cell rules (`"` escaped as `""`).
- **`text/html` (secondary enhancement):** Minimal semantic `<table><tr><td>...</td></tr></table>` carrying formatted display strings and preserving row/column shape without heavy layout wrappers.
- **Locked/formula columns:** Include evaluated values of `Weekly Cap` (F) and `Overtime Calc` (G) in copy output using their raw numeric values so snapshots export cleanly without altering formulas.
- **Announcement:** Announce the copied shape via the single polite live region (`aria-live="polite" aria-atomic="true"`), e.g., `"Copied 4 rows by 5 columns."`
- **Shortcut scope:** Grid-level copy runs only in Navigation mode; inside an active cell editor, native text copy applies.

---

### 3. Paste Specification

#### Target & Parsing
- Grid-level paste runs only in Navigation mode; if Edit mode is active, paste goes strictly into the active `<input>`.
- Parse `text/html` table cells when present (falling back to `text/plain` TSV), normalizing `\r\n` and `\n` and stripping Excel's single trailing newline so it does not create an empty extra row.
- Anchor the top-left pasted cell at the active focus cell (or the top-left corner of the active range selection) and map rightward and downward.

#### Pre-Write Integrity Rules
Run these checks across the entire `R × C` pasted rectangle **before** mutating state:

1. **Protect locked/formula columns (Fixes Rank 1):** Mark `Weekly Cap` (F), `Overtime Calc` (G), and all other derived/locked cells with `aria-readonly="true"`, a muted locked visual state, and a non-color lock indicator (padlock glyph plus `"Locked"` label/note). During paste, **skip** every `aria-readonly="true"` target cell—never replace formulas with literals or pasted numbers, and count each skipped cell.
2. **Bound to grid dimensions without silent drops (Fixes Rank 3):** Never auto-expand rows or columns silently, and never drop overflow silently. Write only to in-bounds `(row, col)` coordinates, leave out-of-bounds values unapplied, and count every clipped cell separately by edge (right edge and/or bottom edge).
3. **Validate every writable cell individually (Fixes Rank 2):** Run the target column's parser and constraints on each in-bounds writable cell (see Section 4).

#### Batch Summary & Reconciliation
After any multi-cell paste, display one concise, dismissible batch summary banner (mirrored to the polite live region) with:
- Mutually exclusive counts that sum to the exact pasted block (`R × C`):
  **`applied + locked skipped + clipped + rejected = total pasted cells`**
- Exact coordinates of rejected cells (with a **Jump to first error** action focusing the first rejected cell).
- A direct **Undo paste** button (enabled whenever `applied > 0`).
- Omit zero-count clauses on clean pastes (e.g., `"Pasted 8 cells."` with **Undo paste**).
- Briefly apply a non-color highlight (e.g., outline + subtle tint) to the in-bounds paste rectangle, clearing on the next selection change or banner dismiss, so coordinators can distinguish applied, skipped, and rejected cells at a glance.

**Illustrative 4×5 (20-cell) paste reconciliation** (assuming `D` is the anchor, `F`/`G` are locked, `G` is the rightmost column so column `H` overflows, and `'TBD'` / `'-4'` land in `D2` / `E3`):
- `6 applied` (valid writable cells in `D`, `E`) + `8 locked skipped` (`F`, `G` × 4 rows) + `4 clipped` (col `H` × 4 rows) + `2 rejected` (`D2`, `E3`) = **20 cells**.
- Banner copy: *"Pasted 6 cells; 8 locked skipped (F, G); 4 past right edge ignored; 2 errors rejected (D2, E3) — prior values kept."* `[Jump to D2]` `[Undo paste]` `[Dismiss]`

---

### 4. Validation Specification

Use **reject-and-keep-old-value** as the default policy for pasted and edited values across typed columns so corrupt text never enters live staffing records or downstream math:

- **Numeric parsing (for `Shift Hours` and pay-rate columns):**
  - Trim surrounding whitespace and strip unambiguous currency symbols (`$`) and thousands separators (`,`) when parsing numeric input (e.g., `"1,200"` or `"$42.50"` parses cleanly to `1200` / `42.5`).
  - Reject mixed prose, unit labels that conflict with the column type, placeholders (`'TBD'`, `'N/A'`, `'--'`), blanks where required, and negative values (`'-4'`) in non-negative columns such as `Shift Hours` (minimum `0`, plus any configured maximum for that column).
- **On invalid paste cell:**
  - Do **not** overwrite the cell's prior valid value; retain the old value in state so `Weekly Cap` (F) and `Overtime Calc` (G) never compute from `'TBD'` or `'-4'`.
  - Attach a rejection error state on that cell: `aria-invalid="true"`, `aria-errormessage` referencing readable copy naming the cell, rejected raw input, and rule (e.g., *"D2: 'TBD' rejected — restored previous value; enter 0 or greater"*), plus a non-color error marker (dashed/heavy border and error icon/badge, not color alone).
  - Never include invalid raw text in save/export payloads.
- **Clearing rejection notices:** Clear a cell's rejection marker when the coordinator enters a valid edit, pastes a valid value over it, dismisses the batch notice, or undoes the paste.
- **Consistency with single-cell edits:** Use the exact same parser and bounds check when committing an inline edit (`Enter`, `Tab`, click-away). Do not commit invalid drafts into stored data; keep the prior valid value or remain in error state until resolved, and keep `Escape` reverting strictly to the pre-edit value without triggering blur-to-save.

---

### 5. Undo & Redo Specification

- **One atomic transaction per user intent (Fixes Rank 4):**
  - One multi-cell paste = **1 history entry** (reverting the 4×5 paste takes **1 `Ctrl/Cmd+Z`** press, never 20).
  - Each single-cell commit, range `Delete`/`Backspace` clear, or fill/bulk transform also records **1 history entry**.
  - Inside Edit mode, `Ctrl/Cmd+Z` uses the input's native text undo; once committed or cancelled, it drives grid-level undo.
- **Transaction payload:** Store `anchorCoord` and an array of `{ coord, oldValue, oldErrorState, newValue, newErrorState }` for every cell whose value or batch rejection state changed. **Exclude skipped locked cells** (`F`, `G`) and clipped overflow cells so Undo never touches formulas or out-of-bounds data.
- **Empty-op rule:** If a paste produces `0 applied` (e.g., all-locked, all-clipped, or all-rejected), push **no** history entry; keep the banner and rejection notices visible so `Undo` is never a dead click.
- **On Undo (`Ctrl/Cmd+Z` or **Undo paste** button):**
  1. Restore `oldValue` and `oldErrorState` for every cell in the transaction in one atomic state update (clearing rejection flags introduced by that paste).
  2. Recompute affected `Weekly Cap` (F) and `Overtime Calc` (G) formulas from the restored inputs.
  3. Move focus back to the paste anchor cell (`D1` / starting row of column `D`).
  4. Announce concisely via the polite live region (e.g., *"Undid paste of 6 cells; cleared 2 error notices"*).
- **Redo (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y`):** Symmetrically reapply `newValue` and `newErrorState`, moving focus to the anchor and announcing the count. Clear the redo stack only when a new edit transaction is recorded.
- **Controls & save state:** Expose Undo and Redo controls enabled/disabled strictly from stack availability, alongside a quiet dirty/saved status indicator so coordinators know whether reverted changes are saved or pending.

---

### 6. Edge Cases & Verification Checks

- **Single cell copied, multi-cell range selected:** Paste into the top-left corner of the selection (do not silently tile across unrequested cells); report `1 cell pasted` (or `1 error rejected`).
- **Overlapping selection containing mixed editable and locked cells on `Delete`/`Backspace`:** Clear only writable cells in one atomic undo entry, leave `aria-readonly="true"` formula cells untouched, and report `"Cleared X cells; Y locked skipped."`
- **All-locked or all-overflow paste:** Zero cells modified, no undo entry pushed, clear banner explaining why (`"0 cells pasted; 8 locked skipped (F, G)."`).
- **IME composition:** Leave `event.isComposing` events untouched during editing and pasting.

**Rollout acceptance checks:**
1. Paste a 4×5 block starting at `D`: columns `F` (`Weekly Cap`) and `G` (`Overtime Calc`) keep live formulas untouched; banner count sums to exactly `20`.
2. Paste past the bottom row and rightmost column: overflow count matches the exact unapplied cell count; zero silent drops.
3. Paste `'TBD'` and `'-4'` into `Shift Hours`: prior values remain intact, `aria-invalid="true"` + `aria-errormessage` + non-color markers appear with exact coordinates, and `F`/`G` recalculate only from valid numbers.
4. Press `Ctrl/Cmd+Z` once after the 4×5 paste: all applied cells revert, batch rejection notices clear, focus returns to the `D` anchor cell, and formulas match pre-paste values.
5. Copy `'$42.50 / hr'` cells and paste into Excel: Excel parses `42.5` as a numeric value usable directly in formulas.
