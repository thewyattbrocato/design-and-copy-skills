### 1. Risk Ranking

Ranked by potential harm to **staffing safety, payroll accuracy, detectability, and reversibility** in a clinic staffing context:

| Rank | Severity | Bug | Primary Risk | Why It Ranks Here |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Critical (P0)** | Overwriting locked `Weekly Cap` (F) & `Overtime Calc` (G) formulas | Silent corruption of compliance & payroll logic | Destroys row-level rules permanently. Cells still look plausible, so missed hour caps and overtime miscalculations propagate to every future edit without triggering errors. Hardest to detect and repair after the fact. |
| **2** | **Critical (P0)** | Saving `'TBD'` or `'-4'` in numeric `Shift Hours` | Downstream math & aggregate corruption | Bad values persist directly into source-of-truth records. Negative hours (`-4`) subtract from totals and can mask cap breaches or cancel real overtime; text (`'TBD'`) breaks exports, formulas, or silently coerces to `0`/`NaN`. |
| **3** | **High (P1)** | Silent truncation past grid bounds | Silent loss of staffing assignments | Coordinators assume all pasted shifts landed; missing tail rows/columns leave clinic slots unstaffed or create half-applied shift swaps. Slightly below #1–#2 because untouched rows keep valid data and formulas. |
| **4** | **Medium (P1)** | Per-cell undo (20 `Ctrl+Z` presses per 4×5 paste) | Amplifies #1–#3 into partial, inconsistent schedules | Not a direct corruption source, but causes botched recovery: users stop undoing partway, leaving half-reverted rows, or reload/re-type and introduce new errors. |
| **5** | **Low–Med (P2)** | Copying `'$42.50 / hr'` as plain text to Excel | Broken Excel round-trip & manual cleanup risk | Does not corrupt Alderbrook's grid directly, and Excel surfaces visible symptoms (left-aligned text, `#VALUE!`). Risk is secondary human error when coordinators strip labels by hand. |

---

### 2. Target Specification

#### Core Invariant: Atomic Preflight-Then-Commit Pipeline
Every paste runs in memory **before** mutating grid state, autosaving, or pushing to history:

```text
Parse clipboard → Map to visible cells → Classify (bounds, locks, types, rules)
  ├─ All clean (in-bounds, editable, valid) → Commit 1 atomic batch + toast with Undo
  ├─ Editable cells exist + conflicts/overflow/errors → Show Preflight Review (0 writes yet)
  └─ Zero writable valid cells → Block with inline error toast (0 writes, 0 undo entry)
```

---

#### A. Copy (`Ctrl/Cmd+C`)
Decouple **stored value** from **display formatting**. Every cell holds `{ rawValue, dataType, unit/currency, displayFormat }`.

1. **Default `Ctrl/Cmd+C` copies machine-ready values, never display labels:**
   - **Currency / Hourly Rate** (displayed `$42.50 / hr`): `text/plain` TSV outputs `42.50` (no `$`, no commas, no `/ hr`).
   - **Numeric Hours** (displayed `8.0 hrs`): outputs `8` or `8.0` (no `hrs` suffix).
   - **Computed columns (`Weekly Cap`, `Overtime Calc`)**: output the **evaluated number** (e.g., `40`, `4.5`), never status strings like `"40 / 40 max"` or `"4.5 hrs OT"`.
   - **Percentages**: output with `%` (e.g., `12.5%`), which Excel parses as numeric `0.125` formatted as a percent.
   - **Dates**: ISO `YYYY-MM-DD` (avoids US/UK day-month swaps).
   - **Empty cells**: `""` (never `"—"`, `"N/A"`, or `"TBD"`).
   - **Escaping & formula-injection safety**: RFC 4180 quote strings containing tabs, quotes, or newlines. On **text-typed** cells only (not numeric fields), neutralize leading `=`, `+`, `-`, `@`, `\t`, or `\r` when exporting to Excel to prevent formula injection (CWE-1236).
