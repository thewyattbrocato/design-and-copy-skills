**No — build a plain, semantic read-only `<table>`.** Do not add `role="grid"`, roving `tabindex`, full spreadsheet borders, or double-click editing stubs.

Matching your forecasting sheet component makes sense for shared data-formatting standards, not for interactive widget semantics or visual chrome. A board-facing, warehouse-sourced close summary is a document to read, compare, copy from, and print — not a worksheet to edit.

### Why to skip each suggestion

- **`role="grid"`:** Shifts screen readers out of normal table-browsing shortcuts into widget interaction mode and complicates ordinary drag-to-select text copying for board emails or memos. Use native `<table>`, `<thead>`, `<tbody>`, `<th>` (with `scope="col"` and `scope="row"`), and a visible `<caption>` (not just `aria-label`) stating the title, quarter/period, and currency/unit scale.
- **Roving `tabindex` on every cell:** Roving `tabindex` solves multi-input tab traps in editable grids (it isn't a keyboard trap itself), but a read-only table has no cell controls and needs no widget focus stop at all. Adding it inserts an unnecessary stop into the page `Tab` order and forces arrow-key mechanics onto static numbers.
- **Full vertical and horizontal cell borders:** All-around borders make every cell read as an editable input target and add noisy vertical gridline ink across a compact 6-row table. Use light horizontal row dividers (and extra vertical whitespace between columns) so board members scan cleanly across each business unit's numbers.
- **Double-click editing stubs:** Dead or stubbed edit hooks mislead stakeholders into thinking close numbers can be changed on this page, risk accidental confusion during board review, and create dead code to maintain. Numbers sourced from the warehouse should look unmistakably final.

### What to keep consistent with the forecasting sheet instead

Share visual and numeric hygiene, not grid interaction code:

- **Alignment and numerals:** Left-align the business unit column, right-align all five numeric columns (`Revenue`, `COGS`, `Gross Margin`, `Gross Margin %`, `YoY Change`) with their headers aligned to match, and set `font-variant-numeric: tabular-nums` so digits line up vertically.
- **Units stated once:** Put currency and unit scale once in either the `<caption>` or the column headers — not duplicated in both and not repeated in every cell.
- **Consistent formatting and cues:** Match typography, decimal precision per column, and sign formatting (e.g., minus sign or parentheses for negative `YoY Change` rather than color alone).
- **Packet readiness:** Keep plain text selection working cleanly and ensure the table renders cleanly in print/PDF exports for the board pack.

**When to revisit:** Only adopt the forecasting sheet's `role="grid"` component if this page actually turns into an editing workflow where users repeatedly modify cells, adjust assumptions across rows/columns, or paste batches from Excel or Sheets.
