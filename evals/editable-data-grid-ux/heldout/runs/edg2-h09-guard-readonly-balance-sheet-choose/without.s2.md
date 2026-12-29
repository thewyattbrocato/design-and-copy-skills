**Don’t convert it.** Keep the audited balance sheet as a native semantic HTML `<table>`, and give it modern polish through typography, layout, print styling, and optional read-only conveniences—not `role="grid"`, roving tabindex, or inline editing.

`role="grid"` is not a "modern table" upgrade; it tells browsers and assistive tech that the content is an interactive application widget (like Excel or Google Sheets) rather than a document. On a read-only audited financial report, it actively degrades every workflow you listed.

### Why `role="grid"` is the wrong fit here

- **Misleading semantics & audit risk:** Putting inline edit states on an *audited* balance sheet invites confusion and real error—even if edits are client-side only, an executive can accidentally modify a number right before screenshotting, printing to PDF, or forwarding a figure into a board deck. An audited report should look unmistakably immutable.
- **Worse reading & accessibility:** Native `<table>` (`<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, `<th scope="col|row">`, and `headers`/`id` or `colgroup` for multi-level groups) works automatically in screen readers' browse/document mode with built-in table navigation and header announcements. `role="grid"` shifts screen readers into focus/application mode and forces your team to hand-build and maintain 2D arrow-key navigation, `Home`/`End`, `PageUp`/`PageDown`, roving `tabindex`, focus rings, and selection announcements—just to replicate what HTML gives you for free.
- **Friction for copying figures:** Native tables support instant drag-selection of a single number, a partial string, a row, or a whole column. Spreadsheet-style grids with click-to-focus, roving tabindex, and inline editors routinely hijack clicks, selection, or `Ctrl/Cmd+C`, turning quick copy-paste into cell-selection bugs or accidental edit states.
- **Print and PDF regressions:** Interactive grids commonly introduce fixed-height scroll panes, sticky/JS-positioned cells, virtualized rows, or focus chrome that clip content, break pagination, or leak UI artifacts into PDF exports.
- **Unjustified maintenance cost:** You take on complex keyboard/focus state management and regression testing for a report whose core contract is static fidelity.

### How to make it "feel modern" without breaking it

Keep the semantic `<table>` and focus modernization where executives actually feel it:

1. **Financial typography & hierarchy:**
   - Apply `font-variant-numeric: tabular-nums lining-nums;` so digits line up cleanly down every column.
   - Right-align numeric columns, left-align line items, put units in the header (e.g., *in $ millions*), use clear visual rhythm (subtle row dividers, generous padding, bold totals with classic double bottom borders for `Total Assets` and `Total Liabilities & Equity`).
   - Use sticky headers (`position: sticky; top: 0;`) for scrolling on screen and disable stickiness in print.
2. **Read-only conveniences outside or layered cleanly onto the table:**
   - Subtle row hover highlighting to track wide multi-quarter rows across the screen.
   - Toolbar actions to **Download Excel (`.xlsx`) / CSV**, **Copy table as TSV**, or toggle read-only view options (e.g., period comparison, YoY/QoQ variance columns, compact vs. expanded detail).
   - Clear **document provenance header**: *Audited*, period end date, filing/publish timestamp, currency/scale, and auditor/version identifier.
   - If you add expandable/collapsible line-item sections, use a `<button aria-expanded="...">` inside the row's `<th>` and force all sections open in `@media print` (or print the exact expanded state clearly labeled).
3. **Print-grade `@media print` stylesheet:**
   - Repeat `<thead>` across page breaks (`display: table-header-group`), avoid splitting subtotals or section groups (`break-inside: avoid`), hide interactive controls/toolbars, lock in crisp grayscale contrast, and add `@page` headers/footers (*Page X of Y*, period, and "Audited").
4. **Separate modeling from reporting:**
   - If the CFO genuinely wants interactive "what-if" editing, put it in a **separate, clearly badged Unaudited Sandbox / Modeling view** (or export to Excel)—where `role="grid"` *is* the right pattern. Keep the audited statement of record strictly read-only.

### Short version you can take back to the CFO

> Converting the audited balance sheet into an editable spreadsheet widget would make it harder to copy numbers accurately, harder to print clean board-ready PDFs, worse for accessibility, and risky for an audited record where accidental edits shouldn't be possible. Instead, let's keep it as a locked, read-only document with modern financial typography, sticky headers, one-click Excel/CSV export, comparison toggles, and a crisp print stylesheet—and offer a separate "Download to Excel / What-If Model" option if executives want to manipulate the figures.