2. **Write dual clipboard formats:**
   - `text/plain`: clean TSV as defined above (universal Excel / Sheets / CSV compatibility).
   - `text/html`: minimal `<table>` carrying `data-raw-value`, `data-type`, `data-col-key`, and `data-readonly` per `<td>` for lossless paste-back into Alderbrook's grid, plus Excel numeric formatting hints (e.g., `mso-number-format:"$#,##0.00"`) so Excel keeps cells numeric while displaying currency cleanly.
3. **Filtered rows & secondary copy mode:**
   - Copy **visible rows only** so filtered-out clinicians' rates/schedules are never silently included.
   - Offer **"Copy formatted (with labels)"** in the context menu for Slack/email/docs—never as the default shortcut.
   - Consider moving static units (`"/ hr"`, `"hrs"`) into column headers (`Hourly Rate ($/hr)`, `Shift Hours (hrs)`) so even manual mouse drag-selection stays numeric.
4. **Feedback**: Brief toast confirming scope and format, e.g., `"Copied 4×5 cells (values only)"`.

---

#### B. Paste (`Ctrl/Cmd+V`)
1. **Strict clipboard parsing:**
   - Prefer `data-raw-value` when pasting from Alderbrook's own `text/html`; otherwise parse `text/plain` TSV with RFC 4180 handling for quoted multiline cells and `\r\n` / `\n`.
   - Strip **one** trailing newline from Excel copies so a 4-row selection is not treated as 5 rows (which would trigger false out-of-bounds errors).
   - Never inject pasted HTML, styles, or literal Excel formula strings (`=SUM(...)`) as executable formulas.
2. **Anchor & alignment rules:**
   - Never silently shift columns left to dodge locked columns—shifting misaligns data across days/fields.
   - Target **currently visible rows in visual order** (so hidden filtered rows are never silently overwritten); if an active filter sits inside the target span, disclose it in preflight.
   - `1×1` clipboard over a multi-cell selection fills editable selected cells; any `m×n` block anchors at the selection's top-left cell.
   - Explicit empty cells inside the pasted rectangle clear editable target cells (subject to required-field validation) and show a `"clears N existing values"` note in preflight when `> 0`.
3. **Locked / Formula Columns (`Weekly Cap`, `Overtime Calc`):**
   - **Hard server + client invariant**: locked/computed columns are **never** writable via paste.
   - If the paste overlaps **only** locked columns → block immediately with inline error: `"Cannot paste into Weekly Cap (F) or Overtime Calc (G) — calculated automatically. Select an editable column."`
   - If the paste overlaps locked **and** editable columns → open **Preflight Review** highlighting skipped columns (`F`, `G`) and showing a `Source col → Target col` preview so coordinators can confirm alignment before choosing:
     - **`Paste editable columns only (keep F & G formulas)`**
     - **`Cancel`**
   - After editable cells commit, **recalculate `F` and `G`** from the authoritative formula engine.
4. **Out-of-Bounds Overflow:**
   - **Distinguish viewport/virtual-scroll bounds from dataset bounds.** If rows below the fold exist in the grid's dataset (virtualized/paginated), write them normally and report `"Includes N rows below current view"`.
   - If the paste extends past the **actual end of the dataset** (no row/column exists): **never silently truncate**, and do not auto-create phantom clinician rows. In Preflight Review, show the exact excluded range and count (`"1 row (5 cells) extends past the grid"`), offering:
     - **`Paste fitting area only (N cells)`** (commits fitting cells + toast confirming `"N pasted · M out-of-bounds excluded"`)
     - **`Cancel`**
5. **Single batched backend write:**
   - Persist via **one atomic batch request** (all-or-nothing on server error). On network/5xx/409 failure, roll back optimistic UI immediately, push no undo entry, and surface `"Retry"`.

---

#### C. Validation (`Shift Hours` & Editable Columns)
Enforce identical rules in **both client preflight and backend API** (returning structured per-cell errors `{ rowId, colKey, code, message }`).

