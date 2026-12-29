Below is a complete interaction and state-model specification for clipboard copy/paste, inline + batch validation, and atomic undo/redo on a manufacturing BOM cost grid.

---

### Column Schema & Core Invariants

| Column Key | Type | Editable | Display Format | Internal Value | Validation / Normalization |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `component_sku` | string | Yes | Uppercase/raw code (`MTR-402`) | Trimmed string | Required, non-empty, max length, SKU pattern; duplicate check if BOM enforces unique SKUs |
| `description` | string | Yes | Plain text (wrapped/ellipsis) | Raw string | Optional or max length; preserves internal spaces, quotes, and newlines |
| `unit_cost` | decimal | Yes | Currency (`$12.5000`) | High-precision decimal (e.g. string/integer micro-units, never float) | Required, finite, `≥ 0`, max precision (e.g. 4 dp) |
| `quantity` | decimal | Yes | Number (`1,000` or `2.5`) | High-precision decimal | Required, finite, `> 0` (or `≥ 0` if zero-qty placeholders are allowed) |
| `scrap_pct` | percent | Yes | Percent (`5.0%`) | Decimal ratio (`0.05`) | Required (or empty → `0`), finite, `0 ≤ x < 1` (0% to <100%; adjust upper bound if ≥100% is valid in your domain) |
| `lead_time_days` | integer/decimal | **No (Locked)** | Read-only + lock glyph (`14 d`) | Numeric (`14`) | ERP/supplier-managed; **copyable**, never mutated by paste or undo |

*(If the grid shows derived columns such as `extended_cost = unit_cost × quantity × (1 + scrap_pct)` or a footer BOM total, they are **read-only, recomputed synchronously** from committed internal values, and never participate in paste mutation or undo deltas.)*

**Three core invariants:**
1. **Committed data integrity:** An invalid paste value never overwrites a cell's committed internal value, so cost rollups never turn into `NaN` or `$0.00`.
2. **Non-destructive partial apply:** Valid edits in a mixed paste apply immediately; blocked/invalid cells are isolated in-place for correction.
3. **One gesture = one atomic transaction:** Undo and redo move committed values, invalid draft overlays, banner state, and derived totals together in a single synchronous commit.

---

### 1. Copy Serialization (Single Cells & Rectangular Ranges)

#### Mode Check
- **Navigation / selection mode:** Grid intercepts `Cmd/Ctrl+C` (and context menu *Copy*) and runs the serializer below.
- **In-cell edit mode:** Do **not** intercept; let the browser copy the highlighted text inside the cell editor.

#### Value Serialization Rules (`text/plain`)
Emit unformatted, locale-neutral, machine-parseable values so round-tripping through Google Sheets or Excel preserves meaning and precision:

| Column | Example Display | `text/plain` Output | Why |
| :--- | :--- | :--- | :--- |
| `component_sku` | `MTR-402` | `MTR-402` | Exact trimmed identifier |
| `description` | `Bracket, 1/4" steel` | `Bracket, 1/4" steel` | Preserves raw text (quoted only if special chars appear) |
| `unit_cost` | `$1,250.50` | `1250.50` *(full stored precision, e.g. `0.0125`)* | No `$` or `,`; avoids rounding loss and currency-locale breakage in Sheets |
| `quantity` | `1,000` | `1000` | Plain numeric value |
| `scrap_pct` | `5.0%` | `5%` *(full precision, e.g. `2.5%`)* | Google Sheets parses `5%` as numeric `0.05` with `%` format; round-trips unambiguously back into this grid |
| `lead_time_days` (locked) | `14 d` 🔒 | `14` | Locked cells remain **copyable**; strips display unit suffix (`d`) |

