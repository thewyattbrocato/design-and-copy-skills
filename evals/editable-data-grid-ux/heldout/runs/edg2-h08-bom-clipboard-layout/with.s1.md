### Grid assumptions and concrete defaults

* **Columns (in order):** `Component SKU` (required text, unique ID), `Description` (text), `Unit Cost ($)` (editable numeric, `≥ 0`), `Quantity` (editable numeric, `> 0`), `Scrap %` (editable numeric, `0`–`100`), and `Lead Time (days)` (locked, `aria-readonly="true"`, synced from an external source). Units/currency appear once in column headers, never inside cell values.
* **Coordinates:** Cells are referenced by row and domain column name (for example, `Row 2 (SKU-1042), Unit Cost`).
* **Markup and announcements:** Grid widget roles (`role="grid"`, `role="row"`, `role="gridcell"`, `aria-multiselectable="true"`) sit on native `<table>` markup with one roving `tabindex="0"` cell. One persistent `aria-live="polite" aria-atomic="true"` region announces copy dimensions, edit mode entry/cancellation, paste summaries, validation errors, and undo/redo results without announcing routine arrow-key movement.
* **Partial-failure policy:** Valid pasted cells are applied immediately to the working grid state. Malformed pasted cells are retained in place as flagged **invalid draft text** (not coerced to `0`/`NaN`, not silently reverted, and blocking final save/export until fixed or undone).

---

### 1. Copy serialization (single cells and rectangular ranges)

Copy runs in **Navigation mode** (in **Edit mode**, copy delegates natively to the active `<input>` text selection). It writes two MIME flavors to the clipboard and never modifies cells:

| Flavor | Single cell | Rectangular range (`R × C`) |
| --- | --- | --- |
| `text/plain` | Single raw unformatted value, no trailing `\t` or `\n`. | TSV: `\t` between columns, `\n` between rows, spanning the bounding rectangle of `aria-selected="true"` cells from `(minRow, minCol)` to `(maxRow, maxCol)`. |
| `text/html` | Optional minimal `<table><tbody><tr><td>…</td></tr></tbody></table>` carrying the clean display value. | Minimal semantic `<table><tbody><tr><td>…</td></tr></tbody></table>` with display values, preserving exact row/column shape and omitting layout styles, lock badges, and error chrome. |

**Serialization rules**
* **Raw numeric values in `text/plain`:** Strip currency signs, thousands commas, `%` signs, and unit suffixes so Excel and Google Sheets parse numbers directly as numbers (e.g., `$18.75` → `18.75`, `1,250` → `1250`, `2.5%` → `2.5`, locked `14 days` → `14`).
* **Locked cells included as readable data:** Include `Lead Time` raw values in copy output so users can export complete BOM snapshots cleanly.
* **Draft error values preserved:** If a selected cell holds an invalid draft string (such as `"TBD"`), export that literal raw string in `text/plain` so visible user input is not silently dropped.
* **UI chrome excluded:** Never serialize padlock text, `"Skipped"` tags, `"Invalid"` badges, or validation error messages.
* **TSV escaping:** Wrap any cell value containing a tab (`\t`), newline (`\r`/`\n`), or double quote (`"`) in double quotes (`"..."`) and escape internal double quotes by doubling them (`""`). Leave ordinary text unquoted.
* **Live announcement:** Announce dimensions once per copy: `"Copied 1 cell"` (or `"Copied 1 cell: Row 2, Unit Cost"`) for single cells, and `"Copied 3 rows by 6 columns"` for ranges.

---

### 2. Pasting a TSV block from Google Sheets

Paste runs as a grid matrix operation in **Navigation mode** (in **Edit mode**, paste inserts plain text natively into the active `<input>`).

#### Parsing and anchoring
1. **Source parsing:** Parse `text/plain` TSV (falling back to `text/html` `<table>` rows/cells only if `text/plain` is absent). Handle `\r\n` and `\n`, ignore **one** trailing EOF newline emitted by Google Sheets/Excel so no phantom blank row is created, respect double-quoted cells containing embedded tabs/newlines/`""`, and preserve intentionally empty interior cells (`\t\t`).
2. **Anchor rule:** Map row 0, column 0 of the parsed `R × C` block to the **top-left corner** of the active selection (or the active roving cell when a single cell is selected), extending rightward and downward. For a `1 × 1` clipboard value pasted onto a multi-cell selection, tile that single value into every editable cell inside the selection (skipping locked cells).

#### Pre-write integrity pipeline
Evaluate every cell in the parsed `R × C` block **before** mutating grid state:

