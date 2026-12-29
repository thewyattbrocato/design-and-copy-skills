Below is the behavioral specification for clipboard serialization, validated TSV paste, non-destructive error reporting, and atomic undo/redo on the manufacturing BOM cost grid.

### Column Contract & Validation Rules

State units once in column headers (not repeated inside cells or copy output). Reference cells by row identifier and column header rather than spreadsheet letters.

| Column | Mode | Display example | Raw TSV copy | Paste normalization & validation rule |
| --- | --- | --- | --- | --- |
| **Component SKU** | Editable | `SKU-1042` | `SKU-1042` | Trim whitespace; collapse internal newlines to spaces; non-empty single-line string |
| **Description** | Editable | `Bracket, 1/4" thick` | `"Bracket, 1/4"" thick"` | Trim whitespace; collapse internal newlines to spaces; optional single-line text |
| **Unit Cost (USD)** | Editable | `$1,250.00` | `1250` | Strip single leading `$` and unambiguous thousands `,`; finite decimal `>= 0` |
| **Quantity** | Editable | `4` | `4` | Strip unambiguous thousands `,`; finite decimal `> 0` (rejects `0`, negatives, text) |
| **Scrap %** | Editable | `2.5%` | `2.5` | Strip single trailing `%`; parse directly as percentage points `0 <= value <= 100` (prevents 100× scaling errors on Sheets round-trips) |
| **Lead Time (days)** | Locked (`aria-readonly="true"`) | `14` | `14` | Never editable, never cleared by `Delete`, never overwritten by paste; always skipped |

---

### 1. Copy Serialization (Single Cells & Rectangular Ranges)

Copy runs in **Navigation mode** (in Edit mode, copy delegates to the native text selection inside the active input).

- **Selection scope:**
  - **Single cell:** Exports only the active roving cell (`1 × 1`) with no tabs and no trailing newline.
  - **Rectangular range:** Exports every cell inside `(minRow..maxRow, minCol..maxCol)` in row-major order, anchored from the selection bounds created via `Shift+Arrow` or pointer drag.
  - **Locked cells:** `Lead Time (days)` cells are included verbatim as raw numbers so snapshot exports remain complete. Copy never modifies them.
  - **Invalid draft cells:** Cells carrying `aria-invalid="true"` serialize their visible raw draft text (not an older hidden value) so clipboard output matches what the user sees on screen.
- **Dual MIME flavors written to the clipboard:**
  1. **`text/plain` (canonical TSV):**
     - Columns separated by `\t`; rows separated by `\n`; no trailing `\n` after the last row.
     - **Raw unformatted numerics:** Strip `$`, `,`, `%`, and unit words (`days`, `ea`). Represent negatives with a leading `-`, never accounting parentheses, so Excel and Google Sheets parse copied values as numbers.
     - **RFC-4180 escaping:** Wrap a field in `"..."` only if it contains `\t`, `\n`, `\r`, or `"`, doubling internal quotes (`"` → `""`). Plain commas are left unquoted in TSV.
  2. **`text/html` (secondary table flavor):**
     - Minimal semantic `<table><tbody><tr><td>…</td></tr></tbody></table>` preserving grid shape, HTML-escaped (`&`, `<`, `>`, `"`), with no inline styling wrappers, lock glyphs, or error badges leaked into cell text. Keep numeric cell contents clean (`14`, `2.5`, `1250`) rather than decorated strings (`🔒 14 days`).
- **Illustrative outputs:**
  - Single cell copy on `SKU-1043 Flange Ring — Unit Cost (USD)` displaying `$1,250.00`:
    - `text/plain`: `1250`
    - `text/html`: `<table><tbody><tr><td>1250</td></tr></tbody></table>`
  - Rectangular `2 × 4` copy across `Unit Cost (USD)` through `Lead Time (days)`:
    - `text/plain`:
      ```text
      18.5	4	2.5	10
      1250	6	3	14
      ```
    - `text/html`: `<table><tbody><tr><td>18.5</td><td>4</td><td>2.5</td><td>10</td></tr><tr><td>1250</td><td>6</td><td>3</td><td>14</td></tr></tbody></table>`
- **Live-region announcement (single polite update):**
  - Single cell: `"Copied SKU-1043 Flange Ring — Unit Cost (USD)"`
  - Range: `"Copied 2 rows by 4 columns"`

---

