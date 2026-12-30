### Recommendation: Option (C) — Paid Data/Discovery Audit + Fixed-Fee Migration Option

Propose **(C)**. Right now, the project has three unquantified cost drivers—unknown duplicate rates, undocumented business rules living in one retiring staffer's head, and undecided board reporting requirements. You cannot honestly price a fixed-fee migration against those unknowns, and most regional symphony boards will balk at signing an uncapped check.

A paid Phase 1 converts those unknowns into documented facts, locks in the retiring staffer's knowledge **before** they walk out the door, and gives the board a defensible Phase 2 fixed fee—with a clean off-ramp if they pause or choose another vendor.

---

### Honest Comparison of All Three Options

| Dimension | (A) Single Fixed-Fee | (B) Uncapped T&M | (C) Paid Audit → Fixed-Fee Option |
| :--- | :--- | :--- | :--- |
| **Who bears estimation risk** | Vendor (initially), then client via change orders or quiet corner-cutting | 100% Client | Shared cleanly: capped small spend in Phase 1; vendor prices known scope in Phase 2 |
| **Board budget predictability** | High on paper; low in practice once unknowns trigger change orders | Very low; tough sell for a nonprofit board / finance committee | High where it matters: small capped commitment now, true fixed bid before the big spend |
| **Heavy duplicate records** | Vendor must either heavily pad the fee (risking losing the bid) or apply naive automated merges that corrupt donor history | Easily absorbed financially, though billable hours can snowball if data quality is worse than expected | Measured directly in Phase 1 so dedup effort, survivorship rules, and manual-review thresholds are priced accurately |
| **Retiring staffer's tacit rules** | Danger of rushing migration assumptions before rules are surfaced, leading to broken pledges/receipts | Flexible enough to interview thoroughly, but no hard milestone forcing rules to be written down before departure | Front-loaded as the highest-priority Phase 1 workstream, preserving the rules permanently regardless of Phase 2 timing |
| **Undecided board reports** | Forces either premature guesses (rework later) or rigid exclusions that sour the relationship | Absorbs iteration smoothly, but gives the board no incentive to stop tinkering | Separates schema-affecting requirements from downstream layout tweaks and forces a sign-off gate |
| **Trust & governance dynamics** | Adversarial once scope realities diverge from the contract | Requires very high pre-existing trust; vulnerable to "meter running" anxiety | Most transparent and collaborative—aligns both sides around facts before committing migration dollars |

#### The Honest Trade-Offs of Each

* **(A) Single Fixed-Fee** — *Why it still tempts buyers:* one procurement vote, one headline number. *Why it fails here:* any responsible vendor has to bake in a large risk buffer, which punishes the symphony if the data turns out cleaner than feared—and still leaves a change-order fight if the retiring staffer remembers exceptions (e.g., unusual DAF soft-credit rules or split concert-sponsorship pledges) mid-migration. Worse, it incentivizes the vendor to finish fast rather than resolve tricky patron/household duplicates carefully.
* **(B) Uncapped T&M** — *Why it's honestly often the most efficient contract in theory:* zero risk-padding, zero negotiation overhead when the board tweaks a report, and immediate start on rescuing the retiring staffer's knowledge. *Why it's a hard sell here:* regional nonprofit boards rarely approve uncapped capital/IT spend without a not-to-exceed ceiling. Without a cap or Phase 1 gate, it also hides how big the total investment really is until the development office is halfway through. *(Note: if the symphony refuses a two-step process because of an imminent staffer departure date, a T&M Phase 1 with a **Not-to-Exceed cap** is a reasonable variant.)*
* **(C) Paid Audit → Fixed-Fee Option** — *Its real downsides:*
  * **Slower path to go-live:** adds a separate discovery window and a second board/executive sign-off cycle.
  * **"Paying to get a quote" objection:** skeptical board members may view Phase 1 as overhead that doesn't move a single record.
  * **Re-bid exposure (for you):** once the symphony owns a clean Phase 1 blueprint, they could technically hand it to a lower-cost vendor for Phase 2—and you have to price Phase 1 standalone to cover its true value rather than treating it as a loss leader.
  * **Decision risk remains:** Phase 1 surfaces undecided board views, but it can't force a board to agree; Phase 2 still needs a firm sign-off deadline or a separate reporting bucket.

---

### Outline: Phase 1 Exit Deliverable

