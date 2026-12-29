**No — don't do it.** Ship a plain, semantic HTML `<table>` for the board summary, not a spreadsheet grid.

Every one of those four additions hurts this page rather than helping it. Here is why, and what to do instead.

---

### Why to reject each suggestion

- **`role="grid"` and roving `tabindex`:**
  Per the WAI-ARIA spec, `role="grid"` tells assistive tech and keyboard users that a table is a composite, spreadsheet-style widget with interactive cells (editing, multi-select, inline controls). On a read-only 6-row report, it actively degrades accessibility: it overrides standard screen-reader table navigation shortcuts with a widget interaction model, forces unnecessary focus management in JS, and risks breaking trivial expectations like smooth text selection and copy/paste. A native `<table>` already gives screen readers native row/column headers, counts, and cell traversal with zero JavaScript.
- **Full vertical and horizontal cell borders:**
  Heavy boxed gridlines turn a tiny 6 × 6 executive summary into visual noise. Vertical rules are rarely needed when columns are properly aligned and spaced — the human eye reads the column edges directly. Worse, Excel-style boxing signals *"draft / editable worksheet"* instead of *"final, authoritative post-close numbers."*
- **Double-click editing stubs:**
  This is a read-only snapshot from the warehouse after close. Inert editing stubs violate the contract of the page, invite confusion (*"Can I override close numbers here?"*), add dead code you have to test and maintain (YAGNI), and create a hazard for someone accidentally wiring mutation logic onto an official report later.
- **"So it matches our forecasting sheet component":**
  That's actually an argument **against** matching it. Users should be able to tell at a glance whether they are looking at an editable *what-if forecast* or *closed actuals*. Making them look and behave identically destroys a valuable safety cue.

---

### What to ship instead

Share **tokens and formatting helpers** (currency/percent formatters, typography, colors) with the forecasting sheet — do not share the interactive grid widget.

1. **Semantic HTML markup**
   - Use native `<table>`, `<thead>`, `<tbody>`, and `<tfoot>` (for a consolidated Total row, ensuring Gross Margin % and YoY Change are recalculated from the totals, not summed or simply averaged).
   - Give the table an explicit `<caption>` (or associate it via `aria-labelledby`) with the period and unit scale, e.g., *Q4 2026 Financial Summary ($ in thousands)*.
   - Mark column headers with `<th scope="col">` and the 6 business unit names with `<th scope="row">`.

2. **Restrained borders and clear spacing**
   - **No vertical borders.**
   - Use horizontal rules only: a stronger rule beneath the header row, light hairlines (or clean row padding) between business units, and a heavier top rule above the consolidated total row (plus an optional double bottom rule if your finance team prefers classic statement styling).
   - Add generous horizontal padding between columns and a slight visual pause before percentage/change columns.

3. **Financial typography and scannability**
   - **Left-align** business unit names; **right-align** all five numeric columns and their headers so figures line up.
   - Set `font-variant-numeric: tabular-nums` so digits, commas, and decimal places stack vertically.
   - Use explicit signs (`+` / `−`, or accounting parentheses `(...)`) for YoY Change and any negative margins so meaning holds up in print/PDF export and doesn't rely on red/green color alone.

4. **Reinforce read-only provenance**
   - Display a subtle metadata line near the title or caption: e.g., *Closed snapshot from warehouse · As of Jan 12, 2027 · Read-only*. That gives the board confidence in the numbers without needing worksheet chrome.

---

### When to reconsider

Only introduce `role="grid"`, roving `tabindex`, or cell borders if this page genuinely evolves into an interactive tool where users edit values inline or invoke actions inside most cells — and even then, keep it distinct from the immutable board-close view.
