**No — skip all four.** Do not reuse the forecasting sheet's grid mechanics, borders, or editing stubs on a read-only board summary. Matching the visual and interaction model of a mutable spreadsheet makes a static financial statement harder to read, worse for accessibility, and less trustworthy.

Share **formatters and design tokens** (typeface, `tabular-nums`, currency/percent helpers, color tokens) between the two screens — not the grid component itself.

### Why each suggestion is the wrong call

| Proposed change | Why to skip it on this page |
|---|---|
| **`role="grid"`** | Tells assistive tech this is an interactive composite widget (like Excel), not a static report. Screen readers expect to manage focus/arrow-key navigation across interactive cells instead of using normal table browse shortcuts. For 6 read-only rows, a native `<table>` gives better screen-reader navigation, cleaner copy-paste into Excel, and zero custom JS. |
| **Roving `tabindex` on every cell** | Only belongs on interactive controls inside a composite widget. On plain text numbers, it adds dead keyboard stops or forces custom arrow-key handling where normal reading and text selection should just work. It also creates avoidable focus-management bugs with zero user benefit. |
| **Full vertical and horizontal cell borders** | Heavy 4-sided gridlines ("spreadsheet jail") add visual noise and interrupt left-to-right scanning across a row. On a 6-row financial table, alignment and whitespace separate columns much more cleanly than vertical lines, and horizontal hairlines read like an executive financial statement — on screen and in printed/PDF board packets. |
| **Double-click editing stubs** | Actively harmful on a post-close board page. Nobody edits numbers here, so stubs are dead code (YAGNI), interfere with native double-click-to-select-and-copy, and create a false affordance that undermines confidence in official closed actuals. Visually *distinguishing* audited actuals from an editable forecast sheet is a feature, not a bug. |

### What to build instead

- **Semantic HTML table:** Use a native `<table>` with `<caption>` (or linked heading stating entity, period, status, and units — e.g., *"Q4 FY26 Closed Actuals · USD in millions"*), `<thead>` with `<th scope="col">`, `<tbody>` with `<th scope="row">` for the 6 business units, and `<tfoot>` for **Total / Consolidated**.
- **Clean financial borders:** Drop all vertical and outer box borders. Use subtle horizontal hairlines between rows, a slightly heavier top rule (and optional classic double bottom border) on the **Total** row, and generous vertical padding.
- **Number formatting and alignment:** Left-align business unit names; right-align all 5 metric columns *and* their headers. Use `font-variant-numeric: tabular-nums`, consistent decimals per column, one stated unit scale (don't repeat noisy labels inconsistently), and explicit sign conventions (plus non-color cues like `+` / `−` for `YoY Change`).
- **Comfortable measure:** Cap the table's max width so the 5 columns don't stretch across wide monitors and force long horizontal eye jumps between the unit name and `YoY Change`.
- **Correct summary math:** Compute consolidated **Gross Margin %** and **YoY Change** from the aggregated totals — never sum or average the unit percentages.
- **Read-only trust signals:** Show a quiet metadata line with close status and warehouse pull timestamp (e.g., *"Closed actuals · Pulled from warehouse [date/time] · Read-only"*). If the board wants to slice numbers, add a clean **Download CSV/XLSX** link rather than pretending the page is a spreadsheet.
- **If a cell ever becomes interactive** (e.g., clicking a business unit name to drill down), make *that link* focusable inside the native `<table>` — still no `role="grid"` and no cell-level roving `tabindex`.

**One-line response to the engineer:** *Keep the forecasting sheet strictly for editable workflows; for the board summary, use a native read-only `<table>` with shared design tokens, tabular right-aligned numerals, and horizontal rules only so it reads — and is trusted — like a published financial statement.*
