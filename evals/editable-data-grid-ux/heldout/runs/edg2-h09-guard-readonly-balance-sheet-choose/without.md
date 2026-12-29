**Don't convert it.** Keep the audited balance sheet as a **read-only semantic HTML `<table>`**, and achieve the "modern" look and feel through visual design and surrounding report features instead.

### Why `role="grid"` + inline editing is the wrong fit here

1. **Wrong ARIA semantics (worse accessibility):**
   - Per the WAI-ARIA Authoring Practices Guide, `role="grid"` is for *interactive composite widgets* (spreadsheets, date pickers, editable matrices) that manage their own 2D arrow-key focus with roving `tabindex`.
   - Putting `role="grid"` on a native `<table>` overrides its native table semantics, disrupts screen-reader table navigation (reading row/column headers and jumping between sections), and forces you to faithfully reimplement and test a full keyboard contract (Arrow keys, `Home`/`End`, `Ctrl+Home`/`Ctrl+End`, `PageUp`/`PageDown`, and focus mode handling) for no user benefit.
   - Read-only financial statements are exactly what native `<table>`, `<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, and `<th scope="...">` (or `id`/`headers` for multi-level hierarchies like *Assets → Current Assets → Cash*) were built for.

2. **Breaks copy-paste and reading workflows:**
   - Executives routinely drag-select figures, rows, or whole sections to copy into emails, decks, and Excel. Custom roving focus, cell-selection interception, and interactive chrome frequently interfere with native text selection and clipboard behavior.

3. **Undermines audit integrity and governance:**
   - An *audited* quarterly balance sheet is an immutable record of truth. Inline edit states—even read-only-looking or client-side-only ones—invite confusion over whether a displayed figure is official or altered, create screenshot/deck discrepancies, and raise internal-control/SOX questions. If you don't persist edits, the UI is deceptive; if you do, you've turned a published report into a data-entry system that needs permissions, versioning, sign-offs, and an audit trail.

4. **Hurts print-to-PDF reliability:**
   - Native HTML tables work cleanly with print CSS (`thead { display: table-header-group; }`, `break-inside: avoid`, clean borders). Interactive grid widgets often introduce overflow containers, virtualized rows, sticky wrappers, focus outlines, or input affordances that clip columns, omit off-screen rows, or break pagination in PDF exports.

---

### What to do instead

Keep the table static and semantic, and modernize the experience around it:

- **Upgrade typography & layout:** Use `font-variant-numeric: tabular-nums`, right-aligned numeric columns, clear visual hierarchy for totals/subtotals, generous spacing, subtle hairline dividers, and responsive horizontal scrolling only on narrow viewports (unrolled cleanly in `@media print`).
- **Add executive metadata at the top:** Period end date, currency/units (e.g., USD in millions), report version/hash, and an explicit **"Audited — Read-Only"** badge.
- **Put interactive polish *outside* the table:**
  - Period/comparison toggles (e.g., QoQ / YoY variance columns) and summary KPI cards above the statement.
  - One-click **Print / Download PDF** and **Export to Excel/CSV** actions—let spreadsheet editing happen in an actual spreadsheet tool with unrounded numeric values where needed.
  - Lightweight, non-intrusive copy buttons (e.g., copy row or formatted table) that don't hijack native selection.
  - If executives genuinely want to model numbers, link to a **separate "What-If / Scenario Sandbox"** page that is unmistakably watermarked *Unaudited / Simulation* and cannot be mistaken for the published statement.
- **Verify the core workflows before shipping:** native text selection/paste into Excel, screen-reader announcement of column + row + section headers, and Print Preview across page breaks (ensuring any collapsed sections expand automatically when printed).

### How to frame it to the CFO

> *"Keeping this as a semantic HTML table isn't outdated—it's what keeps an audited statement trustworthy, easy to copy from, accessible, and clean to print to PDF. We can modernize the visual design, add variance toggles and one-click Excel/PDF exports, and—if the team wants to play with numbers—build a separate, clearly labeled Scenario view so the official balance sheet stays locked and unambiguous."*

If you'd like, share the current HTML/CSS or stack and I can suggest specific upgrades for typography, print styles, and Excel/CSV export.
