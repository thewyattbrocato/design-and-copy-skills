### Recommendation: **(C) Paid Data/Discovery Audit + Fixed-Fee Migration Option**

Propose **(C)**. Right now, the scope has three compounding unknowns that make pricing a single migration responsibly impossible: unmeasured duplicate volume, undocumented financial/gift rules tied to one retiring employee's timeline, and unfrozen board reporting requirements. Option (C) converts those unknowns into a priced, signed-off blueprint before either side commits to a fixed migration fee—and lets you start capturing the retiring staffer's knowledge immediately, before a full migration contract could even clear committee review.

---

### Honest Comparison of the Three Options

| Dimension | (A) Single Fixed-Fee | (B) Uncapped T&M | (C) Paid Audit + Fixed-Fee Option |
| :--- | :--- | :--- | :--- |
| **How the symphony/board sees it** | Easiest to approve initially: one number, clear budget cap. | Hardest sell: nonprofit boards and finance committees rarely sign open-ended checks. | Reasonable if Phase 1 is priced modestly as a risk-reduction step with an explicit off-ramp. |
| **Budget & margin risk** | **High risk to both sides.** Either you pad heavily (and lose the bid) or you absorb losses / fight over change orders the moment messy data surfaces. | **All risk on the client.** Removes budget predictability and creates perception of misaligned incentives if work drags on. | **Balanced.** Phase 1 has a fixed cap; Phase 2's fixed fee is grounded in measured data rather than guesses. |
| **Handling the retiring staffer** | Too slow if procurement debates risk buffers; incentivizes rushing rule capture to stay on budget. | Fast to start, good for open-ended discovery. | Best fit **if** Phase 1 starts immediately with staffer knowledge capture as Week 1 priority. |
| **Handling heavy duplicates** | Blind guessing. Leads to dangerous shortcuts (over-merging donors or dumping review back on unprepared staff). | Transparent, pays for actual effort, though deduplication cleanup can balloon unnoticed. | Quantifies duplicate tiers and assigns clear automation vs. staff-review splits before migration pricing. |
| **Handling undecided board reports** | Major trap. Every late board tweak triggers a contentious change order or forces rework of field mappings. | Accommodates iteration, but lets indecision quietly burn budget. | Forces a structured decision gate with concrete options and cost impacts before locking Phase 2. |
| **Key downside** | Adversarial change-order spiral or corrupted donor/tax history. | Low likelihood of approval; invites "why are we still paying?" friction with the board. | **Two-step friction.** Adds a second decision gate before Phase 2, risks "audit fatigue" (money spent before a single record moves), and exposes the blueprint to being shopped to a cheaper vendor. |

**Bottom line on honesty:** Option (C) isn't risk-free. To avoid getting stuck in a stalled Phase 1, frame the audit as fast and bounded (typically 3–6 weeks, sized to fit under executive-director/committee authority if possible) and make clear that Phase 2's fixed fee only holds *if* the board locks report views and rules at the Phase 1 exit gate. (If the retiring staffer leaves in days and the board demands work tomorrow, starting with a small, *capped* T&M discovery block achieves roughly the same protection as Phase 1.)

---

### Phase 1 Exit Deliverable

Design the exit deliverable as a **Decision-Ready Migration Blueprint & Binding Phase 2 Quote**—valuable enough that the symphony owns a complete operational asset even if they pause or use another vendor, and concrete enough to eliminate guesswork from Phase 2 pricing.

1. **Cross-System Data Profile & Health Baseline**
   - Record counts, date spans, and schema inventories across all three legacy databases.
   - Estimated duplicate rates segmented by match confidence (high-confidence auto-merge, ambiguous human-review queue, likely distinct).
   - Defect inventory: missing contact data, broken gift-to-pledge links, inconsistent fund/campaign/appeal codes, orphaned notes, and inactive/archival cutoffs.

2. **Deduplication, Householding & Survivorship Specification**
   - Exact matching rules and conflict-resolution precedence across the three source systems (which database wins for address, salutation, giving status, and deceased flags).
   - Nonprofit-specific handling rules: households vs. individuals, organizations/foundations, duplicate legacy ID cross-references (for audit trails), and explicit split of *automated vendor merges* vs. *manual steward review queues* with estimated staff hours.

3. **Gift, Pledge & Stewardship Rules Playbook** *(priority #1 against the retirement date)*
   - Captured through recorded interviews with the retiring staffer and **validated against real historical edge-case records**—not just verbal descriptions.
   - Documents pledge schedules, installment write-offs/cancellations, soft credits, donor-advised funds (DAFs), matching gifts, corporate sponsorships vs. tax-deductible benefit portions, stock/in-kind valuation, restricted funds, fiscal-year cutoffs, and receipting/acknowledgment triggers.
   - Flags undocumented exceptions and informal workarounds requiring Finance or Development Director policy sign-off.

4. **Canonical Data Model & Source-to-Target Mapping Matrix**
   - Field-by-field mapping from each of the three legacy databases into the new CRM, including required custom fields, picklists, and transformation logic.
   - Clear disposition of legacy data: migrate live, consolidate as summary history, or archive read-only outside the CRM.

5. **Board Annual-Report Options & Decision Brief**
   - A finite menu of **2–3 concrete report-view options** (with mockups/definitions for giving tiers, household recognition rolls, fund summaries, and multi-year comparisons).
   - For each option: legacy data gaps, mapping complexity, and incremental Phase 2 cost/timeline impact—paired with a firm **lock date** so the board can ratify one view before Phase 2 kicks off.

6. **Cutover, Reconciliation & Readiness Plan**
   - Migration sequence (test loads, parallel run/freeze window, go-live), plus Finance/GL tie-out controls (how historical totals and open pledge balances will be reconciled to prove zero financial drift).
   - Realistic estimate of internal symphony staff time required for manual cleanup, UAT sign-off, and training during Phase 2.

7. **Assumptions, Decisions & Risk Register**
   - Single sign-off sheet listing open policy choices, data anomalies accepted "as is," external dependencies (e.g., CRM vendor limits, export formats), and owner assignments.

8. **Phase 2 Fixed-Fee Migration Proposal (Optional to Exercise)**
   - Binding fixed-fee price tied to the ratified report view and cleanup split, with milestone payments, timeline, and acceptance criteria.
   - Explicit exclusions and a simple change-order clause covering any rule or report-view changes reopened after Phase 1 sign-off.
   - Optional pre-negotiated hourly rate card strictly for out-of-scope manual data stewardship if the symphony prefers vendor help over internal cleanup.
