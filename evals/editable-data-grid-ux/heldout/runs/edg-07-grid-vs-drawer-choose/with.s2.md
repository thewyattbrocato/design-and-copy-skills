Two screens belong as inline-editable spreadsheet grids **(A)** and two belong as semantic read-only tables paired with a drawer or full form **(B)**.

| # | Screen | Recommendation |
| --- | --- | --- |
| 1 | 30 monthly utility meter readings (copied from Excel) | **(A) Inline-editable spreadsheet grid** |
| 2 | 120 tenant lease summaries (~1 phone update/week) | **(B) Read-only table + edit drawer** |
| 3 | Vendor service contracts (14 fields, conditional routing, PDFs) | **(B) Read-only table + full form** |
| 4 | Weekly crew shift hours (6 technicians × 5 weekdays) | **(A) Inline-editable spreadsheet grid** |

---

### 1. 30 Monthly Utility Meter Readings
**Recommendation: (A) Inline-editable spreadsheet grid**

- **Why:** This is high-repetition, uniform batch entry sourced directly from Excel. Staff need to paste ranges, scan previous/adjacent readings while adjusting values, and fix outliers in place without leaving the sheet.
- **What breaks if you pick (B):** A read-only table with an edit drawer strips out range paste and keyboard-driven row-to-row traversal. Entering 30 readings turns into 30 open → edit → save → close cycles of manual re-keying, which increases context-switching and transcription errors and makes comparing neighboring meters harder.
- **Must-haves for (A):** Layer `role="grid"` over native `<table>` markup with one roving `tabindex="0"` stop; keep Navigation and Edit modes separate with a cancel-safe `Escape` (no blur-to-save race); mark prior readings or calculated consumption `aria-readonly="true"` with a non-color lock marker so paste/delete cannot overwrite them; validate every pasted cell, bound overflow without silent clipping, report exact counts/coordinates, and group each paste into one atomic Undo step. Use raw unformatted numeric values inside `<input type="text" inputmode="decimal">` and in TSV copy output so numbers round-trip cleanly with Excel.

### 2. 120 Tenant Lease Summaries
**Recommendation: (B) Standard semantic read-only table + edit drawer**

- **Why:** The primary job is reading, sorting, filtering, looking up units, and comparing summaries across 120 rows, with only about one single-field edit per week. A plain semantic `<table>` (with a visible `<caption>` stating the title and scope) keeps scanning clean, and a row-level **Edit** action opening a small drawer handles the occasional phone-number update cleanly.
- **What breaks if you pick (A):**
  - Stamping `role="grid"` onto a mostly read-only lookup table shifts screen readers out of standard table-browsing shortcuts into widget interaction mode.
  - Roving `tabindex` adds an unnecessary widget focus stop (it is not itself a keyboard trap—it exists to prevent Tab traps—so the problem is worse if implemented with permanent `<input>`s in every cell, which *does* create 120 rows of input soup and a Tab trap).
  - Plain text selection (such as copying a tenant name or unit ID) becomes awkward, heavy vertical cell borders add visual clutter across 120 rows, and type-to-edit invites accidental overwrites during browsing.
  - You pay the build and maintenance cost of range selection, clipboard parsing, undo history, and dual-mode focus for roughly one edit a week.

### 3. Vendor Service Contracts
**Recommendation: (B) Standard semantic read-only table + full form**

- **Why:** Each contract is a complex single-record workflow, not a flat matrix. Fourteen validated fields, conditional approval routing (dependent fields appearing based on earlier choices), and PDF uploads need vertical space, clear labels and grouping, inline field errors, visible approval-state context, and an explicit Save/Submit action. Use a plain read-only `<table>` for browsing/filtering contracts and route edits to a dedicated full form (or a spacious full-height form view) rather than a cramped drawer.
- **What breaks if you pick (A):**
  - Fourteen horizontal columns force heavy horizontal scrolling and hide related fields while editing one contract.
  - Conditional routing breaks row geometry—there is no clean spreadsheet pattern for showing/hiding dependent fields or multi-step approval branches for a single row without cluttering or blanking every other row.
  - PDF attachment upload, preview, and replacement controls do not fit inside cell boundaries or copy/paste semantics.
  - Cell-by-cell commits undermine cross-field validation and atomic submission (staff can leave a contract half-valid or accidentally trigger routing rules on `Enter`/blur), and a stray `Delete` or paste can overwrite contract terms.

### 4. Weekly Maintenance Crew Shift Hours (6 × 5)
**Recommendation: (A) Inline-editable spreadsheet grid**

- **Why:** This is a compact 30-cell numeric matrix (6 technicians × 5 weekday columns) where staff adjust multiple cells per session, compare coverage side by side across rows and columns, and benefit from keyboard traversal, multi-cell clearing, and pasting/copying shift blocks (e.g., carrying over a prior week's hours). Read-only auto-calculated row totals (weekly hours per technician) and column totals (daily crew hours) give immediate balancing feedback as cells change.
- **What breaks if you pick (B):** Rebalancing a week across 6 technicians forces repeated drawer opens and saves for tiny numeric tweaks, breaking visual continuity between adjacent days and technicians. You lose rapid `Arrow`/`Enter`/`Tab` entry, range clear, and block copy/paste, making it slower to spot coverage gaps and adjust shifts together.
- **Must-haves for (A):** Keep unit labels (`hrs`) once in the caption or headers (not inside every cell), right-align figures in `tabular-nums`, protect row/column total cells with `aria-readonly="true"` plus non-color lock markers, expose raw numbers on edit/copy, validate numeric bounds per cell (flagging errors with `aria-invalid="true"` + non-color cues), and make each paste or range clear one atomic Undo step.

---

### Rule of Thumb for Future Roadmap Screens
Choose **(A) inline-editable grid** when staff repeatedly edit many uniform cells in one sitting, scan adjacent cells while adjusting values, or copy/paste blocks from spreadsheets. Default to **(B) semantic read-only `<table>` + drawer or full form** when staff mostly browse and look up records, edit rarely, or work through branching rules, cross-field validation, or file uploads.
