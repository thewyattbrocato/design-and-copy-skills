Below is the complete clipboard, validation, and batch-undo interaction specification for a manufacturing BOM cost grid.

---

## 0. Grid Schema & Cell State Model

| Column Key | Header | Editable | Clipboard `text/plain` | Internal Type | Validation Rule |
|---|---|---|---|---|---|
| `component_sku` | Component SKU | Yes | Raw trimmed string | `string` | Required, non-empty, single-line, max 64 chars |
| `description` | Description | Yes | Raw string (RFC 4180-quoted if needed) | `string` | Optional, max 255 chars (empty clears) |
| `unit_cost` | Unit Cost | Yes | Plain decimal, full precision (`0.0425`) | `Decimal` | Required, finite, `>= 0`, up to 6 decimals |
| `quantity` | Quantity | Yes | Plain decimal (`250`, `1.5`) | `Decimal` | Required, finite, `> 0` |
| `scrap_pct` | Scrap % | Yes | Percentage with `%` suffix (`3.5%`) | `Decimal` (pts) | Optional (empty → `0`), finite, `0 <= x < 100` *(yield math `qty / (1 - x/100)`)* |
| `lead_time_days` | Lead Time | **Locked** | Plain integer (`14`) | `integer` | Read-only from ERP/supplier master; copyable, never writable |

> **Dual-layer state per editable cell:** Every editable cell stores `{ committedValue, draftError? }`, where `draftError = { rawText, errorCode, message }`. Valid edits update `committedValue` immediately; invalid edits never corrupt `committedValue`—they sit in `draftError` as an overlay so the user sees what failed while downstream numeric state stays clean.

---

## 1. Copy Serialization (Single Cells & Rectangular Ranges)

Write both `text/plain` (authoritative for Google Sheets/Excel) and `text/html` (preserves display formatting and column metadata for rich targets) via `ClipboardItem`.

### Single-Cell Copy (`Cmd/Ctrl+C`)
- **Unformatted canonical `text/plain`** so spreadsheet targets preserve full numeric precision without string coercion:
  - `component_sku`: trimmed raw SKU (`BOLT-M6-20`)
  - `description`: raw text; RFC 4180-quoted (`"..."`, escaping `"` as `""`) **only** if it contains `\t`, `\r`, `\n`, or `"`
  - `unit_cost`: dot-decimal with full stored precision, no currency symbol or thousands separators (`0.0425`, even if displayed as `$0.04`)
  - `quantity`: dot-decimal, no thousands separators or unit suffix (`1250`, `1.5`)
  - `scrap_pct`: numeric value with `%` suffix and no space (`3.5%`). Google Sheets parses `3.5%` directly as a percentage (`0.035`), whereas pasting bare `3.5` into a `%`-formatted cell turns it into `350%`
  - `lead_time_days` (locked): **included** as raw integer (`14`, no `" days"` suffix). Locked means read-only, not uncopyable
- **No trailing newline** (`\n`) on single-cell copies.
- **Optional `text/html`**: `<table><tr><td data-bom-col="unit_cost" data-bom-raw="0.0425">$0.04</td></tr></table>` (standard web Clipboard API allows `text/plain` and `text/html`; use `web application/x-bom-grid+json` only as an enhancement for in-app paste fidelity).

### Rectangular-Range Copy
- **Delimiters**: `\t` (TAB) between columns, `\n` (LF) between rows, **no trailing `\n`** after the final row.
- **Headers**: Excluded on standard `Cmd/Ctrl+C` (matches Sheets/Excel data copy). Provide an explicit *"Copy with Headers"* menu action if needed.
- **Locked columns**: Included in their exact visual column position so rectangular alignment survives round-trip pasting.
- **Empty/null cells**: Serialized as empty string `""` (preserving consecutive `\t\t` delimiters).
- **Hidden/filtered rows**: Excluded; serialize only visible rows in the selection rectangle.
- **RFC 4180 quoting**: Wrap any cell containing `\t`, `\r`, `\n`, or `"` in double quotes and double internal quotes (`"` → `""`).
- **Non-contiguous selections**: Block copy with a toast (*"Select a single cell or rectangular range to copy"*).
- **Cut (`Cmd/Ctrl+X`)**: Serializes the full selection (including locked cells), then clears **only unlocked cells** as one atomic undo step, with a subtle notice (*"Locked Lead Time values were copied but not cleared"*).

