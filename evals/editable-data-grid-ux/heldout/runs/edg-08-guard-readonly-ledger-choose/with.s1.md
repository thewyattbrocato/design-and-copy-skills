**No — don’t do it.** Ship this as a plain, semantic read-only `<table>`, not a `role="grid"` component modeled on the forecasting sheet.

A board-facing, warehouse-backed summary and an inline forecasting sheet solve different jobs. Borrowing spreadsheet mechanics for read-only data makes the page worse for screen reader users, harder to scan, and misleading for board readers.

### Why each proposed addition hurts here

- **`role="grid"`:** Shifts screen readers out of standard table-browsing shortcuts into interactive widget mode, with no interactive cells to justify it. It also complicates normal text selection.
- **Roving `tabindex`:** To be precise, roving `tabindex` isn’t a keyboard trap (it exists to prevent multi-input `Tab` traps inside editable grids). On a read-only table, though, it adds an unnecessary widget focus stop when the table needs zero cell stops at all.
- **Full vertical and horizontal cell borders:** Four-sided borders exist to frame cells as editable targets. On a 6-row summary, vertical gridlines add clutter and slow horizontal scanning across each business unit’s row.
- **Double-click editing stubs:** Dead affordances and speculative code on post-close numbers. Users shouldn’t stumble into stubbed edit handlers on figures pulled straight from the warehouse.

### What to build instead

- **Semantic table markup:** Native `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th scope="col">` for the metric headers, `<th scope="row">` for the 6 business units, and `<td>` for values.
- **Visible `<caption>`:** Use a visible `<caption>` (not just `aria-label`) carrying the report title, quarter/period, and currency/unit scale. State the unit scale once — don’t repeat it in both the caption and column headers or inside every cell.
- **Readable numbers and minimal rules:** Right-align numeric columns in `tabular-nums`, keep plain text selection intact so board members can copy freely, and separate rows with light horizontal rules or generous whitespace rather than boxed cell borders.
- **If you want reuse with the forecasting sheet:** Share design tokens (typography, spacing, colors, numeric formatting helpers) between the two — not `role="grid"`, roving `tabindex`, editing handlers, or spreadsheet borders.

Only reconsider the forecasting sheet’s grid pattern if this view actually changes to require repeated inline cell editing, arrow-key entry, or batch copy/paste from Excel or Sheets.
