**Verdict: Hold engineering handoff.** This wireframe hides critical billing logic, seat-counting rules, and failure states behind premature visual styling. Send it back for one low-fidelity greybox + wireflow pass before engineers estimate or build.

---

### What is wrong (in priority order)

| Issue | Why it blocks review & engineering | How to fix it |
| --- | --- | --- |
| **1. Premature visual polish** (`#0F172A` dark slate, indigo gradients, glassmorphic cards, custom SVGs) | Pulls stakeholders into debating colors and aesthetics instead of task order and missing paths, makes changes look final/expensive, and tempts engineers to hardcode one-off styling instead of using design-system tokens. | Strip back to a strict grayscale greybox (`#ffffff`, `#f4f4f5`, `#e4e4e7`, `#71717a`, `#18181b`), 1px borders, plain system sans/monospace type, and no gradients, glass effects, shadows, or decorative SVGs. Keep at most three hierarchy levels (1 primary heading/action, 2–4 secondary sections/controls, tertiary metadata). |
| **2. Dead-end `Upgrade Seats` button** | Engineers cannot tell whether clicking opens a modal, drawer, or full route, how proration/payment is confirmed, where `Back`/`Cancel` returns, or whether entered seat counts persist on failure. | Replace the standalone screen with a **connected wireflow** labeling every trigger, condition, branch, and return loop (`Back` / `Cancel` / retry). |
| **3. Missing non-happy & guardrail states** (failed card, admin removal, seat cap—plus core billing states) | Forces engineers to invent destructive-action safeguards, payment recovery, and cap gating in code—where billing bugs are expensive and risky. | Add explicit wireframe frames or state callouts for the three omitted states **plus** empty/solo team, zero-filter results, loading/duplicate-submit locks, inline validation, pending async holds, permission-gated views, and narrow/mobile stacking (matrix below). |
| **4. Placeholder copy & toy rows** (`Lorem ipsum`, `Alice`/`Bob`/`Carol`/`Dave`/`Eve`, no roles or statuses) | Hides line wrapping, long emails, missing optional fields, and the real domain question of which rows count toward paid seats (`Pending`? `Deactivated`?). Also obscures row-level permissions and actions. | Use real billing copy and worst-case sample rows: long hyphenated name, long/aliased email, missing optional field, `Owner`/`Admin`/`Member` roles, `Pending invite`, `Deactivated`, and an explicit seat-cap tally. |

**What to keep from the current draft:**
- **Table layout** for `Team Members` is the right pattern for scanning and acting on accounts (better than a decorative card grid).
- **Seat count in the section header** anchors context—just pair it with the plan cap (e.g., `5 of 5 seats used`).
- **Explicit `Upgrade Seats` action** on the member-management page puts expansion where admins actually hit the wall.

---

### Replacement greybox wireflow (structure + realistic data)

```text
[Entry: Settings -> Billing & Seats]
   |
   v
+----------------------------------------------------------------------+
| Team Billing & Seats                                [Upgrade Seats]  |
| Growth plan: 5 of 5 billable seats used ($29/seat/mo).               |
| Next invoice: Jan 26, 2027 · Card ending 4242.                       |
|----------------------------------------------------------------------|
| [ALERT — shown only when active condition applies]                   |
| • Card failed: "Payment for Dec invoice failed (insufficient funds). |
|   Add seats/invites paused until updated."  [Update card] [Retry]    |
| • Cap reached: "5 of 5 seats used. Upgrade seats or deactivate an    |
|   active member to invite someone new."            [Upgrade Seats]   |
|----------------------------------------------------------------------|
| Team Members (5 billable / 1 deactivated)  [Search...] [Filter v]    |
|                                            [+ Invite Member]*        |
|                                  (*disabled w/ cap hint when 5 of 5) |
|----------------------------------------------------------------------|
| Name / Email                        | Role   | Status          | Act |
|-------------------------------------|--------|-----------------|-----|
| Priya Nair-Kowalski                 | Owner  | Active          | ... |
| priya.nair-kowalski@northstarco.org |        | 1 seat          |     |
| Marcus Vance (Dept: —)              | Admin  | Active          | ... |
| marcus.vance@northstarco.org        |        | 1 seat          |     |
| Devon Brooks                        | Member | Pending invite  | ... |
| devon.brooks+temp@northstarco.org   |        | Sent 12d ago    |     |
|                                     |        | 1 seat reserved |     |
| Hannah Chen                         | Member | Active          | ... |
| h.chen@northstarco.org              |        | 1 seat          |     |
| Elena Morales                       | Member | Active          | ... |
| elena.morales@northstarco.org       |        | 1 seat          |     |
| Samuel Okafor                       | Member | Deactivated     | ... |
| s.okafor@northstarco.org            |        | Dec 10 · 0 seat |     |
+----------------------------------------------------------------------+
  |                               |                          |
  | Click "Upgrade Seats"         | Click "+ Invite Member"  | Row "..." -> "Remove"
  v                               | (when seats < cap)       v
[2. Change Seat Count]            +--> [2B. Invite Modal]  [3. Remove Check]
  | Current: 5 | New: [ 8 ]              | invalid/dup       |-- target = Owner/last Admin
  | Prorated today: $87.00               | -> inline error   |   -> Blocked modal:
  | Next bill: $232.00/mo                |   (keeps email)   |      "Transfer ownership first"
  | [Back to Billing] [Confirm Upgrade]  v                   |      [Go to Transfer] [Cancel]
  |                                    Row added as          |
  |-- (submit: lock button,            "Pending invite"      |-- target = Admin (≥1 other Admin)
  |    inline spinner)                                       |   -> Destructive warning modal:
  |-- (payment ok) --> [4. Confirmed]                        |      names user + access revoked
  |                     "8 seats active                      |      + checkbox/confirm
  |                      ($232/mo). Receipt                  |      [Cancel] [Remove Admin]
  |                      emailed to Owner."                  |
  |                     [Done -> Billing]                    |-- target = Member
  |                                                          |   -> Simple confirm modal
  |-- (card declined) -> Stay on [2.]                        |      "Seat freed immediately"
  |    keep New=[8] & show inline error                      |      [Cancel] [Remove Member]
  |    [Retry] [Update Card ->] [Support]
```

