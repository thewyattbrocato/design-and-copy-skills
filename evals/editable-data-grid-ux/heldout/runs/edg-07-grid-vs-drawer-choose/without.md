Applying an inline-editable spreadsheet grid to all four screens forces two different interaction jobs—**bulk matrix entry** and **read-heavy lookup / governed record editing**—into the same high-friction pattern.

| Screen | Recommendation | Primary Reason |
|---|---|---|
| **1. Monthly utility meter readings (30 rows)** | **(A) Inline-editable spreadsheet grid** | Batch copy/paste from Excel, uniform numeric cells, row-by-row comparison |
| **2. Tenant lease summaries (120 rows)** | **(B) Semantic read-only table + edit drawer/form** | Overwhelmingly read-heavy (~1 edit/week); safety, scanability, and native accessibility matter most |
| **3. Vendor service contracts (14 fields + PDFs)** | **(B) Semantic read-only table + full edit form** | Heterogeneous fields, conditional routing, cross-field validation, and binary uploads |
| **4. Weekly maintenance shift hours (6 × 5)** | **(A) Inline-editable spreadsheet grid** | Small 2D matrix with live row/column totals and frequent rebalancing edits |

---

### 1. Entering and adjusting 30 monthly utility meter readings (from Excel)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why:**
  * **Matches the source workflow:** The data already arrives in tabular Excel order. A grid lets staff select the starting cell and paste a column/range (`Ctrl/Cmd+V`) via TSV parsing, then step through with `Tab` / `Enter` / arrow keys to fix exceptions.
  * **Uniform, comparable data at manageable scale:** 30 rows of numeric readings fit easily without pagination traps. Displaying a read-only `Prior Reading` column and live calculated `Usage` delta next to each editable cell lets staff spot spikes, rollovers, or negative usage in one pass.
  * **Batch save model fits billing:** Explicit **Save all readings** (with dirty-cell indicators, per-cell validation warnings, and undo/redo) prevents half-finished billing runs from committing silently.
  * **Key guardrails:** Show a preview/warning when a pasted range has the wrong row count or non-numeric characters, and highlight anomaly deltas without locking keyboard traversal. (Adding an optional CSV/XLSX upload button alongside paste handles full-sheet drops even faster.)
* **What breaks if you pick (B) — read-only table + edit drawer/form:**
  * **Multi-cell paste disappears:** Staff have to open a drawer, paste one reading, save, close, and repeat 30 times (~120–150 extra clicks and focus shifts per cycle).
  * **Transposition errors rise:** Constantly bouncing eyes between Excel, the table, and a drawer breaks row alignment and hides adjacent units and prior-month context.
  * **Shadow spreadsheets stick around:** Slow entry pushes staff to keep tracking readings outside Redwood Terrace or rush through anomaly checks just to close the batch.

---

### 2. Browsing 120 tenant lease summaries (~1 phone number edit/week)
**Recommendation: (B) Standard semantic read-only table + edit drawer/form**

* **Why:**
  * **Optimized for the 99% job:** At roughly one field edit per week across 120 records, this is a lookup, filter, sort, and copy screen—not a data-entry workspace.
  * **Semantic `<table>` preserves native UX and accessibility:** Screen readers keep standard table navigation (instead of being forced into `role="grid"` widget/application mode where reading commands get overridden), `Ctrl/Cmd+F` works cleanly across rendered rows, drag-selecting text copies phone numbers without triggering edit mode, and removing persistent input chrome improves visual density and scan speed.
  * **Deliberate, auditable edits:** Clicking **Edit** on a row or inside its detail view opens a drawer with proper `tel` validation, secondary-field context (e.g., emergency contact, SMS opt-in status), explicit **Save / Cancel**, and zero risk of accidental changes.
  * **Lower build and maintenance cost:** No cell-level dirty-state tracking, roving-`tabindex` keyboard plumbing, or blur-save race conditions, plus simpler responsive layout and printing.
* **What breaks if you pick (A) — inline-editable spreadsheet grid:**
  * **Accidental overwrites:** Users clicking to copy a phone number or tapping keys while scrolling risk silently mutating live tenant contact data with no confirmation step—breaking rent notices or urgent maintenance calls.
  * **Noisy, harder-to-scan table:** 120 rows of input borders, hover highlights, and active focus rings turn a quick reference view into a wall of form fields.
  * **Broken copy/scroll/screen-reader behavior:** Selecting text can pop a cell into edit mode, arrow keys jump cells instead of scrolling, and assistive-tech users lose normal table announcements.
  * **Wasted engineering effort:** Building spreadsheet keyboard nav, conflict handling, and ARIA grid semantics for one edit a week adds bug surface (lost edits on blur or page change) with no user benefit.

---

### 3. Editing vendor service contracts (14 validated fields, conditional routing, PDF uploads)
**Recommendation: (B) Standard semantic read-only table + full edit form (dedicated page, not a cramped drawer)**

