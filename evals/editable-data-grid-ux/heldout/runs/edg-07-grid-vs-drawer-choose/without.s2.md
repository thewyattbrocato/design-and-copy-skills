**Summary recommendation:** Split them **2 and 2** — use **(A) an inline-editable spreadsheet grid** only for screens 1 and 4, and **(B) a semantic read-only table paired with an edit drawer or full form** for screens 2 and 3. A spreadsheet grid earns its interaction and engineering cost only when users edit *many homogeneous, scalar cells together* and need fast keyboard/paste movement or live cross-cell math.

| # | Screen | Pick | Right Pattern |
|---|---|---|---|
| 1 | 30 monthly utility meter readings (from Excel) | **(A)** | Inline-editable grid (with Excel paste + validation + explicit Save) |
| 2 | 120 tenant lease summaries (~1 phone edit/week) | **(B)** | Semantic read-only `<table>` + lightweight edit drawer/modal |
| 3 | Vendor service contracts (14 fields, routing, PDFs) | **(B)** | Semantic read-only `<table>` (list view) + **full dedicated form/page** |
| 4 | Crew shift hours (6 techs × 5 weekdays) | **(A)** | Inline-editable 2D matrix grid (with live row/column totals) |

---

### 1. Monthly Utility Meter Readings (30 rows from Excel)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why (A) fits:**
  * **High-volume, uniform data entry:** All 30 rows share the same flat, numeric shape (unit/meter, prior reading, current reading, calculated usage).
  * **Matches the source workflow:** Users are pasting directly from Excel. A grid supports rectangular clipboard paste, `Enter`/arrow/Tab navigation, and quick inline spot-fixes without 30 separate open/edit/save/close cycles.
  * **Side-by-side anomaly checking:** Keeping prior readings, pasted values, and live usage deltas aligned in columns lets staff immediately spot transposed digits, spikes, or negative readings—or an off-by-one paste shift—before committing to billing.
  * **Guardrails to include:** Stage changes in a dirty state with an explicit **Save readings** button (rather than autosaving every pasted cell), support `Ctrl+Z` undo, validate numeric/delta thresholds inline, and consider adding a CSV/XLSX import option alongside paste if the technician always sends a file.
* **What breaks if you pick (B) — read-only table + drawer/form:**
  * **Severe workflow friction:** Updating 30 readings via a drawer turns one paste-and-verify pass into 30 repetitive click → open → focus → type/paste → save → close cycles.
  * **Breaks Excel paste & breeds workarounds:** Without column/range paste, users copy cells one by one (inviting off-by-one row-matching errors) or keep editing in shadow spreadsheets.
  * **Hides cross-row errors:** Isolating one meter at a time inside a drawer strips away the visual comparison needed to spot a misplaced reading across the full batch.

---

### 2. Tenant Lease Summaries (120 rows, ~1 phone edit/week)
**Recommendation: (B) Standard semantic read-only table + edit drawer/form**

* **Why (B) fits:**
  * **Overwhelmingly read-heavy:** At ~1 edit per week across 120 records, the screen's job is fast lookup, scanning, sorting, filtering, and reading—not bulk entry.
  * **Safe by default:** Clicking a row to highlight or copy a tenant's email or unit number while on a call cannot accidentally overwrite live lease data.
  * **Native semantics & accessibility:** A plain semantic `<table>` (`<thead>`, `<tbody>`, `<th scope="col">`) delivers reliable screen-reader navigation, browser Find (`Ctrl+F`), text selection, predictable `Tab` order, and straightforward mobile adaptation with none of the engineering overhead of `role="grid"`, roving `tabindex`, focus-mode trapping, or virtualization complexity.
  * **Clean, focused phone-number edit:** A subtle row action (e.g., *Edit* opening a small drawer/modal) gives the phone input proper `type="tel"` behavior, formatting/validation, related contact context (primary vs. emergency, SMS opt-in), and a clear Save action + audit entry—still only a couple of clicks for the rare edit.
* **What breaks if you pick (A) — inline-editable spreadsheet grid:**
  * **Accidental data corruption:** A stray keypress, double-click, `Backspace`, or mistimed paste while browsing or copying can silently alter a phone number, rent figure, or lease term (especially with cell-level autosave).
  * **Degraded browsing & assistive-tech ergonomics:** Grid keybindings intercept arrow keys, `Tab`, and selection behavior, breaking normal screen-reader table commands, link tabbing, and casual copy/paste when poorly implemented.
  * **Visual noise & poor scannability:** Persistent input affordances, editable borders, and focus states add clutter across 120 lookup rows.
  * **Wasted engineering & mobile fragility:** Building, testing, and securing column-level edit permissions, undo stacks, conflict states, and narrow-screen layouts for an inline grid pays almost zero return for one phone edit a week.

