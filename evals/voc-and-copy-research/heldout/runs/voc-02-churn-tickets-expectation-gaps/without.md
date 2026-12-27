Of the **14 logged items** (**8 cancellations**, **6 support tickets**), **6 of 8 cancellations** and **5 of 6 tickets** come from three repeatable drivers—not one-off churn.

### 1. What’s actually driving cancellations vs. one-off exits

| Category | Items | Cancels (of 8) | Tickets (of 6) | Readout |
| --- | --- | :---: | :---: | --- |
| **Payroll export gated behind Plus ($89)** | #2, #6, #10, #14 | **3** (#2, #6, #10) | 1 (#14) | **#1 driver of actual cancellations.** All 4 buyers discovered the $40/mo jump *after* onboarding effort (entering 14 staff, week two, first payroll run, or clicking a grayed-out export button). |
| **Login & email-verification friction** | #3, #8, #13 | **2** (#8, #13) | 1 (#3) | **#2 driver of cancellations.** Affects weekend/part-time hourly staff and non-smartphone managers who don’t check email on shift. |
| **Dead-zone / offline failures** | #1, #5, #9, #12 | 1 (#1) | **3** (#5, #9, #12) | **#1 source of active support tickets (churn risk).** Happens in normal vet/kennel spaces (cinderblock back run, tub room, boarding wing, isolation ward). |
| **One-off exits** | #4, #11 | 2 (#4, #11) | 0 | **Not systemic.** #4 is unavoidable (retiring/closing clinic); #11 is a staffing/tool-preference shift (nephew prefers Excel). |
| **Accidental cancel (UX error)** | #7 | 0 | 1 (#7) | **Not churn intent.** Receptionist tried to update a credit card and hit cancel instead. Verify this wasn’t counted in reported churn. |

**Important compounding link:** Ticket #5 (`"loses signal and logs them out mid-shift"`) connects connectivity failures directly to login friction. When weak Wi-Fi kicks staff out mid-shift, it pushes them straight into the 10-minute reset-link / verification loop behind #3, #8, and #13.

---

### 2. Expectation gaps for marketing to fix (pricing & signup copy)

Every fix below puts the constraint beside the benefit at equal weight, using exact buyer phrasing. Fill the `[bracketed]` spots with confirmed product facts before shipping—do not guess capabilities.