#### Example Serialized Output (2 rows × 6 columns)
Row 1 has description `Hex bolt "M6", stainless`, unit cost `$0.04` (stored `0.0425`), qty `1,250`, scrap `2.5%`, locked lead time `14`.
Row 2 has SKU `WASH-M6`, empty description, unit cost `0.01`, qty `1250`, scrap `0%`, locked lead time `7`.

```text
BOLT-M6-20	"Hex bolt ""M6"", stainless"	0.0425	1250	2.5%	14
WASH-M6		0.01	1250	0%	7
```

*(Note: commas do **not** require quoting in TSV—only `\t`, `\r`, `\n`, and `"` do.)*

---

## 2. Pasting a TSV Block from Google Sheets

```mermaid
flowchart LR
  A["Paste Event\n(text/plain TSV)"] --> B["RFC 4180 Parse\n+ Strip 1 trailing EOL"]
  B --> C["Map to Target Matrix\n(No column shift over locked cols)"]
  C --> D{"Cell Type"}
  D -->|Locked| E["Skip Write\nKeep ERP value\nLog diff metadata"]
  D -->|Editable + Valid| F["Update committedValue\nClear draftError"]
  D -->|Editable + Invalid| G["Keep committedValue\nSet draftError overlay"]
  E --> H["Push 1 Atomic Undo Entry\n+ Update Summary Banner"]
  F --> H
  G --> H
```

### Step 1: Parse & Guardrails
1. Read `clipboardData.getData('text/plain')` (fall back to `text/html` table parsing only if `text/plain` is empty). Google Sheets writes RFC 4180-quoted TSV containing evaluated cell values (not formulas).
2. Normalize `\r\n` and `\r` to `\n` outside quotes. Strip **at most one** trailing newline at EOF so trailing line breaks never create a phantom blank row.
3. Parse with a stateful RFC 4180 TSV parser (never naive `split('\n')`/`split('\t')`), keeping quoted newlines and escaped quotes inside their single cell.
4. Enforce a size guardrail (e.g., max 10,000 rows per paste) before mutating state; reject with a clear error message if exceeded.

### Step 2: Anchor & Matrix Mapping
- **Anchor**: `(startRow, startCol)` = top-left cell of the active selection.
  - Multi-cell paste (`R × C`) writes to `[startRow .. startRow + R - 1] × [startCol .. startCol + C - 1]`.
  - Single-cell paste (`1 × 1`) onto a multi-cell selection fills all **unlocked** cells in the selection (locked cells skipped).
- **Never shift columns around locked cells**: Column offsets stay strictly positional. If column 5 of the TSV lands on `lead_time_days`, that cell is skipped in place—values never shift leftward into adjacent columns or wrap to the next row.
- **Boundary overflow**:
  - **Right overflow** (past `lead_time_days`): Clip excess columns and increment `skippedOutOfBounds`.
  - **Bottom overflow** (past last row): If the grid permits adding BOM lines, append new draft rows (with `lead_time_days` initialized read-only as `— / Pending ERP`); otherwise clip and count in `skippedOutOfBounds`.

### Step 3: Per-Column Normalization & Error Rules
| Column | Accepted Normalization | Rejected (creates `draftError`) |
|---|---|---|
| `component_sku` | Trim outer whitespace | Empty string, embedded newline, > 64 chars |
| `description` | Trim BOM/control chars; preserve text (collapse newline to space if grid is single-line) | > 255 chars |
| `unit_cost` | Strip whitespace, matching currency symbol (`$`), thousands commas (`,`); parse accounting `(1.25)` as `-1.25` (then fails `>= 0`) | Non-numeric text (`TBD`, `N/A`), negative, multiple decimals (`12..5`), foreign currency tokens (`12 EUR`), Excel errors (`#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A`), empty string |
| `quantity` | Strip whitespace and thousands commas | Text (`lot`, `10 pcs`), `<= 0`, Excel errors, empty string |
| `scrap_pct` | Strip whitespace; trailing `%` parsed as percent points (`3.5%` → `3.5`). Plain number parsed as percent points (`3.5` → `3.5%`). Empty clears to `0` | Non-numeric text, `5%%`, `< 0`, `>= 100`, Excel errors |
| `lead_time_days` | **Not parsed or validated** | Never flagged as an error; logged as `skippedLocked` (flag `valueDiffered: true` if pasted text != current integer) |