1. **Three-step pipeline:**
   - **Sanitize & parse**: Trim spaces and `\u00A0`, normalize Unicode minus (`−`), reject ambiguous strings (`"TBD"`, `"~8"`, `"8-10"`, `"N/A"`). Allow unambiguous numeric formats (e.g., `"8"`, `"8.5"`, `"8.00"`; optionally `"$42.50"` → `42.5` on currency columns).
   - **Hard errors (blocking — never persisted)**:
     - Non-numeric text in numeric fields (`'TBD'`).
     - Domain violations (`-4` negative hours, `> 24` hrs/single shift, `NaN`/`Infinity`, excess decimal precision—flag instead of silently rounding payroll hours).
     - Required-field clears where nulls are disallowed.
   - **Soft warnings (non-blocking — saved with badge)**:
     - Unusual but valid values (e.g., 16-hour shift, or a valid paste that pushes `Weekly Cap` into overtime). Keep **cell validity** distinct from **scheduling policy warnings**.
2. **Behavior on mixed valid/invalid pastes (e.g., 18 valid + `'TBD'` + `'-4'`):**
   - Preflight lists each blocked cell with row/clinician, column, attempted value, reason, and current value (scrollable if `> 5`):
     - `D4 · J. Rivera · Shift Hours: "TBD" is not a number (currently 8.0)`
     - `D6 · M. Chen · Shift Hours: -4 cannot be negative (currently 6.0)`
   - Choices:
     - **`Paste N valid cells (keep previous values for 2 errors)`**: commits only valid cells atomically as 1 Undo entry. Rejected cells **keep their committed previous values** (`8.0`, `6.0`) in the model, formulas, and exports—never saved as `'TBD'`/`-4`/`0`—and display a transient, non-persisted error indicator (`"Paste skipped 'TBD' — kept 8.0"`) with inline **`Fix`** or **`Dismiss`** actions until resolved or undone.
     - **`Cancel`** (no changes).
3. **Direct single-cell typing:**
   - Keep the last valid value in the backing model/formulas while editing. Show an inline error while invalid; `Esc` restores the old value; blurring out with an invalid draft reverts to the previous valid value with a brief notice rather than saving garbage.

---

#### D. Undo / Redo (`Ctrl/Cmd+Z`, `Ctrl/Cmd+Shift+Z` / `Ctrl/Cmd+Y`)
1. **One user intent = one history entry:**
   - An entire paste (20 cells, 200 cells, partial paste after preflight), bulk clear, or fill pushes **exactly one** compound transaction.
   - No-op or cancelled pastes push **no** entry.
   - Single-cell edits commit one entry on Enter/Tab/blur (while inside an active input, `Ctrl/Cmd+Z` uses native text undo).
2. **Command structure (stable keys, never visual indices):**
   ```ts
   type HistoryEntry = {
     id: string;                 // UUID, matches backend audit batchId
     type: 'paste' | 'edit' | 'clear' | 'fill';
     label: string;              // e.g. "Paste 10 cells into D3:H6"
     timestamp: number;
     selectionBefore: Range;
     selectionAfter: Range;
     changes: Array<{
       rowId: string;            // Stable ID — survives sort/filter/row insert
       colKey: string;           // Locked/formula columns never stored here
       beforeRaw: unknown;
       afterRaw: unknown;
     }>;
   };
   ```
   - Store **only cells that actually changed** (`beforeRaw !== afterRaw`).
   - **Never snapshot formula columns** (`F`, `G`); always **recalculate** them after applying the inverse editable changes.
   - On Undo, restore `selectionBefore`, briefly highlight reverted cells, clear any transient paste-rejection badges attached to that `id`, and show a toast with **`Redo`**.
3. **History depth, toast, and concurrency:**
   - Cap stack at **50–100 transactions** (not cells).
   - After every paste, show an 8–10s non-focus-stealing toast: `"Pasted N cells (M skipped) · [Undo]"`.
   - Undo sends **one batched inverse mutation** carrying per-row version tokens (`rowVersion` / `updatedAt`). If another coordinator edited any affected row in the meantime (`409 Conflict`), halt and ask whether to undo only the untouched cells or cancel—never silently clobber newer edits.
   - Log every paste and undo under the same grouped `batchId` in the server audit log so ops can still trace or roll back a bad batch after a page reload (session undo alone clears on reload).