| Page / placement | Customer-reported gap | Exact phrases to note | Copy fix |
| --- | --- | --- | --- |
| **Pricing page ($49 Standard vs. $89 Plus)** | Calling $49 `"Payroll-ready timecards"` led buyers to assume Gusto/ADP export or sync was included, triggering `"Feels like bait and switch"` (#2) and `"Not paying $89/mo just for a CSV"` (#6). | `"Payroll-ready timecards"` (#10)<br>`"Gusto sync costs $40 extra a month"` (#10)<br>`"export straight to Gusto"` (#2)<br>`"ADP export"` (#6) | Retire or qualify `"Payroll-ready timecards"`. Right inside the $49 card, state what *is* and *isn’t* included (e.g., `[printable/raw timecards only; no Gusto or ADP export]`). On the $89 card, name the exact mechanism (`[direct API sync vs. formatted CSV]` for Gusto and ADP) and show the **+$40/mo** difference plainly. |
| **Homepage & sales pages** | Buyers say `"like the homepage implied"` (#2) and `"Your sales page didn't say I needed Plus for that"` (#14). | `"export straight to Gusto"` (#2)<br>`"Your sales page didn't say I needed Plus for that"` (#14) | Whenever Gusto, ADP, or payroll export is mentioned on a homepage or landing page, put **`Plus plan ($89/mo)`** right beside the claim—never only on a comparison table or discovered as a `"button is grayed out"` post-setup. |
| **Signup / FAQ / technical requirements** | Buyers couldn’t find offline behavior before signing up (#9). | `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (#9)<br>`"cinderblock kills the wifi"` (#1) | Add a plain **Works best where… / What you need** line stating whether ShiftPeg requires continuous Wi-Fi/cellular to clock in (`[currently requires an active connection; offline punch queueing is not available]` — adjust if partially supported). Call out back runs, tub rooms, boarding wings, and isolation wards so clinics can test in their worst spot before rolling out. |
| **Signup / requirements (staff login)** | Buyers with rotating hourly or non-smartphone staff expect PIN/wall-clock simplicity, not email loops. | `"4-digit PIN"` (#3)<br>`"wall punch clock"` (#8)<br>`"weekend kennel kids"` (#3)<br>`"hates smartphones"` (#8) | State clearly during signup how staff sign in today (`[requires an individual email login and smartphone/browser; no shared 4-digit PIN or wall-kiosk mode yet]`). |
| **Billing & cancel confirmation screen** | Accidental cancel during a card update (#7) plus panic over schedule deletion. | `"hit cancel subscription instead of update credit card"` (#7)<br>`"please don't delete our April schedule!!"` (#7) | Label the actions distinctly (**Update payment card** vs. **Cancel subscription**). On the cancel confirmation screen, state plainly what happens to future schedules (`[kept / archived / deleted on date]`) before the final button. |

#### Draft replacement lines for the pricing cards (placeholders must be verified)
- **Standard — $49/month** *(for [who this fits, e.g., clinics exporting hours manually]):* `Track schedules and review hours. Export: [state exact format included, e.g., manual review / basic CSV only]. Direct Gusto and ADP export are not included (requires Plus at $89/month, +$40/month).`
- **Plus — $89/month** *(for teams exporting straight to payroll):* `Everything in Standard, plus [direct Gusto sync / formatted ADP & Gusto CSV export — state exact method].`
- **Before you roll out (site & signup note):** `ShiftPeg currently [requires live Wi-Fi or cellular at the clock-in spot; does not queue punches offline] and [signs each employee in by email/password—no 4-digit PIN kiosk yet]. Test it in your back run, tub room, or isolation ward before onboarding your team.`

*(Note: Verify exact billing terms—monthly vs. annual totals, refund rules, and whether CSV is in Standard—before publishing.)*

---

### 3. What copy can fix vs. what is a product / packaging issue

Copy can eliminate **surprise and `"bait and switch"` resentment**; it cannot make the app work in cinderblock kennels, stop mid-shift logouts, or justify $89 for a CSV.

| Owner | Issues copy **can** fix (fast) | Issues copy **cannot** fix (product, engineering, or pricing) |
| --- | --- | --- |
| **Payroll export gating** (#2, #6, #10, #14) | Align homepage, sales page, and pricing page; replace `"Payroll-ready timecards"`; show the +$40/mo tier boundary before staff setup. Add upgrade text to the grayed-out button explaining what Plus adds instead of silently disabling it. | **Packaging call:** Decide whether CSV export belongs in Standard ($49) while keeping native API sync (if built) in Plus ($89). Clearer copy reduces anger, but won’t stop buyers from refusing `"$89/mo just for a CSV"` (#6). |
| **Connectivity & offline** (#1, #5, #9, #12) | Tell prospects upfront what happens when Wi-Fi drops so dead-zone buyers aren’t blindsided. | **Engineering:** Queue punches offline with local timestamps and sync on reconnect; kill the infinite loading spinner; **stop logging staff out mid-shift** when signal drops (#5). |
| **Login & auth friction** (#3, #8, #13) | Disclose email/smartphone login requirements upfront so buyers know before onboarding part-time teens or non-smartphone managers. | **Product / Eng:** Add a shared-device **4-digit PIN / kiosk mode** for kennel/cage-cleaning shifts; extend the **10-minute reset link expiry** (#3); debug and fix the Monday `"email verification loop"` (#8). |
| **Accidental cancel** (#7) | Distinct labels (**Update payment card** vs. **Cancel subscription**) and clear schedule-retention copy. | **UI / Billing safety:** Separate destructive billing controls, add a protective confirmation screen (not a retention maze), and support self-serve restore if a cancel happens by mistake. |
| **One-off exits** (#4, #11) | Nothing needed. | Nothing needed (outside ShiftPeg’s control; #4 is retirement, #11 is a front-desk preference shift). |

---

### 4. What we still can’t tell from this log alone

1. **Denominators, churn rate, and revenue impact:** We don’t know total customers, total cancels/tickets last quarter, whether these 14 entries are *all* cancellations or a sample, or which plan each customer was on (#1, #4, #8, #11, #13 don’t state their tier). We also can’t quantify total MRR lost.
2. **Conversion vs. churn tradeoff on payroll gating:** We don’t know how many Standard customers *did* happily upgrade to Plus (+$40/mo) for Gusto/ADP export. Moving exports down to Standard could shrink upgrade revenue more than it saves churn—or vice versa.
3. **Exact payroll export mechanics:** The log blurs `"Gusto sync"`, `"export straight to Gusto"`, `"ADP export"`, and `"just for a CSV"`. We can’t confirm whether Plus offers direct API sync vs. formatted CSVs, or what (if anything) Standard lets users export.
4. **Live marketing & acquisition sources:** These are customers’ recollections (`"homepage implied"`, `"sales page didn't say"`). We need to inspect the actual homepage, pricing table, ads, referral links, and in-app grayed-out button copy to find every misleading phrase.
5. **Whether active tickets converted to churn or upgrades:** Did #3, #5, #9, #12, and #14 stay or cancel later? Did #14 upgrade to Plus? Was #7 restored in time and excluded from churn metrics?
6. **Device, browser, and session specifics behind bugs:** For #1/#5/#9/#12, we can’t tell iOS vs. Android, native app vs. web, Wi-Fi-only tablets vs. cellular phones, or whether #5’s mid-shift logout is a session-token drop on reconnect. For #8, we don’t know if the `"email verification loop"` is a real auth bug, blocked cookies, or user flow confusion.
7. **Silent & involuntary churn:** No-comment cancels, failed-payment churn, and abandoned signups/trials aren’t represented here. Nor do we know whether #11 (`"prefers doing everything in Excel"`) reflects pure preference or unstated setup/login friction.
8. **Tenure & segment differences:** Except for early clues (#2 `"14 staff"`, #6 `"first payroll run"`, #10 `"week two"`), we lack signup dates and staff counts—and we can’t tell whether **vet clinics** skew toward payroll-gating churn while **boarding kennels and groomers** skew toward dead zones and weekend-staff login friction.
9. **Prevalence among *retained* customers:** We don’t know how many happy customers also have cinderblock dead zones or high-school weekend staff and simply tolerate workarounds.
