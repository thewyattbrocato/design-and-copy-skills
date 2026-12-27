Based on this 14-item log (**8 `[Cancel]`**, **6 `[Ticket]`**), **6 of the 8 cancellations** cluster around three recurring friction points, while **2 of 8** are one-off exits. **5 of the 6 tickets** hit those exact same three problems—treating them as early churn warnings matters most for connectivity, where tickets already outnumber cancellations.

---

### 1. What’s Driving Cancellations vs. One-Off Exits

| Category | `[Cancel]` (n = 8) | `[Ticket]` (n = 6) | Total (n = 14) | Entries |
|---|---:|---:|---:|---|
| **Payroll export gating / pricing surprise** | 3 | 1 | 4 | #2, #6, #10, #14 |
| **Login, auth & device friction** | 2 | 1* | 3* | #3, #8, #13 *(+#5 logout overlap)* |
| **Connectivity / offline failure** | 1 | 3 | 4 | #1, #5, #9, #12 |
| **One-off / non-product exits & UI error** | 2 | 1 | 3 | #4, #11 *(exits)*; #7 *(accidental cancel)* |

*\*Counted once by primary cause so rows sum to 8 cancels, 6 tickets, and 14 total. #5 is filed under connectivity, though signal loss also triggers a mid-shift logout.*

