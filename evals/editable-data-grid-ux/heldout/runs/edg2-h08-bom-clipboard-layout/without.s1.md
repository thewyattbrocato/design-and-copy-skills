## Core State Model

Every editable cell stores a two-value state so valid edits commit immediately without losing malformed input or crashing cost rollups:

| Field | Purpose |
| :--- | :--- |
| `rawInput` | Exact string last typed or pasted (e.g., `"TBD"`, `"$4.25"`). |
| `committedValue` | Last **valid** canonical typed value (`number \| string \| null`). Used by live BOM cost rollups while a cell is invalid so totals never turn into `NaN`. |
| `displayValue` | Formatted UI string (e.g., `$4.2500`, `2.5%`, `14 d`). |
| `validationState` | `'valid' \| 'invalid' \| 'warning'` plus optional `errorCode` / `errorMessage`. |
| `locked` | `true` for the **Lead Time** column (ERP/supplier-master owned: selectable and copyable, never paste-editable). |
| `dirty` | `true` when `committedValue` differs from the saved server baseline or `validationState === 'invalid'`. |

**Rollup & Save Gate:** While any cell is `'invalid'`, BOM cost rollups continue using each invalid cell’s `committedValue` fallback, display a subtle `"Unverified — N invalid cells excluded"` badge, and disable **Save / Publish BOM** (optional separate **Save Draft** allowed if the backend stores raw drafts).

---

## 1. Copy Serialization (Single Cells & Rectangular Ranges)

### Clipboard MIME Layers
On `Cmd+C` / `Ctrl+C`, write up to three representations in parallel (falling back to `text/plain` + `text/html` where custom web MIME types are unsupported):

1. **`text/plain`** (primary external format): TSV compatible with Google Sheets, Excel, Notion, and plain-text editors.
2. **`text/html`**: Minimal `<table>` with `<td>` text and spreadsheet formatting hints (e.g., preserving leading zeros in SKUs).
3. **`application/x-bom-grid+json`** (same-app round-trip): Schema version, ordered column IDs, raw unrounded canonical values, and `validationState`. Prevents rounding drift and unit ambiguity when copying/pasting between BOM grids.

### Single Cell vs. Rectangular Range Rules

| Scope | Serialization Rules |
| :--- | :--- |
| **Inline edit mode** (caret active inside cell) | Defer to native browser copy of the selected substring. |
| **Single cell** (grid navigation mode) | Write the single cell value to `text/plain` with **no trailing `\t` or `\n`**, so pasting into search boxes, forms, or Sheets cells never injects an extra row. |
| **Rectangular range** (default `Cmd+C`) | Rows joined by `\n`, columns joined by `\t`, **no trailing `\n`**. Preserve exact rectangle geometry: include empty cells as empty strings between tabs and **include locked Lead Time cells** in place so column alignment stays 1:1. **Data cells only** (matches Excel/Sheets muscle memory). |
| **With headers** (`Cmd+Shift+C` / context menu) | Same rectangular rules, prepended with header row including units (`Component SKU\tDescription\tUnit Cost\tQuantity\tScrap %\tLead Time (days)`). |
| **Filtered / hidden rows** | **Exclude** rows hidden by active filters or collapsed groups (WYSIWYG). Show a transient toast confirming copied dimensions, e.g., `"Copied 12 rows × 6 columns"`. |
| **TSV escaping** (RFC-4180 style) | Wrap a cell in `"..."` and double internal quotes (`""`) **only** when the value contains `\t`, `\n`, `\r`, or `"`. |

### Per-Column `text/plain` Serialization Contract

| Column | `text/plain` Format | Rationale |
| :--- | :--- | :--- |
| **Component SKU** | Raw string (e.g., `0045-A1`) | Preserves leading zeros and casing. |
| **Description** | Exact string (TSV-quoted if needed) | Round-trips commas, quotes, and line breaks cleanly. |
| **Unit Cost** | Unformatted decimal, full stored precision (e.g., `4.2500`, `0.0425`) | No `$` or thousands commas so Sheets treats it as numeric with zero rounding loss. Display currency formatting lives in `text/html` (or a secondary **Copy Formatted** action). |
| **Quantity** | Plain integer/decimal (e.g., `250`, `12.5`) | No thousands commas or UoM suffix. |
| **Scrap %** | Explicit percent string (e.g., `2.5%`) | Google Sheets and Excel parse `2.5%` directly as percentage `0.025` instead of `250%`. Custom JSON MIME carries canonical `2.5`. |
| **Lead Time (locked)** | Pure numeric days (e.g., `14`) | Always copyable even though locked; pure number lets Sheets run `MAX`/`AVERAGE` formulas (header carries `(days)`). |
| **Any cell in `'invalid'` state** | Its exact `rawInput` (e.g., `TBD`) | "What you see is what you copy" so users can export broken entries to fix them offline. Toast notes `"Includes N invalid cells copied as raw text"`. |