1. **Bound to grid dimensions (no silent clipping):** Map only inside `[0..rowCount-1] × [0..colCount-1]`. Cells extending past the rightmost column or bottom row are left unapplied, do **not** auto-create rows or columns, and are counted as `clipped`.
2. **Protect locked cells (`aria-readonly="true"`):** Check every in-bounds target cell for locked/formula ownership (`Lead Time`, plus any read-only totals row). **Skip** it completely—keep its existing value intact, count it as `skipped locked`, and do **not** run numeric validation against its ignored incoming value. If a paste targets *only* a locked cell, ignore the write and announce `"Lead Time is read-only; paste skipped"`.
3. **Normalize and validate writable cells per column:**
   * **`Component SKU`:** Trim whitespace; must be non-empty and unique across the BOM (including duplicates introduced within the same pasted block).
   * **`Description`:** Trim outer whitespace (collapse embedded newlines to single spaces for single-line grid display).
   * **`Unit Cost ($)`:** Strip unambiguous formatting (`$`, spaces, thousands commas, leading `+`); reject negative values, prose (`"TBD"`, `"N/A"`, `"$12/ea"`), or malformed decimals. Require finite decimal `≥ 0`.
   * **`Quantity`:** Strip spaces and thousands commas; reject blanks, zero, negative values, or prose. Require finite number `> 0`.
   * **`Scrap %`:** Strip spaces and a single trailing `%` when unambiguous (e.g., `"2.5%"` → `2.5`); reject values `< 0`, `> 100`, or prose (e.g., `"five"`).

#### Reconciled walkthrough (illustrative `3 × 6` Google Sheets paste)
Anchored at `Row 2 (SKU-1042), Component SKU`, targeting Rows 2–4 across all 6 columns (`18` cells total, all in bounds):

| Target row | Component SKU | Description | Unit Cost ($) | Quantity | Scrap % | Lead Time (locked) |
| --- | --- | --- | --- | --- | --- | --- |
| Row 2 | `SKU-1042` (valid) | `M6 Hex Bolt` (valid) | `"TBD"` **(error)** | `120` (valid) | `"2.5%"` → `2.5` (valid) | `14` **(skipped)** |
| Row 3 | `SKU-1043` (valid) | `Steel Washer` (valid) | `0.45` (valid) | `240` (valid) | `0` (valid) | `10` **(skipped)** |
| Row 4 | `SKU-1044` (valid) | `Nylon Spacer` (valid) | `1.20` (valid) | `60` (valid) | `"five"` **(error)** | `7` **(skipped)** |

Counts are **mutually exclusive and arithmetically exact** across the entire `R × C` footprint:

`applied valid (13) + invalid drafts / errors (2) + skipped locked (3) + clipped (0) = 18 cells`

If a paste overflows the bottom or right edge (for example, an extra 4th pasted row beyond the last grid row), those 6 out-of-bounds cells are tallied strictly under `clipped` and reported explicitly instead of dropped silently. If `applied valid + invalid drafts === 0` (entire paste hit locked cells or out-of-bounds), push **nothing** to the undo stack while still surfacing the skip/clip notice.

---

### 3. Invalid cells and batch error summary (preserving valid edits)

Valid edits remain immediately applied in the working grid state so users never lose clean rows when one or two numeric values fail.

#### Invalid cell, locked cell, and paste footprint states (non-color cues)
* **Invalid draft cells** (`Row 2, Unit Cost` and `Row 4, Scrap %`):
  * Retain the raw pasted text (`"TBD"`, `"five"`) inside the cell alongside the stored `lastValidValue` metadata so the user can see and fix what Google Sheets sent without switching windows.
  * Mark the `<td>` with `aria-invalid="true"` and `aria-errormessage="<id>"` pointing to concise, actionable text naming the cell and constraint (e.g., `"Row 2 (SKU-1042), Unit Cost: 'TBD' is not a valid number. Enter 0 or greater."`), with `aria-describedby` fallback where needed.
  * Style with a heavy or dashed error border **plus** a non-color warning glyph/corner indicator (never color tint alone).
* **Skipped locked cells** (`Lead Time` in Rows 2–4):
  * Retain `aria-readonly="true"`, muted surface, and non-color padlock glyph, plus a subtle left-aligned `"Skipped"` indicator so right-aligned tabular figures stay aligned along the right edge and never look like validation errors.
* **Recently pasted footprint:** Apply a quiet wash across the pasted rectangle (clearing on the next selection or banner dismissal) so applied, skipped, and errored cells stay scannable without stacking competing thick dashed borders.
* **Downstream cost totals and save guard:** Do **not** recalculate derived line costs or total BOM cost from malformed text. Display affected totals as `"Incomplete"` / stale (explicitly noting the blocking error count, e.g., `"Stale — 2 invalid cells"`). Continue allowing grid edits so the user can correct the errors, and block final Save / Publish / Export until zero `aria-invalid="true"` cells remain.
* **In-place recovery:** Focusing an invalid cell shows its coordinate, raw draft, and full error message in the formula/detail bar above the headers. Entering Edit mode mounts `<input type="text" inputmode="decimal">` containing the raw draft (never `<input type="number">`, avoiding scroll-wheel drift and spin buttons). Committing a valid value clears `aria-invalid`, removes the warning marker, and recalculates affected totals. Pressing `Escape` during editing sets a `cancelling` guard flag so the unmount `blur` event cannot commit, restores the prior draft, and returns focus directly to the host `gridcell`.

