Across the **14 entries** (**8 cancellations**, **6 support tickets**), **6 of 8 cancellations** and **5 of 6 tickets** cluster around just **three systemic issues**. Only **2 cancellations** are true one-off exits, and **1 ticket** is an accidental cancellation rather than churn intent.

---

### 1. What’s Actually Driving Cancellations vs. One-Off Exits

| Category | Cancels (of 8) | Tickets (of 6) | Total (of 14) | Items | Role in Churn |
|---|---:|---:|---:|---|---|
| **Payroll export paywall / copy gap** (Gusto, ADP, CSV) | 3 | 1 | 4 | #2, #6, #10 *(Cancel)*; #14 *(Ticket)* | **#1 actual cancellation driver** — hits hard at setup or first payroll run |
| **No offline mode / poor Wi-Fi handling** | 1 | 3 | 4 | #1 *(Cancel)*; #5, #9, #12 *(Ticket)* | **#1 leading churn risk** — half of all support tickets, actively creating Friday/shift cleanup work |
| **Login & auth friction for frontline staff** | 2 | 1 | 3 | #8, #13 *(Cancel)*; #3 *(Ticket)* | **#2 actual cancellation driver** — causes staff to stop clocking in or revert to paper/wall clocks |
| **One-off / unpreventable exits** | 2 | 0 | 2 | #4 *(retiring/closing)*; #11 *(nephew prefers Excel)* | Not a systemic product or messaging problem |
| **Accidental cancel (UX mishap)** | 0 | 1 | 1 | #7 *(Ticket: meant to update card)* | Not churn intent; billing-settings UX hazard |

