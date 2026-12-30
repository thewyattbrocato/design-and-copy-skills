**Sample & bias:** `N = 14` last-quarter entries (`8` cancellations, `6` support tickets) from voluntary, self-selected channels—they capture only customers who chose to write or ticket, over-index on acute friction, miss silent churners, and miss shoppers who bounced before signup. Counts below use `n of N` (too small and self-selected for percentages).

### 1. Cancellation drivers vs. one-off exits

Ranked by total recurrence (`n of 14`) first, then cancellation count and buyer stake. Notice `6 of 8` cancellations tie to three recurring issues; `2 of 8` are non-product one-off exits.

1. **Payroll export gated behind the $89 Plus tier — `4 of 14` (`3 of 8` cancels: #2, #6, #10; `1 of 6` tickets: #14)**
   - **Why it ranks #1 for cancellations:** Top cancellation driver (`3 of 8`), highest sunk-effort anger, and a clear pricing-expectation failure. Triggered *after* setup—`"after entering 14 staff"` (#2), `"week two"` (#10), or `"first payroll run"` (#6). `3 of 4` name Gusto (#2, #10, #14); `1 of 4` names ADP/CSV (#6).
   - **Copy tags:** Anxiety (price/feature surprise), Trigger (first payroll / completed onboarding), Sticky phrases.
   - **Exact customer wording:**
     - #2: `"Signed up for the $49 plan thinking we could export straight to Gusto like the homepage implied. Found out after entering 14 staff that payroll export is locked behind the $89 Plus tier. Feels like bait and switch."`
     - #6: `"Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."`
     - #10: `"Pricing page just said 'Payroll-ready timecards' under the $49 box—didn't find out till week two that Gusto sync costs $40 extra a month."`
     - #14: `"Trying to export hours to Gusto on the $49 plan and the button is grayed out. Your sales page didn't say I needed Plus for that."`

2. **Wi-Fi dead zones & no confirmed offline clock-in — `4 of 14` (`1 of 8` cancels: #1; `3 of 6` tickets: #5, #9, #12)**
   - **Why it ranks #2 (and #1 ticket risk):** Matches payroll gating in total volume, dominates open support tickets (`3 of 6`), and creates recurring manual rework (`"fixing timecards every Friday anyway"`, `"override six missed clock-outs this week"`). Affected spaces are routine vet/kennel zones: `"back run where the cinderblock kills the wifi"` (#1), `"tub room"` (#5), `"boarding wing"` (#9), `"isolation ward"` (#12).
   - **Copy tags:** Push (manual fixes, skewed start times), Anxiety (missing offline disclosure in #9), Sticky phrases.
   - **Exact customer wording:**
     - #1: `"Our kennel techs clock in from the back run where the cinderblock kills the wifi. App just spins and drops their punch half the time so I'm fixing timecards every Friday anyway."`
     - #5: `"Every time the groomers walk into the tub room the app loses signal and logs them out mid-shift. Had to override six missed clock-outs this week."`
     - #9: `"App freezes on the loading wheel whenever wifi dips in the boarding wing. Does ShiftPeg work offline at all? Couldn't find anything about this on your site."`
     - #12: `"Dead zone in our isolation ward means techs can't clock in until they walk back to the lobby, which messes up shift start times."`

3. **Login, email-verification, and password-reset friction — `3 of 14` (`2 of 8` cancels: #8, #13; `1 of 6` tickets: #3)**
   - **Why it ranks #3 (and #2 cancellation driver):** Repeatedly blocks hourly, part-time, or non-smartphone staff from clocking in—triggering reversion to `"wall punch clock"` (#8) or staff stopping clock-ins altogether (#13). Note: #5 also reports forced mid-shift logout when signal drops (`"logs them out mid-shift"`), an adjacent session issue counted under #2 above to avoid double-counting.
   - **Single-mention sub-leads inside this group:** `#3` specifically asks for `"a 4-digit PIN?"` (`1 of 14 — lead, not a pattern`); `#8` specifically flags smartphone aversion and `"wall punch clock"` fallback (`1 of 14 — lead, not a pattern`).
   - **Copy tags:** Push (lockouts, email hoops), Trigger (`"every Monday morning"`), Sticky phrases.
   - **Exact customer wording:**
     - #3: `"Three of my weekend kennel kids got locked out again because the password reset link expires in 10 minutes and they don't check email on shift. Is there just a 4-digit PIN?"`
     - #8: `"My older kennel manager hates smartphones and keeps getting stuck in the email verification loop every Monday morning. Going back to our wall punch clock."`
     - #13: `"Too many login hoops for part-time high schoolers cleaning cages—reset link expired twice and they just stopped clocking in."`

**Excluded one-off / non-product cancellations — `2 of 14` (`2 of 8` cancels: #4, #11):**
- #4 (`1 of 14`): `"Closing the clinic at the end of March—retiring after 28 years! Nothing wrong with ShiftPeg."` — External closure; no product or copy driver.
- #11 (`1 of 14`): `"Hired my nephew to manage the front desk and he prefers doing everything in Excel."` — Internal staffing/tool preference; names Excel as an alternative workflow (`1 of 14 — lead, not a pattern`).

**Lead to check (accidental cancel / billing UI) — `1 of 14` (`1 of 6` tickets: #7):**
- #7 (`1 of 14 — lead, not a pattern`): `"Our receptionist accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` — Not a voluntary churn driver, but flags confusion between billing actions and fear of losing schedule data.

*(No supplied item contained explicit Pull/desired-outcome praise; bucket omitted.)*

---

### 2. Expectation gaps to fix in pricing, homepage, and signup copy

Only wording directly referenced by customers is listed under current site wording; draft wording shifts below are unquoted copy ideas, kept separate from customer verbatims.

| Exact customer wording (`n of N`) | Current wording referenced | Draft wording shift for pricing / signup |
|---|---|---|
| `"Payroll-ready timecards"` / `"export straight to Gusto like the homepage implied"` / `"payroll export is locked behind the $89 Plus tier"` / `"ADP export wasn't in the base plan"` / `"button is grayed out"` (`4 of 14`) | Pricing page $49 box: `'Payroll-ready timecards'` (#10). Homepage & sales page: implied Gusto export without stating Plus requirement (#2, #14) `[to check: live homepage and sales-page wording]`. | **Drop** ambiguous "Payroll-ready timecards" on the $49 box. **Label Standard** with what it actually outputs—e.g., Track and review hours for manual payroll entry; no Gusto/ADP export or CSV download on $49 `[confirm: exact Standard vs. Plus export formats and whether CSV export requires Plus]`. **Label Plus ($89/mo)** directly next to every homepage Gusto/ADP mention: Gusto and ADP export included on Plus ($89/mo) `[confirm: direct API sync vs. formatted CSV]`. On the grayed-out export button inside $49, state the upgrade requirement clearly *before* staff onboarding rather than at first payroll run. |
| `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` / `"App just spins and drops their punch half the time"` (`4 of 14` dead-zone items; `1 of 14` cites missing site info) | Site appears silent on offline capability (#9) `[to check: FAQ, mobile app, and pricing copy]`. | Add a plain FAQ / setup requirement line on the pricing and signup page: Active Wi-Fi or cell signal required to clock in; punches do not queue offline in dead zones like back runs, tub rooms, or isolation wards `[confirm: whether any offline punch queueing exists today]`. Better to disclose upfront than lose trust after sign-up. |
| `"password reset link expires in 10 minutes and they don't check email on shift"` / `"stuck in the email verification loop"` / `"hates smartphones"` (`3 of 14`) | Not quoted directly in this log `[to check: what signup/pricing says about employee logins and supported devices]`. | Spell out login requirements in onboarding/FAQ copy so buyers aren't surprised with part-time or non-smartphone staff: Each employee clocks in on their own login using email verification and a 10-minute reset link; no shared-device PIN mode `[confirm: current reset-link expiry, email/smartphone requirements, and whether PIN/kiosk mode exists]`. |
| `"please don't delete our April schedule!!"` (`1 of 14 — lead`) | In-app billing/cancel UI wording not quoted `[to check: cancel vs. update-card labels and confirmation text]`. | Separate Update Payment Card and Cancel Subscription actions visually, and state exact data-retention behavior on the cancel confirmation screen `[confirm: whether canceling deletes schedules immediately or preserves them during a grace window]`. |

---

### 3. Copy-fixable vs. product, packaging, and UX issues

| Theme | What copy can fix (prevents surprise / bad-fit churn) | What requires product, packaging, or UX changes |
|---|---|---|
| **Payroll export gating** (`4 of 14`; `3 of 8` cancels) | Removes `"bait and switch"` shock by showing what $49 exports vs. what needs $89 Plus on the homepage, $49 pricing box, and signup flow. | Won't win buyers who refuse `"$89/mo just for a CSV"` (#6). Deciding whether basic CSV export belongs on Standard ($49) is a packaging/pricing choice; direct Gusto/ADP sync is a tiering choice. |
| **Wi-Fi dead zones & drops** (`4 of 14`; `3 of 6` tickets) | Sets honest expectations upfront and answers `"Does ShiftPeg work offline at all?"` before setup—filtering out bad-fit buildings or letting managers plan router/lobby workarounds. | Cannot save customers whose staff work in cinderblock runs, tub rooms, or isolation wards without signal. Needs **offline punch queueing/sync**, graceful timeout handling instead of freezing/spinning, and **persistent sessions** so signal dips don't log staff out mid-shift (#5). |
| **Login & device friction** (`3 of 14`; `2 of 8` cancels) | Prepares managers pre-signup for email verification, 10-minute reset links, and smartphone expectations. | Won't keep clinics relying on high school part-timers or smartphone-averse staff. Needs **longer reset windows / non-email auth** and potentially a **shared kiosk / 4-digit PIN** mode (`#3` lead) or wall-mount tablet flow (`#8` lead). |
| **Accidental cancel / data fear** (`1 of 14 — lead`) | Clearer button labels and reassurance on data retention during cancellation. | Billing UI separation (card update vs. cancel) and confirmation safeguard so a misclick can't trigger cancellation. |
| **One-off exits (#4, #11)** (`2 of 14`; `2 of 8` cancels) | Nothing—no copy fix retains a retiring clinic owner or a front-desk preference for Excel. | No product bug to fix here. |

---

### 4. What we still can't tell from this log alone

- **Actual churn rate & denominator:** No total active customers, total cancellations, or total tickets for the quarter—so we can't measure how common these issues are across ShiftPeg's base or how many customers hit them silently without writing in.
- **Whether ticket accounts churned later:** Items #3 (PIN), #5 (tub room), #9 (boarding wing), #12 (isolation ward), and #14 (Gusto button) were open tickets—we can't tell if those clinics stayed, upgraded, or cancelled afterward.
- **Standard-to-Plus upgrade rate:** We see `3` cancels and `1` ticket angry about the $49 → $89 payroll gate, but zero visibility into how many clinics accepted the upgrade happily when hitting it.
- **Plan mix & revenue stake:** We don't know which plan #1, #3, #4, #5, #7, #8, #9, #11, #12, or #13 were on, exact days-to-cancel, or MRR lost per theme (plus whether #7 was rescued before losing data).
- **Exact live marketing copy & product truth:** Customers paraphrase (`"homepage implied"`, `"sales page didn't say"`), and only one literal pricing phrase (`'Payroll-ready timecards'`) is quoted. We can't confirm live copy, Standard vs. Plus CSV/API details, offline behavior, session/reset timeouts, or data-deletion timing from this log.
- **Segment differences & pre-purchase drop-off:** Sample (`N = 14`) is too small to compare independent vet clinics vs. boarding kennels, and shoppers who bounced at the pricing page before signing up aren't represented at all.

- All quotes come from private cancellation notes and support tickets—keep them internal unless you get explicit permission and anonymize them before publishing externally.
- Have ops/product pull live homepage, pricing, and billing-UI screenshots plus full-quarter plan, upgrade, and cancel logs (and confirm the `[confirm: ...]` capability items above) before finalizing copy changes.