#### Batch error summary banner and focus
* **Placement and content:** Show one compact, dismissible feedback banner directly below the toolbar (above the formula bar, keeping the formula bar docked above the column headers). Omit zero-count clauses on clean pastes:
  * Partial failure (walkthrough above): `"Pasted 13 valid cells · 2 errors (Row 2 Unit Cost, Row 4 Scrap %) · 3 locked Lead Time cells skipped"` — actions: **`Jump to first error`**, **`Undo paste`**, and **`Dismiss`**.
  * With overflow (when `clipped > 0`): append `"· N cells outside grid bounds skipped"`.
  * Clean paste: `"Pasted N cells"` with **`Undo paste`** and **`Dismiss`**.
* **Interactive jump targets:** Each error coordinate (and `Jump to first error`) moves roving `tabindex="0"` focus directly to that `gridcell` and scrolls it into view in Navigation mode so pressing `Enter` or typing fixes it immediately.
* **Live updates:** As each invalid cell is fixed, decrement the remaining error count in the banner (resolving to `"All paste errors resolved"` or dismissing when `0` remain) so banner text never contradicts the grid.
* **Focus and announcement:** After paste, keep roving focus on the paste anchor cell (`Row 2, Component SKU`) and emit the exact banner summary string **once** to the polite live region.

---

### 4. Atomic undo and redo behavior

#### Transaction boundaries
Each user intent equals **one** history entry on the grid undo stack:
* One committed single-cell edit (`Enter`, `Tab`, or click-away blur commit) = 1 entry.
* One entire multi-cell paste (the 13 valid updates **plus** 2 invalid draft insertions = 15 mutated cells) = **1 atomic entry**; reverting requires **one** Undo, never 15 presses.
* One range `Delete` / `Backspace` clear = 1 entry (skipping locked cells).
* One fill-handle drag or bulk transform = 1 entry.
* Subsequent fixes to an error cell each push their own 1-cell entry on top of the paste entry (first Undo reverts the fix back to the error draft; second Undo reverts the whole paste).
* **No-ops suppressed:** Cancelling with `Escape`, committing an unchanged value, or pasting exclusively onto locked/out-of-bounds cells pushes **nothing** onto the stack.

#### Transaction record
Each history entry stores:
* `actionType` (`"edit" | "paste" | "clear" | "fill"`), `label`, and `anchorCoord` (`Row 2, Component SKU`).
* `changes[]`: one record **only for each mutated writable cell**, keyed by stable row ID and column key:
  * `oldValue`, `oldErrorState` (`null` or `{ rawDraft, message, code }`)
  * `newValue`, `newErrorState` (`null` or `{ rawDraft, message, code }`)
* **Excluded:** Skipped locked `Lead Time` cells and clipped out-of-bounds cells are never stored in `changes[]`, so Undo and Redo cannot overwrite externally managed lead times or derived totals.

#### Undo (`Ctrl/Cmd+Z` or `Undo` / `Undo paste`) and Redo (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y` or `Redo`)
1. **Undo execution:** Pop the top transaction from `undoStack`, push it to `redoStack`, and restore every entry's `oldValue` and `oldErrorState` in **one** batched state update (clearing error flags created by the reverted paste while restoring any pre-existing error states). Recalculate affected downstream totals once, clear/update any stale batch feedback banner, move roving `tabindex="0"` focus back to `anchorCoord`, and announce concisely: `"Undid paste: restored 15 cells (13 valid, 2 errors cleared)"`.
2. **Redo execution:** Pop from `redoStack`, push to `undoStack`, reapply every `newValue` and `newErrorState` atomically, recalculate or re-mark affected totals `"Incomplete"` if invalid drafts return, move focus to `anchorCoord`, and announce concisely: `"Redid paste: 13 valid, 2 errors flagged"`.
3. **Redo invalidation:** Any new mutating transaction clears `redoStack`. Read-only actions (navigation, copy, banner dismissal, no-op pastes) leave `redoStack` intact.
4. **Mode separation:** Inside **Edit mode**, `Ctrl/Cmd+Z` and `Ctrl+Y` run native text-input undo/redo for the open cell. After commit or `Escape` cancellation returns focus to the `gridcell` in **Navigation mode**, those shortcuts drive the grid transaction stack.
5. **Controls and save state:** Keep toolbar/status-bar Undo and Redo controls visibly enabled or disabled to match stack availability, and derive the quiet save-state label (`"All changes saved"` vs. `"N unsaved changes"`) against the last-saved snapshot so undoing back to baseline clears the dirty indicator cleanly.
