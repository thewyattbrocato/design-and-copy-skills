| Screen | Recommended Pattern | Core Reason |
| :--- | :--- | :--- |
| **1. Quarterly sales commission adjustment matrix** | **Inline-editable grid** | High-volume edits (20+ numeric cells per sitting) plus spreadsheet copy/paste across a uniform 45 × 6 matrix. |
| **2. Customer support queue** | **Standard read-only table + detail/edit drawer** | Primarily scanning and triage across 100 tickets, with rare single-field edits and long-form email threads/replies. |
| **3. New vendor tax & banking onboarding** | **Standalone multi-field form** | Single-record creation with 24 heterogeneous fields, file upload, sensitive banking data, and compliance attestations. |

---

### 1. Quarterly sales commission adjustment matrix → **Inline-editable grid**

**Why:**
- Finance analysts edit 20+ numeric bonus/clawback cells in one sitting across a uniform 45-rep × 6-column matrix and copy/paste directly from spreadsheets.
- A grid lets them paste batches, traverse cells with the keyboard, and compare adjacent reps/columns while adjusting values—workflows that a drawer or separate form would break into 20+ open-edit-save-close cycles.

**Key UX safeguards:**
- **Semantics & focus:** Layer `role="grid"`, `role="row"`, and `role="gridcell"` over native `<table>` markup with **one** roving `tabindex="0"` tab stop (`tabindex="-1"` on all other cells). Do not mount permanent live `<input>` elements inside all 270 cells, which creates input soup and Tab traps.
- **Navigation vs. edit mode:** Keep outer cell focus and inner editor focus mutually exclusive. Enter edit mode on `Enter`, `F2`, double-click, or printable keystrokes using `<input type="text" inputmode="decimal">` (raw unformatted value, avoiding scroll-wheel drift and spin buttons). `Escape` discards changes, guards against blur-on-unmount saves, and returns focus to the host `gridcell`.
- **Layout & orientation:** Show light horizontal and vertical cell borders so cells read as editable targets. Right-align numeric columns in `tabular-nums`, put currency/units once in column headers (or caption), freeze the header row and the leading rep-identifier column (opaque backgrounds, `border-collapse: separate; border-spacing: 0`), and include a compact formula/detail bar above the grid plus a restrained bottom status bar (selection stats, Undo/Redo, save state).
- **Protected cells:** If any derived totals or locked rows/columns are included, mark them `aria-readonly="true"` with muted fill **plus** a non-color lock marker (e.g., padlock icon or `"Locked"` label), and exclude them from edit triggers and paste overwrites.
- **Copy, paste & undo:** Copy emits raw unformatted TSV (no currency symbols or suffixes) so values paste cleanly back into spreadsheets. Paste maps rightward/downward within grid bounds, skips locked cells, validates every cell (`aria-invalid="true"` + `aria-errormessage` + non-color border/icon cue), reports a concise batch summary (applied, skipped locked, truncated if clipped, and exact error coordinates), and reverts as **one atomic undo step**—with polite live-region announcements for mode entry, cancellation, copy dimensions, and paste summaries.

---

### 2. Customer support queue → **Standard read-only table + detail/edit drawer**

**Why:**
- Agents spend most of their time scanning, sorting, and triaging 100 tickets (ID, subject, priority, assignee, SLA timer), only occasionally reassigning 1 ticket.
- The main action is reading full email threads and writing replies—multi-line conversational content that belongs in a spacious drawer (or split detail pane), not squeezed into table cells.
- A standalone form would lose queue visibility while switching between tickets.

**Why not an inline-editable grid:**
- Adding `role="grid"` shifts screen readers out of normal table-browsing shortcuts into widget interaction mode, complicates plain text selection (e.g., copying a ticket ID or subject), and adds visual clutter from vertical cell gridlines.
- Roving tabindex is not a keyboard trap (it solves multi-input tab traps), but a read-only queue has no need for an extra cell-level widget focus stop at all.

**Key UX safeguards:**
- Use a plain semantic `<table>` with a visible `<caption>` stating the queue title/scope, clean horizontal dividers, proper column headers, and non-color status cues alongside color tints for priority and SLA urgency.
- Open the detail/edit drawer when selecting a ticket to show the full email thread, reply composer, and reassignment controls. If quick triage reassignment occasionally needs to happen without opening the thread, provide a focused per-row action button/popover rather than turning the whole table into an editable grid.

---

### 3. New vendor tax & banking onboarding → **Standalone multi-field form**

**Why:**
- Onboarding happens for **one vendor at a time**, with 24 diverse fields spanning legal entity details, a W-9 PDF upload, routing/account numbers, and compliance attestations.
- None of those require row-by-column scanning, multi-cell selection, or spreadsheet paste. A standalone page gives full width and vertical reading order for clear sectioning, helper copy, conditional fields, document upload status, sensitive banking input handling, and explicit legal attestation before submission.
- A grid cannot represent mixed field types, file uploads, or attestation flows cleanly; a table + drawer assumes an existing record list and cramps a heavy 24-field workflow.

**Key UX safeguards:**
- Group the 24 fields into logical sections (e.g., Legal Entity & Tax, W-9 Upload, Banking Details, Compliance Attestations) with standard `<label>`/`id` bindings and natural `Tab` order.
- Provide clear field-level validation with non-color error markers, an accessible error summary on submit, unambiguous upload/error feedback for the W-9 PDF, and distinct draft/save versus final attestation/submit actions.
