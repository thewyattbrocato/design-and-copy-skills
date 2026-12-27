**Bottom line:** Of the 8 cancellations in this log, **6 are preventable/systemic** and **2 are one-off exits** (#4, #11). The ranking flips between cancellations and support tickets: **payroll export gating** drives the most actual cancellations (3 of 8), while **connectivity/dead-zone failures** drive the most support tickets (3 of 6)—making them an active churn risk to watch. One ticket (#7) isn’t churn intent at all; it’s an accidental cancel.

*(Sample is 14 entries total: 8 `[Cancel]` and 6 `[Ticket]`.)*

---

### 1. Cancellations vs. Tickets vs. One-Off Exits

| Driver | Cancels (of 8) | Tickets (of 6) | Total (of 14) | Key Pattern |
| :--- | :---: | :---: | :---: | :--- |
| **Payroll export / $89 tier surprise** | **3** (#2, #6, #10) | **1** (#14) | **4** | Buyers sign up for $49 Standard assuming Gusto/ADP export is included, then discover the $89 Plus paywall after setup (#2), in week two (#10), or at first payroll (#6, #14). |
| **Dead-zone connectivity / no offline resilience** | **1** (#1) | **3** (#5, #9, #12) | **4** | Signal drops in cinderblock runs, tub rooms, boarding wings, and isolation wards cause spinning/dropped punches (#1, #9), mid-shift logouts (#5), and lobby walk-backs (#12). |
| **Login, email & reset-link friction** | **2** (#8, #13) | **1** (#3) | **3** | Shift staff who don't check email or use smartphones get blocked by 10-minute reset links (#3, #13) and email verification loops (#8), pushing clinics back to wall clocks or missed punches. |
| **One-off / non-systemic exits** | **2** (#4, #11) | **0** | **2** | Retirement/clinic closure (#4: `"Nothing wrong with ShiftPeg."`) and a new front-desk hire's tool preference (#11: `"prefers doing everything in Excel"`). |
| **Billing / cancel UI confusion** | **0** | **1** (#7) | **1** | Accidental click on cancel instead of updating a credit card—not an intentional exit. |

**Cross-link to note:** Connectivity drops (#5: `"loses signal and logs them out mid-shift"`) compound login friction (#3, #8, #13). Whenever a dead zone forces a re-login, non-email staff hit the auth wall again. *(Kept separate in the table so counts sum to 14.)*

---

### 2. Expectation Gaps for Marketing (Pricing, Homepage & Signup Copy)

Put limits directly beside the claims and prices at equal visual weight—not tucked into fine print or discovered inside the app after setup. Bracketed items mark product facts to confirm before publishing.

1. **Standard ($49/mo) vs. Plus ($89/mo) payroll export *(Highest priority — 3 cancels, 1 ticket)***
   - **Customer phrases:** `"Payroll-ready timecards"` (#10), `"export straight to Gusto like the homepage implied"` (#2), `"ADP export wasn't in the base plan"` (#6), `"Gusto sync costs $40 extra a month"` (#10), `"Feels like bait and switch."` (#2), `"after entering 14 staff"` (#2), `"the button is grayed out"` (#14), `"Your sales page didn't say I needed Plus for that."` (#14).
   - **What to fix:**
     - Drop or define `"Payroll-ready timecards"` in the **$49/mo Standard** box on the pricing page. Replace it with what Standard actually outputs (`[e.g., manual timecard review/totals only — no Gusto/ADP export or CSV]`).
     - Audit the homepage and sales page so Gusto/ADP mentions explicitly sit beside **`$89/mo Plus ($40/mo more than Standard)`** and name the exact mechanism (`[API sync vs. formatted CSV export]`).
     - Surface the plan limit **during signup, before staff entry**, instead of surprising users with a grayed-out export button on payroll day.
   - **Honest draft direction (fill brackets with verified facts):**
     - Standard — `$49/month`: `Scheduling and timecards. [Confirm exact export: e.g., manual totals only / printable PDF / basic CSV — direct Gusto and ADP export are NOT included.]`
     - Plus — `$89/month`: `Everything in Standard, plus direct [Gusto and ADP sync / formatted payroll CSV export] (+$40/month vs. Standard).`

2. **Wi-Fi dependency & offline behavior *(1 cancel, 3 tickets)***
   - **Customer phrases:** `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (#9), `"where the cinderblock kills the wifi"` (#1), `"tub room"` (#5), `"boarding wing"` (#9), `"isolation ward"` (#12).
   - **What to fix:** Add a plain line in the pricing FAQ and onboarding checklist stating how the app behaves when signal dips (`[e.g., "Requires an active Wi-Fi or cellular connection to clock in/out; punches do not save offline"]`). Calling out typical clinic/kennel dead zones helps buyers plan router/tablet placement before rollout instead of finding out during Friday payroll fixes.

3. **Device & email requirements for frontline staff *(2 cancels, 1 ticket)***
   - **Customer phrases:** `"hates smartphones"` (#8), `"email verification loop"` (#8), `"password reset link expires in 10 minutes"` (#3), `"don't check email on shift"` (#3), `"Is there just a 4-digit PIN?"` (#3), `"wall punch clock"` (#8).
   - **What to fix:** Until a non-email login exists, disclose up front in signup/setup that each employee needs `[smartphone/device + active email access to sign in and reset passwords]`. Don't frame ShiftPeg as a drop-in swap for a wall punch clock if staff don't carry phones or check email on shift.

4. **Billing vs. cancellation & schedule safety *(1 ticket — in-app microcopy)***
   - **Customer phrase:** `"accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` (#7).
   - **What to fix:** Clarify the confirmation modal and help text with the true data-retention policy (`[e.g., "Canceling stops future billing; your existing schedules stay read-only/recoverable for X days"]`).

---

### 3. Copy Fixes vs. Product, UX & Packaging Issues

Clearer copy reduces `"bait and switch"` anger and filters out bad-fit signups; it **cannot** fix broken workflows once a clinic is onboarded.

- **Copy can fix (fast, low effort):**
  - Clarifying `"Payroll-ready timecards"` and tying Gusto/ADP explicitly to `$89/mo Plus` on homepage, pricing, sales page, and pre-setup onboarding.
  - Publishing honest Wi-Fi/offline expectations on the site and onboarding checklist.
  - Publishing honest device/email login requirements up front.
  - Improving billing-screen labels and cancellation reassurance microcopy.

- **Product & UX issues (copy cannot fix):**
  - **Offline/poor-signal handling (#1, #5, #9, #12):** Local punch queuing with retry/sync on reconnect, eliminating infinite loading spinners, and stopping signal drops from logging staff out mid-shift.
  - **Shift-worker authentication (#3, #8, #13):** A shared-device/kiosk **4-digit PIN** option, fixing the recurring email verification loop, and replacing or lengthening the 10-minute email password-reset link.
  - **Billing / cancel UX (#7):** Separating `"Update credit card"` from `"Cancel subscription"`, adding clear confirmation friction, and preventing accidental data loss or fear of it.

- **Pricing/packaging decision (copy reduces surprise, not necessarily price pushback):**
  - Comments like `"Not paying $89/mo just for a CSV."` (#6) signal a **perceived-value gap**, not just a copy gap. Even with clear copy, clinics that only want a CSV export may refuse to pay $40/mo extra unless ShiftPeg either includes basic CSV export in Standard (saving automated sync for Plus) or makes the other Plus differentiators compelling.

- **Not solvable by copy or product:**
  - Clinic closure/retirement (#4). Note on #11: a new manager preferring Excel is primarily a one-off habit/preference exit, though smooth onboarding sometimes helps retain new decision-makers.

---

### 4. What We Still Can't Tell From This Log Alone

- **Actual rates & denominators:** Total active customers, total new signups, and whether these 14 entries are *all* cancellations/tickets from last quarter or a hand-picked sample.
- **Plan mix & conversion math:** Which plan accounts #1, #3–#5, #7–#9, and #11–#13 were on; how many Standard users hit the grayed-out button and *upgrade* to $89 vs. cancel; and what share of Standard clinics actually need Gusto/ADP.
- **Post-ticket outcomes:** Whether the 6 ticket accounts (#3, #5, #7, #9, #12, #14)—especially the 3 connectivity tickets—stayed, upgraded, or churned later.
- **Exact current product capabilities:** Whether Standard includes *any* CSV export (#6 says `"CSV"`, #10 says `"Gusto sync"`), what else Plus includes beyond payroll export, whether offline queuing or kiosk PIN mode exists anywhere, and what actually happens to schedules on cancel.
- **Account context & revenue impact:** Tenure at cancellation (only #2, #6, and #10 give timing clues), MRR lost/refunded, monthly vs. annual billing, business type split (vet clinic vs. kennel vs. grooming), device/OS mix (personal phones vs. shared tablets), and whether connectivity failures are pure dead zones or app bugs triggered by brief dips.
- **Actual live copy & flow:** We haven't seen the homepage, pricing page, sales page, signup steps, grayed-out button modal, or billing settings—only customers' descriptions of them.
- **Hidden cause in #11:** Whether `"prefers doing everything in Excel"` was purely personal habit or hid an unmentioned setup/usability complaint.
