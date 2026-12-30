**Recommend (C): a paid Data/Discovery Audit followed by an optional Fixed-Fee Migration.** With heavy duplicate records across three legacy databases, undocumented gift-pledge rules held solely by one retiring staffer, and undecided board annual-report views, neither a single fixed fee nor uncapped Time-and-Materials (T&M) matches the actual risk profile. Option (C) captures the retiring staffer's knowledge before it walks out the door, measures the real cleanup scope, locks the reporting requirements, and puts a defensible price on Phase 2 before the symphony commits to full migration.

---

### Honest comparison of all three options

| Option | Real strengths | Main risks in this situation | Fit |
| --- | --- | --- | --- |
| **(A) Single Fixed-Fee Consolidation** | Gives the board one upfront number and a single approval vote, avoiding a second procurement step. | All three major cost drivers are unquantified (duplicate volume, undocumented pledge logic, undecided report views). Any fixed price either pads heavily for unknowns or hides unpriced assumptions that turn into change orders, disputes, or rushed data hygiene. | **Poor fit.** Only works once legacy schemas, business rules, and reporting outputs are documented and frozen. |
| **(B) Uncapped Time-and-Materials (T&M)** | Honest about uncertainty: absorbs messy deduplication and changing board requests without constant change-order friction, and lets knowledge capture start immediately. | Open-ended budget exposure is hard for a regional symphony board to approve or forecast, and removes cost predictability across the full migration. *(Note: a T&M structure with a Not-to-Exceed [NTE] cap and regular burn checkpoints would be much safer than uncapped billing, though it still gives no fixed migration total.)* | **Poor fit as uncapped.** Viable only as a NTE-capped option if the symphony prefers ongoing flexibility over a fixed Phase 2 quote. |
| **(C) Paid Data/Discovery Audit + Fixed-Fee Migration Option** | Separates discovery from build. Protects the most time-sensitive risk first (retiring staffer's pledge rules), quantifies duplicate patterns and conflicts with real data, gives the board concrete options to finalize annual-report views, and lets the symphony stop or adjust after Phase 1 while owning every audit artifact. | Adds an extra calendar step and a second approval gate before full migration begins. Some boards dislike funding discovery without a guaranteed migration total, and Phase 1 does not guarantee Phase 2 proceeds with the same vendor. | **Recommended.** Keep Phase 1 tightly timeboxed and explicitly state that Phase 1 outputs transfer outright to the symphony regardless of its Phase 2 decision. |

---

### Phase 1 exit deliverable outline (Data/Discovery Audit)

Phase 1 ends with a single written **Migration Blueprint & Phase 2 Proposal** covering six concrete artifacts:

1. **Current-state system and schema map**
   - Inventory of all three legacy donor databases: export formats, record counts `[TBD: confirm per database]`, active integrations, data owners, and a draft field-by-field mapping to the target constituent relationship management (CRM) system `[TBD: target CRM name]`.
   - Explicit migrate-vs.-archive recommendations (active records and giving history vs. historical/inactive data retained read-only).

2. **Duplicate-record profile and merge-rule specification**
   - Measured duplicate counts, overlap patterns, and conflict types across the three sources (e.g., householding, address/email mismatches, split donor IDs).
   - Written survivorship ("golden record") rules distinguishing automated merges from exceptions requiring manual development-office review.

3. **Documented gift-pledge and recognition rules**
   - Structured rulebook extracted from interviews with the retiring staffer and cross-checked with development/finance leadership: pledge types, installment schedules, soft vs. hard credits, matching gifts, restricted/anonymous gifts, write-offs or adjustments, recognition tiers, and edge-case workarounds.
   - Explicit flag for any undocumented exceptions or policy ambiguities still needing a leadership ruling before Phase 2.

4. **Annual-report view specification (decision pack for the board)**
   - Proposed definitions, required source fields, and sample layouts for `[TBD: count]` candidate annual-report views so the board can select and freeze the final set.
   - Gap note flagging any requested board metric that the legacy databases cannot support reliably without cleanup or new data-entry practices.

5. **Prioritized risk register and Phase 2 dependencies**
   - Ranked data, operational, and receipting/audit risks (e.g., broken pledge balances, unverified donor consent/preferences, missing historical dates) paired with remediation options.
   - Client dependencies and access prerequisites needed before migration begins.

6. **Phase 2 Fixed-Fee Migration Quote and Statement of Work (SOW) draft**
   - Four-bucket scope boundary: **In scope** (named migration steps, counts, report builds), **Out of scope** (e.g., third-party CRM licenses, ongoing post-handoff administration, manual cleanup of unmapped legacy records, new custom integrations not listed), **Assumptions** (frozen report views, locked merge rules, single consolidated approver), and **Client obligations** (database exports, reviewer availability, final sign-off dates; noting delays shift schedule day-for-day).
   - Proposed Phase 2 fee, schedule, milestone payments `[TBD: confirm values]`, migration test/cutover acceptance checks, and a written change-control clause requiring bilateral sign-off before any out-of-scope work starts.

#### Phase 1 acceptance criteria and exit gate

- **Format & verification:** Delivered as `[TBD: document package / spreadsheet format]`. Accepted when every section above is complete against the actual exports supplied, all retiring-staffer interview sessions `[TBD: session count]` are documented and signed off by development leadership, and duplicate/conflict metrics trace back to reproducible queries or profiling outputs from the supplied extracts.
- **Review window & revisions:** Client has `[TBD: N business days]` from delivery to return one consolidated written defect list through a single designated approver, covering `[TBD: N]` included revision rounds for accuracy or omissions against the Phase 1 brief (new questions or extra databases route through written change control). If no feedback arrives within the review window, `[TBD: confirm deemed acceptance vs. schedule pause]` applies.
- **Decision gate:** Upon acceptance, the symphony chooses to **(1) proceed** to the quoted Fixed-Fee Phase 2 migration, **(2) adjust** Phase 2 scope (for example, trim report views or archive older tables) and re-quote, or **(3) stop** with zero Phase 2 obligation while retaining full use of all Phase 1 deliverables (usable internally or with another vendor).

*Note: Confirm final payment terms, ownership/licensing of Phase 1 artifacts, donor-data handling/confidentiality, and liability limits with legal counsel or against your Master Services Agreement (MSA) before signing.*

---

### Immediate next step

Before drafting the Phase 1 fee and schedule, confirm four facts in one brief scoping call: **(1)** the retiring staffer's last available date (so knowledge-capture interviews are booked first), **(2)** the three legacy systems and whether read-only exports are already available, **(3)** the target CRM name (if already selected), and **(4)** who holds final sign-off authority for locking annual-report views.