---

### 3. Worked Example (All 5 Bugs Triggered at Once)

Coordinator copies a `4×5` block from Excel (`cols 1–5`, including calculated columns and `'TBD'`, `'-4'`) and pastes at **`D3`** with only 3 rows left in the dataset:

1. **Preflight triggers (0 cells written):**
   - `F (Weekly Cap)`, `G (Overtime Calc)` flagged **locked / formula — skipped (8 cells)**.
   - Bottom row (`row 6`) flagged **out of bounds — 1 row excluded (3 remaining editable cells)**.
   - `D4 = "TBD"` and `E5 = -4` flagged **invalid — blocked (2 cells)**.
   - **7 valid editable cells** ready in `D3:E5, H3:H5` (Wait: `4 rows × 5 cols = 20`: 4 rows minus 1 OOB row = 3 in-bounds rows × 5 cols = 15 cells; minus 6 cells in F & G = 9 editable in-bounds cells; minus 2 invalid cells = **7 valid cells**).
2. Coordinator clicks **`Paste 7 valid cells`** (or **`Cancel`**).
3. Grid commits **7 cells atomically**, recalculates `F` & `G` from valid inputs, keeps previous values on `D4`/`E5` with transient warning badges, logs **1 audit batch**, and pops toast: `"Pasted 7 cells · 6 formula skipped · 5 out-of-bounds excluded · 2 invalid kept previous · [Undo]"`.
4. Pressing **`Ctrl+Z` once** reverts all 7 cells, clears the 2 transient badges, recalculates `F` & `G`, and restores selection.

---

### 4. Implementation Order & QA Checklist

- **Phase 1 (P0):** Server + client write lock on `F`/`G`; server + client schema/range validation on `Shift Hours`; atomic batch save endpoint; reject bad values without overwriting.
- **Phase 2 (P1):** Preflight Review UI for lock overlap, bounds overflow, and mixed valid/invalid pastes; virtual-scroll vs dataset bounds distinction; compound `HistoryEntry` undo/redo with `rowId`/`colKey` + conflict check.
- **Phase 3 (P2):** Dual-format TSV/HTML copy (`42.50` raw values), formula-injection neutralization on text cells, header unit labels, optional *"Copy formatted"* menu item.

**Key QA test cases:**
- Paste `4×5` at `D`: `F`/`G` formulas intact, recompute after editable paste, direct API write to `F`/`G` returns `4xx`.
- Paste past last rendered virtual row (in dataset) saves all rows; paste past final dataset row triggers overflow preflight with exact excluded count.
- Paste trailing-newline Excel selection (`4\t5\r\n`) does not falsely trigger overflow.
- Paste `'TBD'`, `'-4'`, `'−4'` (Unicode minus), `''` (blank), and `'16'` into `Shift Hours`: first three blocked with previous values preserved; blank follows required-field rule; `'16'` triggers soft warning only.
- Paste 20 cells → sort grid → press `Ctrl+Z` once → exact 20 original rows revert, formulas recalculate, 1 network batch sent; concurrent edit triggers conflict prompt.
- Copy `$42.50 / hr` → paste into Excel → `ISNUMBER()` returns `TRUE` and `SUM()` succeeds; paste back into Alderbrook → preserves exact raw value.

### Open Policy Questions for Ops
1. Should exceeding **`Weekly Cap`** remain a **soft warning** (save + badge) or become a **hard block**?
2. Does **`Shift Hours`** require payroll increments (e.g., `0.25` or `0.5` hr) and a hard single-shift max (e.g., `16` vs `24` hrs)?
3. Should **blank cells** inside a copied Excel range clear existing shifts or leave them unchanged?
4. When a paste targets a filtered view, should it keep targeting visible rows only (recommended) or block pasting while filters are active?
