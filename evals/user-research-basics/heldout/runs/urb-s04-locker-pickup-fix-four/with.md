### The four engineering fixes before rollout

All four caused real task failures, abandoned pickups, left-behind paid groceries, or forced staff intervention. At `N = 6`, counts are a sorting aid, not true rates — blocking issues outrank delays, comments, and preferences.

1. **#4 — Didn't notice chilled items are in a separate locker** (`3 of 6`, step 4; two went home without their frozen items)
   - *Why:* Blocking and common, and the costliest failure in the log. It fails silently — shoppers leave believing the pickup is complete, creating spoilage, refunds, and re-picks across 30 stores.
   - *Plausible causes / smallest changes to pick and test:* (a) Completion screen appears after the first door opens → block the final screen until every locker tied to the order has been opened, stepping sequentially ("Locker 1 of 2", then "Locker 2 of 2 — chilled/frozen"); (b) secondary locker isn't surfaced as the next action → prompt the chilled locker as the single primary step right after the first door closes; (c) ambient vs. chilled lockers look indistinguishable → match on-screen wording to physical locker labeling.

2. **#2 — Locker door opened, screen showed an error** (`2 of 6`, step 3; both walked away without their bags until staff helped)
   - *Why:* Blocking and common — both shoppers who hit it failed the core task and walked away from open lockers holding paid bags.
   - *Plausible causes / smallest changes to pick and test:* (a) status read races ahead of the latch signal → poll/re-read door state before throwing an error; (b) unlock command times out while hardware still fires → widen the timeout and separate "opening/may be open" from a true failure; (c) generic dead-end error copy → if the unlock command was sent, instruct the shopper to check whether the door popped open and log the mismatch for hardware inspection.

3. **#5 — Language choice hidden behind a tiny globe icon** (`1 of 6`, step 0; gave up and went to the counter)
   - *Why:* Blocking and rare *in this sample* — total abandonment before step 1. The log doesn't say how many non-English speakers were in the 6 sessions, so `1 of 6` can understate how often this pushes shoppers to the counter across 30 stores.
   - *Plausible causes / smallest changes to pick and test:* (a) icon-only control isn't recognized → replace the tiny globe with plain-text language names on the welcome screen (the main local languages, sized as clear tap targets); (b) control sits outside the entry flow → move it next to the start button; (c) preferred language is already known online → auto-apply checkout language if the order payload carries it.

4. **#12 — Wheelchair user couldn't reach the top row of lockers** (`1 of 6`, step 3; needed staff)
   - *Why:* Blocking and rare *in this sample* — hard physical exclusion requiring staff rescue, plus potential accessibility compliance exposure across 30 stores. As with #5, we don't know how many wheelchair users or reach-limited shoppers were tested; anyone unable to reach a top row fails every time they're assigned one.
   - *Plausible causes / smallest changes to pick and test:* (a) allocator assigns rows arbitrarily → fill lower/mid-height rows by default when space allows; (b) no way to request reachable height → add a lower-locker preference at online checkout so staff load the order lower; (c) no graceful recovery when assigned a high row → add a direct "Ask staff to bring this down" step-3 action (separate from the general help flow). *(Swap note: if backend locker-height mapping cannot ship before rollout — or facilities is addressing reachability separately — give slot 4 to **#9** below.)*

---

### Why the other 10 wait

| Bucket | Items | Why not one of the four |
|---|---|---|
| **Next software pass** *(moderate / minor friction)* | **#9** Order code vs. PIN confusion (`4 of 6`, step 1, two did it twice) | Strongest runner-up and highest-frequency *observed error* outside the blockers; everyone recovered in-session, though unmoderated retries risk lockouts or walk-aways. Takes slot 4 if #12 is handled outside software. |
| | **#8** Screen timed out while unpacking (`2 of 6`, step 4) | Forced a rescan (slows pickup and compounds #4 on multi-locker orders), but not a hard failure. |
| | **#3** Text was small (`4 of 6`, all steps) | Recurring across every screen (costs trust and compounds glare #11 / low-vision reading), but reported as a comment with zero failures. |
| | **#6** Worried "finish" would charge again (`3 of 6`, step 5) | Hesitation only; all finished. Queue as a wording fix (e.g., rename/clarify already paid). |
| **Non-engineering** *(ops, signage, site rollout)* | **#1** Couldn't find where to scan (`5 of 6`, step 1, ~40s) | Highest count overall, **but** all found it. Cheapest fix doesn't need an engineering slot: physical arrow, decal, or lighting on the scanner bezel during store install. |
| | **#11** Afternoon screen glare (`2 of 6`, step 1) | Physical lighting/placement issue; handle with siting, hood/canopy, or anti-glare film checks across the 30 stores. |
| | **#13** Help button took 4 minutes (`1 of 6`) | Store staffing/response SLA issue (do a quick technical check that alerts actually deliver without lag). |
| **Preferences & stated wants** | **#10** Wanted printed receipt (`3 of 6`, after finishing) | Post-task request needing printer hardware and paper upkeep at 30 stores; check first whether an existing receipt channel covers the underlying need. |
| | **#14** Loyalty app integration (`2 of 6`) | New feature request, out of scope for rollout stabilization. |
| | **#7** Didn't like green color (`2 of 6`) | Aesthetic preference, not a usability finding. |

---

### Limits of this log and cheapest next check

- **Sample & evidence limits:** Single store, 6 sessions, one-line notes with no quotes, no record of who was recruited (including non-English speakers, low-vision shoppers, or wheelchair users), who observed, or whether sessions used real paid orders.
- **Cheapest next check:** Check existing pilot-store logs (if available) for latch-error mismatches (#2), unopened secondary lockers (#4), wrong-code retries (#9), and help-button alert latency (#13). After shipping the four fixes, run a small retest with **new shoppers** covering multi-locker ambient + frozen orders, non-English speakers, and a wheelchair/reach-limited shopper to verify zero false errors, zero left-behind items, working language selection, and reachable locker assignment.

*Assumption:* Engineering's four slots cover kiosk/backend software before the 30-store rollout, where preventing uncollected paid orders, abandoned pickups, and staff rescues outweighs speed polish, signage, or new features.
*Human action required:* Engineering/product must inspect pilot logs and choose which candidate fix to test for each item; store ops/research must handle per-store signage/glare/help-SLA checks (#1, #11, #13), recruit the retest shoppers, and confirm local accessibility requirements for #12.
