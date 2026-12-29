Below is a concrete behavioral spec for clipboard copy, bounded multi-cell paste, non-destructive validation feedback, and atomic undo/redo on the BOM cost grid (`Component SKU`, `Description`, `Unit Cost (USD)`, `Quantity`, `Scrap %`, and locked `Lead Time (days)`). Currency and unit labels live once in the column headers—never inside editable cell values or copy output.

---

### 1. Copy Serialization (Single Cells and Rectangular Ranges)

On `Ctrl/Cmd+C`, copy the active cell or contiguous selected rectangle (`aria-selected="true"`) using two clipboard MIME flavors. Copying never mutates data, pushes no undo entry, and **includes locked `Lead Time` cells** so snapshots export intact.

| Column | Display format | `text/plain` (TSV) payload | `text/html` cell text |
| --- | --- | --- | --- |
| `Component SKU` | Plain text | Raw SKU string | Same |
| `Description` | Plain text | Raw text (RFC-quoted if needed) | HTML-escaped text |
| `Unit Cost (USD)` | Right-aligned tabular, e.g. `12.50` | Raw unformatted number, e.g. `12.5` (no `$`, commas, or `/ea`) | Formatted display value |
| `Quantity` | Right-aligned tabular, e.g. `1,200` | Raw unformatted number, e.g. `1200` (no commas or unit suffix) | Formatted display value |
| `Scrap %` | Right-aligned tabular, e.g. `3.5` | Raw numeric percentage on the header's `0–100` scale, e.g. `3.5` (no `%`) | Formatted display value |
| `Lead Time (days)` *(locked)* | Right-aligned tabular + lock cue, e.g. `21` | Raw unformatted number, e.g. `21` (no `"days"` suffix) | Formatted display value |

- **Single cell:**
  - `text/plain`: the raw unformatted cell value only (no trailing `\t` or `\n`), so pasting into a single spreadsheet cell or text field works cleanly.
  - `text/html`: minimal `<table><tr><td>…</td></tr></table>` carrying the display value (no inline layout styles).
- **Rectangular range (`R × C`):**
  - `text/plain`: rows joined by `\n`, columns joined by `\t`, row-major order. Escape any cell containing `\t`, `\n`, `\r`, or `"` by wrapping it in double quotes and doubling internal quotes (`"` → `""`).
  - `text/html`: minimal semantic `<table><tr><td>…</td></tr></table>` preserving row/column shape without inline styling wrappers.
- **Live-region announcement:** Announce dimensions once via a persistent `aria-live="polite" aria-atomic="true"` region: `"Copied 1 cell"` or `"Copied 3 rows by 6 columns"`.

---

### 2. Bounded Paste from Google Sheets (Locked Cells + Malformed Text)

#### Parsing and anchor mapping
1. **Input flavor:** Read `text/plain` TSV first so raw unformatted values take precedence over spreadsheet HTML styling. Fall back to parsing `text/html` `<table>` cells only if `text/plain` is absent.
2. **Line and quote handling:** Normalize `\r\n` and `\r` to `\n`, trim the single trailing newline Google Sheets appends to copied blocks, split rows/columns while honoring double-quoted fields (preserving embedded tabs/newlines in `Description`), and unescape `""` → `"`.
3. **Target anchor:** Map parsed rows downward and columns rightward starting from the **top-left corner of the active selection** (or the active focus cell when one cell is focused). If a single cell is pasted while a multi-cell range is selected, paste into the top-left cell only.

#### Pre-write integrity pipeline
Build a complete paste plan across the incoming `R × C` block **before** mutating any cell:

1. **Protect locked `Lead Time` cells (`aria-readonly="true"`):** Skip every target cell marked `aria-readonly`. Never overwrite, clear, or push it into the undo stack. If a single-cell paste targets `Lead Time` directly, write nothing and announce `"Lead Time is locked; paste skipped"`.
2. **Bound to grid dimensions (no silent clipping):** Map only into existing `(row, col)` coordinates. Do not auto-append rows or silently discard overflow; count every cell past the last row or rightmost column as **clipped/ignored**.
3. **Validate every writable cell individually:**
   - Trim leading/trailing whitespace.
   - `Unit Cost (USD)`: strip unambiguous `$` and thousands separators `,`; require a finite number `>= 0`.
   - `Quantity`: strip unambiguous thousands separators `,`; require a finite number `>= 0`.
   - `Scrap %`: strip an optional trailing `%`; require a finite number in `0` to `100` inclusive.
   - `Component SKU`: require non-empty text.
   - `Description`: accept any text (empty allowed).
   - Reject prose or mixed units in numeric columns (e.g., `"TBD"`, `"N/A"`, `"$12/ea"`, negative values).
