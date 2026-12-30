**Sample:** `N = 14` supplied items from last quarter (`8` cancellation notes, `6` support tickets). Self-selected vocal slice with nonresponse bias: misses silent churners who left without writing, customers tolerating workarounds, and prospects who bounced before signup; support tickets over-index on operational friction. Counts are written as `n of N` because `N = 14` is too small for percentages or broader extrapolation.

## 1. What Is Driving Cancellations vs. One-Off Exits

**6 of 8 cancellations** (and **5 of 6 tickets**) cluster into three recurring themes. Ranked by cancellations first, then total recurrence and operational stake:

1. **Payroll export paywall / $49 Standard vs. $89 Plus expectation gap — `3 of 8 cancels`, `1 of 6 tickets` (`4 of 14 items`)**
   - *Copy bucket:* Anxiety (broken pricing promise) + Trigger (setup/first payroll run).
   - *Stake:* High — buyers feel misled after investing setup time (`"after entering 14 staff"`), hit a hard block at payroll, and balk at paying $40/mo more. Gusto appears in `3 of 4` items (#2, #10, #14); ADP/CSV in `1 of 4` (#6).
   - *Exact wording:*
     - #2 `[Cancel]`: `"Signed up for the $49 plan thinking we could export straight to Gusto like the homepage implied. Found out after entering 14 staff that payroll export is locked behind the $89 Plus tier. Feels like bait and switch."`
     - #6 `[Cancel]`: `"Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."`
     - #10 `[Cancel]`: `"Pricing page just said 'Payroll-ready timecards' under the $49 box—didn't find out till week two that Gusto sync costs $40 extra a month."`
     - #14 `[Ticket]`: `"Trying to export hours to Gusto on the $49 plan and the button is grayed out. Your sales page didn't say I needed Plus for that."`

2. **Login, password-reset, and smartphone friction for shift staff — `2 of 8 cancels`, `1 of 6 tickets` (`3 of 14 items`)**
   - *Copy bucket:* Push (recurring shift lockouts) + Sticky phrases.
   - *Stake:* High — blocks hourly, part-time, and smartphone-averse staff (`"weekend kennel kids"`, `"part-time high schoolers cleaning cages"`, `"older kennel manager"`), stops clock-ins altogether, and pushes one buyer back to a `"wall punch clock"`.
   - *Exact wording:*
     - #8 `[Cancel]`: `"My older kennel manager hates smartphones and keeps getting stuck in the email verification loop every Monday morning. Going back to our wall punch clock."`
     - #13 `[Cancel]`: `"Too many login hoops for part-time high schoolers cleaning cages—reset link expired twice and they just stopped clocking in."`
     - #3 `[Ticket]`: `"Three of my weekend kennel kids got locked out again because the password reset link expires in 10 minutes and they don't check email on shift. Is there just a 4-digit PIN?"`

3. **Weak wifi / dead-zone clock-in drops — `1 of 8 cancels`, `3 of 6 tickets` (`4 of 14 items`)**
   - *Copy bucket:* Push (dropped punches, forced manual edits) + Anxiety (site silence on offline support).
   - *Stake:* High churn risk — tied for largest total volume (`4 of 14`) and is the **largest active ticket cluster (`3 of 6`)**. Every mention names a normal vet/kennel dead zone (`"back run where the cinderblock kills the wifi"`, `"tub room"`, `"boarding wing"`, `"isolation ward"`) that leaves managers manually fixing timecards or shifts.
   - *Exact wording:*
     - #1 `[Cancel]`: `"Our kennel techs clock in from the back run where the cinderblock kills the wifi. App just spins and drops their punch half the time so I'm fixing timecards every Friday anyway."`
     - #5 `[Ticket]`: `"Every time the groomers walk into the tub room the app loses signal and logs them out mid-shift. Had to override six missed clock-outs this week."`
     - #9 `[Ticket]`: `"App freezes on the loading wheel whenever wifi dips in the boarding wing. Does ShiftPeg work offline at all? Couldn't find anything about this on your site."`
     - #12 `[Ticket]`: `"Dead zone in our isolation ward means techs can't clock in until they walk back to the lobby, which messes up shift start times."`

**One-off exits and non-churn noise (`2 of 8 cancels`, `1 of 6 tickets` — `3 of 14 items`):**
- **Clinic closure / retirement — `1 of 8 cancels` (#4):** `"Closing the clinic at the end of March—retiring after 28 years! Nothing wrong with ShiftPeg."` External exit; exclude from product/copy prioritization.
- **Spreadsheet preference after staff turnover — `1 of 8 cancels` (#11, `lead, not a pattern`):** `"Hired my nephew to manage the front desk and he prefers doing everything in Excel."` Single mention; worth tracking only if Excel replacements recur.
- **Accidental cancel click — `1 of 6 tickets` (#7, non-exit UI incident):** `"Our receptionist accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` Not churn intent; make sure billing records do not count this as a cancelled customer.

## 2. Expectation Gaps to Fix in Pricing & Signup Copy

| Buyer wording (exact) | Current company wording | Suggested copy shift (draft direction, not customer quotes) | Copy slot |
|---|---|---|---|
| `'Payroll-ready timecards'` read as `"export straight to Gusto"`, `"ADP export"`, `"Gusto sync"` (#2, #6, #10, #14; `4 of 14`) | Pricing page: `'Payroll-ready timecards'` under the $49 box (#10); homepage/sales page implied Gusto included (#2, #14 — exact live text not supplied) | Replace Payroll-ready timecards on the $49 card with what Standard actually outputs, and list Gusto/ADP/CSV explicitly inside the $49 vs. $89 comparison matrix—plus an inline tier tag beside any payroll mention on the homepage/sales page `[confirm: exact $49 Standard vs. $89 Plus export matrix — CSV download vs. direct Gusto/ADP sync]` | Homepage, sales page, $49 vs. $89 pricing cards, signup checkout |
| `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` / `"cinderblock kills the wifi"` / `"tub room"` / `"isolation ward"` (#1, #5, #9, #12; `4 of 14`) | Silent on offline behavior (`"Couldn't find anything about this on your site"`, #9) | Add a plain FAQ and signup line naming connectivity requirements in back runs, tub rooms, boarding wings, and isolation wards (state clearly if offline punching is queued or requires live wifi/cell) `[confirm: whether any offline punch queueing or session caching exists]` | Pricing FAQ, technical requirements, onboarding checklist |
| `"older kennel manager hates smartphones"` / `"reset link expires in 10 minutes"` / `"Is there just a 4-digit PIN?"` (#3, #8, #13; `3 of 14`) | No site copy quoted in log; buyers appear to assume simpler shift-floor clock-in | State directly how staff clock in on shift—whether every worker needs a smartphone and personal email, how password resets work, and whether a shared kiosk or 4-digit PIN is available `[confirm: device/email requirement, actual reset-link expiry, and whether PIN or kiosk clock-in exists]` | Feature page, FAQ, signup onboarding step |

*Note on copy job:* Fixing these phrases addresses **expectations before signup**—stopping `"bait and switch"` anger and wasted setup—rather than pitching features ShiftPeg may not have.

## 3. What Copy Can Fix vs. What Is a Product Issue

| Theme | What copy / pricing page can fix | What is a product, pricing, or UX issue |
|---|---|---|
| **Payroll export paywall** (#2, #6, #10, #14) | Remove `'Payroll-ready timecards'` ambiguity; label Gusto, ADP, and CSV tier availability upfront on homepage, sales page, and $49 card so wrong-fit clinics don't onboard 14 staff before finding out. | Packaging decision on whether CSV / basic export belongs in $49 Standard vs. $89 Plus (`"Not paying $89/mo just for a CSV"`, #6); surfacing the Plus requirement *before* staff import instead of showing a `"grayed out"` button at payroll run (#14). |
| **Weak wifi / dead zones** (#1, #5, #9, #12) | Tell clinics upfront how ShiftPeg behaves when wifi drops in cinderblock runs, tub rooms, boarding wings, and isolation wards so they can plan coverage or decide fit before buying. | Real offline reliability: queueing punches locally, stopping mid-shift logouts (`"logs them out mid-shift"`, #5), and preventing loading-wheel freezes (`"App just spins and drops their punch half the time"`, #1). Copy alone won't keep these clinics from leaving. |
| **Login & auth friction** (#3, #8, #13) | Set clear expectations on smartphone/email requirements and staff onboarding steps before signup. | Shift-floor auth design: extending/replacing 10-minute email reset links (#3), fixing the `"email verification loop"` (#8), and evaluating a shared kiosk or 4-digit PIN for part-time/non-smartphone staff (#3, #8, #13). |
| **Accidental cancel** (#7) | Microcopy distinguishing billing updates from cancellation (`Update payment method` vs. `Cancel subscription`). | Information architecture / UI separation, destructive-action confirmation, and safe recovery so an accidental click cannot wipe an April schedule. |
| **One-off exits** (#4, #11) | Nothing needed. | Nothing needed (retirement; nephew's Excel preference). |

## 4. What We Still Can't Tell From This Log Alone

- **Actual churn rate and denominator:** Total active customers, total cancellations, total support tickets last quarter, and plan mix ($49 Standard vs. $89 Plus) are missing—we don't know if these 8 cancels are all cancels or a sample.
- **Silent churn & bounced prospects:** Customers who cancelled without leaving a note, or shoppers who left the pricing page or abandoned onboarding after seeing `'Payroll-ready timecards'` or the grayed-out button.
- **Exact live marketing copy:** Only `'Payroll-ready timecards'` (#10) is quoted directly; homepage/sales page claims in #2, #9, and #14 are buyer paraphrases.
- **Confirmed product specs:** Exact feature split between $49 Standard and $89 Plus (CSV vs. direct Gusto/ADP sync), whether offline punching exists at all, whether the 10-minute reset link (#3) is universal, and whether accidental cancel #7 was reversed.
- **Ticket outcomes:** Whether accounts behind the 6 tickets (#3, #5, #9, #12, #14) subsequently upgraded to $89, stayed as frustrated accounts, or cancelled after this log snapshot.
- **Willingness to pay vs. surprise anger:** Whether payroll-export cancellers rejected $89/mo strictly on budget (`"Not paying $89/mo just for a CSV"`, #6) or primarily because the paywall arrived after setup (`"after entering 14 staff"`, #2)—and whether payroll tools beyond Gusto and ADP also matter.
- **Clinic vs. kennel split & purchase triggers:** How many items come from vet clinics vs. boarding kennels, team sizes, and what originally motivated happy buyers to sign up (cancel/ticket logs supply zero positive `Pull` data).
- **Hidden friction behind terse exits:** Whether #11 (nephew prefers Excel) hides an unmentioned setup snag or is purely a personal tool preference.

- Treat all 14 items as internal research only—get explicit permission or anonymize before publishing any verbatim quote from cancellation notes or support tickets.
- Next human step: audit the live homepage, sales page, and pricing page against the actual $49/$89 feature matrix, and pull full quarterly cancel/ticket totals (including silent churn) before shifting roadmap or pricing.
