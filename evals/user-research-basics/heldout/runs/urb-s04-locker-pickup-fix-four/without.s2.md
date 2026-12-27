### Fix these four: **#2, #4, #12, and #5**

The rule here is simple: **before scaling to 30 stores, eliminate task failures, silent order loss, and complete exclusion before shaving seconds off recoverable friction.** Also, with only 6 sessions, raw counts mislead for specific groups and conditions—a "1 of 6" can easily be a 100% failure rate for that shopper segment.

1. **#2 — Door opened, screen showed an error (2 of 6, step 3; both walked away without their bags)**
   - **Why:** Catastrophic bug + active abandonment. Leaving unlocked bags behind creates theft/spoilage risk, angry customers, refunds, and emergency staff intervention. At 30 stores, a 1-in-3 failure rate breaks the system on day one.
   - **Engineering fix:** Fix the latch/sensor state-sync error between the locker controller and UI, and ensure recovery/status messaging clearly tells shoppers whether their door is open and ready.

2. **#4 — Didn't notice chilled items are in a separate locker (3 of 6, step 4; two went home without frozen items)**
   - **Why:** Silent, unrecovered failure hitting a third of shoppers. Unlike #2, staff didn't catch them—meaning melted perishables, support/refund volume, and wrecked trust across 30 stores.
   - **Engineering fix:** Don't let the flow show "Finish" after a single door. Make multi-locker pickups an explicit step-by-step sequence (e.g., *Locker 1 of 2 — Ambient*, then *Locker 2 of 2 — Chilled/Frozen*) that blocks completion until every assigned locker is opened and confirmed.

3. **#12 — Wheelchair user couldn't reach the top row (1 of 6, step 3; needed staff)**
   - **Why:** Complete loss of independence—and a sample-size trap. One of 6 likely means **100% of wheelchair users** tested (plus implications for shorter or mobility-limited shoppers). Across 30 stores, this is also an accessibility/ADA compliance risk, not just a UX nuisance.
   - **Engineering fix (and caveat):** Kiosk UI alone can't move bags down once staged. Engineering needs to add an **accessible / lower-row locker preference** at checkout/account level that drives locker assignment rules during fulfillment. *(Pair with a facilities/ops check to confirm reachable rows are reserved and within compliant reach range at all 30 stores.)*
   - *If engineering is strictly locked to kiosk code this sprint and cannot touch checkout/assignment yet:* escalate lower-row staging to ops/facilities immediately, and spend the 4th software slot on **#9** (code vs. PIN confusion).

4. **#5 — Language choice hidden behind a tiny globe icon (1 of 6, step 0; gave up and went to the counter)**
   - **Why:** Complete abandonment at step 0—and the same sample-size trap as #12. We don't know how many shoppers needed another language; if it was 1, that's a 100% failure rate. It directly dumps shoppers onto the counter staff the lockers are meant to offload.
   - **Engineering fix:** Low effort, high impact. Replace the bare icon with a prominent, text-labeled language picker on the welcome screen (each language written in its own script), and default to the shopper's online-order language when known.

---

### Why the other 10 wait (and who owns them)

**Next software backlog — high friction, but everyone completed pickup:**
- **#9 — Order code vs. PIN confusion (4 of 6, step 1; two did it twice):** Strongest runner-up. High frequency and repeat errors slow queues across 30 stores, though no one abandoned. Fix next (clearer labels, visual example of which code is which, or better format validation).
- **#8 — Screen timed out while unpacking (2 of 6, step 4):** Real annoyance that forces a rescan (and compounds #1/#9). Extend timeout on the open-locker state or add a "Still unpacking?" prompt—good fast-follow.
- **#3 — Small text (4 of 6, all steps; zero failures):** Broad readability concern that makes #4, #5, #6, and #9 worse, especially for older or low-vision shoppers. Worth a typography/scale pass right after launch blockers.
- **#6 — Worried "Finish" would charge them again (3 of 6, step 5; all finished):** Easy, low-risk microcopy tweak (*"Done — already paid"*), not worth burning a blocker slot—unless your team separates quick copy changes from engineering fixes.
- **#1 — Couldn't find scanner (5 of 6, step 1; ~40s delay, all found it):** Most frequent finding, so tempting to prioritize—but 40 seconds of hunting isn't as costly as lost groceries or exclusion. Pair an on-screen pointer later with **physical decals/lighting** around the scanner now (cheaper and more effective).

**Non-engineering rollout items — ops, facilities, and industrial design:**
- **#11 — Afternoon glare (2 of 6, step 1):** Hardware/siting issue, not a software bug—and another denominator trap (if only 2–3 sessions ran in the afternoon, glare may hit most afternoon shoppers). Check sun exposure across the 30 stores and plan anti-glare film, hoods, or orientation before installation.
- **#13 — Help button took 4 minutes (1 of 6):** Primarily a store staffing/SLA problem (and we don't know how many shoppers pressed it). Fixing #2, #5, and #12 will also cut help requests sharply. Engineering can later add clearer alert routing or an on-screen ETA.

**Defer or cut:**
- **#10 — Printed receipt (3 of 6, post-pickup):** Nice-to-have after the task is already done, plus printer hardware/paper-jam maintenance across 30 stores. Remind shoppers their receipt is in email/app instead.
- **#14 — Loyalty app integration (2 of 6):** Roadmap feature request, not a rollout risk.
- **#7 — Didn't like the green color (2 of 6):** Pure preference with no functional impact (unless tied to contrast, which wasn't reported).