---

## 2. Pasting a TSV Block from Google Sheets

### Concrete Reference Scenario
Existing rows `2–5` all have locked `Lead Time = 14`. User selects anchor `A2` and pastes this 4×6 TSV copied from Google Sheets:

| Row | Component SKU | Description | Unit Cost | Quantity | Scrap % | Lead Time (locked) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **2 (before)** | `CMP-101` | `Steel Bracket Old` | `$3.90` | `80` | `2.0%` | `14` |
| **2 (paste)** | `CMP-101` | `Steel Bracket` | `$4.25` | `100` | `2.5%` | `21` *(locked diff)* |
| **3 (before)** | `CMP-102` | `Rubber Gasket` | `$3.80` | `250` | `1.0%` | `14` |
| **3 (paste)** | `CMP-102` | `Rubber Gasket` | **`TBD`** *(invalid)* | `250` | `1.0%` | `10` *(locked diff)* |
| **4 (before)** | `CMP-103` | `M6 Bolt` | `$0.12` | `400` | `1.5%` | `14` |
| **4 (paste)** | `CMP-103` | `M6 Bolt` | `0.12` | **`500x`** *(invalid)* | **`-3%`** *(invalid)* | `7` *(locked diff)* |
| **5 (before)** | `CMP-104` | `Aluminum Plate` | `$18.50` | `10` | `4.0%` | `14` |
| **5 (paste)** | `CMP-104` | `Aluminum Plate` | `18.50` | `10` | `4%` | `14` *(locked match)* |

**Result accounting (24 cells total):** `4 updated` · `3 errors` · `3 locked skipped` · `14 unchanged` (`13` editable unchanged + `1` matching locked cell). Only the **7 mutated cells** (`4 valid + 3 invalid`) enter the undo patch.

### Step-by-Step Paste Pipeline

1. **Payload selection & parsing**
   - Prefer `application/x-bom-grid+json` for internal pastes; otherwise prefer `text/plain` TSV (ignore noisy Google Sheets `text/html` wrapper styles unless `text/plain` is absent).
   - Parse with a **state-machine TSV parser** (never naive `split('\n')` / `split('\t')`) so quoted multiline descriptions and embedded tabs/quotes remain intact.
   - Normalize `\r\n` and `\r` to `\n`. Strip **exactly one** trailing newline added by Sheets; preserve intentional empty cells and interior blank rows.
   - **Header guard:** Do not silently drop row 1. If every cell in pasted row 1 matches normalized BOM column headers, leave it in place or surface a one-click `"First row looks like headers — Ignore header row"` action in the paste banner.

2. **Positional mapping & bounds**
   - **1×1 paste into a multi-cell selection:** Broadcast the single value to every **unlocked** cell in the selection; silently skip locked cells.
   - **R×C paste:** Anchor at top-left of selection and map positionally `(r0 + dr, c0 + dc)`. **Never skip over the locked Lead Time column** when advancing `dc` (shifting subsequent columns left would corrupt data).
   - **Filtered rows:** Map onto **visible rows only** in display order; note in summary if hidden rows were bypassed.
   - **Right overflow (extra columns):** Clip excess columns without shifting and record `N columns out of bounds skipped`.
   - **Bottom overflow (extra rows):** Auto-append draft BOM rows (up to a safety cap, e.g., 500 rows) with Lead Time empty/locked (`—`, populated when SKU resolves from ERP). If the grid disallows row creation, clip at the last row and report skipped rows.

3. **Locked Lead Time cell handling**
   - **Never** abort the paste when the TSV block intersects Lead Time.
   - **Never** write to Lead Time or mark it as an error or dirty cell.
   - Compare against current locked value:
     - **Differs** (e.g., `21 ≠ 14`): skip write and increment `lockedSkippedCount` (*Skipped — Read-only*, non-blocking).
     - **Matches** (e.g., `14 == 14`): count as unchanged to avoid inflating warning noise.
   - **All-locked paste** (e.g., pasting directly onto a Lead Time cell): make zero edits, push **no** undo transaction, pulse a brief lock tooltip/border shake, and show toast: `"Lead Time is read-only (managed by ERP). Paste skipped."`