**Key patterns:**
- **Payroll export gating is the top stated cancellation driver (3 of 8 cancels; 4 of 14 items).** All four (#2, #6, #10, #14) involve clinics on the **$49/month Standard** plan discovering late—`"after entering 14 staff"`, `"till week two"`, or `"until our first payroll run"`—that Gusto (3 items) or ADP (1 item) export requires the **$89/month Plus** plan (`$40/month` more). Sunk setup time is turning a pricing misunderstanding into trust damage (`"Feels like bait and switch."`).
- **Connectivity is tied for highest total volume (4 of 14 items), mostly showing up as active tickets (3 of 6 tickets).** For vet clinics and boarding kennels, dead zones aren’t edge cases—they are normal rooms: `"back run"` (#1), `"tub room"` (#5), `"boarding wing"` (#9), and `"isolation ward"` (#12). Staff are forced to compensate manually (`"fixing timecards every Friday anyway"`, `"override six missed clock-outs this week"`), making #5, #9, and #12 high churn risks if unresolved.
- **Login/auth friction targets ShiftPeg’s actual workforce (2 of 8 cancels; 1 of 6 tickets).** Weekend kennel kids (#3), part-time high schoolers (#13), and an older kennel manager who `"hates smartphones"` (#8) are getting blocked by email-based verification loops and a 10-minute reset link (`#3`). When logins fail repeatedly, workers stop punching in—or clinics revert to `"our wall punch clock"`.
- **One-off exits (2 of 8 cancels) are not product trends:** clinic closure/retirement (`#4`: `"Nothing wrong with ShiftPeg."`) and a new hire’s tool preference (`#11`: `"prefers doing everything in Excel."`).
- **#7 is a billing-UI ticket, not dissatisfaction:** `"accidentally hit cancel subscription instead of update credit card—please don't delete our April schedule!!"` Still worth fixing so UI confusion doesn’t create schedule-loss panic or inflate churn numbers.

---

### 2. Expectation Gaps to Fix in Pricing, Signup, and Onboarding Copy

Place plan limits and environment requirements **right beside the promise and buy button**, at the same visual weight as the benefits. Items in `[brackets]` need confirmation from product/ops before publishing—don't promise capabilities ShiftPeg doesn't have.

#### Gap A — Payroll export and `"Payroll-ready timecards"` (Explicitly cited on site: #2, #10, #14; implied: #6)
- **Customer phrases to address directly:**
  - `"Payroll-ready timecards"` (#10) — read as including payroll export/sync
  - `"export straight to Gusto like the homepage implied"` (#2)
  - `"payroll export is locked behind the $89 Plus tier. Feels like bait and switch."` (#2)
  - `"Didn't realize ADP export wasn't in the base plan until our first payroll run. Not paying $89/mo just for a CSV."` (#6)
  - `"didn't find out till week two that Gusto sync costs $40 extra a month."` (#10)
  - `"Trying to export hours to Gusto on the $49 plan and the button is grayed out. Your sales page didn't say I needed Plus for that."` (#14)
- **Copy fixes:**
  - **Homepage & sales page:** Stop implying Gusto or ADP export is included in the starting price. Whenever naming Gusto or ADP, attach the tier right beside it (e.g., `"Gusto and ADP [direct sync / CSV export] on Plus ($89/month)"`).
  - **Pricing page — Standard ($49/month):** Replace or immediately qualify `"Payroll-ready timecards"` with what Standard actually outputs and explicitly state what it lacks: *e.g., `"[Exact output included in Standard — e.g., viewable/printable timecards]. Does not include Gusto or ADP export (requires Plus, $89/month — $40/month more)."`*
  - **Pricing page — Plus ($89/month):** Clarify exact export mechanics (`CSV export` vs. direct API `sync`) so buyers aren’t surprised by either, and list `[other Plus-only features]` so the `$40/month` jump doesn’t read as paying extra `"just for a CSV."`
  - **Signup / onboarding:** Ask `"Which payroll tool do you use?"` before staff import (before anyone enters 14 staff), and immediately surface the plan requirement if they pick Gusto or ADP.

#### Gap B — Offline / Wi-Fi requirements (Explicitly cited on site: #9; felt in #1, #5, #12)
- **Customer phrases to address directly:**
  - `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (#9)
  - `"cinderblock kills the wifi"` (#1), `"loses signal and logs them out mid-shift"` (#5), `"Dead zone in our isolation ward"` (#12)
- **Copy fixes:**
  - **Pricing / FAQ / sales page:** Add a plain connectivity line in buyer language: *e.g., `"[Requires Wi-Fi or cellular signal at clock-in locations — no offline punch queue today / Offline punches queue locally and sync when back online]."`*
  - **Onboarding checklist:** Add one practical pre-launch check: have managers test clock-in from dead-zone spots (`back run`, `tub room`, `boarding wing`, `isolation ward`) before rolling out to staff.

#### Gap C — Staff login, email & device requirements (Requirements gap from #3, #8, #13 — not tied to a quoted page claim)
- **Customer phrases to address directly:**
  - `"password reset link expires in 10 minutes and they don't check email on shift. Is there just a 4-digit PIN?"` (#3)
  - `"hates smartphones and keeps getting stuck in the email verification loop every Monday morning"` (#8)
  - `"Too many login hoops for part-time high schoolers cleaning cages"` (#13)
- **Copy fixes:**
  - **Signup / requirements & FAQ:** State up front what each staff member needs to clock in—no surprises after rollout: *e.g., `"[Requires each employee to have a smartphone or browser and email access for login/resets; reset links expire after 10 minutes. Shared PIN / wall-kiosk login is (available on X / not currently supported)]."`*

#### Secondary in-app microcopy fixes (#7, #14)
- **#14 (paywall button):** Give the grayed-out Gusto/ADP export button clear helper copy naming the required plan (`"Included in Plus ($89/month) — $40/month more than Standard"`) and exact export format.
- **#7 (billing page):** Visually separate `Update credit card` from `Cancel subscription`, add a plain confirmation step, and state `[actual schedule/data retention policy on cancellation]` directly inside the modal.

---

### 3. What Copy Can Fix vs. What Requires Product or Packaging Changes

Honest copy removes **surprise and resentment**, not **unmet workflow needs**. If copy warns away clinics with dead zones or non-smartphone staff, you trade week-two cancellations for fewer bad-fit signups—good for retention and trust, but you still lose that segment until the product/packaging changes.

| Issue | What Copy / Messaging Can Fix | What Requires Product or Packaging Changes |
|---|---|---|
| **Payroll export gating** (#2, #6, #10, #14) | Stops `"bait and switch"` anger, wasted setup (`14 staff`), and week-two surprises by putting plan limits beside `"Payroll-ready timecards"`, Gusto, and ADP mentions. | **Packaging / pricing decision:** Decide whether basic CSV export belongs in `$49` Standard (keeping live sync / `[other Plus features]` in `$89` Plus), or keep gating it and accept losing price-sensitive clinics that won’t pay `$89/mo` `"just for a CSV."` |
| **Wi-Fi dead zones & drops** (#1, #5, #9, #12) | Answers `#9`’s question upfront and prevents clinics from discovering connectivity limits after rollout. | **Product fix:** Offline punch queuing with local timestamp + retry/sync, graceful handling of brief signal dips without logging staff out mid-shift (`#5`), and no infinite loading wheel (`#1`, `#9`). |
| **Login & device friction** (#3, #8, #13) | Sets realistic expectations before onboarding (who needs a smartphone/email, 10-minute link expiry) so clinics self-select accurately. | **Product fix:** Shared-device/kiosk mode with 4-digit PIN clock-in (addresses `#3` and `"wall punch clock"` in `#8`), longer reset-link expiry or SMS/manager-assisted reset, and eliminating repeated Monday email verification loops (`#8`). |
| **Cancel vs. update card** (#7) | Clearer button labels, separation, and data-retention reassurance (`April schedule`). | **UI fix:** Confirmation modal with explicit action naming + easy self-serve restore/undo window. |
| **One-off exits** (#4, #11) | Nothing needed—don’t bend roadmap or copy around retirement or a single hire preferring Excel. | No product action warranted from this log alone. |

---

### 4. What We Still Can’t Tell From This Log Alone

1. **Base rates and denominators:** How many total customers, cancellations, and tickets did ShiftPeg have last quarter? Are these all of them or a sample? Without denominators, we can’t size true churn rate or segment share.
2. **Revenue, plan, and segment impact:** Only #2, #6, #10, and #14 state their plan (`$49` Standard). We don’t know the plan tier, tenure, clinic headcount (only #2 gives `"14 staff"`), monthly vs. annual billing, or vet clinic vs. boarding kennel vs. grooming split for the rest—nor MRR lost per driver.
3. **What happened to the 6 tickets:** Did #3, #5, #9, #12, and #14 work around the issue, upgrade to Plus, or cancel later? Was #7 restored cleanly without losing the April schedule—and did it accidentally get counted in churn?
4. **Actual product specs and live site copy:** From this log alone, we can’t verify:
   - What Standard vs. Plus *actually* includes today—including whether Gusto/ADP exports are **CSV files** (`#6`), **direct sync** (`#10`), or something else, and what else justifies the `$40/month` Plus gap.
   - Whether offline queuing, longer reset windows, PIN login, or non-smartphone clock-in already exist (or are just hidden/buggy).
   - What the live homepage, pricing page, and sales page currently say verbatim (versus older copy, ads, or comparison pages).
5. **Silent drop-offs and conversion trade-offs:**
   - How many prospects saw `"Payroll-ready timecards"` or grayed-out buttons and **quietly upgraded** from `$49` to `$89`? Without upgrade conversion data, we can’t tell whether un-gating CSV export would gain or lose revenue.
   - How many people bounced at signup or cancelled with blank/vague notes without filing a ticket.
6. **Technical root cause of connectivity failures:** Whether `#1`, `#5`, `#9`, and `#12` are purely zero-signal dead zones or an app session/timeout bug that fails even on brief dips (especially `#5`’s forced logout). Also no device/OS/app-vs-browser breakdown.
7. **Unmentioned secondary friction:** Free-text exit notes usually name only the last straw—#4 and #11 may or may not have had friction, and #1/#8/#13 may have had overlapping issues they didn’t type out.

**Practical next check before making pricing or roadmap commitments:** Pull (a) the exact current homepage, pricing, and sales-page copy plus the Standard vs. Plus feature matrix, (b) Standard-to-Plus upgrade count vs. export-related cancellations over the same quarter, and (c) current account status (active/churned) for the clinics behind tickets #3, #5, #7, #9, #12, and #14.
