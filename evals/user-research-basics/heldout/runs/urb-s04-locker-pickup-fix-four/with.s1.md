**Fix these four: #2, #4, #5, and #12.**

All four **stopped shoppers from finishing a core pickup on their own** — either sending them away without their groceries or forcing staff rescue. In a 6-person round, **task blockers outrank raw frequency**: an item that hits 1 of 6 here (like #5 or #12) often reflects how few shoppers in that group were in the room, not how rarely it will happen across 30 stores.

### The four engineering fixes (in order)

1. **#2 — Locker door opened, screen showed an error (2 of 6, step 3; both walked away without their bags until staff helped)** · *Observed directly; blocking and common*
   - **Why now:** False failure state causing complete pickup abandonment and staff rescues.
   - **Plausible causes:** Latch/sensor state timed out before reporting open; a secondary call (logging/receipt) failed after unlock and surfaced a generic error; transient network hiccup treated as unlock failure.
   - **Smallest changes to evaluate:** Separate door-unlock status from non-critical logging errors; wait/poll latch state before showing an error; if state is ambiguous, default to telling the shopper the door may be open before assuming failure. Check pilot logs for those 2 sessions first.

2. **#4 — Didn't notice chilled items are in a separate locker (3 of 6, step 4; two went home without their frozen items)** · *Observed directly; blocking and common*
   - **Why now:** Worst failure in the set — silent partial failure. Shoppers left believing they were done, creating spoiled-food loss, refunds, and lost trust across 30 stores.
   - **Plausible causes:** Flow allows finishing before all assigned lockers open; pickup isn't framed as multiple lockers upfront; the second locker unlocks/highlights after attention is on unloading the first.
   - **Smallest changes to evaluate:** Default the flow to require opening/acknowledging each locker in sequence before showing Finish; state total locker count at the start (e.g., regular + chilled); highlight the next locker location immediately after the first door closes.

3. **#5 — Language choice hidden behind a tiny globe icon (1 of 6, step 0; gave up and went to the counter)** · *Observed directly; blocking, single-session lead in a high-impact group*
   - **Why now:** Total abandonment before step 1. We don't know how many of the 6 needed another language; across 30 stores, hiding language selection locks out an entire segment on entry.
   - **Plausible causes:** Icon-only control isn't recognized; icon size/placement misses shoppers scanning step 0 (possibly compounded by #3 small text).
   - **Smallest changes to evaluate:** Replace the hidden icon with visible, named language buttons directly on step 0 (remove the extra tap rather than adding instructions). Pull store/order language demand to decide which buttons appear.

4. **#12 — Wheelchair user couldn't reach the top row of lockers (1 of 6, step 3; needed staff)** · *Observed directly; blocking, single-session lead in a high-impact group*
   - **Why now:** Physical task failure, staff dependency, and accessibility/compliance exposure across 30 new stores. We don't know how many of the 6 used a wheelchair or had limited reach.
   - **Plausible causes:** Assignment logic puts orders in top rows even when lower/middle rows are free; no way to request accessible height before staff load the locker; too few reachable bays at the pilot store.
   - **Smallest changes to evaluate:** Default assignment software to fill lower/middle reachable rows first and use top rows only for overflow; add an accessible-height preference at online checkout so staff load low before arrival (a kiosk toggle at step 1 can't move already-loaded bags).
   - **Scope swap:** If these four slots cover *only* kiosk UI and cannot touch locker-assignment or checkout software, route #12 to the assignment/physical-install track before the 30 walls go in (do not drop it) and put **#9** in the fourth kiosk slot.

### Where the other 10 go

| Item | Count (of 6) | Triage | Why not top four / where it goes |
|---|---|---|---|
| **#9** Confused order code with PIN (two did it twice) | 4 of 6 (step 1) | **#5 runner-up** (moderate, common) | No abandonment or staff rescue logged. First swap if #12 is outside kiosk scope. Check whether the confirmation email/text uses the same labels as the screen; consider renaming or accepting either format. |
| **#1** Couldn't find where to scan order code (~40s) | 5 of 6 (step 1) | **Next round / physical cue** (slows, common) | Highest count, **all 6 found it**. Don't burn a software slot when a physical arrow/decal/LED bezel around the scanner may fix it cheaply; re-check if still slow. |
| **#3** Text was small | 4 of 6 (all steps) | **Next round** (recurring minor) | Nobody failed, though it recurs on every step and likely compounds #5 and #11. Bundle into the next UI readability pass. |
| **#8** Screen timed out while unpacking, had to rescan | 2 of 6 (step 4) | **Next round** (slows, moderate) | Disruptive rework; extend or pause timeout while a door is open. Also check whether a timeout can cut off the chilled-locker prompt (#4). |
| **#6** Worried "Finish" would charge again | 3 of 6 (step 5) | **Low-cost copy tweak** (hesitation) | All 6 finished. Rename the button / state already paid in a wording pass rather than spending an engineering slot. |
| **#11** Afternoon glare on screen | 2 of 6 (step 1) | **Rollout / site check** (environment) | Hardware/siting issue (anti-glare film, hood, screen tilt, brightness) to audit across the 30 store layouts — afternoon sessions may also be underrepresented here. |
| **#13** Help button took 4 minutes | 1 of 6 | **Operations / check alert log** | Staffing SLA, not core UI — though it worsens #2, #5, and #12. Verify the alert actually fired immediately and wasn't delayed by software. |
| **#7** Didn't like the green color | 2 of 6 | **Preference** (not a finding) | Aesthetic preference; park it. |
| **#10** Wanted a printed receipt | 3 of 6 (after finishing) | **Feature / hardware request** | Happens after completion. Ask *why* (proof, item check, records) before buying printers for 30 stores. |
| **#14** Loyalty app integration | 2 of 6 | **Feature request** | Post-rollout roadmap item, not a launch blocker. |

### Evidence limits and cheapest next step

- **What these notes limit:** One-line logs from 6 sessions don't show how shoppers were recruited, how many were first-time vs repeat users, how many sessions ran in the afternoon, how many needed another language or used a wheelchair, or whether anyone hit a hard error after typing the wrong code in #9. Six sessions catch common issues; they do not guarantee you found most problems.
- **Cheapest checks before coding:** Pull pilot backend logs for the #2 error sessions and the #13 help alert timestamp; check the exact wording of the order-confirmation message (#9); check how often lower/middle lockers were empty when top rows were assigned (#12).
- **Retest after fixing:** Run **5 to 8 new shoppers** (not the original 6) — deliberately include non-default-language shoppers, at least one wheelchair user or someone with limited reach, and an afternoon session. Set pass rules before testing (zero false-error walkaways, zero missed chilled lockers, step-0 language switched unassisted, accessible-height order retrieved without staff).

*Assumptions:* Prioritizing failed pickups and staff rescues before the 30-store rollout, and assuming engineering can modify locker-assignment logic alongside the kiosk UI.
*Human actions required:* Pull the pilot logs and store-layout/language records, build the chosen fixes, recruit and consent 5–8 new shoppers for the retest, and run the rollout site/ops checks for #11 and #13.