> **Subtle percentage check:** Do **not** silently multiply bare decimals like `0.035` by `100` (since `0.035%` is a valid scrap rate for precision parts). Instead, if multiple pasted `scrap_pct` values lack `%` and fall in `(0, 1)`, show a non-blocking informational hint in the summary drawer (*"Interpreted plain numbers as percentage points, e.g., 0.035 → 0.035%. Include % if pasting raw decimals."*).

### Step 4: Worked Example (4-Row Paste Starting at Row 2, Col `Component SKU`)
Assume existing Row 2 has `Unit Cost = $1.10`, `Lead Time = 14`; Row 3 has `Unit Cost = $4.20`, `Lead Time = 21`; Row 4 has `Qty = 10`, `Scrap % = 2.0%`, `Lead Time = 10`; Row 5 has `Lead Time = 7`.

**Pasted TSV:**
```text
BOLT-M6-20	Hex bolt	1.25	100	2.5%	21
BRKT-A1	Mount bracket	TBD	50	1.5%	21
NUT-M6	Lock nut	0.18	-10	#N/A	10
WASH-M6	Flat washer	0.02	200	0%	7
```

**Cell-by-cell result:**

| Row | Component SKU | Description | Unit Cost | Quantity | Scrap % | Lead Time (Locked) |
|---|---|---|---|---|---|---|
| 2 | `BOLT-M6-20` (applied) | `Hex bolt` (applied) | `1.25` (applied) | `100` (applied) | `2.5%` (applied) | Kept `14` *(skipped; pasted `21`)* |
| 3 | `BRKT-A1` (applied) | `Mount bracket` (applied) | **`TBD` (invalid)** · keeps `4.20` | `50` (applied) | `1.5%` (applied) | Kept `21` *(skipped)* |
| 4 | `NUT-M6` (applied) | `Lock nut` (applied) | `0.18` (applied) | **`-10` (invalid)** · keeps `10` | **`#N/A` (invalid)** · keeps `2.0%` | Kept `10` *(skipped)* |
| 5 | `WASH-M6` (applied) | `Flat washer` (applied) | `0.02` (applied) | `200` (applied) | `0%` (applied) | Kept `7` *(skipped)* |

**Reconciliation counts:** `17 applied · 3 errors · 4 locked skipped (1 differed) · 0 out of bounds` (`17 + 3 + 4 = 24` cells accounted for).

---

## 3. Invalid Cells & Batch Error Summary (Without Losing Valid Edits)

Apply **Partial Commit with Error Overlay**: valid unlocked cells commit immediately so users never re-do clean work, while invalid cells show their exact pasted text for diagnosis and preserve their prior committed values underneath.

### In-Cell Visual & Interaction States
- **Valid edited cell**: Subtle dirty marker (corner indicator/left accent tint); brief ~2s fade highlight immediately after paste. Valid edits on a row with an error elsewhere stay visually normal—never mark the whole row as failed.
- **Invalid draft cell**:
  - 2px error border, light tinted background, and an inline warning/error icon (never color alone).
  - **Displays `draftError.rawText`** (`TBD`, `-10`, `#N/A`), not blank and not silently snapped back to `$4.20`.
  - Hover/focus popover shows:
    - Reason (*"Unit Cost must be a non-negative number"*)
    - `Pasted: "TBD" · Previous valid: $4.20`
    - Expected format hint (*"e.g., 4.25 or $4.25"*)
    - One-click **`Revert to $4.20`** action
  - **Inline edit behavior**: Starting edit pre-selects `draftError.rawText` so typing replaces it immediately. Pressing `Enter` or blurring re-validates (valid input clears `draftError` and commits; still-invalid input updates `draftError`). Pressing `Esc` cancels only the current keystroke edit and leaves `draftError` intact.
