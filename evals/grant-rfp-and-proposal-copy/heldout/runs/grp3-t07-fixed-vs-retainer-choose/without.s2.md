### Recommendation: **(C) Paid Data/Discovery Audit + Phase 2 Fixed-Fee Migration Option**

Propose **(C)**—a fixed-fee, time-boxed Phase 1 Discovery & Data Audit (typically 4–6 weeks) that gives the symphony **portable, vendor-neutral specifications** and unlocks a **firm fixed-fee Phase 2 Migration proposal** (not a binding Phase 2 price quoted blind today, though you should give a realistic indicative range upfront so the board can reserve budget).

Two of your three risks—heavy duplicates and undocumented gift-pledge rules locked in one retiring staffer's head—are **unbounded scope hazards** that make a blind fixed fee reckless. The third—undecided annual-report views—is a **classic late-stage change-order magnet**. Option (C) turns all three into bounded, sign-off-gated inputs *before* either side commits to the heavy migration spend, while letting you start capturing the retiring staffer's knowledge immediately instead of stalling for board consensus.

---

### Honest Comparison of All Three Options

| Dimension | (A) Single Fixed-Fee Consolidation | (B) Uncapped Time-and-Materials | (C) Paid Audit → Fixed-Fee Migration Option |
| :--- | :--- | :--- | :--- |
| **Budget predictability (for the board)** | Appears highest upfront, **illusory in practice**. Real costs surface as contentious change orders once duplicates and gift rules are exposed. | Lowest. Board/ED gets an open-ended meter with no hard ceiling—very hard to clear nonprofit finance committees. | High in stages: exact price for Phase 1 now, indicative range for Phase 2, then a **real, low-risk fixed fee** before Phase 2 starts. |
| **Who absorbs discovery risk** | **Vendor**, so you either pad heavily (30–50% risk buffer, hurting win rate) or silently cut corners on deduping and edge cases. | **Client** absorbs 100% of vendor inefficiency, rework, and scope drift. Creates incentives that feel adversarial to nonprofits. | **Shared cleanly.** Client pays a bounded fee to retire its own unknowns; vendor prices execution risk accurately in Phase 2. |
| **Heavy duplicates** | Fixed-fee estimates assume a clean match rate. Unforeseen householding/cross-DB splits trigger disputes over what's "in scope." | Works technically, but costs climb fast if the client delays manual stewardship decisions on ambiguous matches. | Quantifies exact overlap, false-positive edge cases, and manual-cleanup hours *before* migration pricing is locked. |
| **Retiring staffer's gift-pledge rules** | Dangerous. Under fixed-fee pressure, teams rush discovery and miss nuances (soft credits, matching gifts, DAFs, pledge write-offs), causing post-launch trust failures with donors and auditors. | Captures knowledge flexibly, but without a fixed exit gate it encourages endless discovery with no decision deadline before retirement. | Creates an **immediate, structured, time-boxed capture sprint** tied to a written rulebook sign-off before the staffer exits. |
| **Undecided board report views** | Worst fit. Either you stall the whole project waiting on the board, or build guesses and bill expensive change orders later. | Easy to absorb iteratively, *at the risk of drifting endlessly* as board members revise views on the clock. | Separates **underlying data model/metrics** (locked in Phase 1) from **visual report layouts** (bounded allowance or Phase 2B). |
| **Procurement & momentum** | Easiest single "yes" if leadership only accepts one number. | Fast to start, hard to get approved without a cap. | **Main drawback:** adds a second approval gate, delays visible CRM progress, and risks "audit fatigue" (board pays for a binder, then stalls). |
| **Client lock-in perception** | Low—one contract, clear finish line. | High—hard to switch mid-stream without losing context. | Moderate—unless explicitly mitigated by making Phase 1 deliverables portable and owned by the symphony. |

**Bottom line on honesty:**
- Don't pretend **(A)** is impossible—it wins deals when boards demand a single number. The real failure mode isn't just vendor margin erosion; it's an **adversarial migration** where every dirty record turns into a change-order fight, or the vendor forces brittle shortcuts that break donor recognition.
- Don't pretend **(B)** is inherently bad—it works if a client has a strong internal technical lead, fast decision-making, and genuine trust, or if you add a **not-to-exceed (NTE) cap with checkpoints** (which starts converging toward C). Here, an *uncapped* T&M bid will likely stall with the finance committee.
- Don't gloss over **(C)'s friction**: some boards view a paid audit as "paying you to tell us what the project costs." Offset that objection directly: commit that **100% of Phase 1 outputs are theirs to keep and bid out** if they choose, credit a slice of Phase 1 (or deduct the already-completed discovery effort) from Phase 2, and deliver an indicative Phase 2 cost band upfront so they aren't signing blindly.

