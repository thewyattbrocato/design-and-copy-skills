**No—keep the audited balance sheet as a semantic HTML `<table>`.** Converting a read-only, audited financial statement into an interactive `role="grid"` spreadsheet with roving tabindex and inline edit states adds real accessibility, usability, and compliance risks while hurting the exact workflows executives rely on.

---

### Why `role="grid"` + inline editing is the wrong fit

1. **Wrong accessibility pattern (worse for screen readers & keyboard users)**
   - Per the WAI-ARIA Authoring Practices Guide, `role="grid"` is for *interactive composite widgets* (like spreadsheets), not static reports.
   - Setting `role="grid"` tells assistive tech (e.g., NVDA, JAWS) to switch out of reading/browse mode into forms/application mode. Users lose native table-reading shortcuts (jumping tables, reading headers on demand, skimming cell by cell) unless you manually re-implement the entire 2D keyboard contract (arrow navigation, `Home`/`End`, `PageUp`/`PageDown`, `Escape`, focus restoration, and announcements).
   - Roving tabindex collapses the whole report into a single Tab stop and adds unnecessary JS complexity and maintenance burden.

2. **Breaks copying figures and printing to PDF**
   - Custom grid focus/selection handlers frequently interfere with native browser text selection and `Ctrl`/`Cmd+C` behavior—and inline edit states risk putting `<input>` elements or interactive chrome into cells, degrading copy/paste into email, slides, or Excel.
   - Native `<table>` elements work far better with `@media print`: repeating `<thead>` headers across pages, clean `break-inside: avoid` pagination, crisp borders, and zero stray focus rings or editor controls in exported PDFs.

3. **Audit integrity and governance risk**
   - An audited quarterly balance sheet is a finalized, point-in-time record. Inline edit states blur the line between **official audited figures** and **ad-hoc scratchpad numbers**, risking accidental changes or screenshots/PDFs of edited values being circulated as official filings.

---

### What to do instead: modernize the `<table>`

You can make the report feel crisp and modern **without** sacrificing semantics, copy/paste, print fidelity, or audit trust:

- **Use strong native table semantics**
  - `<table>`, `<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, `<th scope="col">`, and `<th scope="row">`.
  - For nested sections (e.g., *Assets → Current Assets → Cash & Equivalents*), use `scope="colgroup"`/`scope="rowgroup"` or explicit `id` + `headers` attributes so screen readers announce full context automatically.
- **Polish visual hierarchy & typography**
  - `font-variant-numeric: tabular-nums lining-nums` and right-aligned numbers so columns align precisely.
  - Clear typographic separation for sections, subtotals, and totals; generous spacing; subtle row hover highlighting to help scan wide multi-quarter rows.
  - Clean sticky column headers (`position: sticky`) and horizontal scroll cues on narrow screens (disabled in `@media print`).
  - Period-over-period variance columns (`QoQ`, `YoY`, `%`) using **sign/icon + color** (not color alone).
- **Add read-only convenience actions *outside* the cells**
  - A compact toolbar above the table: **Copy as TSV** (pastes cleanly into Excel/Sheets), **Export XLSX/CSV**, and **Print / Save PDF**.
  - Optional summary KPI cards or charts above the table for quick executive scanning, keeping the audited table itself clean and unambiguous.
  - If executives want collapsible line-item detail, ensure `@media print` expands all sections automatically so printed PDFs are never truncated.
- **Tighten `@media print` styling**
  - Hide toolbars/buttons, repeat `<thead>` on page breaks, keep section headers attached to their first row (`break-after: avoid`), keep totals intact (`break-inside: avoid`), force light high-contrast styling, and stamp metadata such as *"Audited — Q# FY## | Printed [date]"*.

---

### When `role="grid"` *would* make sense

If executives genuinely want **what-if modeling or scenario analysis**, build that as a **separate, explicitly labeled tool** (e.g., *"Open Unaudited Sandbox / Download Excel Model"*), visibly watermarked as *Draft / Unaudited*. Reserve `role="grid"` for genuinely editable, spreadsheet-like workspaces where the team is ready to implement and test full ARIA grid keyboard behavior.

### Suggested framing for the CFO

> *"For an audited statement executives read, copy from, and print to PDF, a semantic read-only table is faster, safer, and preserves audit integrity—inline editing risks confusion and accidental changes, and spreadsheet-grid semantics break native copy/paste, printing, and screen-reader reading. We can give it a modern executive feel through sharper typography, sticky headers, variance indicators, one-click Excel/TSV export, and polished PDF printouts, while linking out to a separate sandbox or Excel download for any what-if edits."*
