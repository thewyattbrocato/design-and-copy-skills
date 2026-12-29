### 1. Quarterly sales commission adjustment matrix → **Inline-editable grid**

- **Why:** This is high-frequency, repetitive batch editing across a homogeneous numeric matrix (45 reps × 6 bonus/clawback columns = 270 cells). Analysts modify 20+ cells in one sitting, scan adjacent values while editing, and copy/paste ranges from spreadsheets. A table with a drawer would force 20+ repetitive open–edit–save cycles and break side-by-side comparison and rectangular paste; a standalone form handles only one rep at a time.
- **Key UX guardrails:**
  - Layer `role="grid"` over semantic `<table>` markup with a single roving `tabindex="0"` stop—never render 270 permanent live `<input>` elements in the `Tab` order.
  - Keep navigation mode and edit mode strictly separate (no dual focus between cell and editor), with `Enter`/`F2`/type-to-edit entry and a race-free `Escape` that reverts uncommitted input and returns focus to the cell.
  - Use light visible cell borders, freeze the column header row and leading rep-identifier column, and right-align numeric values in `tabular-nums` (stating the currency/unit once in the headers or caption).
  - Mark any calculated or locked cells (e.g., totals or derived payouts, if present) `aria-readonly="true"` with non-color lock markers and shield them from editing and paste overwrites.
  - Copy raw unformatted numeric values as TSV (and optional HTML) for clean spreadsheet round-tripping; bound multi-cell pastes to grid limits, validate per cell with non-color error cues, summarize applied/skipped-locked/truncated counts and error coordinates, and make each paste one atomic Undo/Redo step (with polite live-region announcements for mode changes, cancellations, copies, and paste summaries).

---

### 2. Customer support queue → **Standard read-only table with a detail/edit drawer**

- **Why:** The primary task is scanning, sorting, and comparing 100 tickets (ID, subject, priority, assignee, SLA timer), with occasional single-ticket reassignment and deeper read/reply work on full email threads. The drawer preserves queue visibility while giving threads and replies adequate room.
- **Why not the alternatives:**
  - *Not an inline-editable grid:* Stamping `role="grid"` on a mostly read-only table pulls screen readers out of normal table-browsing shortcuts into widget interaction mode, hinders plain text selection (such as copying a ticket ID or subject), wastes visual weight on full cell borders, and adds an unnecessary cell focus stop. (Roving `tabindex` solves multi-input tab traps—it isn't itself a keyboard trap—but a read-only table needs no widget cell stop at all.)
  - *Not a standalone multi-field form:* Navigating away to a full-page form breaks triage context across the 100-ticket list.
- **Key UX guardrails:**
  - Use a plain semantic `<table>` with a visible `<caption>` (title and queue context, rather than `aria-label` alone).
  - Handle the occasional single-ticket reassignment inside the detail drawer (or via a lightweight per-row action), leaving table rows clean for scanning and clicking into a ticket's thread.

---

### 3. New vendor tax & banking onboarding → **Standalone multi-field form**

- **Why:** This is one-off, single-record data entry for one vendor at a time across 24 heterogeneous fields—legal entity details, W-9 PDF upload, routing/account numbers, and compliance attestations. Mixed input types, file upload, sensitive banking fields, and attestations need clear section grouping, vertical breathing room, focused validation, and an explicit review/submit flow.
- **Why not the alternatives:**
  - *Not an inline-editable grid:* Spreadsheet cells are ill-suited to PDF uploads, multi-part legal attestations, conditional fields, and single-record entry; 24 varied fields across columns would degrade legibility and error recovery.
  - *Not a read-only table with a drawer:* There is no multi-row comparison/triage task driving a table on this screen, and a drawer is too cramped for 24 complex fields, document upload, and compliance review.
- **Key UX guardrails:**
  - Group the 24 fields into logical sections (legal entity, W-9/tax upload, banking details, compliance attestations) with explicit per-field validation, accessible labels/error messaging, and a clear confirmation step before final submission.