Structure Phase 1 as a short, fixed-fee, timeboxed engagement (typically **3–6 weeks**, gated around the retiring staffer's calendar) whose exit package is **100% vendor-agnostic and owned by the symphony**—so even if they stop after Phase 1, the audit paid for itself by documenting institutional knowledge and quantifying their data debt.

1. **Executive Summary & Risk Register**
   * High-level health scorecard across the three legacy databases.
   * Ranked migration risks (e.g., staffer departure gap, unresolved GL discrepancies, householding ambiguity) with owners and mitigations.
   * Go / Pause / Proceed-in-Stages recommendation for the board.

2. **Cross-System Data Profile & Deduplication Blueprint**
   * Record counts, date ranges, active vs. lapsed/archived segments, field fill rates, and format/encoding anomalies for each legacy system.
   * Cross-database overlap analysis: estimated exact vs. fuzzy duplicate rates across individuals, households, corporations, and foundations.
   * Proposed **matching & survivorship rules** (which legacy DB wins when email, address, giving history, or salutations conflict; how to handle joint gifts, spouses, deceased donors, and merged patron/box-office accounts).
   * Recommendation on **historical cutoff & archival strategy** (what migrates live vs. what stays in a read-only archive).
   * Concrete sample set of 15–25 messy real-world records showing how proposed rules resolve them (for Development sign-off, not abstract theory).

3. **Canonical Gift, Pledge & Accounting Rules Specification (Retiring-Staffer Capture)**
   * Structured documentation of every tacit rule captured via recorded interviews, live screen-walks, and real edge-case transactions—**cross-checked with Finance**:
     * Hard vs. soft credits (Donor-Advised Funds, family foundations, workplace matching, board give-or-get attribution).
     * Pledge mechanics (installment schedules, multi-year promises, conditional grants, write-offs, upgrades, unapplied payments).
     * Split designations, restricted vs. unrestricted funds, fiscal-year cutoff, tribute/memorial gifts, recurring sustainers, and in-kind gifts.
     * Sponsorship/benefit valuations (tax-deductible portion vs. fair-market value of gala tickets/concert perks) and donor-recognition tiers.
   * Reconciliation targets tying legacy totals to the symphony's latest audited financial statements / GL so Finance knows what "migration complete" means numerically.

4. **Source-to-Target Data Model & Mapping Matrix**
   * Field-level mapping from all three legacy schemas to the target CRM's objects, custom fields, and picklists (including explicit *"Retire / Do Not Migrate"* flags).
   * Required transformations, lookup normalizations (campaign/appeal/fund codes), and external IDs needed to preserve audit lineage back to legacy records.

5. **Board & Operational Reporting Decision Package**
   * Concrete catalog of core annual-report and board KPIs (e.g., LYBUNT/SYBUNT, retention, major-gift pipeline, fund totals, campaign progress) with low-fidelity view layouts/wireframes.
   * **Dependency split** separating:
     * *Data-model-blocking decisions* (must be settled before migration—e.g., whether a metric needs new fund codes or historical household attribution), vs.
     * *Presentation-only decisions* (chart style, PDF formatting, grouping tweaks) that can safely wait until after go-live.
   * Named approver list and decision deadline so board deliberation cannot silently stall Phase 2.

6. **Migration Architecture, Testing & Cutover Plan**
   * High-level ETL sequence, number of mock/trial migrations, and manual-review workflow for ambiguous duplicates the rules shouldn't auto-merge.
   * UAT test script checklist (sampling real donors, pledges, DAFs, receipts, and GL roll-ups).
   * Operational cutover plan: data freeze window, rollback criteria, legacy read-only retention, and staff training / hypercare needs.

7. **Phase 2 Fixed-Fee Proposal & Contract Boundaries**
   * Fixed-fee pricing grounded in **measured** record counts, deduplication volume, and signed-off rules—never guessed.
   * Modular scoping options so the board can trade off budget vs. polish:
     * *Core:* Clean migration + rule implementation + GL reconciliation + baseline operational reports.
     * *Optional add-ons:* Deep manual dedup of borderline legacy records, historical-archive cleanup beyond X years, custom board annual-report dashboards.
   * Explicit assumptions, client responsibilities (e.g., turnaround times for reviewing exception queues), change-control triggers, and a quote-validity window tied to Phase 1 sign-off.
   * **Targeted caveat:** keep custom/evolving board annual-report polish in a small capped T&M or allowance line even inside Phase 2, so last-minute board preferences don't derail the fixed-fee migration.

---

### Practical Framing Tip for the Pitch

Don't pitch Phase 1 as "a paid discovery before we can give you a proposal." Pitch it as **Phase 1: Institutional Knowledge Capture & Migration Readiness**, led by the retiring staffer's clock. Make clear that:
1. If the migration itself waits six months, the symphony still walks away with every undocumented gift/pledge rule preserved and a clean audit they own outright.
2. Phase 1 eliminates the hidden contingency cushion baked into single fixed bids, so total spend (Phase 1 + Phase 2) is typically lower—and far more defensible in front of a finance committee—than a padded Option (A).