### 2. Pasting a TSV Block from Google Sheets

Paste handling intercepts only in **Navigation mode**; in Edit mode, paste falls through natively to the active cell's text editor.

#### Anchor & parsing pipeline
1. **Anchor coordinate:** Always start at the **top-left cell** of the active selection (or the active roving cell if only one cell is focused) and map rightward and downward using the pasted block's own `R × C` dimensions. Never silently tile a `1 × 1` value across a multi-cell selection.
2. **MIME priority:** Parse `text/plain` TSV first (Google Sheets' TSV avoids wrapper styles, `<meta>` noise, and inline formatting spans). Fall back to parsing `<table>` rows/cells from `text/html` only if `text/plain` is absent.
3. **Line-ending & quoting hygiene:**
   - Normalize `\r\n` and `\r` to `\n`.
   - Strip **at most one** trailing `\n` appended by Google Sheets/Excel so a 3-row copy never fabricates a phantom 4th empty row.
   - Parse with an RFC-4180 quoted-field scanner so double-quoted multiline descriptions and escaped `""` quotes stay inside a single cell instead of shifting downstream columns.

#### Pre-write integrity checks (evaluated across the whole `R × C` block before committing)
1. **Bounds check (no silent clipping, no auto-expansion):** Map each parsed `(r, c)` to `(anchorRow + r, anchorCol + c)`. Any target outside the grid's row or column bounds is excluded from writes and counted in `clipped`. This BOM grid does not auto-append rows on paste.
2. **Locked-cell protection (`Lead Time (days)`):** Any in-bounds target marked `aria-readonly="true"` is **skipped untouched** regardless of whether the pasted text is valid, identical, or malformed. It is never flagged as an error and never added to the undo diff. Count it in `skippedLocked`.
3. **Per-cell validation (single committed policy — accept-as-invalid-draft):**
   - Run the column's normalizer and validator independently on every remaining in-bounds writable cell. Reject ambiguous prose (`"TBD"`, `"N/A"`, `"18.50 est"`), accounting parentheses, multiple decimal points, and out-of-range numbers.
   - **Valid writable cell:** Immediately writes its normalized raw value (`"$1,250.00"` → `1250`, `"2.5%"` → `2.5`), clears any prior `aria-invalid` error on that cell, and increments `applied`.
   - **Invalid writable cell:** Stores the raw pasted string as a visibly flagged **invalid draft** with `aria-invalid="true"` and `aria-errormessage` (preserving the prior valid committed value internally for reference), does **not** coerce it to `0`, does **not** roll back valid edits in the batch, and increments `invalid`.
   - **Downstream cost calculations:** Any extended line cost or BOM total depending on a cell with `aria-invalid="true"` is flagged **Stale** (displays `—` with an unresolved-error cue) rather than recomputing from `0`, `NaN`, or a hidden obsolete number.

#### Mutually exclusive count reconciliation
Every cell in the parsed `R × C` block belongs to **exactly one** bucket:

```text
applied + invalid + skippedLocked + clipped = R × C
```

#### Illustrative `3 × 4` paste trace (from Google Sheets)
Pasted anchored at **`SKU-1042 Bracket Plate — Unit Cost (USD)`** spanning `Unit Cost (USD) | Quantity | Scrap % | Lead Time (days)`:

```text
18.50	4	2.5%	10
$1,250.00	TBD	3	14
0.85	12	105	7
```

| Row | Unit Cost (USD) | Quantity | Scrap % | Lead Time (days) |
| --- | --- | --- | --- | --- |
| **SKU-1042 Bracket Plate** | `18.5` (applied) | `4` (applied) | `2.5` (applied) | unchanged (skipped locked) |
| **SKU-1043 Flange Ring** | `1250` (applied) | `"TBD"` (invalid — not a number) | `3` (applied) | unchanged (skipped locked) |
| **SKU-1044 Spacer Washer** | `0.85` (applied) | `12` (applied) | `"105"` (invalid — must be `0–100`) | unchanged (skipped locked) |

- **Reconciliation:** `7 applied + 2 invalid + 3 skippedLocked + 0 clipped = 12 cells`.
- **If the paste had started one row lower** (only 2 rows remaining): Row 3's 4 cells are not written and count as `clipped`, reconciling as `5 applied + 1 invalid + 2 skippedLocked + 4 clipped = 12 cells`.
- **All-locked no-op case** (e.g., pasting 3 rows strictly onto `Lead Time (days)`): `0 applied + 0 invalid + 3 skippedLocked + 0 clipped = 3 cells`. Nothing is written, **no undo entry is pushed**, and the banner reports `"0 cells pasted · 3 locked cells skipped"` with **Dismiss** only.

---

### 3. Invalid Cells & Batch Error Summary (Without Losing Valid Edits)

Valid edits remain committed in the working grid state immediately so users fix only the bad cells rather than re-pasting the whole block.

#### Cell-level states (legible without color alone)
- **Invalid draft cell (`aria-invalid="true"`):**
  - Carries `aria-invalid="true"` and `aria-errormessage="<id>"` (mirrored via `aria-describedby` fallback) pointing to actionable text naming row, column, invalid text, and constraint — e.g.:
    - `"SKU-1043 Flange Ring — Quantity: 'TBD' is not a valid number. Enter a value greater than 0."`
    - `"SKU-1044 Spacer Washer — Scrap %: '105' exceeds 100. Enter 0 to 100."`
  - Uses a distinct heavy/dashed error border **plus** a non-color warning glyph/corner marker alongside the visible raw draft text (never red tint alone and never hidden strictly behind a hover tooltip). Error borders take visual precedence over any paste-footprint cue so borders do not stack or fight.
  - Focusing an invalid cell echoes its coordinate, raw draft text, validation message, and previous valid value (`"Previous valid value: 6"`) in the detail/formula bar above the grid.
  - Pressing `Enter`, `F2`, or double-clicking opens `<input type="text" inputmode="decimal">` pre-filled with the raw invalid draft (`TBD` or `105`) so typos can be edited in place.
- **Skipped locked cell (`Lead Time (days)`):**
  - Keeps `aria-readonly="true"`, muted surface, and existing lock indicator (padlock glyph / `"Locked"` label).
  - While the transient paste highlight is active, shows a quiet `"Skipped"` cue on the **left** side of the cell so right-aligned tabular figures stay aligned.
- **Recent paste footprint (applied cells):**
  - Applies a quiet subtle wash/outline across the pasted rectangle to separate newly applied cells from untouched rows and skipped locked cells. Clears automatically on the next navigation selection change or banner dismissal.
- **Save / export gating:**
  - While any cell has `aria-invalid="true"`, the final commit/export-BOM action is disabled with an inline reason (`"Fix 2 invalid cells before saving BOM"`), while working grid state preserves all valid edits.

#### Batch error summary banner
- **Placement:** Single compact, dismissible banner positioned immediately **below the top toolbar and above the formula/detail bar** (keeping the detail bar flush above the column headers).
- **Copy templates (exact reconciled counts, zero-count clauses omitted):**
  - Mixed paste (illustrative `3 × 4`):
    `"Pasted 7 cells · 3 locked cells skipped · 2 errors (SKU-1043 Flange Ring — Quantity, SKU-1044 Spacer Washer — Scrap %)"`
    Actions: **Jump to first error** · **Undo paste** · **Dismiss**
  - With clipping: append `"· 4 cells past bottom edge ignored"`
  - Clean paste (all valid, no skips or clipping):
    `"Pasted 9 cells"`
    Actions: **Undo paste** · **Dismiss**
- **Interactive recovery:**
  - Clicking **Jump to first error** or any coordinate link in the banner moves roving `tabindex="0"` focus directly to that cell in Navigation mode and scrolls it into view.
  - Fixing an invalid cell commits a valid value, immediately removes `aria-invalid` and `aria-errormessage` from that cell, decrements the banner error count (`"1 error remaining: SKU-1044 Spacer Washer — Scrap %"`), and recalculates downstream totals as soon as the final error clears.
  - Pressing `Escape` while editing an invalid draft guards against blur-on-unmount saving (cancelling flag checked in `blur`), restores that cell's pre-edit invalid draft (it does **not** erase the paste draft), returns focus to the host `gridcell`, and announces cancellation.
- **Live-region announcement:**
  - Mirror the batch summary **once** via the single persistent `aria-live="polite" aria-atomic="true"` region (e.g., `"Pasted 7 cells; 3 locked skipped; 2 errors in SKU-1043 Quantity and SKU-1044 Scrap %."`). Do not announce individual rows or routine arrow-key moves.

---

### 4. Atomic Undo / Redo Behavior

#### Granularity & mode rules
- **One user intent = one history entry:**
  - Entire multi-cell paste (all 7 applied + 2 invalid cells above): **1 transaction** (one `Ctrl/Cmd+Z` reverts the entire paste).
  - Single-cell edit commit (`Enter`, `Tab`, or non-cancelling click-away blur): **1 transaction**.
  - Range `Delete` / `Backspace` clear across editable cells (skipping `Lead Time (days)`): **1 transaction**.
  - Manual fix of an invalid draft cell after a paste: **1 new transaction** stacked above the paste (first Undo restores the invalid draft; second Undo reverts the whole paste).
  - No-op actions (all-locked paste, `Escape` cancel, copying): push **nothing**.
- **Keyboard scope:**
  - **Navigation mode:** `Ctrl/Cmd+Z` pops `undoStack`; `Ctrl/Cmd+Shift+Z` (and `Ctrl+Y`) pops `redoStack`.
  - **Edit mode:** `Ctrl/Cmd+Z` performs native text-input undo within the active editor until the edit is committed or cancelled.

#### Transaction record shape
Key entries by stable internal `rowId` (never DOM row index or editable SKU string) and strictly **exclude** skipped locked `Lead Time (days)` cells so undo/redo can never overwrite supplier-synced lead times:

```json
{
  "type": "batch-paste",
  "label": "Paste 3×4 block",
  "anchor": { "rowId": "r-1042", "colKey": "unitCost" },
  "appliedCount": 7,
  "invalidCount": 2,
  "skippedLockedCount": 3,
  "clippedCount": 0,
  "changes": [
    {
      "rowId": "r-1043",
      "colKey": "quantity",
      "before": { "value": 6, "draftText": null, "error": null },
      "after": {
        "value": 6,
        "draftText": "TBD",
        "error": { "code": "NOT_A_NUMBER", "message": "Enter a value greater than 0." }
      }
    }
  ]
}
```

- Cells whose `before` and `after` value, draft text, and error state are completely identical are omitted from `changes` to keep history clean.
- If a second paste overwrites an existing invalid cell, its `before` snapshot preserves the first paste's `draftText` and `error` so undo restores that exact state.

#### Execution semantics
- **Undo (`Ctrl/Cmd+Z` or Undo control):**
  1. Pop the top transaction from `undoStack` and push it onto `redoStack`.
  2. Atomically restore every changed cell's `before` state (`value`, `draftText`, `error`, plus matching `aria-invalid` / `aria-errormessage` attributes).
  3. Recalculate downstream totals once (clearing the `Stale` flag if no invalid cells remain).
  4. Return roving `tabindex="0"` focus to `transaction.anchor` (if still present/visible) in Navigation mode and clear the paste footprint highlight.
  5. Dismiss the batch error summary banner if it belonged to the reverted paste.
  6. Announce once via the polite live region: `"Undid paste of 9 modified cells; restored previous values"` (match the count of entries actually mutated, distinguishing `applied` and `invalid` when helpful: `"Undid paste of 7 applied and 2 invalid cells"`).
- **Redo (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y` or Redo control):**
  1. Pop from `redoStack`, push onto `undoStack`, and atomically reapply every changed cell's `after` state — including restoring `draftText`, `aria-invalid`, and `aria-errormessage` on invalid cells and re-marking affected totals `Stale`.
  2. Move roving focus back to `transaction.anchor`.
  3. Announce once: `"Redid paste of 7 applied and 2 invalid cells; 2 errors restored"`.
- **Redo-stack clearing rule:** Clear `redoStack` strictly when a new mutating transaction is pushed — never on navigation, selection, copy, `Escape` cancel, or an all-locked no-op paste.
- **Banner `Undo paste` safety rule:** Once any subsequent transaction is pushed onto `undoStack` (such as manually fixing one of the invalid cells), remove the inline **Undo paste** button from the batch banner so undo always executes strictly LIFO via the global Undo control and never silently wipes out newer edits.
- **Controls & dirty/save state:** Reflect `undoStack.length > 0` and `redoStack.length > 0` in the enabled/disabled state and accessible label of Undo/Redo buttons (e.g., `"Undo paste"` / `"Redo paste"`). Compare the current history revision against the last saved revision so undoing back to saved state clears `"Unsaved changes"` back to `"All changes saved"`.