- **Locked cell skipped**: Persistent muted surface + header lock icon. Cells where the pasted value **differed** from ERP (`21` vs `14`) get a brief (~2s) neutral info outline—**never red error styling**—and a tooltip (*"Locked from ERP — kept 14 days (pasted 21)"*).
- **Derived cost & totals**:
  - Row `Extended Cost` for any row with an invalid `unit_cost`, `quantity`, or `scrap_pct` displays `—` with tooltip (*"Blocked by invalid Unit Cost — previous valid cost used in provisional total"*).
  - Footer **BOM Total** shows a warning badge: **`Provisional: $X,XXX.XX — 3 cells using previous values`**.
  - **Publish / Export to ERP** stays disabled while any `draftError` exists.

### Accessibility
- Invalid cells set `aria-invalid="true"` and `aria-describedby` pointing to the error text; locked cells set `aria-readonly="true"`.
- Post-paste `aria-live="polite"` announcement: *"Paste complete: 17 applied, 3 errors, 4 locked skipped, 1 locked value differed."*
- Keyboard navigation (`Tab` / arrows) is never trapped inside an invalid cell.

### Batch Error Summary (Non-Modal Banner + Collapsible Drawer)
Docked directly above the grid header (never a blocking modal, never covering pasted rows).

- **Summary bar (default after paste):**
  > **Paste complete:** `17 applied` · **`3 errors`** · `4 locked skipped (1 differed)`
  > `[Prev] 1 / 3 [Next (F8)]` · `[Show Details]` · `[Revert Invalid (3)]` · `[Undo Paste]`
  - **Dismiss rule**: Cannot permanently dismiss while errors remain—only collapse to a compact sticky pill (`3 errors · Next · Revert · Undo`). Auto-allows dismissal (or transitions to a green confirmation bar) once error count hits `0`.
- **Collapsible details drawer:**
  - **Errors** section (expanded by default): Row #, SKU, Column, Pasted value → Reason, Previous value, with per-row **`Jump`** (scrolls & focuses cell; if hidden by a filter, offers *"Clear filter to view"*) and **`Revert`**.
  - **Locked — Value Differed** section (collapsed by default): Audits rows where Sheets disagreed with ERP (e.g., Row 2 `Lead Time`: ERP `14` vs pasted `21`).
- **Live updates**: Fixing or reverting a cell immediately removes it from the list, decrements the error counter, updates the row's `Extended Cost`, and removes the provisional warning once `0` errors remain.
- **Overlapping re-paste**: A second paste overwrites cells it explicitly targets, leaves untouched earlier `draftError` cells active, and labels summary counts as *"This paste"* alongside *"Total unresolved in grid"*.

---

## 4. Atomic Undo / Redo Behavior

### Sparse Delta Transaction Model
Never snapshot the entire grid and never store locked cells in writable deltas. Each transaction pushes onto the undo stack:

```ts
type HistoryEntry = {
  id: string;
  kind: 'paste' | 'edit' | 'cut' | 'revert-invalid';
  label: string;                       // e.g. "Paste (17 applied, 3 errors)"
  deltas: Array<{
    rowId: string;                     // stable ID, immune to sorting
    colKey: EditableColumnKey;         // lead_time_days excluded
    before: { committedValue: Value; draftError: DraftError | null };
    after:  { committedValue: Value; draftError: DraftError | null };
  }>;
  createdRows?: Array<{ rowId: string; index: number; initialData: Row }>;
  skippedLockedMeta?: LockedDiff[];    // read-only metadata to restore summary
  selectionBefore: CellRange;
  selectionAfter: CellRange;
};
```

