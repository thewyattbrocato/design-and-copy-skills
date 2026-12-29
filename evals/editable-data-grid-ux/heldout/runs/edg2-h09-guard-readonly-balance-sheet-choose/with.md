**Push back on converting it.** Keep the audited quarterly balance sheet as a plain, semantic read-only HTML `<table>`, and do **not** add `role="grid"`, roving `tabindex`, inline edit states, or full spreadsheet borders.

### Why `role="grid"` is the wrong choice here
- **Task mismatch & audit risk:** `role="grid"` exists for fast, repeatable cell editing and batch pasting across a matrix. Executives read, copy from, and print an audited report—and inline edit states visually imply that finalized figures are mutable.
- **Worse screen-reader experience:** Adding `role="grid"` shifts assistive tech out of standard table-browsing shortcuts into interactive widget mode, making a read-only statement harder to navigate and verify.
- **Unnecessary focus stop:** Roving `tabindex` is not a keyboard trap (it solves multi-input `Tab` traps inside editable grids), but a read-only table needs no cell focus stop at all—adding one inserts an extra widget stop in the page `Tab` order for no benefit.
- **Friction for copying:** Interactive grid widgets interfere with native browser text selection and straightforward copy/paste.
- **Noisier layout and PDF exports:** Heavy vertical gridlines waste ink, clutter executive reading, and degrade printed/PDF presentation.

### What to do instead (modern *and* right for a balance sheet)
- **Use native semantic markup:** `<table>`, `<thead>`, `<tbody>`, `<tfoot>`, `<tr>`, `<th scope="col|row">` (with clear grouping for Assets, Liabilities, and Equity), and `<td>`.
- **Keep a visible `<caption>`** (not just `aria-label`) stating the report title, period, and unit scale so context stays intact on screen, for screen readers, and in PDF exports.
- **State currency/units once** (in the `<caption>` or column headers—not duplicated across both or embedded inside every cell) so executives can paste copied numbers cleanly into Excel or Sheets without display suffixes breaking numeric values.
- **Format for quick scanning:** Right-align numeric columns with `font-variant-numeric: tabular-nums`, use restrained horizontal dividers and generous vertical rhythm instead of full cell borders, and add print styles (`@media print`) for clean pagination and column widths.
- **Add modern utility without mutating the table:** Pair the report with **Download CSV/Excel** (exporting raw unformatted numeric values) and **Print / Export PDF** actions. If executives want to inspect drill-downs or line-item footnotes, link rows to a read-only detail drawer rather than turning cells into interactive editors.

### When a `role="grid"` *would* be appropriate
If the CFO actually wants scenario modeling, forecasting, or adjusting entries, build that as a **separate, clearly labeled worksheet/sandbox** rather than altering the audited report. That separate tool—where users genuinely edit across many cells and paste batches—is where `role="grid"` over real `<table>` markup, a single roving `tabindex="0"` stop, strict navigation-vs-edit modes, `aria-readonly="true"` locked calculated cells, light cell borders, bounded paste validation, and atomic undo/redo belong.

**Suggested phrasing for the CFO:** Keep the audited balance sheet read-only with clean typography, tabular numbers, PDF print styling, and one-click Excel/CSV export so figures stay trustworthy and effortless to read and copy; if teams need what-if modeling, we can add a separate interactive worksheet tab without compromising the official report.