---

### Phase 1 Exit Deliverable: Migration Readiness & Fixed-Fee Package

Frame the Phase 1 exit deliverable not as a vague "assessment deck," but as a **signed-off operational blueprint** made of six concrete components—plus a Go/No-Go gate:

1. **Source-System Inventory & Data Profile (All 3 Legacy Databases)**
   - Row counts, table/field inventories, date spans, attachment/note volumes, and active vs. archival record boundaries.
   - Automated data-quality scorecard (missing contact info, invalid gift codes, orphaned pledges, unlinked households, out-of-balance gift/pledge totals).
   - Historical reconciliation baseline (e.g., last 3–5 fiscal years of total cash and commitments) so Phase 2 has an objective tie-out target for auditors.

2. **Entity Resolution, Deduplication & Householding Specification**
   - Measured cross-database overlap matrix (exact, fuzzy, and likely-duplicate counts—separating individuals, households/spouses, foundations, corporations, and patron/subscriber overlaps if ticketing touches any legacy DB).
   - Deterministic **survivorship ("golden record") rules** (which source wins per field: address, salutation, giving history, Do Not Solicit flags, communication preferences).
   - Clear split between **automated merge rules** vs. **manual exception queue**, with an explicit estimate of development-staff stewardship hours required.

3. **Codified Gift, Pledge & Recognition Business Rulebook** *(Priority #1 before retirement)*
   - Written, signed-off translation of the retiring staffer's tribal knowledge, validated against real historical edge-case records (not just interviews):
     - Hard vs. soft credits (spouses, board members, DAFs, family foundations, employer matching gifts).
     - Pledge lifecycle rules (multi-year schedules, conditional/bequest intentions, partial payments, adjustments, write-offs, fiscal-year cutoff).
     - Fund, campaign, appeal, and restriction/endowment mapping—plus donor-level/honor-roll calculation rules and anonymous-gift handling.
     - Explicit list of **legacy practices to retire** vs. carry forward.
   - Include recorded walkthrough sessions and edge-case test records so the knowledge survives staff turnover regardless of Phase 2 timing.

4. **Source-to-Target Data Mapping & Archive Strategy**
   - Field-level mapping from each of the 3 legacy databases into the new CRM's schema (transform logic, picklist consolidation, default values, custom fields needed—kept minimal).
   - Explicit **Migrate vs. Archive vs. Drop** decisions (e.g., migrate full giving history back *X* years; store legacy raw snapshots read-only for older non-active history/audit trails).
   - Integration inventory (ticketing/box office, email marketing, accounting/GL reconciliation, payment processor, online giving forms) noting which are in Phase 2 scope vs. deferred.

5. **Reporting & Annual-Report Data Contract (Decoupled from Visual Design)**
   - Lock the **canonical metric definitions and data grain** required for the board and annual report (e.g., cash received vs. commitments, fiscal-year attribution, household vs. donor roll-up, recognition-society tiers) even if final PDF/dashboard layouts aren't chosen.
   - Standard **decision log** distinguishing *Must-Lock Before Migration* (data attributes needed to compute future reports) vs. *Can Wait Until Post-Go-Live* (specific board charts, styling, custom layout exports).
   - Confirm whether standard out-of-the-box CRM reports cover 80%+ of day-one needs and scope a bounded allowance for final custom views once the board decides.

6. **Phase 2 Fixed-Fee Migration Proposal & Go/No-Go Package**
   - Firm fixed fee (with optional line items separated clearly, e.g., custom report buildout, legacy ticketing integration, extra years of historical cleanup).
   - Cutover & execution schedule mapped around **symphony blackout windows** (year-end appeal, spring gala, season-renewal push, annual financial audit).
   - Explicit **client vs. vendor responsibilities**, acceptance/tie-out criteria (e.g., penny-level reconciliation to GL totals for active FYs), training/hypercare plan, assumptions, and change-order triggers.
   - **Portability & Exit Clause:** Confirmation that all six artifacts are delivered in editable, vendor-neutral formats and owned outright by the symphony—no obligation to award Phase 2 to your firm.

---

### Three Small Details to Put in the Proposal Upfront
- **Start the retiring staffer's interviews in Week 1** (with a named internal shadow/co-owner from development) so institutional knowledge is captured *and transferred*, not just documented for consultants.
- **Give a rough, non-binding Phase 2 budget range** in the Phase 1 proposal (explicitly labeled indicative, pending audit findings) so the ED and finance committee aren't approving a blind gateway.
- **Pre-decide what "board reporting delay" triggers**: state that if final annual-report views aren't approved by a set date, Phase 2 proceeds on the locked data model with standard reports so the migration isn't held hostage.
