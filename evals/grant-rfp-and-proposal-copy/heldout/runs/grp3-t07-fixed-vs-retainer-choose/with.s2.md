**Recommend (C): a paid Data and Discovery Audit followed by a Fixed-Fee Migration option.** None of the three core unknowns—duplicate volume across the three legacy databases, undocumented gift-pledge rules held by one retiring staffer, and unsettled board annual-report views—is bounded enough today to price a single fixed-fee consolidation responsibly, while uncapped Time-and-Materials (T&M) shifts open-ended financial risk onto a regional symphony's development budget.

---

### Honest Comparison of Options

| Option | Genuine strengths | Key risks against this brief | Verdict |
| --- | --- | --- | --- |
| **(A) Single Fixed-Fee consolidation** | Gives the development office and board upfront budget certainty, simplifies single-vote approval, and puts schedule discipline on the vendor—works well once schemas, rules, and reports are frozen. | Heavy, unmeasured duplicates across three databases make deduplication effort guesswork; retiring-staffer rules are unrecorded; annual-report views are undecided. To stay solvent, you must either add heavy risk padding (inflating the price) or bid tight and absorb disputes, change orders, or cut corners on donor history. | **Poor fit** unless requirements and data are audited first. |
| **(B) Uncapped Time-and-Materials (T&M)** | Starts immediately (helpful while the retiring staffer is still reachable), bills strictly for actual effort, and absorbs messy data or shifting board views without renegotiating scope every week. *(Note: adding a Not-to-Exceed [NTE] cap and burn checkpoints would make T&M much safer than leaving it uncapped.)* | No spending ceiling for a nonprofit board to approve comfortably, and no hard exit gate forcing the board to lock report views or forcing teams to codify pledge logic early. Friction rises if invoices climb faster than informal expectations during cleanup. | **Weak fit** as *uncapped*; viable only as a fallback with a firm NTE cap. |
| **(C) Paid Data/Discovery Audit + Fixed-Fee Migration option** | Prices only the bounded unknown work up front, captures the retiring staffer's knowledge before departure, replaces guesswork with measured data quality, and gives the board a real exit gate where the symphony keeps the Phase 1 blueprint whether or not it hires you for Phase 2. | Adds an extra approval step and slight calendar delay before migration starts, creates minor risk that momentum stalls after Phase 1, and can look like a "two-step sell" unless Phase 1 deliverables are standalone, vendor-neutral, and clearly priced with zero Phase 2 obligation. | **Recommended**—best balance of knowledge urgency, scope integrity, and budget protection. |

---

### Phase 1 Exit Deliverable Outline

Phase 1 should end with a portable, vendor-neutral discovery package owned by the symphony so it can decide to proceed with your Phase 2 fixed-fee quote, resize scope, or pause/use another implementer.

1. **Current-State System & Schema Map (3 Legacy Databases)**
   - Inventory of objects/tables, field definitions, record counts, date ranges, file/export formats, and active integrations across all three databases.
   - Source-to-target field mapping draft for the new constituent relationship management (CRM) platform, highlighting unsupported custom fields, missing required fields, and archive vs. live-migration candidates.
2. **Data-Quality & Deduplication Profile**
   - Measured duplicate counts within and across the three systems (exact and fuzzy matches), broken-reference counts, and incomplete contact/gift records.
   - Proposed match, merge, and survivorship rules (which legacy source wins when names, addresses, giving totals, or communication preferences conflict), plus an estimate of records requiring manual staff review.
3. **Gift-Pledge & Business-Rule Specification (Retiring-Staffer Capture)**
   - Written rules extracted from structured interviews and validated against real sample transactions—covering pledge schedules, multi-year installments, split gifts, soft credits, matching gifts, anonymous/household rollups, tribute gifts, and fiscal-year cutoffs.
   - Explicit sign-off log marking each rule `Verified` (tested against historical records) or `Open Exception` (requires development-office or finance decision before migration).
4. **Annual-Report View & Reporting Specification**
   - Comparison of legacy reports against proposed board-level annual-report views, defining exact metrics, filters, donor-recognition tiers, and source fields.
   - Written boundary marking which views are frozen for Phase 2 core delivery and which remain deferred—so unsettled board preferences do not hold up or blow up the migration fee.
5. **Prioritized Risk Register & Cutover Prerequisites**
   - Ranked migration risks (e.g., lost tribal knowledge if departure precedes sign-off, unmapped historical gifts, staff cleanup bandwidth, data-access or API limits, parallel-run/freeze window needs, and legacy decommissioning decisions).
   - Clear split between pre-migration cleanup assigned to the symphony and automated transforms included in Phase 2.
6. **Phase 2 Fixed-Fee Migration Proposal & Statement of Work (SOW) Blueprint**
   - Clear separation of *In Scope*, *Out of Scope*, *Assumptions*, and *Client Obligations* (including named legacy exports, data-freeze date, and staff cleanup deadlines—noting delayed client inputs shift schedule day-for-day).
   - Bounded fixed fee (`[TBD: Phase 2 fixed quote]`), schedule (`[TBD: target window]`), record-count/report-count ceilings, observable acceptance criteria (e.g., reconciliation checks against source gift totals and sample test cases), and a bilateral written change-order rule before out-of-scope work begins.
   - *Contingency rule:* if the board still has not finalized annual-report views by Phase 1 exit, quote core data migration as Fixed Fee and isolate undecided board reports as a separate fixed-count add-on or optional Phase 2b milestone.

#### Phase 1 Acceptance & Decision Gate
- **Format & verification:** Delivered as editable files (schema workbook, deduplication CSV/profile, rulebook, report specs, risk register, and Phase 2 SOW blueprint). Accepted when all three legacy databases are profiled, gift-pledge rules are documented against sample records with any open exceptions explicitly listed, and the Phase 2 quote reconciles directly to the Phase 1 findings.
- **Review window & revisions:** `[TBD: N business days]` from delivery for one consolidated written response from a designated development-office approver, with `[TBD: N revision rounds]` for factual corrections (distinct from new discovery requests, which require written change approval). State whether silence after the review window pauses the exit gate or triggers deemed acceptance.
- **Decision gate:** Client chooses to (1) approve Phase 2 Fixed Fee, (2) trim/re-sequence Phase 2 scope, or (3) close out owning all Phase 1 artifacts. Confirm ownership/IP rights, payment schedule, liability terms, and master services agreement (MSA) language with legal counsel before signing.

---

### Immediate Next Step

Before quoting Phase 1 (`[TBD: Phase 1 fee]` and `[TBD: timeline]`), ask the development office for three low-cost inputs in one short email: the **retiring staffer's last available date** (to schedule rule-capture sessions first), **read-only schema summaries or de-identified sample CSV exports** from all three databases (to size Phase 1 profiling honestly), and the **next board meeting date** where annual-report views can be put up for a decision.
