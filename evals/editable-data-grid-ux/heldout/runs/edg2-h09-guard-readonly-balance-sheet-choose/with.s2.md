**Do not convert it.** Keep the audited quarterly balance sheet as a standard, read-only semantic HTML `<table>` and decline the `role="grid"`, roving `tabindex`, and inline edit states.

### Why `role="grid"` is the wrong fit here
- **Hurts screen-reader reading:** Stamping `role="grid"` onto a read-only table shifts assistive technologies out of normal table-browsing shortcuts (moving by row/column with header announcements) and into interactive widget mode, making a financial statement harder to read.
- **Unnecessary keyboard stop:** Roving `tabindex` isn't a keyboard trap itself—it exists to prevent tab traps inside grids with many inputs—but a read-only report needs **no** cell-level focus stop at all. Adding one inserts an extra stop into the page `Tab` order for no benefit.
- **Breaks simple copying and selection:** Executives copy figures out of the report. Interactive grid semantics, cell selection handlers, and click-to-edit affordances complicate plain text selection.
- **Conflicts with an audited record:** Inline edit states imply mutability and add confusion and audit-integrity risk on a finalized financial statement.
- **Hurts readability and PDF output:** Heavy all-side cell borders exist to mark editable cell targets in spreadsheets; on a balance sheet they waste vertical gridline ink and clutter both screen reading and print-to-PDF exports.

### What to do instead
Make the read-only `<table>` feel crisp and modern through typography, structure, and export tooling rather than spreadsheet interaction:

1. **Keep native table semantics:** Use `<table>`, `<thead>`, `<tbody>`, `<tfoot>`, `<tr>`, and `<th scope="col|row">` (plus section grouping for Assets, Liabilities, and Equity).
2. **Use a visible `<caption>`:** Keep a visible `<caption>` (not just `aria-label`) stating the report title, reporting period, and unit scale (e.g., currency and whether figures are in thousands or millions).
3. **Align numbers for scanning:** Right-align numeric columns with `font-variant-numeric: tabular-nums`, and put currency/units in the caption or column headers rather than repeating suffixes in every cell—that makes figures cleaner both visually and when copied.
4. **Use light horizontal rules, not gridlines:** Rely on spacing, subtle horizontal dividers, and clear typographic weight for subtotals and totals so the table reads cleanly on screen and prints cleanly to PDF.
5. **Polish print and export actions outside the table:** Add a `@media print` stylesheet (clean margins, no chrome, sensible page breaks, repeated headers) and offer a separate **Download CSV / Excel** button with raw unformatted numeric values (and a **Print / Save PDF** button).

### What to tell the CFO
Frame it as preserving usability and audit fidelity: *"An audited statement is a publication, not a worksheet. Turning it into a spreadsheet widget makes it harder to select text, print cleanly, and read with assistive tools—and suggests the numbers can be edited. We can give it a sharper, modern layout with tabular numerals, print-ready PDF styling, and one-click Excel/CSV export while keeping the figures read-only and authoritative."*

If executives actually want to **model changes** (what-if scenarios, reclassifications, or forecasts by adjusting values and pasting batches from Excel), build that as a **separate** interactive worksheet workspace—using `role="grid"` over a real `<table>`, one roving `tabindex="0"` stop, `aria-readonly="true"` on calculated totals, explicit edit-mode separation, and bounded paste with atomic undo—leaving the audited balance-sheet report untouched.
