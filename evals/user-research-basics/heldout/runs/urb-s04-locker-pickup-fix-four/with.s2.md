## The four to fix

Prioritize the **four task-blocking failures** over higher-count frictions and requests. At 6 sessions, raw counts are a sorting aid, not a population rate; a blocker that stops 1 or 2 shoppers from getting paid groceries scales into lost items, refunds, and staff load across 30 more stores.

1. **#4 — Shoppers missed chilled items in a separate locker** *(3 of 6, step 4; 2 of 6 went home without their frozen items — blocking and common; observed directly across several people)*
   - **Why it's #1:** Highest-frequency failure and the worst kind—silent. Unlike a visible error, those two shoppers left believing their pickup was complete. (Note: the log says "chilled" in the issue and "frozen" in the outcome; how the third shopper resolved it isn't recorded.)
   - **Plausible causes & smallest changes to test:**
     - Assumption that one order uses one locker → show all compartments for the order on one progress screen ("1 of 2" / "2 of 2") and don't show the done state until every door is opened.
     - Second door isn't clearly cued → require an explicit step to open the chilled/frozen compartment instead of a single "Finish" action.
     - Unclear which bay opened → display a clear bay number/zone cue when advancing to the next door (verify first whether doors open together or sequentially `[to collect]`).

2. **#2 — Locker door opened, but the screen showed an error** *(2 of 6, step 3; both walked away without their bags until staff helped — blocking and common; observed directly across several people)*
   - **Why it's #2:** Causes total order abandonment unless staff intervene, and risks bags left behind in an unlocked bay. On a core pickup step, a false failure breaks trust immediately.
   - **Plausible causes & smallest changes to test:**
     - State mismatch/race condition between latch-release and UI confirmation → wait on the actual open event before rendering an error screen.
     - Network/sensor drop after firing the open command → show an accurate prompt ("Check door X; retry if it stayed closed") instead of a generic failure.
     - Faulty hardware sensor on specific bays → check logs first to see if both events hit the same bay `[to collect]`.

3. **#12 — Wheelchair user couldn't reach the top row of lockers** *(1 of 6, step 3; needed staff — blocking and rare in sample; observed directly in one session)*
   - **Why it's #3:** Complete physical block on a core step, and the sample likely undercounts it—if only one wheelchair user was tested, this was a blocker for everyone in that group (and can also affect shorter shoppers or others with limited reach). Fix the assignment logic before deploying to 30 more stores, and check local accessibility requirements `[to collect]`.
   - **Plausible causes & smallest changes to test:**
     - Orders assigned without reach preference → add a lower-row/accessible-height option at checkout or on the order profile that restricts assignment to reachable rows.
     - Staff load top rows arbitrarily → enforce lower-row-first rules in the picker/loading UI (requires store ops compliance too).
     - No fallback if a shopper arrives to a high bay → add a priority staff-assist flag at the kiosk (stopgap only; doesn't make pickup self-service).
   - *Scope note:* If engineering can only change kiosk UI and cannot touch order-routing/assignment software before rollout, hold #12 as a **non-negotiable rollout gate** via ops/layout and give engineering slot #4 to **#9** (below).

4. **#5 — Language choice hidden behind a tiny globe icon** *(1 of 6, step 0; gave up and went to the counter — blocking and rare in sample; observed directly in one session)*
   - **Why it's #4:** Total abandonment before step 1—the shopper never entered the flow. Because we don't know how many of the 6 needed another language `[to collect]`, 1 of 6 may seriously understate the impact across 30 stores. It is also likely the cheapest software fix on the list.
   - **Plausible causes & smallest changes to test:**
     - Small unlabeled icon goes unrecognized → replace it with a large, text-labeled selector (showing each supported language in its own script) directly on the start screen.
     - Low-contrast corner placement (compounded by small text #3 and glare #11) → move it beside the primary Start control with high contrast and a larger tap target.

---

## What waits (and why)

### Next engineering queue — moderate/common or recurring minor (nobody failed)

| Item | Count & step | Classification | Why it waits / cheap option |
|---|---|---|---|
| **#9** Order code vs. PIN mix-up | 4 of 6, step 1 (2 did it twice) | Moderate friction (recovered) | Top runner-up. Highest-impact non-blocker; rename/match labels to the confirmation email and show an example or format hint before adding instructions. |
| **#1** Couldn't find scanner | 5 of 6, step 1 (~40s, all found it) | Moderate friction (recovered) | Highest count, but everyone succeeded and first-visit hunting may fade for repeat shoppers. Test a cheap physical arrow/decal/lit bezel at the scanner before spending an engineering slot. |
| **#8** Timeout while unpacking | 2 of 6, step 4 (had to rescan) | Moderate friction (recovered) | Annoying with hands full; extend or pause the idle timeout while a door is open in the next release. |
| **#3** Text was small | 4 of 6, all steps (nobody failed) | Minor, **recurring** | Doesn't block on its own, but hits every screen on every visit and compounds #1, #5, #9, and glare (#11). Prioritize in the next typography/layout pass—recurring minor issues erode trust together. |
| **#6** Worried "Finish" charges again | 3 of 6, step 5 (hesitated, all finished) | Minor anxiety (recovered) | Cheap copy fix (e.g., rename the button and/or drop unnecessary charge ambiguity) to bundle into the next release. |

### Not pure engineering fixes — route to store ops / hardware

- **#11 — Afternoon screen glare** *(2 of 6, step 1):* Physical/environment issue. Check screen placement, awning/shade, brightness, or anti-glare film across the 30 new stores before mounting; software high-contrast mode only partially helps.
- **#13 — Help button took 4 minutes** *(1 of 6):* Staffing/ops SLA issue (though software can confirm the alert was received/escalated). Fixing #2, #5, and #12 also reduces how often shoppers press it.

### Preferences and feature requests — separate backlog (not usability bugs)

- **#10 — Wanted a printed receipt** *(3 of 6, after finishing):* Feature request, and hardware-dependent (may need a receipt printer). Check whether the existing digital/email receipt already covers the need `[to collect]`.
- **#14 — Loyalty app integration** *(2 of 6):* Feature request; not a pickup failure.
- **#7 — Didn't like the green color** *(2 of 6):* Pure preference, not a usability finding.

---

## Limits of this log & cheapest next check

- **Thin notes, single store:** Six one-line entries from one store give no quotes, exact task wording, participant mix (how many used wheelchairs, needed another language, had chilled/frozen items, visited in the afternoon, or were first-time users), or whether the same shoppers hit multiple issues. Don't extrapolate these counts to all 30 stores.
- **Cheapest check before building:** Pull pilot-store records (error/bay logs for #2, missing-item complaints/refunds for #4, staff-assist counts for #5 and #12) and check kiosk hardware, lighting, and shopper language mix across the 30 rollout sites `[to collect]`.
- **Retest after fixing:** Run a fresh round with 5 to 8 new shoppers—including at least one who needs another language, one wheelchair or limited-reach user, and orders with chilled/frozen items—against pre-set pass rules (nobody leaves without items, no error screen after an open door, language selector found unassisted).

*Assumption:* Engineering can take four software/logic changes (including locker-row assignment), and the decision goal is safe, unassisted order pickup before rolling out to 30 stores.
*What a human must do:* Pull the pilot store's logs, verify site hardware/accessibility/language conditions across the 30 stores, and recruit, consent, and run the retest sessions with new shoppers.