4. **Per-column normalization vs. validation**

   | Column | Safe Auto-Normalization | Validation Rule | Rejected Examples |
   | :--- | :--- | :--- | :--- |
   | **Component SKU** | Trim, optional uppercase | Non-empty, allowed charset/length. Unknown ERP SKU is an async **warning** (batched lookup), not a paste block. | `""` (required) |
   | **Description** | Trim `\r`, preserve text | Max length (e.g., 255 chars); empty clears if nullable. | Over max length |
   | **Unit Cost** | Trim, strip BOM currency symbol (`$`/`USD`) and locale thousands `,` | Finite decimal `>= 0` (up to 4 decimals; warn if rounded). Reject **mismatched** currency symbols (`€4.25`). | `"TBD"`, `"12.5 ea"`, `"-4.25"`, `"€4.25"`, `"#REF!"` |
   | **Quantity** | Trim, strip thousands `,` | Finite number `> 0`. Enforce integer for discrete UoMs (`EA`, `PCS`); allow decimals for continuous (`KG`, `M`). | `"500x"`, `"10 pcs"`, `"0"`, `"-2"`, `"#VALUE!"` |
   | **Scrap %** | Trim, strip trailing `%`, parse `4%` and `4` as `4.0` (canonical percent scale `0–100`) | Finite number `>= 0` and `< 100` *(strict `< 100` required if using yield-loss formula `qty / (1 - scrap)`; if using allowance `qty × (1 + scrap)`, allow up to `100` with a warning above `50%`)*. Emit non-blocking **warning** if no `%` sign and value is `0 < x < 1` (e.g., `"Parsed as 0.025%. Did you mean 2.5%?"`). | `"-3%"`, `"105%"`, `"low"`, `"#DIV/0!"` |

   - **Spreadsheet formula errors** (`#REF!`, `#N/A`, `#VALUE!`, `#DIV/0!`, `#ERROR!`, `#NAME?`): detect explicitly and emit `"Spreadsheet formula error (#REF!)"` rather than a generic type error.
   - **Empty cell pasted over valid value:** Clear if nullable (`Description`); enter `'invalid'` (`"Required"`) if required (`SKU`, `Unit Cost`, `Quantity`), retaining `committedValue` as fallback.

5. **Partial-success commit**
   - Execute parsing and synchronous validation in one batched store update (single re-render; chunk/worker above ~10k cells).
   - Commit **valid editable edits immediately** (`$4.25`, `100`, `2.5%`, `Steel Bracket`).
   - Store **invalid cells** in `'invalid'` state with `rawInput` visible (`TBD`, `500x`, `-3%`) and `committedValue` preserved.
   - Skip unchanged cells so they do not mark rows dirty or bloat undo patches.
   - Batch any async ERP SKU checks in one debounced request after paste settles.

---

## 3. Invalid Cells & Batch Error Summary (Preserving Valid Edits)

### In-Grid Visual States (Zero Layout Shift, WCAG-Safe)
Never encode status by color alone, and use `box-shadow: inset` rather than changing border width so row heights and column widths never jump.

| Cell State | Visual Treatment | Text Shown | Accessibility / Interaction |
| :--- | :--- | :--- | :--- |
| **Valid pasted edit** | Subtle transient blue/green left bar (fades after ~2.5s) + persistent dirty corner dot | Formatted `displayValue` (`$4.25`) | Normal editable behavior. |
| **Invalid (error)** | 2px inset red ring, soft danger tint, small top-right alert triangle icon | Rejected `rawInput` (`TBD`, `500x`, `-3%`) at `≥ 4.5:1` contrast | `aria-invalid="true"`, `aria-describedby` popover. Blocks Save/Publish. |
| **Warning** | Amber dashed left edge + dot (e.g., high scrap, ambiguous `0.025`, unknown SKU) | Formatted or raw value | Does **not** block Save/Publish. |
| **Locked (Lead Time)** | Muted surface tint + lock icon in column header | `14 d` | Copyable/selectable; cursor feedback only on edit attempt. |