4. **Invalid-value policy — accept as invalid draft:** Write all valid cells immediately as applied edits. For a malformed writable cell, store the pasted raw text as an **invalid draft** flagged `aria-invalid="true"` so the user can see and fix it in place without losing either the valid edits or the offending string. Never silently coerce bad text to `0` or `NaN`, and never treat it as valid.

#### Worked paste example *(illustrative values)*
Grid has 4 rows and 6 columns (`Component SKU` … `Lead Time (days)` locked). Anchor is **`Row 2 · Unit Cost`**. Incoming Google Sheets TSV is **3 rows × 5 columns (15 cells)**—reaching 1 column past the right edge:

| Incoming row | `Unit Cost` | `Quantity` | `Scrap %` | `Lead Time` *(locked)* | *(Past right edge)* |
| --- | --- | --- | --- | --- | --- |
| Row 2 | `$12.50` → valid (`12.5`) | `40` → valid (`40`) | `3.5%` → valid (`3.5`) | `21` → **skipped** | `Air` → **clipped** |
| Row 3 | `TBD` → **error draft** | `15` → valid (`15`) | `2%` → valid (`2`) | `14` → **skipped** | `Sea` → **clipped** |
| Row 4 | `4.20` → valid (`4.2`) | `100` → valid (`100`) | `120%` → **error draft** | `10` → **skipped** | `Air` → **clipped** |

**Exact mutually exclusive reconciliation (zero double-counting):**
- `7` valid edits applied (`Row 2: Unit Cost, Quantity, Scrap %`; `Row 3: Quantity, Scrap %`; `Row 4: Unit Cost, Quantity`)
- `2` invalid drafts flagged (`Row 3 · Unit Cost`, `Row 4 · Scrap %`)
- `3` locked cells skipped (`Row 2–4 · Lead Time`)
- `3` out-of-bounds cells clipped (column past `Lead Time`)
- **Total:** `7 + 2 + 3 + 3 = 15` (`3 × 5` incoming cells). The on-grid highlighted footprint spans the **`12` in-bounds cells** (`7 + 2 + 3`); the remaining `3` clipped cells have no on-grid cell and are reported solely in the batch summary.

---

### 3. Invalid Cell Appearance and Batch Error Summary (Preserving Valid Edits)

Valid edits remain applied and visible immediately; errors never roll back valid cells from the same paste.

#### Invalid cells and paste-footprint cues (non-color legible)
- **Valid pasted cells:** Quiet soft surface wash (clears on next selection change or banner dismiss). No thick border clutter.
- **Skipped locked `Lead Time` cells:** Retain their muted surface tint, padlock glyph/`Locked` cue, and untouched value. During the active paste feedback, place a quiet `"Skipped"` marker on the **left** side of the cell so right-aligned tabular numbers remain aligned along the right edge.
- **Invalid draft cells:**
  - **Visual precedence:** Heavy or dashed error border replaces the soft paste wash on that cell (avoid stacking competing dashed borders).
  - **Non-color marker:** Small warning/exclamation icon anchored on the **left** edge of numeric cells (preserving right-edge alignment).
  - **Value shown:** Displays the raw offending text (`TBD`, `120%`) directly in the cell—no permanent `<input>` mounted; editing opens on `Enter`, `F2`, double-click, or type-to-edit just like any other editable cell.
  - **ARIA linkage:** Set `aria-invalid="true"` and `aria-errormessage="<id>"` (with `aria-describedby` fallback) pointing to concise, actionable text naming the coordinate and rule, e.g., `"Row 3, Unit Cost: enter a number ≥ 0 (received 'TBD')"` and `"Row 4, Scrap %: enter a number from 0 to 100 (received '120%')"`.
  - **Detail/formula bar:** Whenever focus lands on an invalid cell, display its full validation message and rule in the formula/detail bar above the headers.
- **Protected downstream cost rollups:** Extended row cost for `Row 3` and `Row 4` displays `Stale` / `—` (never `NaN` or `0`), and the BOM total rollup displays `Incomplete (2 errors)` until errors are resolved or reverted. Valid edited rows without errors (e.g., `Row 2`) recalculate immediately.

#### Conditional batch error summary banner
Docked directly below the toolbar and above the formula/detail bar (keeping the formula bar immediately above the column headers):
- **Copy format (using the example above):**
  `Pasted 7 valid cells · 2 errors (Row 3 Unit Cost, Row 4 Scrap %) · 3 locked skipped (Lead Time) · 3 out-of-bounds ignored`
  Followed by inline **Undo paste** and **Dismiss** controls.
