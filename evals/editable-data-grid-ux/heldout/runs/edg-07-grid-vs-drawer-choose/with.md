Here is the recommendation for each screen—only the two batch/matrix workflows warrant an inline-editable spreadsheet grid.

| # | Screen | Recommendation | Primary interaction |
|---|---|---|---|
| 1 | 30 monthly utility meter readings | **(A) Inline-editable spreadsheet grid** | Batch paste from Excel + row-by-row adjustment |
| 2 | 120 tenant lease summaries | **(B) Read-only `<table>` + edit drawer** | Lookup/scanning (~1 single-field edit/week) |
| 3 | Vendor service contracts (14 fields + routing + PDFs) | **(B) Read-only `<table>` + full edit form** | Complex, branching record editing & submission |
| 4 | Maintenance crew shifts (6 × 5 matrix) | **(A) Inline-editable spreadsheet grid** | Cross-row/column numeric scheduling |

---

### 1. Monthly Utility Meter Readings (30 rows, pasted from Excel)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why:** This is the textbook editable-grid task: repeatable numeric entry across many rows with direct copy/paste from a technician's spreadsheet. A `role="grid"` layered over semantic `<table>` markup lets staff paste a TSV block straight into the grid, validate every pasted cell in batch (surfacing a summary with exact error coordinates), shield derived columns (such as calculated usage or billed amounts) with `aria-readonly="true"` and non-color lock markers, step down rows with `Enter`, and revert a bad paste in one atomic Undo step.
* **What breaks if you pick (B) (table + drawer/form):** Staff have to open, edit, save, and close a drawer 30 separate times each month, breaking cross-row scanning (spotting outliers against adjacent units or prior readings). Bulk Excel pasting breaks completely—forcing manual re-keying or a separate CSV-import flow—which increases transcription errors and slows monthly close.

### 2. Tenant Lease Summaries (120 rows, ~1 phone number edit/week)
**Recommendation: (B) Standard semantic read-only `<table>` paired with an edit drawer**

* **Why:** The dominant task is browsing, sorting, and looking up units across 120 records, not editing. Keep it as a plain semantic `<table>` (with a visible `<caption>`, proper `<th>` scope, and zero `role="grid"` or roving tabindex) and put a row-level action that opens an edit drawer with a properly labeled `<input type="tel">` for the occasional phone update.
* **What breaks if you pick (A) (editable grid):**
  * **Accidental overwrites:** Type-to-edit or live inputs across 120 rows invite stray keystrokes that silently corrupt lease records during routine lookups.
  * **Broken reading/selection ergonomics:** Stamping `role="grid"` pulls screen readers out of standard table-browsing shortcuts into widget interaction mode, roving tabindex adds an unnecessary widget focus stop, and plain text selection/copying gets harder (while rendering permanent `<input>` elements inside every cell creates input soup and Tab traps).
  * **Visual clutter & wasted scope:** Full cell borders across every column waste visual ink and slow scanning, and you pay the engineering cost of keyboard modes, clipboard parsing, and atomic undo for roughly one edit a week.

### 3. Vendor Service Contracts (14 validated fields, conditional approval routing, PDF uploads)
**Recommendation: (B) Standard semantic read-only `<table>` paired with a full edit form**

* **Why:** Use the plain read-only table only as the index to find and open a contract, and route edits to a dedicated **full form** (a narrow side drawer is also cramped for 14 fields plus attachments and routing rules). A full form supports logical field grouping, inline help, progressive disclosure for conditional approval fields, proper PDF upload/preview dropzones, cross-field validation, and an explicit Save/Submit-for-Approval commit.
* **What breaks if you pick (A) (editable grid):**
  * **Spatial collapse:** Fourteen columns plus approval controls and PDF attachments force severe horizontal scrolling, hiding the relationship between fields that trigger conditional routing.
  * **Unusable workflows & attachments:** Grid cells cannot cleanly host file upload dropzones, upload progress, PDF previews, or branching approval steps; conditional fields either disappear unpredictably or leave confusing locked gaps across rows.
  * **Partial-save and cross-field validation failures:** Cell-by-cell commits (on `Enter`, `Tab`, or blur) run before dependent fields are updated, creating premature validation errors, invalid intermediate contract states, or unintended approval notifications mid-edit.

### 4. Weekly Maintenance Crew Shift Hours (6 technicians × 5 weekday columns)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why:** A compact 6 × 5 matrix is built for grid editing: staff repeatedly tweak numeric values across both axes, compare a technician's row total (weekly hours/overtime) against each weekday's column total (daily coverage), and benefit from range selection, block clear/fill, and copying a previous week's hours in one paste. Keeping Navigation and Edit modes separate (single roving `tabindex="0"` stop, `inputmode="decimal"`, safe `Escape` cancel, protected `aria-readonly="true"` total cells, and atomic Undo) makes the entire 30-cell schedule fast to operate without horizontal scrolling.
* **What breaks if you pick (B) (table + drawer/form):** Editing a schedule forces opening and saving up to 6 separate technician drawers, hiding other crew members and daily column coverage totals while you adjust hours—breaking the exact cross-row and cross-column balancing task staff need to perform. It also blocks fast keyboard traversal and copy/paste/fill across cells.

---

**Build note for the two grids (1 and 4):** Do not ship permanent `<input>` elements in every cell—mount the editor only in Edit mode, keep one roving `tabindex="0"` stop on real `<table>` markup, serialize raw unformatted numbers on copy/paste, and never rely on color alone for locked, selected, or invalid states.
