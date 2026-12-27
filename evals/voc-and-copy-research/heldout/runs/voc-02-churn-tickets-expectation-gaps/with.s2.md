**Sample:** `N = 14` last-quarter entries (`8` cancellation notes, `6` support tickets; internal private source — only customers who wrote in appear, missing silent churners, shoppers who left before signing up, and retained accounts without tickets).

### 1. What is driving cancellations vs. one-off exits

Of the `8` cancellations, `6 of 8` fall into three recurring themes, `1 of 8` is a non-product business closure, and `1 of 8` is a one-off preference switch. Ranked by cancellation impact and recurrence:

| Rank | Theme | Counts (`n of N`) | Bucket | Exact customer anchors |
|---|---|---|---|---|
| 1 | **Payroll export gated behind `$89` Plus** (top cancellation driver; hits after setup/first payroll run) | `4 of 14` total (`3 of 8` cancels: #2, #6, #10; `1 of 6` tickets: #14) | Anxiety (surprise gate) + Push (wasted setup) | #2: "Signed up for the $49 plan thinking we could export straight to Gusto like the homepage implied. Found out after entering 14 staff that payroll export is locked behind the $89 Plus tier. Feels like bait and switch."<br>#6: "Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."<br>#10: "Pricing page just said 'Payroll-ready timecards' under the $49 box—didn't find out till week two that Gusto sync costs $40 extra a month."<br>#14: "Trying to export hours to Gusto on the $49 plan and the button is grayed out. Your sales page didn't say I needed Plus for that." |
| 2 | **Email/smartphone login friction for shift staff** (forces rollback or abandoned punches) | `3 of 14` total (`2 of 8` cancels: #8, #13; `1 of 6` tickets: #3) | Push (lockouts, manual chasing) | #3: "Three of my weekend kennel kids got locked out again because the password reset link expires in 10 minutes and they don't check email on shift. Is there just a 4-digit PIN?"<br>#8: "My older kennel manager hates smartphones and keeps getting stuck in the email verification loop every Monday morning. Going back to our wall punch clock."<br>#13: "Too many login hoops for part-time high schoolers cleaning cages—reset link expired twice and they just stopped clocking in." |
| 3 | **Weak-wifi / dead-zone punch drops and logouts** (tied for largest overall volume; heaviest open-ticket churn risk) | `4 of 14` total (`1 of 8` cancels: #1; `3 of 6` tickets: #5, #9, #12) | Push (manual cleanup) + Anxiety (unanswered on site) | #1: "Our kennel techs clock in from the back run where the cinderblock kills the wifi. App just spins and drops their punch half the time so I'm fixing timecards every Friday anyway."<br>#5: "Every time the groomers walk into the tub room the app loses signal and logs them out mid-shift. Had to override six missed clock-outs this week."<br>#9: "App freezes on the loading wheel whenever wifi dips in the boarding wing. Does ShiftPeg work offline at all? Couldn't find anything about this on your site."<br>#12: "Dead zone in our isolation ward means techs can't clock in until they walk back to the lobby, which messes up shift start times." |

**Excluded / one-off items (`3 of 14` — each `1 of 14`, not trends):**
- **Non-product exit (`1 of 8` cancels, excluded from product/copy causes):** #4 — `"Closing the clinic at the end of March—retiring after 28 years! Nothing wrong with ShiftPeg."`
- **One-off preference switch (`1 of 8` cancels — lead, not a pattern):** #11 — `"Hired my nephew to manage the front desk and he prefers doing everything in Excel."`
- **Accidental billing click (`1 of 6` tickets — lead, not a pattern; not exit intent):** #7 — `"Our receptionist accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` Worth flagging as an account-safety/retention risk despite being a single ticket.

---

### 2. Expectation gaps for marketing to fix (pricing & signup copy)

| Exact buyer phrase (`n of N`) | Current site wording (only what the log reports) | Copy job & shift (draft direction — not customer quotes) |
|---|---|---|
| `'Payroll-ready timecards'` / `"export straight to Gusto"` / `"ADP export"` / `"Not paying $89/mo just for a CSV."` / `"button is grayed out"` (`4 of 14`) | Pricing page: `'Payroll-ready timecards'` under `$49` (#10). Homepage implied straight-to-Gusto export (#2); sales page omitted that Plus is required (#14). *(Exact live copy not supplied.)* | **Pricing card + homepage + signup tier picker:** Drop `'Payroll-ready timecards'` unless it states exactly what `$49` produces (e.g., manual CSV vs. view/print only) and explicitly list Gusto/ADP export under `$89` Plus, not `$49` Standard `[confirm: exact CSV export vs. direct Gusto/ADP sync entitlements on Standard vs. Plus]`. Stop implying Gusto export in `$49`-facing homepage lines without naming the Plus tier. |
| `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (`1 of 14` asking directly; `4 of 14` affected by dead zones) | Silent on offline behavior, per #9. | **FAQ + system requirements / signup:** State plainly whether clock-ins require live wifi/cell signal and what happens in dead zones such as cinderblock runs, tub rooms, boarding wings, or isolation wards `[confirm: whether any offline queueing, caching, or auto-reconnect exists — do not claim offline mode unless built]`. |
| `"Is there just a 4-digit PIN?"` / `"email verification loop"` / `"reset link expires in 10 minutes"` (`3 of 14`) | Not disclosed, per these entries. *(Exact onboarding copy not supplied.)* | **Signup / team-setup page + FAQ:** State upfront how staff clock in (individual email/smartphone login vs. shared device/PIN) so clinics hiring weekend kids, part-time high schoolers, or non-smartphone managers know before setup `[confirm: whether PIN/kiosk, SMS, or longer reset-link expiry options exist]`. |
| `"accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` (`1 of 14` — lead) | Billing/cancel UI wording not supplied. | **In-app billing/cancel microcopy:** Separate card-update labels from cancellation and state clearly whether cancelling pauses access or deletes schedules `[confirm: schedule retention/deletion policy on cancel]`. |

**Sticky buyer language worth keeping in internal briefs (and verifying before any public use):** `"fixing timecards every Friday"`, `"override six missed clock-outs this week"`, `"wall punch clock"`, `"cinderblock kills the wifi"`, `"tub room"`, `"isolation ward"`, `"boarding wing"`, `"don't check email on shift"`, `"bait and switch"`.

---

### 3. Copy fix vs. product issue

| Issue | What copy can fix | What is a product / packaging issue |
|---|---|---|
| **Payroll export gate** (`4 of 14`) | **Eliminates the surprise and trust damage:** naming `$49` vs. `$89` export entitlements honestly stops wrong-tier signups (`#2, #6, #10, #14`). | **Pricing/packaging call:** copy won't make clinics willing to pay `$40/mo` extra `"just for a CSV"` (`#6`). Product/ops must decide whether CSV stays gated in Plus or moves to Standard. |
| **Wifi dead zones & dropped punches** (`4 of 14`) | **Expectation setting only:** telling buyers offline isn't supported (if true) filters out bad fits before signup. | **Core product/reliability issue:** copy cannot stop spinning loaders (`#1, #9`), dropped punches (`#1`), mid-shift logouts (`#5`), or lobby walk-backs (`#12`). Needs offline queueing/resilient sessions/graceful reconnect. |
| **Email & reset-link auth friction** (`3 of 14`) | **Expectation setting only:** disclosing email/smartphone login requirements prevents mismatch for `"wall punch clock"` teams (`#8`). | **Core auth/workflow issue:** copy cannot fix a 10-minute reset link (`#3, #13`) or Monday verification loops (`#8`). Needs shared kiosk/4-digit PIN, longer reset window, or non-email clock-in. |
| **Cancel vs. update card** (`1 of 14` — lead) | **Microcopy clarity:** clearer button labels, confirmation screen, and data-retention reassurance. | **Settings UX separation:** update-payment and cancel-subscription should not be adjacent or easily confused (`#7`). |

---

### 4. What we still can't tell from this log alone

- **Actual churn rate and base mix:** Missing total active accounts, total cancellations (including silent churners who never wrote in), and the `$49` vs. `$89` subscriber split.
- **Upgrade conversion vs. churn on the payroll gate:** How many clinics who hit the grayed-out Gusto/ADP prompt actually *upgraded* to `$89` Plus instead of cancelling or opening a ticket — and the MRR at stake per theme.
- **Live site and in-app copy:** We haven't read the actual homepage, sales page, pricing comparison table, or billing screen — only `'Payroll-ready timecards'` (`#10`) and buyer descriptions (`#2, #9, #14`).
- **Actual product specs:** Whether `$49` includes CSV export or view-only timecards; whether Gusto/ADP is direct sync or CSV formatting; whether any offline mode, PIN/kiosk option, or configurable reset-link expiry exists; and whether cancelling deletes schedule data.
- **Outcomes of open tickets and `#11`:** Whether `#3, #5, #9, #12, #14` stayed or later churned, and whether `#11` switched to Excel purely from habit or because of a missing ShiftPeg feature.
- **Business-type and staff-profile concentration:** Whether dead zones and login friction concentrate more in boarding kennels, vet clinics, or teams with teen/part-time staff (only `#2` gives a headcount: `14` staff; no timestamps beyond `"March"`/`"April"` or tenure past `"week two"`/`"first payroll run"`).

---

- These quotes come from private tickets and cancellation notes — anonymize or get explicit customer permission before using any line publicly.
- Before rewriting pages or reprioritizing the roadmap, pull last quarter's full churn/upgrade counts (including silent cancels), verify exact `$49` vs. `$89` entitlements and live site copy, and check whether `#3, #5, #9, #12, #14` remained active.
