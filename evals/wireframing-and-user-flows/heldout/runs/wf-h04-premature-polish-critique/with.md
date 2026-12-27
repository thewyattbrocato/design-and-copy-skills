**Verdict: Hold engineering handoff.** Do not start building from this file. It mixes premature visual polish with missing flows, fake content, and unmapped failure states—meaning reviewers will critique the dark theme instead of the logic, and engineers will have to invent billing and permission behavior mid-sprint.

---

### 1. What is wrong & how to fix each blocker

| Issue in the shared file | Why it blocks review & engineering | How to fix it |
| --- | --- | --- |
| **Dark slate (`#0F172A`), indigo gradients, glass cards, custom SVGs** | Signals the screen is "final," pulls stakeholder feedback onto colors/blur/art instead of task order, and hides real vertical space and hierarchy problems. | Strip to a strict grayscale greybox (`#ffffff` containers, `#f4f4f5` / `#e4e4e7` muted regions, `#71717a` metadata/notes, `#18181b` primary labels and single primary action, 1px borders, system font). Replace SVGs with a crossed box (`[IMG: subject]`) only if an illustration is truly planned. Cap at 3 hierarchy levels: 1 primary heading/action, 2–4 secondary headings/controls/status tags, tertiary metadata. |
| **`Lorem ipsum dolor sit amet` + two-line Latin subcopy** | Hides real wrapping, scannability, and whether the header actually tells an admin what plan they are on, how many seats are left, or when they get charged next. | Replace with real domain copy tested for worst-case length—for example:<br>• **Headline:** `Billing & Team Seats — Growth Annual (5 of 5 seats used)`<br>• **Subcopy:** `Next charge: $240 on Jan 15, 2027 (5 seats × $48/yr). Workspace Owners and Billing Admins can change seats, roles, or payment methods.` |
| **`Team Members (5)` table with `Alice`, `Bob`, `Carol`, `Dave`, `Eve` and no status/role columns** | Toy names hide truncation, wrapping, and missing fields; omitting role and lifecycle states makes it impossible to tell who can be removed, who occupies a paid seat, or who is still waiting to join. | Test worst-case rows and include columns for **Member (Name + Email)**, **Role**, **Seat / Status**, **Last Active / Invited**, and **Actions**. Include at least one long wrapping name/email, a missing optional field (unaccepted invite with no name yet), a `Pending invite`, a `Deactivated` user, and a flagged/protected `Owner` row. |
| **`Upgrade Seats` button with no destination or flow arrow** | Dead-end button. Engineering cannot tell if this opens a modal, drawer, stepped checkout, or separate page—or how proration, cancellation, and payment failure behave. | Turn this single screen into a **wireflow** with labeled arrows (trigger + condition), back/cancel routes, and explicit branch destinations (see Section 2). |
| **Missing critical states** (failed card, removing an admin, seat cap) | Billing and access bugs are expensive to retrofit. Engineers need exact triggers, copy, blockers, and recovery routes before writing code. | Draw/annotate all three core failure paths **plus** the remaining edge states required for a complete spec (see Section 3). |

**Realistic sample rows to replace Alice–Eve:**

| Member | Role | Status | Last Active / Invited | Action |
| --- | --- | --- | --- | --- |
| **Priya Subramanian-Kowalski**<br>`p.subramanian-kowalski@northstar-industrial.example` | Owner (only owner) | Active · Paid seat | Today | `Edit role` *(Remove blocked — transfer ownership first)* |
| **Marcus Chen**<br>`m.chen@northstar-industrial.example` | Admin | Active · Paid seat | 2 days ago | `Edit role` · `Remove` |
| **Jordan Rivera**<br>`j.rivera@northstar-industrial.example` | Member | Active · Paid seat | 14 days ago | `Edit role` · `Remove` |
| *(no name yet)*<br>`elena.rodriguez@northstar-industrial.example` | Member | Pending invite · `[confirm if counted]` | Invited 9 days ago | `Resend` · `Revoke` |
| **Devon Brooks**<br>`d.brooks@northstar-industrial.example` | Member | Deactivated · No seat | Deactivated Dec 2 | `Reactivate` · `Delete record` |

*(Confirm with product/billing whether `Pending invite` consumes a paid seat and whether `Billing-only` exists as a separate role.)*

**What already works (keep this):**
- **Table layout** instead of a decorative card grid—right pattern for scanning and managing team members.
- **Count in the heading** (`Team Members (5)`)—gives instant orientation (upgrade it to `5 of 5 seats used`).
- **Clear primary seat-upgrade control** (`Upgrade Seats`) aligned to the page's core billing job.

---

### 2. Required wireflow (replace the single static screen)