*(On `Back` / `Cancel` from Step 2, return to Step 1; note explicitly whether the unsubmitted seat count resets or persists. Deactivating or removing a member decrements billable seats and re-enables `+ Invite Member`.)*

---

### Missing states to cover before engineering starts

| State | What the screen must show | Recovery path |
| --- | --- | --- |
| **Card payment failed** | Non-blaming banner/alert stating which invoice/action failed and whether seat edits are paused | `Retry charge`, `Update payment method`, or support link; keep pending seat change intact |
| **Seat cap reached** (`5/5`) | Plain status explaining no seats remain; disable or redirect `+ Invite Member` before the user fills a form | `Upgrade Seats` primary CTA or deactivate an unused member |
| **Removing an Admin / last Owner** | Destructive confirmation naming the person and permissions lost; block removal if they are the sole `Owner`/`Admin` | Cancel without change, or transfer ownership before removing |
| **Pending invite / async hold** | Distinct `Pending invite` status with age and whether it consumes a seat | `Resend invite` or `Revoke invite` (frees reserved seat if applicable) |
| **Deactivated member** | Visually muted row showing deactivation date and `0 seat` so billing totals reconcile | `Reactivate` (routes to cap check / upgrade if full) or view audit record |
| **Empty / solo team & zero filter results** | Solo: `"Only you (1 of 5 seats used)"` with prompt to invite; filter empty: show active query/filter | Direct `+ Invite Member` or `Clear filters` |
| **Loading / duplicate-submit guard** | Skeleton or inline spinner during table fetch or charge; disable `Confirm Upgrade` / `Remove` while in flight | Timeout message + safe retry notice (no double charge) |
| **Inline validation** | Field-level errors beside the offending input (invalid/duplicate email; seat count lowered below active usage) | Edit in place; preserve other fields |
| **Non-admin / read-only permission** | What a `Member` sees when visiting this URL (read-only view or restricted billing section) | Plain explanation + `"Contact [Admin] to manage seats"` |
| **Narrow / mobile collapse** | Source stacking order when summary bar, alert, table columns, and action menus collapse | Keep alert, seat cap summary, and primary CTA above the member list |

---

### Developer handoff annotations to attach

Keep these strictly behavioral—no hex colors, pixel redlines, or font specs (leave those to the downstream design system / UI pass):

1. **Triggers & transitions:** Document exact click outcomes for `Upgrade Seats`, `Confirm Upgrade`, `+ Invite Member`, `Resend/Revoke Invite`, `Update Card`, and `Remove`/`Deactivate`, including where `Cancel` and `Back` return and whether draft inputs survive.
2. **Seat accounting & bounds:** Confirm with backend/product whether `Pending invite` reserves a billable seat, whether seat counts can drop mid-cycle below current active members, max seats per self-serve upgrade (vs. "Contact sales"), max name/email display truncation rule, default sort order (`Owner`/`Admin` first vs. alphabetical vs. status), and pagination threshold `[confirm limit with backend]`.
3. **Failure & idempotency rules:** Specify which payment failure reasons allow immediate retry vs. requiring a new card, whether failed renewal grants a grace period before blocking invites, and idempotency/button-lock handling on `Confirm Upgrade`.
4. **Role matrix:** Specify exact visibility and actions for `Owner`, `Admin`, `Billing Manager` (if applicable), and `Member`.
5. **Responsive stacking order:** Top-to-bottom mobile order: (1) alert banner if active, (2) plan/seat summary + `Upgrade Seats`, (3) `+ Invite Member` + search/filter, (4) stacked member cards (Name + Status + Role + overflow action menu).
6. **Styling boundary note:** State plainly that palette, spacing scale, type tokens, and component skins come from the design system in the UI pass—not from wireframe boxes.

---

### How to re-frame the review session

Do **not** ask *"Any thoughts?"* or *"How does this look?"* Send the revised greybox with:
- **Fidelity contract upfront:** *"Colors, fonts, and spacing are unstyled placeholders so we can lock down flow, permissions, and failure states before visual design and engineering."*
- **Concrete structural questions (pick 3–4):**
  1. Should `Pending` invites reserve a billable seat immediately, or only upon acceptance?
  2. When a team hits the seat cap, should `+ Invite Member` be disabled with an inline upgrade prompt, or open the invite flow and route to checkout?
  3. On a failed renewal, do we show a warning across the full billing page with a grace period, or immediately block seat additions?
  4. Should non-admin `Members` be blocked from this page entirely, or see a read-only roster?
- **Redirecting stray visual comments during review:**
  - *"Make the upgrade button pop"* → *"Which action needs to win attention first when the team is under cap vs. at cap?"*
  - *"The table feels crowded"* → *"Which column isn't needed to decide who to invite, downgrade, or remove?"*
  - *"Just put billing in a separate tab"* → *"Is seat-cap friction happening often enough that admins need plan status right beside the roster?"*