- **Cell popover (on focus or hover):** Shows column + exact reason (`Unit Cost: "TBD" is not a valid number`), expected format (`Non-negative number, e.g., 4.25`), previous valid value (`$3.80`), and an inline **`Revert cell`** button. Pressing `Enter`, double-clicking, or typing opens inline edit pre-filled with `rawInput` selected for fast correction.
- **Row gutter badges & scrollbar ticks:** Display a compact red error-count dot/badge in the frozen row-index column (e.g., `1` on Row 3, `2` on Row 4) plus thin red ticks on the vertical scrollbar track so errors remain discoverable when scrolled away.
- **Live re-validation:** Fixing an invalid cell and committing (`Enter` / `Tab` / blur) immediately clears its red styling, decrements banner/gutter counts, updates cost rollups, and unlocks **Save BOM** the moment `errorCount === 0`. Pressing `Escape` while editing only cancels the active edit and leaves the invalid cell intact.

### Non-Modal Batch Error Summary (No Blocking Dialog)
Never show a modal dialog that blocks grid context or risks discarding valid edits on dismiss. Use a persistent two-tier surface:

1. **Docked Toolbar Summary Strip** (stays visible while `errorCount > 0`; auto-dismisses after ~5s only when errors and skipped-locked counts are both `0`):
   ```text
   Paste applied:  ✓ 4 updated   ▲ 3 errors   🔒 3 locked skipped   14 unchanged
   [ Jump to next error (F8) ]  [ View details ]  [ Revert errors only ]  [ Undo paste (⌘Z) ]
   ```
   - **`Jump to next error` (`F8` / `Shift+F8`):** Cycles through invalid cells in row-major order, scrolling vertically/horizontally and focusing each cell.
   - **`Revert errors only`:** Restores **only** the 3 invalid cells to their `committedValue` (`$3.80`, `400`, `1.5%`), keeping all **4 valid edits**.
   - **`Undo paste` (`Cmd+Z`):** Atomically reverts the entire paste (all 4 valid edits **and** all 3 invalid draft cells).

2. **Expandable Error Summary Drawer** (toggled via `View details` or clicking a count chip; docked at bottom/right so the grid remains editable):
   - Tabs (hide tabs with count `0`): **Errors (3)** *(default)* · **Skipped — Locked (3)** · **Warnings (N)** · **Out of bounds (N)**.
   - Each error row lists: `Row # · SKU` | `Column` | `Pasted` (`TBD`) | `Previous` (`$3.80`) | `Reason` | `Revert`.
   - Clicking any entry scrolls to and selects that cell in the grid.
   - **`Show only rows with errors`** filter toggle for large BOMs (shows an `"All errors resolved — Clear filter"` bar rather than abruptly hiding the row once fixed).
   - **`Copy error report`** exports the failed rows as TSV (`Row, SKU, Column, Pasted Value, Reason`) to send back to the spreadsheet owner.

---

## 4. Atomic Undo / Redo Behavior

### History Data Model (Patch-Based, Bounded to 100–200 Transactions)
Key patches on stable `rowId` (never visible row index) and store full `CellSnapshot` objects so undo/redo accurately restores invalid states, sorting/filtering never corrupts targets, and memory stays compact:

```ts
interface CellSnapshot {
  rawInput: string;
  committedValue: string | number | null;
  validationState: 'valid' | 'invalid' | 'warning';
  errorCode?: string;
  errorMessage?: string;
  dirty: boolean;
}

interface CellPatch {
  rowId: string;
  columnId: string;
  before: CellSnapshot;
  after: CellSnapshot;
}

interface HistoryTransaction {
  id: string;
  kind: 'edit' | 'paste' | 'revert-errors' | 'clear' | 'fill' | 'row-add' | 'row-delete';
  label: string;                // e.g., "Paste 7 cells (4 updated, 3 invalid)"
  patches: CellPatch[];         // ONLY mutated cells; never locked/unchanged
  addedRowIds?: string[];       // draft rows appended by paste (saved with position)
  selectionBefore: SelectionRange;
  selectionAfter: SelectionRange;
  batchMeta?: { lockedSkipped: number; unchanged: number; clipped: number };
}
```

