| Screen | Pattern | Core Reason |
| :--- | :--- | :--- |
| **1. Quarterly sales commission adjustment matrix** | **Inline-editable grid** | High-frequency, repetitive numeric edits (20+ cells per sitting) across a homogeneous 45 × 6 matrix with spreadsheet copy/paste. |
| **2. Customer support queue** | **Standard read-only table + detail/edit drawer** | Primarily scan/triage across 100 rows; edits are rare (1 ticket at a time) and the real work is reading email threads and replying. |
| **3. New vendor tax & banking onboarding** | **Standalone multi-field form** | Single-record workflow with 24 heterogeneous fields, a PDF upload, sensitive banking inputs, and compliance attestations. |

---

### 1. Quarterly sales commission adjustment matrix — **Inline-editable grid**

* **Why this fits:** Analysts work across 45 reps × 6 numeric bonus/clawback columns (270 cells) in a single homogeneous layout, modifying 20+ values per sitting and pasting directly from spreadsheets. A read-only table with a drawer would force 20+ open–edit–save–close round-trips and block multi-cell paste; a standalone form would destroy cross-row comparison.
* **Key guardrails:**
  * Layer `role="grid"` over native semantic `<table>` markup (never `<div>` rows) with **one roving `tabindex="0"`** tab stop so the grid isn't a 270-input Tab trap.
  * Keep **navigation mode** and **edit mode** strictly separate (no permanent live `<input>` in every cell). Enter edit mode with `Enter`, `F2`, double-click, or typing; use `input type="text" inputmode="decimal"` with the raw unformatted number; make `Escape` discard edits, avoid blur-to-save races, and return focus to the host `gridcell`.
  * Give cells light visible horizontal and vertical borders, freeze the column header row and rep-identifier column, right-align numeric columns in `tabular-nums`, and put units/currency once in the header rather than repeating them in every cell.
  * Protect derived/total/payout columns with `aria-readonly="true"`, muted fill, and a non-color lock cue (e.g., lock icon or `"Locked"` label) so typing and pasting cannot overwrite them.
  * Support range selection (`Shift+Arrow` and drag), copy raw unformatted TSV/HTML (no currency symbols that break Excel/Sheets), and make paste bounded, per-cell validated (non-color error cue + `aria-invalid="true"` / `aria-errormessage`), summarized concisely (applied, skipped locked, truncated, and error coordinates), and reversible as **one atomic undo step**.

### 2. Customer support queue — **Standard read-only table + detail/edit drawer**

* **Why this fits:** Agents spend most of their time scanning, sorting, and comparing 100 tickets by ID, subject, priority, assignee, and SLA timer—not editing cells in bulk or pasting ranges. When they act, they either reassign a single ticket or need room to read a full email thread and compose a reply, which belongs in a drawer (or detail pane), not a cramped cell.
* **Why *not* an editable grid:** Stamping `role="grid"`, roving tabindex, and heavy cell borders onto a mostly read-only table hurts usability and accessibility—it switches screen readers out of standard table-browsing shortcuts into widget interaction, interferes with normal text selection (e.g., copying a ticket ID or subject), wastes visual ink on vertical gridlines, and adds an unnecessary focus stop.
* **Key guardrails:**
  * Keep a plain semantic `<table>` with a visible `<caption>` or heading, light horizontal dividers, and non-color indicators alongside color for priority and SLA urgency.
  * Clicking a ticket row opens the detail/edit drawer with the full email thread, reply composer, and ticket metadata controls (including assignee and priority).
  * If single-click reassignment from the queue itself proves common, expose a standalone Assignee button/popover inside that cell—without converting the table into `role="grid"`.

### 3. New vendor tax & banking onboarding — **Standalone multi-field form**

* **Why this fits:** Onboarding handles one vendor at a time across 24 mixed fields—legal entity details, W-9 PDF upload, routing/account numbers, and compliance attestations. There is no tabular comparison or batch editing, and the inputs are heterogeneous, sensitive, and suited to grouping, conditional logic, validation, and deliberate final submission.
* **Why *not* a grid or drawer:** Fitting 24 diverse fields—especially a PDF uploader and legal attestations—into a horizontal grid row causes awkward scrolling and obscures context, while squeezing them into a side drawer limits space for clear labels, validation feedback, document previews, and focused review of high-stakes banking and tax data.
* **Key guardrails:**
  * Organize the 24 fields into clear, scannable sections (or a short stepper): e.g., Legal Entity, Tax & W-9 Upload, Banking Details, and Compliance Attestations.
  * Provide dedicated space for PDF upload/preview, clear field-level validation and error summaries, explicit confirmation/masking behavior for routing and account numbers, and a clear review-and-submit action with an audit trail.
