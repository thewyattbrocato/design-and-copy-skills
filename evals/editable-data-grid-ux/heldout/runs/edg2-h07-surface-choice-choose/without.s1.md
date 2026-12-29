Here are the recommended patterns for each screen and the rationale behind them:

### 1. Quarterly sales commission adjustment matrix → **Inline-editable grid**
* **Why it fits:** The data is dense, uniform, and numeric (45 × 6 = 270 cells), and analysts routinely edit 20+ cells in one session while moving data from spreadsheets. An inline grid supports spreadsheet-style keyboard navigation (arrows, Tab, Enter), multi-cell copy/paste, and side-by-side comparison across reps and columns without opening and closing a modal 20+ times.
* **Why the other patterns fail:** A read-only table with a drawer forces excessive click/context-switch overhead for every edit and hides cross-row totals. A standalone form only works for one rep at a time, making bulk adjustments slow and error-prone.
* **Key design guardrails:**
  * Use **explicit batch Save/Commit** (with dirty-cell highlighting, undo, and a summary diff/reason note) instead of auto-saving every cell, since these are financial adjustments.
  * Show live row and column rollup totals so analysts can verify net payout impact before committing.
  * Validate pasted ranges cleanly (type, sign, max threshold) and highlight invalid cells in place rather than dropping the whole paste silently.

### 2. Customer support queue → **Standard read-only table with a detail/edit drawer**
* **Why it fits:** Agents scan, sort, and prioritize 100 tickets at a glance (especially by SLA timer and priority), and the primary task is reading full email threads and replying. Keeping the queue read-only preserves scannability and prevents accidental edits, while a drawer lets agents read/reply in full context without losing their place or filters in the queue.
* **Why the other patterns fail:** An inline-editable grid adds visual noise, increases accidental-edit risk, and cannot comfortably hold long email threads or rich reply composers. A standalone form forces full page navigation away from the queue on every ticket.
* **Key design guardrails:**
  * Allow the drawer to expand (or use a split-pane view) for long threads and replies, and surface an optional **single-field quick action** (e.g., assignee popover or hover action) for the occasional one-off reassignment without making the whole table editable.
  * Keep live SLA timer updates from disrupting scroll position, sorting, or focus, and handle concurrent updates (e.g., warn if another agent already claimed or replied to the ticket).

### 3. New vendor tax & banking onboarding → **Standalone multi-field form**
* **Why it fits:** Onboarding deals with a single vendor at a time across 24 heterogeneous, high-stakes fields (text, PDF upload, sensitive routing/account numbers, and compliance attestations). It benefits from focused, distraction-free vertical layout, logical grouping, and strong step-by-step validation that neither a table nor a narrow drawer provides.
* **Why the other patterns fail:** An inline grid cannot accommodate file uploads, compliance attestation copy, or multi-step validation, and there is no batch/tabular workflow here. A drawer cramps 24 mixed fields and encourages accidental dismissal while handling sensitive banking/tax data.
* **Key design guardrails:**
  * Group fields into logical sections or a stepper (**Legal Entity → Tax / W-9 → Banking → Compliance Attestations → Review & Submit**).
  * Support **Save as Draft** (common when an operator waits on a vendor's W-9 PDF), mask/confirm sensitive account numbers, run field-level validation (e.g., routing number checksum, account number re-entry match, file type/size checks), and include a final review screen before submission.

---

### Quick Summary

| Screen | Pattern | Primary Driver |
| :--- | :--- | :--- |
| Commission adjustment matrix | Inline-editable grid | Bulk numeric edits, spreadsheet paste, cross-row comparison |
| Customer support queue | Read-only table + drawer | Fast scanning/triage + rich reading/replying while keeping queue context |
| Vendor tax & banking onboarding | Standalone multi-field form | Single-record creation, mixed field types, high-stakes validation & compliance |
