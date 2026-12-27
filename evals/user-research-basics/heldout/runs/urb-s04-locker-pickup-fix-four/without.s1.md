Fix **#2, #4, #5, and #12**.

The rule here is simple: **triage by failure and segment exclusion, not raw count out of 6.** These four are the only issues in the log that actually stopped shoppers from getting their groceries independently. At 30 more stores, leaving any of them unfixed creates daily abandoned orders, spoiled food, staff load, or accessibility exposure—whereas the higher-count items were recoverable delays, preferences, or physical/ops problems.

---

### The 4 engineering fixes before rollout

1. **#2 — Door opened, screen showed an error (2/6, step 3; both walked away without bags)**
   - **Why:** False failure state. Shoppers leave *believing the pickup failed* while an unlocked locker full of groceries sits unattended—causing lost orders, food safety/theft risk, and staff rescues.
   - **Fix:** Fix the door-sensor/API confirmation race condition so an error never displays when the latch actually released, and keep a clear "Locker [X] is open — take your bags" fallback state if status confirmation lags.

2. **#4 — Missed chilled items in a separate locker (3/6, step 4; two went home without frozen items)**
   - **Why:** Silent failure at half the sample rate. Shoppers leave thinking they're done, which across 30 stores turns into melted inventory, refunds, support tickets, and repeat trips.
   - **Fix:** Show multi-zone progress upfront ("2 lockers to open: 1 Ambient, 1 Chilled"), block or warn on the "Finish" action until every assigned door has opened, and immediately guide shoppers to the second locker number after closing the first.

3. **#5 — Language choice hidden behind a tiny globe icon (1/6, step 0; abandoned to counter)**
   - **Why:** Hard gatekeeper at step 0. Don't discount `1/6`—in a 6-person test, one shopper quitting means every shopper who doesn't read the default language hits the same brick wall.
   - **Fix:** Small, fast UI change—replace the globe icon with visible, text-labeled language buttons (in each language's own name) on the welcome screen.

4. **#12 — Wheelchair user couldn't reach top row (1/6, step 3; needed staff)**
   - **Why:** Systemic accessibility blocker and legal/ADA compliance risk across 30 new stores—not a rare edge case just because `n = 6` only included one wheelchair user. Combined with #13's 4-minute help wait, "just call staff" isn't a workable fallback.
   - **Fix:** Even without rebuilding the locker walls, **software** can fix this immediately: default to assigning lower/middle reachable rows first when capacity allows, and add an "accessible height locker" toggle during online checkout (plus allow kiosk/staff reassignment). Pair with a facilities check to confirm touchscreen and reach-range compliance on the 30 new installs.

---

### What to do with the other 10 items

| Item(s) | Count / outcome | Owner & call |
| --- | --- | --- |
| **#9** Order code vs. PIN confusion | 4/6, step 1 (2 repeated) | **Next in line (#5 for eng).** Highest friction among non-failures—without a researcher watching, repeat errors risk lockouts/walk-aways. Fix quickly post-launch via clearer input labels, inline format hints ("That looks like your PIN"), and matching email/SMS wording. *(If locker-slot assignment isn't changeable before launch for #12, swap #9 into slot 4 and push #12 to rollout hardware/specs.)* |
| **#8** Timeout while unpacking | 2/6, step 4 (had to rescan) | **Fast-follow eng.** Recoverable now, but becomes worse when combined with #4 (resetting progress between ambient and chilled lockers). Extend timeout while a door is open and add a "Need more time?" warning. |
| **#3** Small text | 4/6, all steps (0 failed) | **Fast-follow eng (bundled polish).** Easy typography bump; matters more when paired with #11 glare or older shoppers. |
| **#6** Worried "Finish" charges again | 3/6, step 5 (hesitated, all finished) | **Trivial copy fix.** Slip in alongside #2/#4 if possible (e.g., *"Done — already paid ($0 due)"*), but don't spend a full engineering slot on it. |
| **#1** Hard to find scanner | 5/6, step 1 (~40s, all found it) | **Rollout/physical fix.** High count, low severity. Solve at installation with a bright bezel/arrow decal/LED ring rather than burning a software slot. |
| **#11** Afternoon screen glare | 2/6, step 1 (0 failed) | **Facilities/hardware fix.** Likely undercounted if most sessions weren't in afternoon sun. Add anti-glare film, a hood, or adjust placement relative to windows during rollout. |
| **#13** 4-minute help wait | 1/6 | **Operations/SLA.** Fixing #2, #4, #5, and #12 will slash how often shoppers need help; ops still needs clear alert routing (e.g., staff handhelds) and response SLAs before opening 30 stores. |
| **#10** Printed receipt | 3/6, after finishing | **Hardware / scope cut.** Requires printers if not already in the units; offer email/SMS receipts later instead of retrofitting 30 walls. |
| **#14** Loyalty app integration | 2/6 (request) | **Post-rollout roadmap.** Feature request with zero failures and much larger cross-team scope. |
| **#7** Disliked green color | 2/6 (taste) | **Cut.** Pure aesthetic preference with no task impact. |

---

### One quick caveat on the data
With `n = 6`, raw counts don't measure true store frequency: **1 of 6** for a segmented barrier (#5, #12) is a guaranteed failure for that entire group, and **0 failures** in a moderated test (#9 especially) can still turn into abandonment when shoppers are unattended. Once these four ship, run a short verification round—watching specifically for #9 lockouts and afternoon glare (#11)—before rolling out past the first batch of stores.
