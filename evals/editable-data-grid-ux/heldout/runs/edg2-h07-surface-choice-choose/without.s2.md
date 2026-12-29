Each screen maps cleanly to a different pattern—here is the recommendation and rationale for each:

| Screen | Pattern | Primary Driver |
| :--- | :--- | :--- |
| **1. Commission adjustment matrix** | **Inline-editable grid** | High-density batch numeric entry and spreadsheet copy/paste |
| **2. Customer support queue** | **Read-only table + detail/edit drawer** | Fast triage, rich thread reading, and keeping queue context |
| **3. Vendor tax & banking onboarding** | **Standalone multi-field form** | Single-record, high-stakes entry with mixed input types |

---

### 1. Quarterly sales commission adjustment matrix → **Inline-editable grid**
* **Why:** Analysts are updating 20+ cells per session across a compact, uniform matrix (45 × 6 numeric values). A drawer or form would force dozens of open/save/close cycles and hide cross-rep context. An editable grid supports keyboard navigation (Tab/Enter/arrows), range copy/paste from Excel or Sheets, and live row/column totals so analysts can reconcile numbers as they work.
* **Key guardrails:** Stage changes with dirty-cell highlighting and an explicit batch **Save / Submit** (rather than auto-saving every keystroke on financial data), plus undo/redo, numeric bounds validation, and an audit log / optional adjustment reason.

### 2. Customer support queue → **Standard read-only table with a detail/edit drawer**
* **Why:** Agents spend most of their time scanning the queue (ID, priority, SLA timer), opening a ticket to read a full email thread, and replying. Those unstructured threads and replies need vertical/horizontal reading space that does not fit in a grid cell. A read-only table stays visually crisp and prevents accidental edits during triage, while a slide-over drawer preserves the queue's scroll position, sort order, and filters as agents move between tickets.
* **Key guardrails:** Put reassignment and priority edits directly inside the drawer header. If occasional one-off reassignment needs to be even faster, add a lightweight row hover action or popover menu rather than making the entire table inline-editable.

### 3. New vendor tax & banking onboarding → **Standalone multi-field form**
* **Why:** This is a single-record, sequential workflow with 24 heterogeneous fields—structured text, a W-9 PDF upload, sensitive routing/account numbers, and compliance attestations. There is no multi-row dataset to compare or triage, and cramming 24 varied controls plus file previews and legal copy into a drawer creates visual clutter and increases error risk.
* **Key guardrails:** Organize the form into logical sections (e.g., Legal Entity, Tax & W-9, Banking, Compliance Attestations) with clear helper text, masked/double-entry validation for bank account numbers, draft auto-save, and a final review step before submission.
