Fix **#2, #4, #5, and #12** before rolling out to 30 more stores.

They are the **only four findings that caused an actual failure** — leaving without groceries, abandoning the locker, or needing staff to finish. Sorting by raw frequency instead (`#1, #3, #9, #4/6/10`) would burn your engineering budget on annoyances people already worked around while shipping broken pickup flows to 30 stores.

---

### The four engineering fixes

1. **#2 — Door opened, screen showed an error (2 of 6, step 3)**
   - **Why first:** Outright bug and total failure. Both shoppers walked away assuming pickup failed — and without test observers or nearby staff, that means abandoned orders, open lockers, spoiled food, and lost trust at 30x scale.
   - **Fix:** Resolve the state mismatch between the door-latch signal and the UI. Never display a generic error if the latch actually opened; confirm *"Locker #X opened — take your bags"* and log any glitch silently. (This will also take load off the help button in #13.)

2. **#4 — Missed chilled/frozen items in a separate locker (3 of 6, step 4; 2 went home without them)**
   - **Why second:** The most expensive failure in the study because it's **silent**. Unlike #2, shoppers think they succeeded, leave, and discover missing frozen food at home — driving refunds, spoilage, redelivery/comp costs, and support tickets across 30 stores.
   - **Fix:** Don't show a final *"Finish"* state until every assigned locker is accounted for. Sequence the pickup explicitly (*"Locker 1 of 2 — ambient. Next: Locker 2 of 2 — frozen/chilled"*), display the chilled locker number prominently, and confirm both before closing out.

3. **#5 — Language choice hidden behind a tiny globe icon (1 of 6, step 0)**
   - **Why third:** 100% abandonment before the flow even begins. Don't let `1 of 6` fool you — in a 6-person test, that likely means *the only shopper who needed another language* failed. Across 30 stores, that blocks an entire customer segment and pushes them to the staffed counter.
   - **Fix:** Very cheap UI fix — place visible language buttons written in each language's own name (*English / Español / …*) directly on the welcome screen, and verify the downstream error/chilled-locker prompts are actually translated.

4. **#12 — Wheelchair user couldn't reach the top row (1 of 6, step 3)**
   - **Why fourth:** Same `n = 6` trap as #5: you likely tested one wheelchair user, and they were **100% blocked**. It's an accessibility/compliance barrier (and also helps shorter, older, or injured shoppers) that can be prevented in software without rebuilding the locker walls.
   - **Fix:** Add an *"accessible / lower locker"* option during online checkout and default staging assignment to bottom/middle rows first, saving top rows for overflow. *(If ops can enforce a strict "always stage low/mid first" rule as a stopgap and locker-assignment software isn't in this sprint, swap **#9** into this slot.)*

---

### Where the other 10 go (without spending these four slots)

| Bucket | Items | Why / Action |
|---|---|---|
| **Fix right after launch** *(#5 runner-up)* | **#9** order code vs. PIN (4/6; 2 failed twice) | Highest-frequency *software* error that causes real retries. Clear labels, a visual "where to find this" cue, and specific error text (or auto-detecting which code was entered). Top swap candidate if #12 is temporarily solved by staging ops. |
| **Quick config/copy pass** *(if essentially free alongside the 4)* | **#8** unpacking timeout (2/6)<br>**#6** worried "Finish" re-charges (3/6)<br>**#3** small text (4/6) | All recoverable / zero failures. Note one interaction to check: if **#8** times out mid-unpack, it can worsen **#4** — extend the timer or pause it while a door is open. For **#6**, change copy to *"Finish — already paid (no charge)."* Queue **#3** typography polish next (especially helpful with #11 glare). |
| **Non-engineering tracks** *(run in parallel before rollout)* | **#1** can't find scanner (5/6, ~40s)<br>**#11** afternoon glare (2/6)<br>**#13** 4-min help wait (1/6) | Don't spend engineering slots on physical/ops fixes. **#1** is the classic frequency trap: everyone succeeded in ~40s, and a bright arrow/sticker or bezel solves it cheaply. **#11** needs matte anti-glare film, a hood, or better screen placement at the 30 new stores. **#13** is a staffing/alert-routing SLA issue. |
| **Defer to roadmap** | **#10** printed receipt (3/6)<br>**#14** loyalty app (2/6) | Feature/hardware requests, not bugs. Adding receipt printers to 30 stores is costly — offer an email/SMS/app receipt confirmation instead. |
| **Drop** | **#7** didn't like green (2/6) | Pure aesthetic preference with zero behavioral impact. |

**Bottom line:** Two traps to avoid when presenting this back to stakeholders: **(1)** ranking by raw hit count instead of task failure, and **(2)** treating `1 of 6` as "rare" when `n = 6` only reflects who happened to be in the room. Fix the four blockers in software (#2, #4, #5, #12), handle #1 and #11 physically during rollout, and put #9 at the top of the fast-follow sprint.
