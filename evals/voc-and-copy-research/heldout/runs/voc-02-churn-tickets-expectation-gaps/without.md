Across the **14 entries** (**8 `[Cancel]`**, **6 `[Ticket]`**), **6 of 8 cancellations (75%)** come from **three recurring friction themes**—and all **5 non-accidental support tickets** hit those exact same three themes. Only **2 of 8 cancellations (25%)** are true one-off exits, and **1 ticket (#7)** is an accidental cancel attempt rather than churn sentiment.

---

### 1. What’s Actually Driving Cancellations vs. One-Off Exits

| Category | Cancels (`n=8`) | Tickets (`n=6`) | Total (`n=14`) | Signal |
|---|---:|---:|---:|---|
| **Payroll export paywall ($49 vs. $89 Plus)** | **3** (#2, #6, #10) | **1** (#14) | 4 | **#1 current churn driver** (37.5% of cancels). Customers finish setup, then hit the wall on payroll day. |
| **Login / auth friction for shift staff** | **2** (#8, #13) | **1** (#3) | 3 | **#2 current churn driver** (25% of cancels). Expiring email resets and smartphone friction break adoption. |
| **No offline mode / spotty facility Wi-Fi** | **1** (#1) | **3** (#5, #9, #12) | 4 | **Biggest leading churn risk** (50% of all tickets). Clinics are patching missed punches weekly right now. |
| **One-off / non-product exits** | **2** (#4, #11) | 0 | 2 | **Uncontrollable / non-systemic** (25% of cancels). |
| **Accidental cancel (billing UX)** | 0 | **1** (#7) | 1 | **Saveable UI error**, not product dissatisfaction—flag so it doesn’t inflate raw churn counts. |

**Key patterns across the themes:**
- **Payroll-gap churn feels personal, not just price-sensitive.** Three of the four payroll items (#2, #10, #14) name Gusto specifically; #6 names ADP. Crucially, customers discover the paywall *after* investing onboarding effort—`"after entering 14 staff"` (#2), `"until our first payroll run"` (#6), `"till week two"` (#10)—which turns a pricing miss into resentment (`"Feels like bait and switch"`).
- **Wi-Fi drops are under-represented in cancels *so far*, not minor.** Vet clinics and kennels routinely have dead zones (`"cinderblock kills the wifi"`, `"tub room"`, `"boarding wing"`, `"isolation ward"`), and three separate clinics are already overriding missed punches or walking to the lobby (#5, #9, #12).
- **Connectivity and auth compound each other.** When signal drops log groomers out mid-shift (#5), staff get dumped straight back into the exact email-verification and 10-minute reset loops causing quits in #3, #8, and #13.
- **One-offs & accidental cancel:** #4 (`"retiring after 28 years! Nothing wrong with ShiftPeg."`) is pure natural churn. #11 (`"prefers doing everything in Excel."`) is a champion-change exit (worth verifying it wasn’t hiding frustration). #7 (`"accidentally hit cancel subscription instead of update credit card"`) is a billing-screen mistake that risks deleting live data (`"please don't delete our April schedule!!"`)—make sure it’s saved and excluded from churn metrics.

---

### 2. Expectation Gaps for Marketing to Fix (Pricing & Signup Copy)

#### Priority 1: Payroll exports & `"Payroll-ready timecards"` (highest immediate ROI)
- **What’s broken:** Copy across three surfaces creates the same false expectation—`"the homepage implied"` direct Gusto export (#2), the `$49` pricing box says `"Payroll-ready timecards"` (#10), and the `"sales page didn't say I needed Plus for that"` (#14).
- **What to change:**
  - Replace or immediately qualify `"Payroll-ready timecards"` on the `$49` card so buyers know *exact* output format (e.g., manual review/printable summary vs. file export or direct sync).
  - Call out **Gusto, ADP, and CSV export** by name in the `$49` vs. `$89` side-by-side table—explicitly showing which plan unlocks them rather than letting buyers learn via a `"button is grayed out"` (#14) or feel `"Gusto sync costs $40 extra a month"` (#10).
  - Stop implying `"export straight to Gusto"` on the homepage unless tagged **"Plus plan ($89/mo)"** right beside it.
  - Add a one-line heads-up inside signup/onboarding before users enter their roster (`"entering 14 staff"` in #2), especially if you don’t move any export feature down-tier.

#### Priority 2: Offline capability & dead-zone reality
- **What’s broken:** Silence on connectivity forces buyers to discover it during service (`"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."`, #9).
- **What to change:**
  - Add a plain-language FAQ and pricing/signup note stating today’s reality: ShiftPeg requires active Wi-Fi or cellular signal at the clock-in spot, and dead zones (common around cinderblock runs, tub rooms, boarding wings, and isolation wards) will prevent or stall punches.
  - Offer a practical setup tip pre-signup (e.g., placing clock-ins in a reliable-signal area until offline mode exists). Don’t market ShiftPeg as "works anywhere in your kennel" until the app actually queues offline punches.

#### Priority 3: Staff device & login requirements
- **What’s broken:** Independent kennels and clinics assume staff can clock in as easily as a `"wall punch clock"` (#8) or `"4-digit PIN"` (#3), not realizing staff need smartphone/email access and active inbox checks.
- **What to change:**
  - On the signup/onboarding checklist, explicitly tell owners how staff log in today (e.g., whether employees need smartphones and email addresses to verify/reset passwords, and how quickly reset links expire).
  - Do **not** promise kiosk/PIN login in ads or landing pages unless built; instead, use expectation-setting copy so managers with `"weekend kennel kids"` (#3), `"part-time high schoolers cleaning cages"` (#13), or an `"older kennel manager [who] hates smartphones"` (#8) aren’t blindsided on Monday morning.

---

### 3. What Copy Can Fix vs. What Requires Product / Packaging Changes

| Bucket | Specific Issue | Why |
|---|---|---|
| **Copy can fix now** | `"bait and switch"` anger on Gusto/ADP paywall (#2, #10, #14); surprise at no offline mode (#9); surprise that staff need email/smartphone logins (#3, #8, #13) | Eliminates deception/surprise and prevents bad-fit signups or wasted setup time. |
| **Packaging / pricing decision** *(copy alone won’t save these)* | `"Not paying $89/mo just for a CSV."` (#6) | Better disclosure stops the *anger*, but buyers who refuse $89 for basic export will still bounce unless you either include plain CSV export in `$49` Standard (keeping automated Gusto/ADP API sync in Plus) or offer a lower-priced add-on. |
| **Pure product / engineering fixes** | • **Offline punch queue & retry UI** (#1, #9, #12) — queue clock-in/out locally, sync when signal returns, kill the infinite loading wheel<br>• **Session persistence across signal drops** (#5) — stop logging staff out mid-shift when Wi-Fi dips<br>• **Shift-worker auth / shared kiosk mode** (#3, #8, #13) — 4-digit PIN on a shared wall tablet, non-email clock-in, and longer-lived or manager-issued reset codes instead of 10-minute links | No disclaimer fixes `"fixing timecards every Friday anyway"` (#1), `"override six missed clock-outs this week"` (#5), or `"stopped clocking in"` (#13). |
| **Billing UX fix** | Accidental cancel instead of card update (#7) | Separate `"Update credit card"` from `"Cancel subscription"` in billing settings, add an explicit confirmation step, and make sure canceling doesn’t wipe live schedules (`"April schedule"`). |
| **Outside copy & product** | Clinic retirement (#4); new hire prefers Excel (#11) | Natural business churn / internal workflow preference. |

---

### 4. What We Still Can’t Tell From This Log Alone

1. **True rates and denominators:** We don’t know total active accounts, total quarterly cancels (is this 100% of cancels or a sample?), total tickets, or the `$49` vs. `$89` customer mix. We also don’t know whether any ticketed accounts (#3, #5, #9, #12, #14) churned *after* this log closed.
2. **How many customers happily upgraded:** This log only captures complaints and exits. Without seeing how many `$49` clinics *did* upgrade to `$89` for Gusto/ADP export, you can’t judge whether moving CSV down to Standard hurts expansion MRR more than it saves churn.
3. **Revenue impact & tenure by theme:** Are payroll exits mostly low-LTV week-1/week-2 churn while Wi-Fi/auth friction hits longer-tenured or `$89` Plus accounts? Exact MRR, plan tier, and tenure aren’t recorded for most entries.
4. **Vertical & team-size breakdown:** Almost every Wi-Fi and auth example reads like a boarding/grooming/kennel workflow (`"cages"`, `"kennel kids"`, `"tub room"`, `"boarding wing"`), though #12 (`"isolation ward"`) could be either. We don’t know whether vet clinics vs. kennels churn at different rates, or headcount beyond #2 (`"14 staff"`).
5. **What’s actually gated today vs. misunderstood:** Customers conflate `"CSV"` (#6), `"export straight to Gusto"` (#2), and `"Gusto sync"` (#10). We can’t tell from the log whether plain CSV export is genuinely locked in Plus or just hard to find—or whether a shared-tablet/kiosk mode already exists and is undiscovered (#8).
6. **Root cause of mid-shift logouts & network environment:** Is #5 purely a signal-drop bug, a token/session bug, iOS/Android-specific, or weak cellular *and* Wi-Fi?
7. **Silent churn & bounced traffic:** Prospects who read the pricing page, noticed missing offline/Gusto details, and never signed up—or customers who canceled with no comment—aren’t represented here.
8. **Exact pages / ads driving bad expectations:** Entries point vaguely to `"the homepage"` (#2), `"Pricing page"` (#10), and `"sales page"` (#14); we don’t know which URL, ad creative, or sales demo set each expectation.
9. **Whether #7 actually cancelled & how often it happens:** Was the clinic recovered without losing its April schedule, and is this a one-off typo or a recurring billing-screen trap?
10. **Whether #11 was truly preference-only:** Did the nephew switch to Excel purely out of habit, or because ShiftPeg lacked a specific scheduling/reporting feature?
11. **What churned clinics switched to** (beyond `"wall punch clock"` in #8 and `"Excel"` in #11) and their willingness to pay—e.g., whether a `$59–$69` tier or `$10–$15` payroll add-on would have saved #2, #6, and #10.
