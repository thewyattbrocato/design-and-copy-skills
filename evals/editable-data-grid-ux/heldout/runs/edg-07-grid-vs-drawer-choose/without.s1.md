Do not standardize all four screens on an inline-editable grid. An inline-editable spreadsheet grid earns its engineering, UX, and accessibility cost only when users perform **frequent, homogeneous, multi-cell edits** where seeing adjacent cells simultaneously is part of the job. Across Redwood Terrace’s four screens, the right split is **two (A)s and two (B)s**.

| # | Screen | Recommendation | Dominant Job |
|---|---|---|---|
| 1 | 30 monthly utility meter readings | **(A) Inline-editable spreadsheet grid** | Batch entry, Excel paste, cross-row sanity checking |
| 2 | 120 tenant lease summaries | **(B) Semantic read-only table + edit drawer** | Read-heavy lookup, rare single-field update |
| 3 | Vendor service contracts (14 fields + routing + PDFs) | **(B) Semantic read-only table + full-page form** | Complex entity editing, atomic validation, workflow & files |
| 4 | Maintenance crew shifts (6 techs × 5 days) | **(A) Inline-editable spreadsheet grid** | Small 2D matrix balancing across rows and columns |

---

### 1. Monthly Utility Meter Readings (30 rows, copied from Excel)
**Recommend: (A) Inline-editable spreadsheet grid**