- **Clean paste:** Omit every zero-count clause (e.g., `"Pasted 6 cells"` plus **Undo paste** and **Dismiss**).
- **Keyboard-accessible error jumping:** Each coordinate (`Row 3 Unit Cost`, `Row 4 Scrap %`) is a focusable link/button that moves roving `tabindex="0"` focus directly to that cell and surfaces its error message in the formula/detail bar.
- **Dismiss behavior:** Clicking **Dismiss** hides the banner and clears the temporary paste wash and `"Skipped"` cues—it **never** removes `aria-invalid="true"`, cell error markers, `Incomplete` rollup states, or the Save/Export block.
- **Save/Export gating & live updates:** Keep primary **Save** / **Export** disabled while error count `> 0`, while showing `"Unsaved changes · 2 errors to fix"` in the bottom status bar. As each invalid cell is corrected to a valid value, clear its `aria-invalid` flag immediately, recalculate its row rollup, decrement the error count (`2 → 1 → 0`), and re-enable **Save** / **Export** once `0` remain.
- **Live-region announcement:** Emit the concise summary once to the polite live region on paste completion; do not re-announce on subsequent arrow-key navigation.

---

### 4. Atomic Undo and Redo Behavior

#### Transaction unit and payload
Each user intent pushes **exactly one** transaction onto the undo stack:
- One committed single-cell edit (`Enter`, `Tab`, `Shift+Tab`, or non-cancelling click-away blur).
- One entire multi-cell paste (all changed valid edits and flagged invalid drafts together—never one `Ctrl/Cmd+Z` per cell).
- One range `Delete` / `Backspace` clear.

Cancelling an active cell edit with `Escape` pushes **no** undo entry. A paste that results in zero value/error changes (e.g., only locked `Lead Time` cells or identical values) pushes **no** undo entry.

Each transaction stores:
- `kind`: `"paste" | "cell-edit" | "range-clear"`
- `label`: summary text for button labels and announcements (e.g., `"paste (7 valid, 2 errors)"`)
- `anchorCoord`: `{ row, col }` (paste origin or edited cell)
- `changes`: list of `{ coord, oldValue, oldErrorState, newValue, newErrorState }` **only for writable cells whose value or error state changed**. Each error state stores `{ invalid, messageId, message }`. Skipped locked `Lead Time` cells and clipped out-of-bounds cells are **never** included.

Derived row costs and BOM totals are recomputed from current cell values and error flags rather than stored in the transaction, so undo/redo can never desync calculated math.

#### Undo (`Ctrl/Cmd+Z` in Navigation mode, or **Undo** / **Undo paste**)
1. Pop the top transaction from the undo stack and push it onto the redo stack.
2. Atomically restore `(oldValue, oldErrorState)` for every record in `changes`—reverting all 7 valid edits and both invalid drafts together, clearing paste-introduced `aria-invalid` flags (or restoring any pre-existing error state a cell held prior to the paste), and leaving locked `Lead Time` cells untouched.
3. Recompute row and BOM total rollups, update the error count, and re-evaluate the Save/Export gate.
4. Hide the batch-paste banner if it belongs to the undone paste (never leave stale error links pointing at reverted clean cells).
5. Return roving `tabindex="0"` focus to `anchorCoord` (e.g., `Row 2 · Unit Cost`) and collapse selection to that cell.
6. Announce once politely: `"Undid paste (7 valid, 2 errors reverted); focus at Row 2, Unit Cost"` (or `"Undid paste of 12 cells"` for a clean paste).

#### Redo (`Ctrl/Cmd+Shift+Z`, `Ctrl+Y`, or **Redo**)
1. Pop the top transaction from the redo stack and push it back onto the undo stack.
2. Symmetrically reapply `(newValue, newErrorState)` for every record in `changes`—restoring valid edits, invalid drafts, `aria-invalid` flags, `Incomplete` rollups, and the Save/Export gate, without touching locked `Lead Time` cells.
3. Return focus to `anchorCoord` and announce politely: `"Redid paste (7 valid, 2 errors); focus at Row 2, Unit Cost"`.
4. Recording any **new** committed transaction clears the redo stack.

#### Key edge cases
- **Navigation vs. Edit mode:** Inside an active cell editor, `Ctrl/Cmd+Z` uses native text-input undo on the uncommitted draft. Clicking **Undo paste** inside the banner safely discards any uncommitted draft (via the same cancel guard as `Escape` so blur cannot commit) before reverting the batch.
- **Undo after partial manual fixes:** If the user pastes 9 changed cells (7 valid, 2 errors) and then manually fixes `Row 3 · Unit Cost` (`"TBD"` → `8.75`), the undo stack holds `[paste, cell-edit]`. The first `Ctrl/Cmd+Z` reverts only `Row 3 · Unit Cost` back to `"TBD"` (restoring `aria-invalid="true"` and `1 error`); the second `Ctrl/Cmd+Z` reverts the entire original paste atomically.
- **Controls and save state:** Keep **Undo** and **Redo** visibly enabled/disabled strictly from stack availability, with dynamic accessible names (`"Undo paste"`, `"Redo paste"`). If undoing returns the grid to the last saved revision checkpoint, reset the bottom status bar to `"All changes saved"`.
