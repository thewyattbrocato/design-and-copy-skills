| Screen | Recommended Pattern | Core Driver |
| --- | --- | --- |
| 1. Commission adjustment matrix | **Inline-editable grid** | High-volume bulk edits of uniform numeric cells + spreadsheet copy/paste |
| 2. Customer support queue | **Read-only table + detail/edit drawer** | Scan-heavy triage with rare single-record edits and rich thread content |
| 3. Vendor tax & banking onboarding | **Standalone multi-field form** | One complex, heterogeneous, high-stakes record at a time |

---

### 1. Quarterly Sales Commission Adjustment Matrix
**Choose: Inline-editable grid**

* **Why it fits:** Finance analysts make 20+ edits per sitting across a compact, homogeneous matrix (270 numeric cells). An editable grid preserves side-by-side comparison across reps, supports keyboard navigation (arrows/Tab/Enter), enables direct copy/paste from Excel or Google Sheets, and lets analysts see row/column totals and net deltas recalculate immediately.
* **Why not the others:** A read-only table + drawer turns a 2-minute spreadsheet update into 20+ open/edit/save/close cycles and breaks range paste. A standalone form isolates one rep at a time and destroys comparative scanning.
* **Design notes:** Highlight modified ("dirty") cells, support undo/redo and explicit batch submit ("Review & Submit 23 changes") rather than silent auto-save, pin rep name and totals columns, and capture an audit trail/reason note for adjustments and clawbacks.

### 2. Customer Support Queue
**Choose: Standard read-only table with a detail/edit drawer**

* **Why it fits:** The primary job is scanning, sorting, and filtering 100 rows by SLA urgency and priority—not editing cells. Most interactions read rich, multi-line content (full email threads and a reply composer) that cannot live in a table row. A drawer keeps the queue, scroll position, filters, and live SLA timers visible so agents can work through tickets without losing context.
* **Why not the others:** A full inline-editable grid adds visual noise and risks accidental edits on a read-heavy view while still failing to hold email threads. A standalone form navigates away from the queue on every ticket, slowing down triage.
* **Design notes:** Keep the table read-only by default, but optionally allow a single lightweight row control (e.g., an assignee dropdown or hover action) for the occasional one-click reassignment so agents don't need to open the drawer just for that. Add next/previous ticket navigation inside the drawer.

### 3. New Vendor Tax & Banking Onboarding
**Choose: Standalone multi-field form**

* **Why it fits:** This is a single-vendor, creation-focused workflow with 24 heterogeneous fields—structured text, masked banking numbers, a W-9 PDF upload, and legal compliance attestations. It needs generous vertical space, clear grouping, contextual helper text, and thorough field- and cross-field validation without distraction.
* **Why not the others:** An inline-editable grid breaks down on a single record with file uploads and attestations. A drawer is too cramped for 24 fields plus PDF preview, encourages awkward nested scrolling, and increases the risk of accidentally dismissing an in-progress compliance submission.
* **Design notes:** Split the 24 fields into logical sections or a guided stepper (Legal Entity → Tax Documentation → Banking Details → Compliance Attestations), support **Save as Draft**, mask/confirm routing and account numbers, show inline W-9 preview/upload status, and end with a read-only review step before submission.
