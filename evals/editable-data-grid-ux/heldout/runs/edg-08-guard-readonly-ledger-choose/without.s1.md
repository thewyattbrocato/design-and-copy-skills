**No — skip all four.** For a 6-row, read-only board summary, build a plain semantic HTML `<table>` styled for reading and printing, not a spreadsheet widget.

The engineer is optimizing for *code parity* with an editing tool rather than the job of this page. A forecasting sheet is an interactive workspace; a post-close board summary is a published financial statement. Making the latter look and behave like the former actively hurts accessibility, readability, and trust in the numbers.

---

### Why to reject each addition

1. **`role="grid"` — wrong ARIA contract**
   - `role="grid"` tells assistive tech the element is an interactive composite widget (like an editable spreadsheet) with 2D arrow-key navigation and active cells.
   - This table is static data. A native `<table>` (`<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, `<th scope="col">`, `<th scope="row">`) gives screen readers the exact table-navigation semantics they expect, with zero JavaScript. Adding `role="grid"` breaks or complicates that flow for no benefit.

2. **Roving `tabindex` on every cell — unnecessary keyboard clutter**
   - Roving `tabindex` exists to manage focus across *interactive* cells (inputs, menus, buttons) inside a single Tab stop.
   - Putting it on read-only text cells creates focus stops with nothing to activate, adds custom keyboard-handling code to maintain, and can interfere with normal text selection/copying and standard assistive-tech browsing. Leave non-interactive cells out of the tab order entirely.

3. **Full vertical and horizontal borders — visual noise and the wrong cue**
   - All-around cell borders help users target a specific cell while typing. For a reader scanning 6 rows, vertical rules create a heavy "cage" that competes with the numbers.
   - Worse, spreadsheet chrome signals *"editable working draft"* to board members—the opposite of *"locked post-close numbers."*

4. **Double-click editing stubs — dead code and misleading affordance**
   - Stubs add maintenance debt for a feature you don't want, and risk confusing board members who double-click to select or copy a figure (or hit a dead handler / false edit affordance during a meeting).
   - On a warehouse-backed post-close report, immutability is a feature. Don't ship editing listeners or stub paths on this page.

---

### What to build instead

- **Semantic markup:** Native `<table>` with:
  - A `<caption>` (visible or paired with a subtitle) naming the quarter, currency scale (e.g., `$ in thousands`), and close status.
  - `<th scope="col">` for headers, `<th scope="row">` for each business unit, and a `<tfoot>` row for **Consolidated / Total** (if included — and compute `Gross Margin %` and `YoY Change` from the totals, never by summing or averaging unit percentages).
  - No `role="grid"`, no cell `tabindex`, no double-click handlers.
- **Minimal lines, clear separation:**
  - Use **horizontal separation only**: a stronger rule under the header row, subtle hairlines (or whitespace alone—6 rows scan easily) between business units, and a distinct top border / double bottom rule on the Total row. Drop vertical column borders.
- **Financial alignment & formatting:**
  - Left-align `Business Unit`; **right-align** all five numeric columns and **right-align their headers** to match.
  - Apply `font-variant-numeric: tabular-nums` so digits, decimals, and commas line up vertically.
  - Keep precision consistent per column (e.g., consistent dollar rounding, one decimal place for percentages), use a true minus sign `−` or accounting parentheses per Crestline Marine's finance style, and clarify exact **YoY Change** units in the header (e.g., `YoY %` vs. `bps` / `pp` if measuring margin change) so board members don't misread it.
- **Make read-only provenance explicit:**
  - Add a quiet metadata line near the title or caption (e.g., *Closed Q4 · Pulled from warehouse · Read-only*), plus an optional link/button like **"View in Forecasting Sheet"** if anyone needs to model scenarios separately.
- **Print & tablet readiness:**
  - Style cleanly for PDF export / board-pack printing and keep all 6 columns readable without clipping on iPads or narrow viewports.

---

### Where to share code with the forecasting sheet

Agree with the engineer on **consistency of presentation**, just not **widget mechanics**. Share:
- Typography, color, and spacing tokens
- Currency, percentage, variance, and tabular-number formatting helpers
- Shared column metadata/labels where definitions match

Keep the **read-only report `<table>`** and the **editable forecasting `role="grid"`** separate—only adopt `role="grid"`, roving `tabindex`, and spreadsheet borders if this page genuinely becomes an interactive editing surface.