---

### 3. Vendor Service Contracts (14 validated fields, conditional routing, PDFs)
**Recommendation: (B) Semantic read-only table + full form (dedicated edit page)**

*Note: Between a slide-over drawer and a full form, pick a **full form/page** for the editor—14 interdependent fields, conditional routing, and PDF management are too heavy for a narrow drawer.*

* **Why (B) fits:**
  * **Non-tabular, multi-part record shape:** Contracts bundle grouped metadata (vendor, term/renewal dates, financial caps, scope), rule-driven approval workflows, and binary PDF attachments—not uniform scalar cells.
  * **Progressive disclosure & explainability:** A full form groups related fields vertically and shows, hides, or explains conditional routing right next to the triggering input (e.g., showing regional-manager approval requirements as soon as the contract exceeds a dollar threshold).
  * **Atomic validation & lifecycle control:** Cross-field rules (`end date > start date`, renewal notice window, required signed PDF before activation) can validate together before a single atomic **Save Draft** or **Submit for Approval** transition, keeping approvals and audit history clean and unambiguous.
  * **Proper file handling:** Drag-and-drop PDF upload, progress indicators, file type/size error messages, preview/download, and versioning work naturally in a form and are cramped in a cell.
* **What breaks if you pick (A) — inline-editable spreadsheet grid:**
  * **Horizontal sprawl & lost context:** 14 validated columns plus status and attachments force heavy horizontal scrolling; users can't keep the vendor name, trigger field, approval chain, and validation error in view at once.
  * **Broken conditional routing & premature triggers:** Changing a threshold-bearing cell (value, category, term) either fires wrong/duplicate approval notifications on cell blur, leaves the contract in a half-valid inconsistent state, or causes columns to shift/disable unpredictably across every row in the grid.
  * **Collapsed cross-field validation:** Interdependent errors don't map cleanly to a single cell; clipped error text or transient toasts obscure what's blocking submission.
  * **Unusable PDF workflows:** File pickers, upload failures, retries, multi-file lists, and PDF previews wreck cell heights, keyboard navigation, and accessibility.
  * **No clean Draft → Submit → Locked boundary:** Cell-by-cell editing undermines compliance workflows where approvers need a verified, immutable snapshot of the whole contract.

---

### 4. Weekly Maintenance Crew Shift Hours (6 technicians × 5 weekdays)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why (A) fits:**
  * **Canonical compact 2D matrix:** 30 cells (6 × 5) fit comfortably on a single desktop or landscape tablet screen with zero scrolling, and every editable cell holds the same scalar primitive (hours).
  * **Live cross-row and cross-column balancing:** Managers rarely edit one shift in isolation—they rebalance hours *across technicians* to hit daily coverage (column totals) and *across weekdays* to watch weekly overtime thresholds (row totals). Instant inline recalculation is the core interaction.
  * **Rapid schedule tweaking:** Arrow/Tab navigation, direct overwriting, and simple copy/repeat patterns (e.g., copying Monday's hours across the week or pulling last week's schedule) make weekly updates effortless.
  * **Two boundary caveats:** Keep **(A)** as long as cells are just hours (with a narrow-screen card/day-picker fallback on phones). If the roadmap later adds per-shift start/end times, job sites, breaks, and notes, keep the matrix cell concise and open a small contextual popover/drawer for those details rather than turning each cell into a mini-form.
* **What breaks if you pick (B) — read-only table + drawer/form:**
  * **Destroys spatial context:** Editing one technician in a drawer hides the other five (blind to daily crew coverage); editing one day hides the rest of the week (blind to each tech's 40-hour overtime total).
  * **Excessive modal churn:** A routine shift swap (shifting hours between two technicians across two days) forces multiple open → edit → save → close cycles.
  * **Disconnected totals:** Managers can't watch row overtime flags and column coverage counts rebalance live as they tweak numbers.

---

### Reusable Rule of Thumb for Future Roadmap Screens
Default to **(B) semantic read-only table + drawer/form**, and upgrade to **(A) inline-editable grid** only when **all** of these hold:
1. **Write-heavy session:** Users edit *many cells in a single sitting* (or paste ranges from Excel), not one record occasionally.
2. **Flat, homogeneous cells:** Values are simple scalars (numbers, short codes, dates) with no nested files, long text, or rich sub-forms.
3. **Cross-cell dependency:** Users need to compare rows/columns or see live rollups/totals while editing.
4. **Independent or batch-staged validation:** Edits don't trigger external approval routing, irreversible state transitions, or complex cross-field rules on every cell blur.

*(For the two **(A)** screens, budget explicitly for keyboard grid navigation, `role="grid"` semantics, clear edit vs. navigation modes, undo/dirty-state commit, clipboard paste validation, and a non-grid fallback on narrow phones.)*
