**Don't convert it.** Keep the audited quarterly balance sheet as a plain, semantic, read-only HTML `<table>`, and push back with modern reporting polish and optional export tools instead.

### Why a `role="grid"` widget is the wrong fit here
- **Wrong interaction model for an audited report:** Spreadsheet grids exist for fast, repeatable multi-cell editing, batch pasting from Excel/Sheets, and comparing adjacent cells while editing. An audited quarterly statement is immutable—adding inline edit states implies mutability where edits should not happen and introduces unnecessary UI risk and maintenance cost.
- **Breaks screen reader table browsing:** Stamping `role="grid"` onto a read-only table shifts screen readers out of standard table-reading shortcuts into interactive widget mode, making a reading-first report harder to navigate.
- **Adds an unnecessary focus stop:** Roving tabindex is not itself a keyboard trap (it exists to prevent multi-input tab traps inside editable grids), but a read-only report needs no per-cell focus stop in the `Tab` order at all—adding it only creates extra keyboard clutter.
- **Degrades copying and text selection:** Interactive grid handlers and cell wrappers interfere with simple browser drag-select and copy workflows that executives rely on.
- **Wastes ink and hurts print-to-PDF:** Full cell borders and spreadsheet chrome add visual noise on screen and waste vertical gridline ink when printed or exported to PDF.

### What to do instead (so it actually feels modern)
- **Preserve semantic HTML markup:** Use native `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th>` (with proper `scope`), and `<td>`.
- **Keep a visible `<caption>`:** Never replace it with `aria-label` alone. Include the report title, reporting period, and unit scale in the visible caption so the context stays intact on screen, in PDF exports, and for assistive tech.
- **Upgrade financial typography and layout:** Right-align numeric columns with `tabular-nums`, use clear weight/spacing hierarchy for Assets, Liabilities, and Equity subtotals/totals, and use light horizontal rules rather than heavy four-sided cell boxes.
- **Polish copy and export workflows:** State currency/unit scale once in the `<caption>` or column headers (never inside every numeric cell) so plain selection pastes cleanly as numbers into Excel or Sheets. Add a lightweight **Download CSV/Excel** or **Copy table** control (emitting raw unformatted numbers) alongside clean `@media print` styles for crisp PDFs.
- **Keep scroll orientation clean on screen:** Use sticky column headers (and crisp overflow handling) if executives scroll long reports in the browser, hidden automatically in print CSS.

### Where to put interactivity if the CFO wants it
If executives want to run "what-if" scenarios, adjust forecasts, or batch-edit draft numbers, build that as a **separate** forecasting or modeling view—never inside the published audited balance sheet. For occasional single-record updates on a pre-audit draft, a plain table paired with an edit drawer or separate detail form is simpler and safer than a spreadsheet widget; reserve a true `role="grid"` widget (with one roving `tabindex="0"` stop, strict Navigation vs. Edit mode separation, `aria-readonly="true"` + non-color lock cues on calculated totals, bounded validated paste, and atomic undo/redo) strictly for high-frequency matrix editing.