* **Why:** The workflow is batch entry of homogeneous, flat numeric records whose source is already a spreadsheet. Users need multi-cell TSV clipboard paste, fast keyboard traversal (`Tab`, `Enter`, Arrow keys), and side-by-side comparison across rows and against prior-month readings to spot outliers (e.g., negative usage or spikes). At 30 rows, rendering and managing grid state stays lightweight.
* **Key guardrails:** Keep reference and calculated columns (unit #, meter ID, prior reading, computed usage) strictly read-only and visually distinct. Parse pasted ranges with a preview/validation step (non-numeric values, row-count mismatch, negative deltas), and use an explicit **Save / Discard** batch commit (with undo) rather than silent cell-by-cell writes.
* **What breaks with (B):**
  * **Broken paste workflow:** Staff have to manually retype or copy-paste values one drawer at a time across 30 open → edit → save → close cycles.
  * **Lost anomaly detection:** Isolating one meter in a drawer hides neighboring units and previous trends, making off-by-one paste shifts and transposed units much harder to catch.
  * **Shadow spreadsheets:** Staff will keep working in Excel and treat the app as a slow transcription step, bypassing your inline validation checks.

---

### 2. Tenant Lease Summaries (120 rows, ~1 phone update/week)
**Recommend: (B) Standard semantic read-only table + edit drawer**

* **Why:** This screen is overwhelmingly read-heavy — dozens or hundreds of lookups per edit. A semantic HTML `<table>` preserves fast scanning, sorting/filtering, native text selection (highlighting a phone number or lease ID to copy without triggering edit mode), browser `Cmd/Ctrl+F`, clean responsive layouts on tablets/phones, and predictable screen-reader navigation. Routing the rare phone-number update to a lightweight drawer keeps edits intentional, properly formatted/validated, and cleanly attributed in an audit log.
* **What breaks with (A):**
  * **Accidental edits during lookup:** Clicking or dragging to copy a tenant’s phone number or unit info risks opening an editor and mutating live contact records — especially risky if paired with autosave.
  * **Hostile accessibility & broken browser defaults:** Editable grids use `role="grid"` and hijack Arrow keys, `Enter`, `Space`, and `Tab`, pulling screen readers out of normal table browse mode and degrading native text selection and `Cmd+F`.
  * **Visual clutter and unnecessary complexity:** Input borders, focus states, and dirty-cell tracking across 120 rows hurt scannability while paying the full maintenance cost of a spreadsheet engine (keyboard map, focus restoration on sort/filter, undo, concurrency handling) for ~52 edits a year.
  * **Poor narrow-screen UX:** Spreadsheet grids break down quickly when staff check tenant records on a phone or tablet during property walks.

---

### 3. Vendor Service Contracts (14 validated fields, conditional approval routing, PDF uploads)
**Recommend: (B) Standard semantic read-only table + dedicated full-page form** *(use the read-only table for browsing/status; prefer a full-page form over a narrow drawer for 14 fields + routing + attachments)*

* **Why:** A contract is a high-stakes, structured business document — not a flat cell matrix. Fourteen fields with cross-field validation (e.g., term dates, spend thresholds, insurance expiry), conditional fields/approvers driven by contract type or amount, and PDF uploads (with preview, replace, and version/error states) need generous layout, persistent labels, helper text, and grouped sections. A full-page form supports atomic validation and a clear **Draft → Submit for Approval** lifecycle so the user can inspect the resulting approval chain before committing.
* **What breaks with (A):**
  * **Extreme horizontal sprawl & lost row context:** 14+ columns force endless horizontal scrolling; editing column 12 separates the field from which vendor contract you’re editing, and long text/notes truncate into cramped cells or hover tooltips.
  * **Premature or broken conditional routing:** Cell-by-cell inline saves evaluate rules on half-edited contracts — changing a dollar amount before updating the category or scope can fire spurious notifications or trigger the wrong approver chain. Conditional fields have nowhere clean to appear or collapse inside fixed columns.
  * **Broken file-upload UX:** PDFs need drag-and-drop/picker UI, upload progress, preview, deletion, and validation errors. Cramming those into table cells forces nested popovers/modals inside grid cells, creating fragile focus traps and bad keyboard ergonomics.
  * **High-stakes error exposure:** A single mistyped digit in a contract value cell can bypass or trigger approval thresholds without an explicit review-and-submit checkpoint, and nested interactive controls inside `role="grid"` fail accessibility expectations badly.

---

### 4. Weekly Maintenance Crew Shift Hours (6 technicians × 5 weekdays)
**Recommend: (A) Inline-editable spreadsheet grid**

* **Why:** A 6×5 schedule is a textbook bounded 2D matrix (30 cells) where the grid *is* the user’s mental model. Schedulers need to compare and adjust across **both axes at once** — each technician’s weekly total (spotting overtime or under-allocation) and each day’s crew total (spotting coverage gaps). Frequent micro-edits (shifting 2 hours from Tuesday to Thursday, copying last week’s pattern, tabbing straight across a row) are dramatically faster in a grid with live-recalculating row and column totals. At 30 cells, there is no horizontal scrolling or virtualization overhead.
* **Key guardrails:** Make row/column totals read-only and live-updating, enforce clear numeric bounds/increments (distinguishing blank/unscheduled vs. `0` off-day), flag overtime and under-coverage visually, and offer a **Copy previous week** action plus explicit **Save / Publish** (or undo) if edits notify techs or feed payroll. *(Boundary rule: if shifts ever grow rich metadata like split shifts, start/end times, job sites, or PTO approvals, keep the grid for quick hours and open a cell popover/drawer only for those details.)*
* **What breaks with (B):**
  * **Lost cross-axis rebalancing:** Editing a single technician or single day inside a drawer hides either daily crew coverage or that technician’s weekly load, forcing repetitive mental math to avoid overtime or gaps.
  * **High friction for small adjustments:** Moving hours between three techs across two days turns a 10-second keyboard pass into repeated open → edit → save → close cycles.
  * **No live "what-if" totals:** Managers can’t preview how shifting hours impacts both row and column sums before committing.
  * **Reversion to offline tools:** Small maintenance teams will draft the schedule in Excel or on paper just to see the 6×5 picture, then double-enter the final result.

---

### Reusable Rule for the PM
Default to **(B) semantic read-only table + drawer/full form**, and upgrade to **(A) inline-editable spreadsheet grid** only when **all four** hold:
1. High edit frequency or batch/matrix entry (not occasional single-field tweaks).
2. Flat, homogeneous, compact cell values (numbers, short codes — not multi-section forms or file uploads).
3. Cross-row or cross-column visibility is required while editing (totals, paste alignment, anomaly spotting).
4. Partial/individual edits won’t trigger risky workflow side effects (or you gate them behind an explicit batch save).