### Atomicity & Scope Rules
- **1 Paste = 1 Transaction:** All valid updated cells, all invalid draft cells, and any auto-appended draft rows commit as **one** `HistoryTransaction`. Locked skipped cells and unchanged cells are omitted.
- **No-op paste pushes nothing:** If a paste hits only locked cells, unchanged values, or out-of-bounds area, nothing is pushed onto the undo stack so `Cmd+Z` never wastes a keypress.
- **No coalescing across `paste`:** Subsequent manual edits and `Revert errors only` each push their own separate transaction.
- **Inline edit precedence:** While a cell editor is open, `Cmd+Z` runs the text input's local undo. Once committed or closed, `Cmd+Z` pops the grid transaction stack.
- **Redo stack & Save behavior:** Any new mutating transaction clears the redo stack; read-only actions (copy, selection, sort, filter, opening the error drawer, jumping with `F8`) do **not**. Saving to the server does **not** clear undo—undoing past the saved checkpoint simply flips affected cells back to `dirty`.

### Undo / Redo Execution Mechanics
- **Undo (`Cmd+Z` / `Ctrl+Z`):** Pop `T`, push to redo stack, apply every `patch.before` and remove `addedRowIds` in **one batched update** (one rollup recalculation, zero flicker), restore `selectionBefore`, and scroll anchor into view.
- **Redo (`Cmd+Shift+Z` / `Ctrl+Y` / `Ctrl+Shift+Z`):** Pop `T`, push to undo stack, re-insert `addedRowIds` at saved positions, apply every `patch.after` in one batched update, restore `selectionAfter`.
- **Single source of truth for UI state:** Recompute `errorCount`, row gutter badges, scrollbar ticks, summary strip visibility, and Save gate directly from the grid state after every undo/redo—never from stale counters.
- **Safety edge cases:**
  - **Cell locked after edit:** If a concurrent ERP update locks a cell present in `T`, skip patching that cell during undo/redo and toast `"Skipped 1 cell locked since edit"`.
  - **Active filter hides affected rows:** Still apply patches by `rowId` and toast `"Undid paste — N affected rows are hidden by active filter"`.

### Concrete Transaction Walkthrough (Reference 4×6 Example)

| Step | Action | Undo Stack Top | Grid State | Banner / Save Gate |
| :--- | :--- | :--- | :--- | :--- |
| 0 | Initial state | *(empty)* | Rows 2–5 baseline valid (`14 d` locked) | Hidden · Save **Enabled** |
| 1 | Paste 4×6 TSV at `A2` | **T1** (`paste`, 7 patches) | 4 valid edits committed; 3 invalid (`TBD`, `500x`, `-3%`); 3 locked skipped | `4 updated · 3 errors · 3 locked skipped · 14 unchanged` · Save **Disabled** |
| 2 | Fix Row 3 Unit Cost `TBD` → `4.10` | **T2** (`edit`, 1 patch) | 5 valid edits; 2 invalid left (`500x`, `-3%`) | `2 errors` · Save **Disabled** |
| 3 | Click **Revert errors only** | **T3** (`revert-errors`, 2 patches) | 5 valid edits kept; Row 4 reverted to `400`, `1.5%` | `0 errors` (transient toast) · Save **Enabled** |
| 4 | `Cmd+Z` (Undo 1) | **T2** | Undoes **T3**: 2 invalid cells (`500x`, `-3%`) return; 5 valid edits remain | `2 errors` · Save **Disabled** |
| 5 | `Cmd+Z` (Undo 2) | **T1** | Undoes **T2**: Row 3 returns to `TBD` (3 invalid, 4 valid) | `3 errors` · Save **Disabled** |
| 6 | `Cmd+Z` (Undo 3) | *(empty)* | Undoes **T1** atomically: all 7 pasted cells rolled back to baseline | Banner cleared (`"Undid: Paste 7 cells"`) · Save **Enabled** |
| 7 | `Cmd+Shift+Z` × 3 | **T3** | Re-applies T1 → T2 → T3 deterministically, restoring exact `rawInput`, badges, and summary metadata at each step | `0 errors` · Save **Enabled** |

### Keyboard Shortcuts Summary

| Shortcut | Action |
| :--- | :--- |
| `Cmd/Ctrl + C` | Copy single cell or rectangular range (data only, TSV + HTML + JSON) |
| `Cmd/Ctrl + Shift + C` | Copy selection with column headers and units |
| `Cmd/Ctrl + V` | Paste TSV block (partial-success, skip locked Lead Time, 1 atomic transaction) |
| `Cmd/Ctrl + Z` | Local text undo (editing) / atomic grid transaction undo (navigation) |
| `Cmd/Ctrl + Shift + Z` / `Ctrl + Y` | Atomic grid transaction redo |
| `F8` / `Shift + F8` | Jump to next / previous invalid cell |
| `Escape` | Cancel active inline edit or close error drawer (preserves valid edits & error states) |
