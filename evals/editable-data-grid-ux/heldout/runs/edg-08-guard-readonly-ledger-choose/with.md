**No—do not do that.** Ship this page as a plain, semantic, read-only `<table>`. An editable spreadsheet grid solves repeatable multi-cell entry and batch pasting; on a 6-row read-only board report straight from the warehouse, reusing that interaction shell creates accessibility, usability, and visual friction without any upside.

### Why each proposed piece hurts this page

- **`role="grid"`**: Shifts screen readers out of standard table-browsing shortcuts into widget interaction mode and gets in the way of normal text selection. Native `<table>` semantics let assistive tech navigate rows and columns cleanly.
- **Roving `tabindex` on every cell**: In editable grids, roving tabindex exists to prevent tab traps from dozens of live inputs—it is not a keyboard trap itself. A read-only table has no cell controls and needs no cell stop in the page `Tab` order, so adding it just introduces an unnecessary widget stop.
- **Full vertical and horizontal cell borders**: Four-sided borders signal "click here to edit." On a 6-row executive summary, vertical gridlines waste ink, clutter the page, and interrupt left-to-right scanning across a business unit's numbers.
- **Double-click editing stubs**: Stubs imply that warehouse-closed board figures can be edited, create dead interaction affordances and maintenance overhead, and risk confusing stakeholders about what is source-of-truth data.

### What to build instead

- **Markup:** Native `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th scope="col">`, `<th scope="row">`, and `<td>`—no `role="grid"`, no roving `tabindex`, no edit handlers.
- **Visible `<caption>`:** Include a visible `<caption>` (not just `aria-label`) containing the report title, reporting period, and unit/currency scale. State the unit scale once in the caption or column headers rather than repeating it in every cell.
- **Alignment and numerals:** Left-align the business unit column; right-align Revenue, COGS, Gross Margin, Gross Margin %, and YoY Change using `tabular-nums` so values line up cleanly down each column.
- **Row separation:** Use light horizontal dividers (or whitespace) and drop vertical cell borders. If you include a total or consolidated row, separate it clearly (e.g., heavier top rule and medium/bold weight) rather than boxing every cell.
- **Optional link, not stubs:** If board or finance reviewers need to jump into the forecasting tool, add a single clearly labeled link outside the table rather than stubbing double-click edits onto closed numbers.

### What to share with the forecasting sheet

Share the **visual and formatting layer**—font tokens, numeric formatting helpers, `tabular-nums` styling, alignment rules, and color palette—so the two views look like the same product. Keep `role="grid"`, roving `tabindex`, cell borders, and edit/paste mechanics strictly scoped to components where people actually edit cells.