*(If a cell currently holds an unresolved invalid paste overlay, copying emits the **displayed text** in `text/plain` or offers the committed value—recommended: emit the visible error draft text if the user is exporting errors, while storing `committedValue` in the custom MIME payload; alternatively, if the cell displays the committed value, emit that. Be consistent with Section 3's display choice.)*

#### Single Cell vs. Rectangular Range
- **Single cell:** Emit the single serialized value with **no trailing newline** and no tab.
- **Rectangular range** (`r0..r1 × c0..c1`, normalized to visual top-left → bottom-right):
  - Column delimiter: `\t` (tab).
  - Row delimiter: `\n` (LF), with **no trailing newline** after the final row.
  - **Visible cells only:** Respect current sort order, column order, active filters, and hidden columns—never leak filtered-out rows into the clipboard.
  - **RFC 4180-style TSV escaping:** If a serialized field contains `\t`, `\n`, `\r`, or `"`, wrap it in `"` and escape internal `"` as `""`.
    - Example: `Bracket, 1/4" steel\nRev B` → `"Bracket, 1/4"" steel\nRev B"`
  - **Headers:** Excluded by default (matches Sheets/Excel range paste). Provide *Copy with Headers* (`Cmd/Ctrl+Shift+C` or menu item) to prepend visible column labels.
  - **Spreadsheet formula-injection hygiene:** For `component_sku` / `description` values starting with `=`, `+`, `-`, `@`, `\t`, or `\r`, preserve the raw string in internal copy metadata; for external `text/plain` / `text/html` exports, apply your workspace's policy (either prefix with `'` in strict export mode, or leave verbatim when engineering descriptions routinely start with `-` / `+` tolerances and warn on export).

#### Multi-MIME Clipboard Payload
Write all three formats on copy so external and internal pastes both behave cleanly:
- `text/plain`: Canonical TSV (consumed by Google Sheets, Excel, editors, terminals).
- `text/html`: Minimal HTML-escaped `<table><tbody><tr><td>…</td></tr></tbody></table>` for rich pasting into Docs/Sheets/chat.
- `application/x-bom-grid+json` *(optional internal fast path)*: `{ version, columns, rows, lockedCols, rawTextFallback }` for lossless same-app copy/paste. Ignore it on paste if its `rawTextFallback` doesn't match `text/plain` (indicating the clipboard was modified externally).

---

### 2. Pasting a TSV Block from Google Sheets

#### Trigger & Target Mapping
- Intercept `Cmd/Ctrl+V` only when the grid has cell/range focus and is **not** in active in-cell edit mode.
- **Anchor rule:**
  - Single-cell TSV into multi-cell selection → fill-repeat across the selection (skipping locked cells).
  - Multi-cell TSV onto single-cell focus or mismatched selection → anchor at selection's top-left cell `(r_anchor, c_anchor)` and expand to the TSV's `rows × cols`.
- **Bounds overflow:**
  - Columns past the rightmost grid column → truncate and count in summary (`N columns ignored past grid edge`).
  - Rows past the last BOM row → truncate by default and report in summary with an explicit **Append N rows** action (prevents accidental junk rows while making bulk expansion one click).

#### Parsing Pipeline
```text
clipboardData ("text/plain")
  └─► RFC 4180 TSV parser (accepts \r\n, \n, \r; handles quoted \t, \n, "")
        └─► Strip exactly ONE trailing newline emitted by Sheets (keep explicit blank rows)
              └─► Map (dr, dc) → (rowId, colKey) in current visual order
                    └─► Classify every mapped cell
                          ├─► Locked column? ──► Equal to current? SILENT_NO_OP : SKIPPED_LOCKED_DIFF
                          ├─► Normalize & validate
                          │     ├─► Fails parse/domain/unique check ──► INVALID (overlay draft, keep committed)
                          │     ├─► Equals current committed value ───► NO_OP (clear prior error overlay if any)
                          │     └─► Valid & different ────────────────► APPLIED (commit value, clear prior error overlay)
                          └─► Single atomic commit (values + overlays + derived costs + history entry)
```

#### Normalization & Parsing Rules (Google Sheets Edge Cases)
- Trim leading/trailing spaces on `component_sku` and numeric columns (do not collapse internal spacing in `description`).
- **Spreadsheet error literals:** Explicitly detect `#N/A`, `#REF!`, `#VALUE!`, `#DIV/0!`, `#NAME?`, `#ERROR!` and attach a targeted message (`Source formula error "#N/A"`).
- **Currency & grouping** (`unit_cost`, `quantity`): Strip currency symbol (e.g. `$`) and locale thousands separators (`,`). Parse using the grid's active locale (e.g. en-US `.` decimal).
- **Parenthetical negatives:** Parse `($5.00)` as `-5.00`, then fail the domain check with `"Unit cost cannot be negative"` (far clearer than `"Not a number"`).
- **Percentages (`scrap_pct`):**
  - With `%` suffix (`"5%"`, `"2.5%"`) → divide by 100 (`0.05`, `0.025`).
  - Bare number (`"5"`, `"0"`) → treat as percentage points (`5` → `0.05`, matching manual typing).
  - Bare decimal in `(0, 1)` (e.g. `"0.05"` copied from an unformatted Sheets cell) → apply consistently as `0.05%` **and** attach a non-blocking amber hint (`Interpreted "0.05" as 0.05% — include "%" for 5%`) so a 100× unit mismatch is never silent.
- **Empty strings:** Required columns (`component_sku`, `unit_cost`, `quantity`) fail with `"Required value"`; `scrap_pct` follows one explicit rule (either required, or empty → `0%`).

#### Concrete Worked Example (4 × 6 TSV Pasted at Row 2, Col `component_sku`)

Existing grid rows 2–5 all have `lead_time_days = 14`, and Row 3 currently has `unit_cost = 12.50`, Row 4 has `quantity = 20`, `scrap_pct = 5%`.

Incoming Google Sheets TSV (`\t` shown as `│`, `\n` as `↵`):
```text
MTR-402 │ Servo Motor        │ $18.25 │ 100   │ 2.5% │ 21
BRK-118 │ Mounting Bracket   │ TBD    │ 50    │ 5%   │ 14
FST-009 │ Hex Bolt M6        │ 0.12   │ -10   │ 120% │ 30
WSH-014 │ "Washer, ""M6""↵Flat" │ 0.045 │ 1,000 │ 0% │ 14
```

Cell-by-cell outcome:
- **Valid edits committed (`APPLIED`):** `MTR-402`/`Servo Motor`/`18.25`/`100`/`2.5%`, `BRK-118`/`Mounting Bracket`/`50`/`5%`, `FST-009`/`Hex Bolt M6`/`0.12`, `WSH-014`/`Washer, "M6"\nFlat`/`0.045`/`1000`/`0%`.
  *(Values equal to the cell's prior committed value are classified `NO_OP` rather than counted as edits.)*
- **Invalid cells (`INVALID` — committed value preserved, raw draft overlaid):**
  - Row 3 `unit_cost`: `"TBD"` → invalid number; **committed value remains `$12.50`**.
  - Row 4 `quantity`: `"-10"` → must be `> 0`; **committed value remains `20`**.
  - Row 4 `scrap_pct`: `"120%"` → must be `< 100%`; **committed value remains `5%`**.
- **Locked `lead_time_days` column (`SKIPPED_LOCKED` — never overwritten):**
  - Row 2 (`21` vs `14`) and Row 4 (`30` vs `14`) → **kept at `14`**, logged as `SKIPPED_LOCKED_DIFF` (non-blocking warning).
  - Row 3 (`14` vs `14`) and Row 5 (`14` vs `14`) → **silently skipped** (no visual warning; counted only as unchanged/locked in summary detail).

---

### 3. Invalid Cells & Batch Error Summary (Preserving Valid Edits)

#### Inline Cell Presentation
1. **Valid applied cells (`APPLIED`):**
   - Commit immediately; derived `extended_cost` and BOM total update immediately.
   - Brief (~1.5s) subtle tint flash (e.g., soft green/blue) confirming the paste landed.
2. **Invalid cells (`INVALID`):**
   - **Data layer:** Stores the **last valid committed value** (`$12.50`, `20`, `5%`). Totals remain numerically valid.
   - **Visual layer:** Shows an error draft overlay with:
     - `2px` inset red error ring + top-right `!` corner triangle (non-color cue).
     - Displays the **rejected raw text** (e.g. `TBD`) in error-tinted italic style so the user sees what failed and can fix typos inline without returning to Google Sheets.
     - Optional subtle lock/info dot on the row's derived `extended_cost` tooltip (`Calculated using last valid value: $12.50`).
   - **Hover / Focus popover:**
     - Error message: `Unit cost must be a non-negative number (pasted "TBD").`
     - Preserved value line: `Previous valid value kept: $12.50`
     - Actions: **Edit** (`Enter` / `F2`, opens editor pre-filled and selected with `"TBD"`), **Revert to $12.50** (clears overlay), **Copy pasted value**.
3. **Locked column conflicts (`SKIPPED_LOCKED_DIFF`):**
   - Styled **distinctly from errors** (slate/amber lock icon + brief subtle border pulse, never red).
   - Tooltip: `Lead time is ERP-managed (read-only). Pasted "21" ignored; kept "14".`
   - Rows where pasted lead time matched the existing value get **no** cell decoration.

#### Non-Modal Batch Error Summary Bar
Never show a blocking modal that forces confirmation before inspecting the grid. Dock a slim, persistent **summary bar directly above the grid** (expandable into a detail drawer):

> **Example bar:**
> `Paste applied with issues · 11 updated · 3 errors (previous values kept) · 2 locked lead-time values skipped · 2 unchanged`
> `[Prev] [Next Issue (F8)]  [View details]  [Revert 3 errors]  [Undo paste]`

- **View details (expandable drawer):** Groups issues into collapsible sections: *Invalid format / range*, *Locked column skipped (differed)*, *Unit ambiguity hints*, *Truncated rows/columns*. Each row lists `Row # / SKU · Column · Pasted → Kept · Reason` and clicking it scrolls to and focuses that cell.
- **Undo paste:** Reverts the entire batch atomically (see Section 4).
- **Revert 3 errors:** Clears all invalid draft overlays while keeping all 11 valid edits committed (recorded as its own undoable `CLEAR_ERRORS` entry).
- **Dismiss / Collapse:** Never silently lose awareness of unresolved errors. If `errorCount > 0`, *Dismiss* collapses the bar to a persistent toolbar badge (`3 paste errors`) rather than destroying the state.
- **Save / Release guard:** Draft autosave can store committed values (never corrupting the BOM); publishing/releasing to ERP warns or blocks while unresolved invalid overlays exist, explicitly naming which cells still hold unapplied drafts.

#### Live Resolution Lifecycle
- Fixing `"TBD"` → `"14.00"` inline immediately commits `14.00`, recalculates `extended_cost` and BOM total, clears that cell's overlay, and decrements the banner (`3 errors → 2 errors`).
- Pressing `Esc` during inline edit exits without dropping the error overlay (so users don't lose track of unresolved items).
- Re-pasting over an invalid cell replaces its error overlay (or clears it if the new value is valid).
- When `errorCount` drops to `0`, auto-transition the bar to a quiet dismissible summary (keeping locked-skip notes visible until dismissed).

#### Accessibility
- Announce the batch outcome once via `aria-live="polite"` (summary counts only, never reading cell-by-cell).
- Set `aria-invalid="true"` and `aria-describedby` on invalid cells pointing to the reason + kept value.
- Pair colors with icons/shapes (`!` triangle for errors, lock glyph for read-only skips, `?` hint for bare-decimal `%` ambiguity).
- Keyboard shortcuts: `F8` / `Shift+F8` jumps next/previous issue; `Enter` / `F2` edits the rejected text; `Cmd/Ctrl+Z` rolls back the batch.

---

### 4. Atomic Undo / Redo Behavior

#### Transaction Schema (`HistoryEntry`)
Key all deltas by **stable `rowId` and `colKey`** (never visual row index) so sorting or filtering never misapplies an undo:

```ts
type HistoryEntry = {
  id: string;
  kind: 'PASTE_BATCH' | 'CELL_EDIT' | 'CLEAR_ERRORS';
  timestamp: number;
  label: string; // e.g., "Paste 4×6 block (11 updated, 3 errors)"
  cellDeltas: Array<{
    rowId: string;
    colKey: EditableColumnKey; // lead_time_days is structurally excluded
    beforeValue: CellValue;
    afterValue: CellValue;
  }>;
  errorOverlayDeltas: Array<{
    rowId: string;
    colKey: EditableColumnKey;
    beforeError: ErrorOverlay | null; // { rawText, code, message, pastedAt }
    afterError: ErrorOverlay | null;
  }>;
  lockedSkipSnapshot: LockedSkipItem[]; // metadata only; never written to grid cells
  selectionBefore: SelectionRange;      // rowId/colKey anchored
  selectionAfter: SelectionRange;
};
```

#### What Forms One Atomic Step
- **Whole paste (`PASTE_BATCH`):** 1 entry covering all `APPLIED` cell mutations **and** all created/replaced/cleared error overlays **and** the summary banner snapshot.
- **Subsequent inline fix (`CELL_EDIT`):** 1 entry capturing both the committed value change (`12.50 → 14.00`) and error overlay clearance (`"TBD" → null`).
- **Revert all errors (`CLEAR_ERRORS`):** 1 entry clearing only `errorOverlayDeltas`, leaving valid edits intact.
- **Locked cells:** Structurally excluded from `cellDeltas`—undo/redo can never overwrite ERP-managed `lead_time_days`, even after background ERP refreshes.
- **Derived columns:** Excluded from `cellDeltas`; recomputed synchronously inside the same state reducer after applying deltas.

#### Worked Undo / Redo Timeline
| Step | Action | Committed State | Error Overlays | Banner | History Cursor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `S0` | Initial BOM | Original values | None | Hidden | `[ ]` |
| `S1` | Paste 4×6 block | +11 valid edits | `TBD`, `-10`, `120%` | `11 updated · 3 errors · 2 locked skipped` | `[PASTE_BATCH]*` |
| `S2` | Fix Row 3 `unit_cost` (`"TBD"` → `14.00`) | +11 valid edits + `$14.00` | `-10`, `120%` | `2 errors · 2 locked skipped` | `[PASTE_BATCH, CELL_EDIT]*` |
| `S1` | **Undo #1** (`Cmd/Ctrl+Z`) | Row 3 reverts to `$12.50` | **`TBD` restored**, `-10`, `120%` | `3 errors · 2 locked skipped` | `[PASTE_BATCH*, CELL_EDIT]` |
| `S0` | **Undo #2** (`Cmd/Ctrl+Z`) | **All 11 valid edits reverted** atomically | **All 3 overlays cleared** | Hidden | `[ ]*` (2 redo) |
| `S1` | **Redo #1** (`Cmd/Ctrl+Shift+Z`) | **All 11 valid edits re-applied** atomically | `TBD`, `-10`, `120%` restored | `11 updated · 3 errors · 2 locked skipped` | `[PASTE_BATCH*, CELL_EDIT]` |
| `S2` | **Redo #2** (`Cmd/Ctrl+Shift+Z`) | Row 3 becomes `$14.00` | `-10`, `120%` | `2 errors · 2 locked skipped` | `[PASTE_BATCH, CELL_EDIT]*` |

#### Edge Cases & Invariants
- **Single synchronous commit:** Applying a `HistoryEntry` updates `cells`, `errorOverlays`, `bannerState`, derived `extended_cost` / BOM total, and selection in one reducer transaction—no intermediate half-undone renders or temporarily wrong totals.
- **No-op paste:** If both `cellDeltas` and `errorOverlayDeltas` are empty (e.g. only unchanged values or matching locked cells were pasted), push **no** history entry so `Cmd/Ctrl+Z` never wastes a press. Show a transient toast (`No changes applied — 2 unchanged, 2 locked skipped`).
- **Invalid-only paste:** If `cellDeltas` is empty but `errorOverlayDeltas` is non-empty (e.g., pasting `"TBD"` onto a single numeric cell), **do** push a `PASTE_BATCH` entry so `Cmd/Ctrl+Z` removes the error overlay and banner cleanly.
- **Active in-cell editing:** `Cmd/Ctrl+Z` delegates to native text-input undo while editing; grid-level undo applies only outside edit mode.
- **Sorting / filtering:** Deltas apply to hidden/filtered rows accurately via `rowId`; toast calls out when restored changes occurred off-view (`Undid paste — 11 cells restored, 3 in filtered rows`).
- **Dirty state & branching:** Undoing back to the last-saved state clears the dirty flag. Any new mutating action after Undo clears the Redo stack.
- **Stack capacity:** Cap undo depth (e.g. 50–100 entries) and evict oldest entries; compact delta storage keeps even multi-thousand-cell pastes lightweight.
- **External / ERP updates:** Background refreshes to `lead_time_days` bypass the undo stack and stay intact across undo/redo. If a row in an older delta no longer exists (e.g., deleted outside the current session stack), skip that orphaned delta gracefully and notify the user.