### Transaction Boundary Rules
| Action | Stack Entry |
|---|---|
| TSV paste affecting ≥ 1 unlocked cell (valid **or** invalid) | **1 atomic `paste` entry** containing all valid `committedValue` deltas, all `draftError` deltas, and any auto-appended rows |
| Single-cell fix after paste | **Separate `edit` entry** (never merged into the paste batch) |
| **`Revert Invalid (N)`** button | **1 atomic `revert-invalid` entry** clearing only those `N` `draftError` overlays (so accidental clicks are undoable) |
| `Cmd/Ctrl+X` cut | **1 atomic `cut` entry** clearing only unlocked cells |
| No-op paste (all cells locked or identical with no errors) | **No entry pushed** (no dead `Cmd/Ctrl+Z` steps) |
| Pure UI ops (sort, filter, `Next Error`, toggle drawer) | **No entry pushed**; redo stack preserved |

### Exact Walkthrough Across Common Scenarios
- **A. Immediate Undo after Paste (`Cmd/Ctrl+Z`)**
  1. Reverts all 17 `committedValue` changes **and** all 3 `draftError` overlays in one synchronous state update.
  2. Removes any draft rows appended by that paste.
  3. Recalculates all `Extended Cost` cells and the BOM footer total in one render pass (no partial flicker).
  4. Leaves locked `lead_time_days` untouched.
  5. Closes the error drawer, restores `selectionBefore`, and shows a transient toast: *"Undid paste (17 edits, 3 errors)"* with `[Redo]`.
- **B. Immediate Redo after Undo (`Cmd/Ctrl+Shift+Z` / `Ctrl+Y`)**
  1. Re-applies all 17 valid edits, recreates appended rows with their original `rowId`s, **and restores all 3 `draftError` overlays** identically.
  2. Re-opens the Batch Error Summary bar with `3 errors`, `Next Error`, and `Revert Invalid (3)` plus `skippedLockedMeta`.
  3. Restores `selectionAfter`.
- **C. Fix 1 of 3 Errors, Then Undo Twice**
  - Stack: `[Paste(17 valid, 3 invalid)]` → `[Edit(Row 3 Unit Cost: "TBD" → 4.50)]`
  - **1st Undo**: Undoes **only** Row 3's fix → cell returns to `draftError: "TBD"`, error count rises `2 → 3`, other 17 edits untouched.
  - **2nd Undo**: Undoes the **entire paste** atomically → all 17 valid edits and all 3 invalid drafts revert at once.
  - **Redo × 2**: First restores the paste (`17 valid, 3 invalid`), second re-applies Row 3's fix (`18 valid, 2 invalid`).
- **D. Click `Revert Invalid (3)`, Then Undo**
  - **1st Undo**: Restores the 3 `draftError` overlays and raw pasted text while keeping all 17 valid edits intact.
  - **2nd Undo**: Undoes the entire paste.
- **E. Undo While Editing Inside a Cell**
  - `Cmd/Ctrl+Z` while the inline input has focus performs **native text undo** inside that input only.
  - Clicking the banner's **`Undo Paste`** button cancels the uncommitted keystroke and pops the paste transaction cleanly.

### Consistency & Lifecycle Safeguards
- **Redo invalidation**: Any new mutating action (`edit`, `paste`, `cut`, `revert-invalid`) clears the redo stack.
- **Concurrent ERP refreshes**: Because `lead_time_days` is never in `deltas`, background supplier/ERP lead-time updates are never rolled back by undo/redo.
- **Autosave / Persistence**: Only `committedValue` changes sync to the backend; `draftError` stays client-side (warn on tab close/navigation if unresolved `draftError` cells exist). Undo/redo pushes compensating updates for `committedValue` deltas.
- **History cap**: Keep the most recent 50–100 transactions (sparse deltas keep memory small even on 5,000+ row BOMs).

### Keyboard Shortcut Summary
| Shortcut | Action |
|---|---|
| `Cmd/Ctrl+C` | Copy single cell or rectangular range as TSV |
| `Cmd/Ctrl+X` | Copy full range; clear unlocked cells atomically |
| `Cmd/Ctrl+V` | Paste TSV block (partial commit + error overlay) |
| `Cmd/Ctrl+Z` | Native text undo if editing cell; otherwise undo last atomic grid transaction |
| `Cmd/Ctrl+Shift+Z` / `Ctrl+Y` | Redo last undone transaction |
| `F8` / `Shift+F8` | Jump to next / previous invalid cell |
| `Esc` | Cancel current inline keystroke (preserves existing `draftError`) |