**Two patterns worth highlighting:**
- **Ticket count hides how big the Wi-Fi problem is.** It only shows up in 1 cancellation so far (#1), but accounts for 3 of your 6 tickets (#5, #9, #12) across core spaces (`"back run"`, `"tub room"`, `"boarding wing"`, `"isolation ward"`). Those accounts are doing manual overrides today—making them likely next-quarter cancellations if unaddressed.
- **Timing triggers cancellations.** Every payroll-related note fires *after* the customer invested effort or hit payday (`"after entering 14 staff"`, `"week two"`, `"first payroll run"`), which turns a packaging surprise into resentment (`"Feels like bait and switch."`).

---

### 2. Expectation Gaps for Marketing to Fix (Pricing, Homepage & Signup Copy)

#### A. Payroll Export & Plan Gating (Highest urgency — 4 items)
Where the mismatch lives: customers point to the **homepage** (#2), **pricing page** (#10), and **sales page** (#14).
- Exact customer phrases:
  - `"export straight to Gusto like the homepage implied"` (#2)
  - `"Feels like bait and switch."` (#2)
  - `"Pricing page just said 'Payroll-ready timecards' under the $49 box"` (#10)
  - `"Gusto sync costs $40 extra a month."` (#10)
  - `"Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."` (#6)
  - `"the button is grayed out. Your sales page didn't say I needed Plus for that."` (#14)
- **What to change:**
  1. **Replace or qualify `"Payroll-ready timecards"`** on the $49 Standard card. State plainly what Standard *does* include (e.g., manual timecard review/totals, printable summary, or whatever is actually included) and explicitly say **"Does not include Gusto/ADP export"** (and clarify whether basic CSV download is Standard or Plus—#6 suggests customers expect CSV in base).
  2. **Add a plan-tier badge/note on the homepage** wherever Gusto, ADP, or payroll export is mentioned or shown (e.g., *"Direct Gusto & ADP export — Plus plan ($89/mo)"*), instead of implying it's in the starting price.
  3. **Surface the plan requirement during signup/onboarding**, before a team enters 14 employees or runs their first payroll.

#### B. Connectivity / Offline Support (Missing disclosure — 4 items)
- Exact customer phrases:
  - `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (#9)
  - `"cinderblock kills the wifi"` (#1), `"tub room"` (#5), `"boarding wing"` (#9), `"isolation ward"` (#12)
- **What to change:**
  - Add a blunt line in your **pricing/FAQ/product page** (and onboarding checklist) stating: **ShiftPeg requires an active Wi-Fi or cellular connection to clock in/out**—it does not currently queue punches offline.
  - Prompt buyers during signup to check signal coverage in wet/back/isolation areas before rolling it out to techs and groomers. Avoid implying "clock in from anywhere" until offline mode ships.

#### C. Staff Login & Device Requirements (Missing disclosure — 3 items)
- Exact customer phrases:
  - `"weekend kennel kids"`, `"password reset link expires in 10 minutes"`, `"don't check email on shift"`, `"Is there just a 4-digit PIN?"` (#3)
  - `"older kennel manager hates smartphones"`, `"email verification loop"`, `"wall punch clock"` (#8)
  - `"Too many login hoops for part-time high schoolers cleaning cages"` (#13)
- **What to change:**
  - Clarify in signup/FAQ copy **what staff need to clock in** (e.g., personal smartphone/browser + active email access for verification and password resets) and **do not imply shared-kiosk or PIN clock-in** if it doesn't exist.
  - Add a quick setup tip on signup/onboarding warning managers to pre-test logins with part-time or less tech-comfortable staff before ditching their existing clock.

---

### 3. Copy Fixes vs. Product & Packaging Issues

Fixing copy only stops customers from *feeling misled* and weeds out bad-fit buyers earlier; it does **not** solve the underlying friction for your core ICP (independent vet clinics and kennels with cinderblock walls, wet rooms, and part-time staff).

| Theme | What Copy Can Fix | What Requires Product / Packaging / UX Changes |
|---|---|---|
| **Payroll export** (#2, #6, #10, #14) | Removes `"bait and switch"` anger by clearly labeling what’s in $49 vs. $89 before signup and on every homepage mention of Gusto/ADP. | Decide whether **CSV export** belongs in $49 Standard (keeping *direct API sync* in $89 Plus) to avoid losing buyers unwilling to pay `"+$40/mo"` `"just for a CSV"`. Also fix in-app UX: instead of an unexplained `"grayed out"` button (#14), explain the plan tier clearly before onboarding ends. |
| **Offline / Wi-Fi** (#1, #5, #9, #12) | Answers `"Does ShiftPeg work offline at all?"` up front so clinics aren't surprised after rollout. *(Trade-off: may reduce top-of-funnel conversions among kennels/clinics.)* | Offline punch queueing with local storage + auto-sync; resilient retry/error states instead of spinning/freezing; **keep sessions logged in across brief signal drops** (#5 logs groomers out mid-shift). |
| **Login / auth friction** (#3, #8, #13) | Sets realistic expectations on smartphone/email requirements during signup. *(Trade-off: may deter clinics with high-school/older staff.)* | **Shared kiosk mode with 4-digit PIN** (#3); extend password-reset expiry beyond 10 minutes or add manager-triggered/SMS resets; eliminate recurring email verification loops (#8). |
| **Accidental cancel** (#7) | Clearer button labels/warnings inside Billing Settings (UI microcopy, not marketing copy). | Separate **"Update credit card"** from **"Cancel subscription"**, add a confirmation step, and state clearly that schedules aren't immediately wiped. |
| **One-offs** (#4, #11) | Nothing needed. | Nothing needed (low-cost win at most: easy data export for departing clinics; optional Excel import/export won't hurt, though one exit doesn't justify roadmap priority). |

---

### 4. What You Still Can’t Tell From This Log Alone

Before re-pricing or reordering the roadmap, pull these missing signals:
1. **Rates & denominators:** You don't have total active customers, plan mix ($49 vs. $89), total cancellations, or total tickets for the quarter—so you can't tell whether these 14 entries are the whole quarter or a sample, nor calculate true churn rate or MRR impact.
2. **Silent churn:** Customers who cancelled without leaving a note—or staff who `"just stopped clocking in"` (#13) without their manager filing a ticket—are invisible here.
3. **Upgrade conversion vs. paywall churn (survivorship bias):** You see the 4 accounts complaining about the $49 → $89 gate, *not* how many Standard customers happily upgraded when they hit the Gusto/ADP paywall. Moving exports to $49 could cannibalize real upgrade revenue.
4. **Exact feature boundary for CSV vs. direct sync:** #2, #10, and #14 mention Gusto `"export"`/`"sync"`, while #6 says `"ADP export"` and `"just for a CSV"`. Confirm whether basic CSV export is currently gated behind Plus, or if #6 assumed ADP export and CSV were the same thing.
5. **Tenure & timing:** Only a few notes hint at tenure (`"after entering 14 staff"`, `"week two"`, `"first payroll run"`). You can't tell whether offline and login churn happens in month 1 (failed activation) or month 9 (fatigue).
6. **Clinic vs. kennel vs. plan breakdown:** Plan tier is only explicit on #2, #10, and #14 (implied on #6), and team size only appears on #2 (`14 staff`). You can't tell whether these issues hit boarding kennels harder than vet clinics, or whether $89 Plus customers are churning for different reasons.
7. **Ticket outcomes:** It’s unknown whether #3, #5, #9, #12, and #14 stayed, upgraded, built workarounds, or cancelled *after* quarter-end—or whether #7’s schedule and subscription were safely restored.
8. **Exact acquisition path & technical root cause:** You don't know which exact homepage/sales/ad variants each buyer saw, or device/OS details—especially whether #5’s mid-shift logouts are a flaky Wi-Fi issue or an overly aggressive app session-expiry bug.