```text
Entry: Settings -> Billing & Team Seats
  |
  v
[1. Billing & Team Seats (Main Workspace)]
  |-- Click "Upgrade Seats" (role = Owner/Billing Admin)
  |     --> [2. Adjust Seats & Review Proration]
  |           |-- Click "Back / Cancel" --> [1. Main Workspace (no changes saved)]
  |           |-- Enter count > plan max --> [2B. Upgrade Plan Tier / Contact Sales] [confirm cap]
  |           |-- Click "Confirm & Charge" (seats valid)
  |                 |-- Card succeeds --> [1. Main Workspace + Receipt Banner + Invite Unlocked]
  |                 |-- Card declined / network error --> [2. Stay on Step 2: Inline Error +
  |                 |     Retry / Update Payment Method (selected seat count preserved)]
  |                 |-- 3DS / bank auth pending --> [2C. Async Verification Hold]
  |
  |-- Click "Invite Member"
  |     |-- (used < cap) --> [3. Invite Modal/Drawer] --(submit)--> [1. Row added: Pending Invite]
  |     |-- (used == cap) --> [Blocked Inline Callout: "5 of 5 seats used"]
  |                             --> "Upgrade Seats" [2]  OR  "Manage/Deactivate Member" [1]
  |
  |-- Click "Remove" on row
  |     |-- (target = Member) --> [4A. Remove Member Confirm] --(confirm)--> [1. Seat Freed Banner]
  |     |-- (target = Admin)  --> [4B. Remove Admin Confirm (names role & access revoked)]
  |     |                           |-- Cancel --> [1. Unchanged]
  |     |                           |-- Confirm --> [1. Updated + Admin Notified] [confirm]
  |     |-- (target = Last Owner) --> [Blocked: "Transfer ownership before removing"]
  |
  |-- Click "Update payment method" (from Billing Card or Failed-Payment Banner)
        --> [5. Payment Method Form] --(saved)--> [1. Retry Prompt / Error Cleared]
```

*(Non-admin `Member` visiting this URL directly sees a read-only or access-denied state with the workspace Owner's contact path.)*

---

### 3. Missing states to draw & annotate

**Explicitly missing blockers:**
1. **Failed card payment:** Top-of-page alert naming what failed without blaming the user, preserving workspace status (e.g., grace-period end date `[confirm days with billing]`), auto-retry schedule if any, and two recovery actions: `Retry payment` and `Update payment method` (+ support link).
2. **Removing an admin (confirmation + safeguard):** Modal naming the person and role, explaining what stops immediately (billing access, member management, active sessions/tokens `[confirm]`), and whether the seat becomes available now or at renewal. Pair with a **last-owner block** (cannot leave a workspace ownerless) and **self-removal handling**.
3. **Plan seat cap reached:** Prominent usage meter (`5 of 5 seats used`), blocked/gated `Invite Member` state with direct paths to `Upgrade Seats` or `Deactivate a member`, and an explicit note on whether pending invites count toward the cap.

**Additional states engineering still needs:**
- **Empty / solo workspace (1 owner, 0 invites):** Explain why no other members appear and offer one primary `Invite member` action.
- **Zero search/filter results** (for teams > ~10–20 rows): show the active query/filter and a `Clear filters` link.
- **Loading / slow request & duplicate-charge guard:** skeleton or inline progress state; disable `Confirm & Charge` and `Invite` while in flight; include timeout/retry guidance.
- **Inline validation:** malformed email, duplicate/already-invited email, and **seat reduction below active headcount** (e.g., cannot reduce to 3 seats while 5 are occupied).
- **Pending / async hold:** `Pending invite` (`Resend` / `Revoke`), scheduled seat downgrade effective next cycle, or pending payment authentication.
- **Permission-gated view:** what a `Member` or non-billing `Admin` sees (hidden controls vs read-only view with owner name).
- **Narrow / mobile collapse:** keep the failed-payment / seat-cap alert and primary action above the fold; define whether the table scrolls horizontally or collapses into stacked labeled rows.

---

### 4. Engineering handoff notes & review framing

**Numbered behavior notes to attach to the revised greybox:**
1. **Triggers & transitions:** State exact destination on click, `Back`/`Cancel` return target, and that entered seat counts / invite emails survive payment errors or validation fixes.
2. **State matrix:** Link each of the states in Section 3 to the screen region it replaces or overlays.
3. **Data bounds & truncation:** Define max name/email display truncation rules (keep full email accessible on hover/detail), default sort order (e.g., Owners/Admins -> Active -> Pending -> Deactivated, or alphabetical), pagination/search threshold `[confirm with backend]`, duplicate-invite behavior, and max self-serve seat cap before Sales-assisted flow `[confirm with billing]`.
4. **Responsive stacking order:** Payment/cap banner -> Plan & seat summary -> Primary action -> Filters/search -> Member list.
5. **Boundary note:** Colors, typography, radii, shadows, and illustrations come from the downstream design system / UI pass—do not copy styling from the greybox into CSS.

**How to frame the re-review (don't ask "Any thoughts?"):**
- **Fidelity contract upfront:** *"Colors, type, and spacing are unstyled placeholders. Please review only step order, missing edge cases, and table columns."*
- **Ask 3 concrete structural questions:**
  1. Should `Pending invites` immediately consume a paid seat, or only on acceptance?
  2. When a payment fails, should `Upgrade Seats` and `Invite Member` lock immediately or allow a grace period?
  3. Can a workspace drop seats mid-cycle (with credit) or only at renewal?
- **If someone comments on visuals anyway:** redirect *"make it pop"* -> *"which number or action at the top needs to read first?"*, and *"it looks cluttered"* -> *"which row field isn't needed to decide whether to edit or remove a member?"*
