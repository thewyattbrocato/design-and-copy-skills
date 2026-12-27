**Sample:** `N = 14` entries from last quarter (`8` cancellation notes, `6` support tickets). Because these are voluntary, self-selected channels, they omit silent churners who left without writing, over-index on active friction and setup snags (tickets do not reflect happy accounts or visitors who bounced before signup), and are too small to express as percentages or treat as representative of the full customer base. All quotes below are verbatim from private channels `[internal research only — get permission or anonymize before publishing]`.

---

### 1. What is driving cancellations vs. one-off exits

`6 of 8` cancellations come from three recurring friction themes, and `5 of 6` support tickets hit those same three areas—meaning tickets are flagging the same churn risks before those accounts leave.

| Rank | Theme (copy bucket) | Total | Cancels | Tickets | Discovery / trigger moments | Verbatim anchors (exact) |
|---|---|---|---|---|---|---|
| 1 | **Payroll export locked behind `$89` Plus** (`Anxiety` + `Trigger`) | `4 of 14` | `3 of 8` (#2, #6, #10) | `1 of 6` (#14) | `"after entering 14 staff"` (#2); `"until our first payroll run"` (#6); `"till week two"` (#10) | #2: `"Signed up for the $49 plan thinking we could export straight to Gusto like the homepage implied. Found out after entering 14 staff that payroll export is locked behind the $89 Plus tier. Feels like bait and switch."` <br> #6: `"Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."` <br> #10: `"Pricing page just said 'Payroll-ready timecards' under the $49 box—didn't find out till week two that Gusto sync costs $40 extra a month."` <br> #14: `"Trying to export hours to Gusto on the $49 plan and the button is grayed out. Your sales page didn't say I needed Plus for that."` |
| 2 | **Wifi dead zones and no offline punch handling** (`Push` + `Anxiety`) | `4 of 14` | `1 of 8` (#1) | `3 of 6` (#5, #9, #12) | Back run, tub room, boarding wing, and isolation ward shifts; Friday card fixes (#1) | #1: `"Our kennel techs clock in from the back run where the cinderblock kills the wifi. App just spins and drops their punch half the time so I'm fixing timecards every Friday anyway."` <br> #5: `"Every time the groomers walk into the tub room the app loses signal and logs them out mid-shift. Had to override six missed clock-outs this week."` <br> #9: `"App freezes on the loading wheel whenever wifi dips in the boarding wing. Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` <br> #12: `"Dead zone in our isolation ward means techs can't clock in until they walk back to the lobby, which messes up shift start times."` |
| 3 | **Login, email-verification, and reset-link friction for shift staff** (`Push` + `Anxiety`) | `3 of 14` | `2 of 8` (#8, #13) | `1 of 6` (#3) | `"every Monday morning"` (#8); `"weekend"` shifts (#3); `"reset link expired twice"` (#13) | #3: `"Three of my weekend kennel kids got locked out again because the password reset link expires in 10 minutes and they don't check email on shift. Is there just a 4-digit PIN?"` <br> #8: `"My older kennel manager hates smartphones and keeps getting stuck in the email verification loop every Monday morning. Going back to our wall punch clock."` <br> #13: `"Too many login hoops for part-time high schoolers cleaning cages—reset link expired twice and they just stopped clocking in."` |

*Cross-theme note:* #5 (`"loses signal and logs them out mid-shift"`) overlaps connectivity and session authentication; it is counted once above under Theme 2 so items are not double-counted.

**One-off exits and non-voluntary event (`3 of 14` — each `1 of 14 — lead, not a pattern`):**
- **#4 [Cancel] — Business closure (`1 of 8` cancels):** `"Closing the clinic at the end of March—retiring after 28 years! Nothing wrong with ShiftPeg."` Non-controllable exit; exclude from product or copy-driven churn counts.
- **#11 [Cancel] — New hire tool preference (`1 of 8` cancels):** `"Hired my nephew to manage the front desk and he prefers doing everything in Excel."` Single stakeholder-change exit, not a recurring product/copy theme in this log.
- **#7 [Ticket] — Accidental cancellation (`1 of 6` tickets):** `"Our receptionist accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` Not a voluntary exit, but a high-stake factual UX blocker: if counted as a real cancellation it distorts churn reporting, and it signals panic about data loss.

---

### 2. Expectation gaps to fix in pricing and signup copy

The log does not include ShiftPeg's actual homepage, pricing page, or sales page text, so the middle column reflects only what customers report seeing or inferring.

| Priority & count | Exact customer wording | Implied promise (as reported) | Concrete copy shift & placement |
|---|---|---|---|
| **1. Standard vs. Plus payroll export** (`4 of 14`: #2, #6, #10, #14) | `'Payroll-ready timecards'` (#10); `"export straight to Gusto"` (#2); `"ADP export"` / `"just for a CSV"` (#6); `"Gusto sync costs $40 extra a month"` (#10); `"button is grayed out"` (#14) | Base `$49` plan includes direct Gusto/ADP export or CSV payroll export (#2, #6, #10, #14). | Replace or immediately qualify `'Payroll-ready timecards'` on the `$49` Standard card, homepage, and sales page so buyers see before onboarding staff which exports are Standard vs. Plus (`$89/mo`) and distinguish CSV download from direct sync `[confirm: exact Gusto and ADP integration type, whether CSV exists on $49, and whether Plus is $89/mo for all payroll exports]`. |
| **2. Connectivity & offline punch behavior** (`4 of 14`: #1, #5, #9, #12) | `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (#9); `"the back run"` (#1); `"the tub room"` (#5); `"the boarding wing"` (#9); `"our isolation ward"` (#12) | Silence reads as a gap—buyers cannot tell if ShiftPeg handles kennel/clinic wifi dead zones before signing up (#9). | Add a plain FAQ / setup-requirements line on the pricing and signup pages naming the clinic/kennel spaces where signal drops and stating whether punches queue offline or require active wifi/cell `[confirm: whether offline queuing exists, what happens on signal drop, and whether sessions log out]`. |
| **3. Staff clock-in & login requirements** (`3 of 14`: #3, #8, #13) | `"password reset link expires in 10 minutes"` (#3); `"don't check email on shift"` (#3); `"Is there just a 4-digit PIN?"` (#3); `"hates smartphones"` (#8); `"email verification loop"` (#8); `"Too many login hoops"` (#13) | Admins assume kennel techs and part-timers can clock in simply without constant email verification or smartphones. | State how staff actually clock in during signup/pricing (`What your staff need to clock in`): device requirement, whether email verification is needed, reset-link window, and whether PIN/shared-device mode exists `[confirm: supported clock-in methods, smartphone requirement, PIN/kiosk availability, and exact reset-link expiry]`. |
| **4. Cancel vs. update card clarity** (`1 of 14 — lead`: #7) | `"accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` (#7) | Billing page did not clearly separate card updates from cancellation or reassure users about schedule data. | Clarify button/heading copy in the billing screen and cancel confirmation step so payment updates and cancellation are unmistakable and state what happens to schedules `[confirm: schedule retention/grace period after cancellation]`. |

**Draft copy inspired by these themes** *(ready to edit once bracketed product facts are verified; no customer quote marks)*:
- **Standard (`$49/mo`) payroll line:** Includes viewable timecards for payroll review `[confirm: exact output, e.g., PDF/manual entry vs. CSV]`. Direct Gusto sync `[confirm: ADP sync or CSV status]` requires Plus (`$89/mo`).
- **Connectivity FAQ:** Built for clinics with active wifi or cell coverage `[confirm: or state offline-queue limits]`. If your back run, tub room, boarding wing, or isolation ward has dead zones, test signal there before rolling out to staff.
- **Staff clock-in FAQ:** Each employee signs in with `[confirm: email + password / smartphone app / web browser]`. We `[do / do not]` currently offer a shared-device 4-digit PIN `[confirm: PIN/kiosk status and reset-link window]`.

**Sticky verbatim phrases to keep in the internal copy brief** (for plain, non-jargon wording—not public testimonials): `"cinderblock kills the wifi"`, `"fixing timecards every Friday anyway"`, `"Feels like bait and switch."`, `"Not paying $89/mo just for a CSV."`, `"email verification loop every Monday morning"`, `"Going back to our wall punch clock."`, `"Too many login hoops for part-time high schoolers cleaning cages"`.

---

### 3. Copy fix vs. product, UX, or packaging issue

Better copy stops mismatched expectations and wasted setup time—it does **not** retain clinics that fundamentally need the missing capability.

| Problem area | What copy can fix | What requires product, UX, or packaging work |
|---|---|---|
| **Payroll export gating** (#2, #6, #10, #14) | Stops `$49` buyers from feeling tricked (`"bait and switch"`) after entering staff; sets tier expectations upfront. | **Packaging/pricing call:** #6 rejects paying `"$89/mo just for a CSV."` Only changing what lives on `$49` vs. `$89` (e.g., CSV on Standard vs. direct sync on Plus) changes whether price-sensitive clinics stay. |
| **Wifi dead zones / dropped punches** (#1, #5, #9, #12) | Answers `"Does ShiftPeg work offline at all?"` before signup so dead-zone clinics are not blindsided. | **Product engineering:** Offline punch queuing/sync, stopping loading-wheel freezes, and preventing mid-shift logouts when signal dips. Honest copy alone may *reduce* bad-fit signups without saving affected kennels. |
| **Staff login & password resets** (#3, #8, #13) | Discloses smartphone, email, and reset-link requirements before onboarding weekend or teen staff. | **Product engineering:** Shared-device/kiosk 4-digit PIN clock-in, non-email/non-smartphone options, longer reset-link expiry, and fixing the Monday email-verification loop. |
| **Accidental cancellation** (#7) | Clearer billing-screen labels and schedule-retention reassurance in the cancel dialog. | **UX/ops:** Visually separate `Update credit card` from `Cancel subscription`, add a confirmation/undo step, and flag accidental cancels out of churn reporting. |
| **Retirement & Excel preference** (#4, #11) | Nothing needed. | Nothing indicated by this log alone (external exit and unconfirmed personal preference). |

---

### 4. What we still can't tell from this log alone

- **Actual churn rate and denominator:** Total active clinics, total Standard vs. Plus accounts, trial volume, and how many customers churned silently without leaving a note.
- **Plan tier, tenure, and headcount across entries:** Only #2 (`"14 staff"`), #6 (`"first payroll run"`), #10 (`"week two"`), and #2/#6/#10/#14 (Standard `$49`) reveal plan or timing; the other entries omit tier, tenure, and staff count.
- **Ticket outcomes:** Whether accounts #3, #5, #9, #12, and #14 stayed or later churned, and whether #7's cancellation was reversed with the April schedule intact.
- **Live marketing copy vs. customer recollections:** The exact current text of the homepage, pricing box, and sales page (only `'Payroll-ready timecards'` in #10 is quoted), so we cannot verify where `"like the homepage implied"` came from.
- **Confirmed product and packaging facts:** Whether Gusto is a direct sync or CSV, whether ADP is supported at all (and on which tier), what Standard's payroll output actually is, whether any offline queuing or PIN/kiosk option exists, and exact session-timeout / reset-link expiry settings.
- **`$49 → $89` upgrade lift vs. churn loss:** How many clinics upgraded smoothly to Plus for payroll export compared with those who cancelled over it.
- **Vet clinics vs. pet-boarding kennels:** Whether dead-zone and high-school/weekend-staff issues cluster in kennels specifically or span both segments equally.
- **Unstated reason behind #11 (Excel):** Whether the nephew who `"prefers doing everything in Excel"` hit an unspoken feature gap or cost snag, or simply prefers spreadsheets.
- **Pre-signup bounce reasons:** Visitors who saw `'Payroll-ready timecards'` or could not find offline answers and left before ever creating an account.

- Get explicit customer permission or anonymize details before quoting any private cancellation note or support ticket publicly.
- Next step: pull the live homepage/pricing copy, link these 14 records to plan tier and current retention status (checking total active accounts and silent churners), and add neutral post-cancel/pre-signup prompts before running copy changes.