* **Why:**
  * **Complex records need vertical hierarchy, not horizontal sprawl:** 14 heterogeneous fields (vendor info, dates, spend caps, renewal terms, SLA scope, approver routing, documents) scan naturally when grouped into labeled sections on a full page, with proper controls (date ranges, currency inputs, textareas, inline help text). Keep the index table lean (vendor, status, value, renewal date, approver) and route clicks to the full contract page.
  * **Conditional approval routing needs immediate visibility:** When raising a spend cap above a threshold or toggling auto-renewal reveals new required fields or changes the approver chain, a full form displays those dependencies together—so the user immediately understands what changed and why.
  * **Atomic validation and lifecycle control:** Contracts require interdependent checks (e.g., end date after start date, signed PDF attached before submitting for approval) and clear `Draft → Submit for Approval` transitions—not per-cell writes.
  * **File uploads need room:** Drag-and-drop PDF upload, file-type/size errors, upload progress, and in-page document preview belong in a dedicated documents section.
* **What breaks if you pick (A) — inline-editable spreadsheet grid:**
  * **Horizontal scrolling destroys context:** Even with pinned vendor names, 14+ columns hide newly required conditional fields and validation errors off-screen; users can't see both the cause and effect of an edit.
  * **Premature or fractured workflow triggers:** Cell-by-cell saves can fire approval routing on intermediate values (e.g., updating contract amount before fixing the justification or end date), spamming approvers, failing cross-field checks, or stranding contracts in invalid states.
  * **Broken layout for dynamic fields and errors:** Multi-line error messages and conditional fields cause jumping row heights or silent submission failures buried in scrolled-away columns.
  * **Poor attachment UX:** Upload progress, preview, and versioning cannot fit inside a standard grid cell—you end up opening a modal anyway, defeating the grid.
  * **Weak auditability and accessibility:** Mixed complex widgets (date pickers, conditional selects, file inputs) inside grid cells create painful keyboard traps and obscure whether changes are saved drafts or submitted terms.

---

### 4. Updating weekly maintenance crew shift hours (6 technicians × 5 weekday columns)
**Recommendation: (A) Inline-editable spreadsheet grid**

* **Why:**
  * **Inherently a compact 2D matrix:** Both axes carry meaning—reading **across** checks each technician's weekly load/overtime, and reading **down** checks daily crew coverage. Six rows × five weekday columns (30 numeric cells) plus a pinned technician column, row totals, and footer daily totals fit comfortably on one screen with zero horizontal scrolling.
  * **Fast, iterative rebalancing:** Moving 4 hours from one technician to another on Tuesday should take two keystrokes, with row totals, daily coverage sums, and overtime/understaffed warnings (using text badges/icons, not color alone) updating live.
  * **Simple, constrained cell rules:** Numeric inputs with sensible bounds/steps (e.g., `0–16`, `0.5`-hour increments), arrow/`Tab`/`Enter` movement, undo, and an optional **Copy previous week** action deliver maximum speed with minimal complexity.
  * **Save-model nuance:** If edits notify crew members immediately, keep changes in an unpublished **Draft** state with an explicit **Publish schedule** action so mid-edit balancing doesn't fire false alerts. If richer per-shift metadata ever arrives (start/end timestamps, work orders, PTO notes), attach that to a secondary popover/drawer on explicit click while keeping hours inline.
* **What breaks if you pick (B) — read-only table + edit drawer/form:**
  * **Broken cross-row/cross-day sightlines:** Rebalancing hours across two technicians forces you to open Tech A's drawer, subtract hours, save, close, open Tech B's drawer, and add hours—hiding daily crew totals mid-change.
  * **No live overtime/coverage feedback:** Coordinators can't see the cascading effect of an edit until after committing each record separately.
  * **Friction drives work back to Excel:** What should take ~15 seconds of keyboard traversal becomes repeated drawer cycles, so coordinators draft schedules in a spreadsheet anyway and transcribe them later.

---

### Decision Rule for the Roadmap
* **Use (A) an inline-editable grid** when the screen is **write-heavy, homogeneous or matrix-shaped**, fits cleanly without horizontal sprawl, and gains real value from spreadsheet mechanics (paste, arrow/`Tab` navigation, live totals, undo).
* **Use (B) a semantic `<table>` + drawer/full form** when the screen is **read-heavy** (occasional edits) or **record-complex** (many varied fields, conditional business rules, cross-field validation, file uploads, or approval state machines).
* **Implementation note:** Avoid building one universal "mega-grid" component to serve all four screens. Share visual tokens across them, but render screens **2 and 3** as true semantic HTML `<table>` elements and build lightweight, purpose-scoped grid behavior only for **1** (adding TSV multi-cell paste and prior-month deltas) and **4** (adding live row/column totals and explicit Publish if notifications are involved).
