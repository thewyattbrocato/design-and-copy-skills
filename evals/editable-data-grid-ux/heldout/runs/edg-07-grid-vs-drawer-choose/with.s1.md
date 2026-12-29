Don't make all four screens spreadsheet grids. Two warrant **(A) inline-editable spreadsheet grids**, and two belong as **(B) standard semantic read-only `<table>` views paired with an edit drawer or full form**.

| # | Screen | Recommendation | Primary reason |
| --- | --- | --- | --- |
| 1 | 30 monthly utility meter readings (pasted from Excel) | **(A) Inline-editable spreadsheet grid** | Batch numeric entry, Excel TSV/HTML paste, and cross-row comparison |
| 2 | 120 tenant lease summaries (1 phone edit/week) | **(B) Read-only `<table>` + edit drawer** | Read-heavy lookup; rare single-field update |
| 3 | Vendor service contracts (14 fields, branching approvals, PDFs) | **(B) Read-only `<table>` + full edit form** | Heterogeneous validated fields, conditional routing, file uploads, atomic submit |
| 4 | Maintenance crew shifts (6 techs × 5 weekdays) | **(A) Inline-editable spreadsheet grid** | Compact homogeneous matrix with cross-cell editing and live totals |

---

### 1. Monthly utility meter readings (30 rows, copied from Excel)
**Recommendation: (A) Inline-editable spreadsheet grid**

- **Why:** This is the textbook spreadsheet-grid task: repeatable numeric entry across rows, direct clipboard paste from a field technician's Excel sheet, and quick side-by-side scanning to catch anomalous readings against prior readings or neighboring meters before monthly close.
- **What makes it hold up:** Layer `role="grid"` over native `<table>` markup with one roving `tabindex="0"` stop; keep Navigation and Edit modes separate (`<input type="text" inputmode="decimal">` only in Edit mode so scroll wheels can't alter values); mark prior-reading and computed-usage columns `aria-readonly="true"` with a non-color lock cue; validate every pasted cell and bound paste dimensions with a concise summary (applied, skipped locked, clipped, and exact error coordinates); wrap each paste in one atomic Undo; and copy out raw numeric TSV without unit strings.
- **What breaks if you pick (B) read-only table + drawer/form:**
  - Turns a single paste from Excel into 30 repetitive open → edit → save → close cycles.
  - Breaks fast vertical `Enter`/`Arrow` entry and hides adjacent rows while editing, making typos or sudden consumption spikes harder to spot.
  - Eliminates multi-cell range copy/paste and single-step undo for a batch import.

---

### 2. Tenant lease summaries (120 rows, ~1 phone number update/week)
**Recommendation: (B) Standard semantic read-only `<table>` + edit drawer**

- **Why:** Usage is overwhelmingly read, search, sort, and compare across 120 leases, with roughly one isolated edit per week. A native `<table>` with a visible `<caption>` gives staff clean scanning, normal plain-text selection, and effortless lookup; clicking a row (or an Edit action) opens a lightweight drawer focused solely on editing that lease's contact fields with standard form validation and save feedback.
- **What breaks if you pick (A) inline-editable spreadsheet grid:**
  - **Screen-reader regression:** Stamping `role="grid"` onto a lookup table switches screen readers out of standard table-browsing shortcuts into widget interaction mode, and roving `tabindex` adds an unnecessary widget focus stop (it avoids multi-input Tab traps, but read-only tables need no cell stop at all). If built naively with permanent `<input>` controls inside every cell, it creates input soup and a severe Tab trap across 120 rows.
  - **Visual noise and false affordances:** Visible vertical/horizontal cell borders clutter dense lease summaries and advertise editability across hundreds of cells staff almost never change.
  - **Friction on normal lookup tasks:** Cell-selection drags and type-to-edit handlers interfere with copying a tenant name, unit, or phone number, and invite accidental overwrites from stray keystrokes or mistargeted pastes.
  - **Wasted complexity:** Building and maintaining keyboard mode transitions, roving focus, clipboard serialization, and atomic undo adds substantial engineering cost for a once-a-week phone edit.

---

### 3. Vendor service contracts (14 validated fields, conditional approval routing, PDF uploads)
**Recommendation: (B) Standard semantic read-only `<table>` + full edit form**

*(Use a summary `<table>` to browse contracts and open a full dedicated form page—rather than a cramped narrow drawer—for creating or editing a contract.)*

- **Why:** This is complex record-level authoring, not repeatable cell adjustment. A full form gives 14 heterogeneous fields a clear vertical reading order, explicit labels, contextual validation messages, progressive disclosure for conditional approval-routing branches, proper drag-and-drop/file-picker controls with upload progress for PDFs, and one clear Save / Submit-for-approval boundary that validates interdependent fields together.
- **What breaks if you pick (A) inline-editable spreadsheet grid:**
  - **Horizontal sprawl and lost context:** 14 wide, varied columns force heavy horizontal scrolling, hiding related fields offscreen while staff edit or review a contract.
  - **Broken conditional logic:** Conditional approval routing makes some fields appear, hide, or become required depending on another field's value. In a grid, that creates jagged states, disabled/irrelevant cells, and confusing cross-cell validation errors pointing at offscreen columns.
  - **Hostile controls inside cells:** PDF uploaders, attachment lists, multi-line terms, and routing pickers don't fit cleanly in compact cells—they require fragile in-cell popovers, collide with grid keyboard handling (`Enter`/`Escape`/`Tab`), and clip progress or error feedback.
  - **Partial-save and workflow hazards:** Cell-by-cell commits risk saving an incomplete contract or triggering/invalidating approval routing mid-edit before all 14 related fields and required PDF attachments are valid.

---

### 4. Maintenance crew shift hours (6 technicians × 5 weekday columns)
**Recommendation: (A) Inline-editable spreadsheet grid**

- **Why:** A compact 6 × 5 (30-cell) homogeneous numeric matrix is ideal for spreadsheet-style editing: managers adjust hours across people and weekdays in a single view, monitor derived row/column totals (weekly hours per tech, daily crew coverage) as they edit, and copy/paste prior schedules or clear ranges across days—all fitting cleanly inside one desktop viewport without horizontal sprawl.
- **What makes it hold up:** Single roving `tabindex="0"` stop on semantic `<table>` markup; separate Navigation vs. Edit modes (`inputmode="decimal"`); right-aligned `tabular-nums` with the unit (`hrs`) stated once in the caption/header; `aria-readonly="true"` with non-color lock markers on derived weekly/daily total cells so typing or pasting cannot overwrite sums; per-cell bounds validation (e.g., non-negative valid hours); and one atomic Undo per paste or range `Delete` clear.
- **What breaks if you pick (B) read-only table + drawer/form:**
  - Updating a full week forces repeated drawer opens (up to 6 technician drawers or 30 separate day edits) instead of moving fluidly across cells with `Arrow`, `Tab`, and `Enter`.
  - Hides side-by-side daily coverage and live weekly totals during edits, making under-coverage or unbalanced workloads harder to catch before saving.
  - Loses bulk copy/paste from a previous week's roster and single-step undo across multi-cell shift adjustments or clears.

---

### Bottom line for the PM
Use **(A) inline-editable grids** only where the work is **repeated, homogeneous, cross-cell editing or spreadsheet copy/paste** (Screens 1 and 4). Use **(B) semantic read-only tables + drawers/forms** where the work is **read-heavy lookup** (Screen 2) or **complex, conditional, document-attached record authoring** (Screen 3).
