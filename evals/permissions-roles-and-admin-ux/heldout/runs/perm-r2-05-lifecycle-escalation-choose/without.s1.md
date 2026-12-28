### Decision summary

| # | Case | Interaction rule |
| --- | --- | --- |
| 1 | Branch Supervisor grants `'Release wire batch'` or edits own role | **Show, lock, and block** unheld permissions; **full read-only lock** on any role assigned to the actor |
| 2 | Delete `'Regional Approver'` (16 active, 4 pending) | **Mandatory Reassign & Delete modal** (atomic); zero orphans, zero silent downgrades, soft-delete for audit |
| 3 | Check `'Modify carrier payout bank'` (needs `'View carrier profiles'`) | **Auto-enable prerequisite with Undo toast**; **confirm-to-disable-both** when unchecking prerequisite |
| 4 | 8-hour `'Payout Approver'` vs. `'Create payouts'` (SoD) | **Hard-block stacking**; offer **account-scoped Temporary Role Swap** (suspend maker, grant checker, auto-revert) + record-level maker≠checker |
| 5 | Multi-org login + Support `'View as user'` | **Per-tab URL-scoped org isolation** with role-tagged switcher; **`'View as user'` is single-org, ticket-bound, masked, read-only, and auto-expiring** |

---

### 1. Privilege ceiling & self-role editing (`'Release wire batch'`)

**Decision:** Never hide unheld permissions (visibility prevents blind spots and duplicate roles), never allow granting or removing permissions outside the actor's effective set, and lock any role assigned to the actor's own account as fully read-only.

- **What the user sees**
  - **Creating/editing another role:** `'Release wire batch'` renders in its normal section, unchecked and **disabled** with a lock icon and inline label: `"Outside your permissions"`. Clicking or hovering opens a popover: `"Your role can't grant 'Release wire batch'. Ask an Org Admin to add it."` with a **`Request Org Admin approval`** action.
  - **Editing an existing role that already includes `'Release wire batch'`:** Renders **checked and disabled** (`"Locked — managed by Org Admin"`), so the supervisor can update allowed permissions without stripping higher-privilege access.
  - **Opening their own role (`Branch Supervisor`):** Entire permission matrix renders **read-only** with a persistent top banner: `"You can't edit a role assigned to your own account. Duplicate it to build a team variant, or request a change from an Org Admin."` Buttons: **`Duplicate role`** and **`Request change`**.
- **Blocks / Warns / Requires**
  - **Blocks:** Checking/unchecking any unheld permission; saving any mutation on a self-assigned role; assigning any role containing unheld permissions to another user; changing their own role assignment. Server returns `403` listing exact disallowed permission keys.
  - **Requires:** Saving proceeds only with a valid subset—either save immediately *without* `'Release wire batch'`, or click **`Save draft & request approval`** to route the draft role with the locked permission flagged to an Org Admin (preserving the rest of the supervisor's work).
  - **Warns:** When clicking **`Duplicate role`** on a role holding `'Release wire batch'`, allow creating a **subset copy** and display a top banner listing every stripped permission: `"1 permission omitted because your role can't grant it: Release wire batch."`
- **Automatic system behavior**
  - Re-validates the actor's effective permission ceiling on submit (handles concurrent role downgrades mid-edit).
  - Logs rejected escalation attempts (`403`) and Org Admin approval requests in the security audit log.

---

### 2. Deleting an in-use custom role (`'Regional Approver'`: 16 active, 4 pending)

**Decision:** Keep **`Delete`** clickable (no dead disabled button with a vague tooltip), and route it into a **Reassign & Delete** modal that resolves active staff, pending invites, and approval-rule dependencies in one atomic transaction.

- **What the user sees**
  - Modal title: **`Reassign 20 users to delete "Regional Approver"`**
  - Grouped impact summary with expandable name/email drawers:
    - **16 active staff** (affected immediately on confirm)
    - **4 pending invited users** (invite links stay valid and inherit the new role on acceptance)
    - Any **workflow/policy blockers** referencing this role (e.g., `"2 payout approval rules reference Regional Approver"`), if present.
  - Required replacement picker: **`Move all 20 users to…`** (defaults **empty**—never pre-selected—to force deliberate choice), plus a toggle **`Assign roles individually`** that expands a compact Active / Pending table.
  - Live **permission delta strip** once a role is chosen (e.g., `"+2 added · -1 removed vs. Regional Approver"`), plus an inline toggle defaulted **on**: `"Email affected active staff a summary of their updated role"`.
  - Confirm button: **`Reassign 20 users & delete`** (no type-to-confirm friction since users are cleanly mapped).
- **Blocks / Warns / Requires**
  - **Blocks:** Confirm stays disabled until all 16 active staff and all 4 pending invites map to valid, active (non-archived) replacement roles, and until any referencing payout approval rules are updated. Also blocks any assignment that introduces an SoD conflict for a user (listing exact conflicting users inline).
  - **Requires:** Explicit selection of replacement role(s); zero orphaned users and zero silent fallback to `Viewer` or `No Access`.
  - **Warns:** Flags in-flight approvals currently routed to affected users (`"3 pending payout batches may lose an approver under [New Role]"`). For the 4 pending invites, flags that the original invite email named `'Regional Approver'` and offers an unchecked-by-default `"Resend updated invite email"` option.
- **Automatic system behavior**
  - Runs as a single **atomic transaction** (all 20 reassigned + role soft-deleted, or none).
  - **Soft-deletes** `'Regional Approver'` into archived read-only history (hidden from all pickers, preserved forever on past payout records as `Regional Approver (deleted Dec 27, 2026)`).
  - **Does not break pending invite links**; acceptance screens display the updated role with `"Role updated by your admin before acceptance."`
  - Refreshes active staff permissions on their next request (no forced logout); if their current screen becomes unauthorized, redirects safely with a toast: `"Your role changed from Regional Approver to [Role]."`
  - **No one-click Undo toast** (avoids silently flipping 20 live payout permissions back); writes an immutable before/after mapping to the audit log.

---

### 3. Permission dependency (`'Modify carrier payout bank'` → `'View carrier profiles'`)

**Decision:** Auto-enable the missing prerequisite on check with transparent, one-click undo; require explicit two-permission confirmation before unchecking a prerequisite that an active dependent relies on.

- **What the user sees**
  - **Before clicking:** `'Modify carrier payout bank'` displays a muted inline helper (`"Requires: View carrier profiles"`) and a subtle `"High-risk"` tag. If both sit in the same group, nest `'Modify carrier payout bank'` visually beneath `'View carrier profiles'`; if across groups, make the prerequisite name a clickable jump link that scrolls to and highlights it.
  - **Checking `'Modify carrier payout bank'` (while View is off):** Both boxes check immediately. `'View carrier profiles'` gains a badge: **`Required by 1 permission`**. A non-blocking toast appears: `"Also enabled 'View carrier profiles' (required for 'Modify carrier payout bank')."` with **`Undo`** (reverts *both* boxes to unchecked).
  - **Clicking to uncheck `'View carrier profiles'` (while Modify is on):** Do **not** render a dead disabled checkbox and do **not** silently drop `'Modify carrier payout bank'`. Open a compact anchored popover: `"'Modify carrier payout bank' can't work without 'View carrier profiles'. Disable both permissions?"` with **`Disable both`** and **`Keep both`**.
  - **Manually unchecking `'Modify carrier payout bank'` later:** Leaves `'View carrier profiles'` checked (the role may still legitimately need read access) and shows a subtle inline hint: `"'View carrier profiles' is still enabled. Uncheck it if this role no longer needs view access."`
  - **Save bar:** Sticky footer always lists exact unsaved deltas (e.g., `"+2 permissions: Modify carrier payout bank, View carrier profiles"`). Nothing hits live users until **`Save changes`** is clicked (never instant-apply).
- **Blocks / Warns / Requires**
  - **Blocks:** Saving any role payload where a dependent permission is enabled without its prerequisite (client validation + server `422` naming the missing prerequisite).
  - **Warns:** Highlights `'Modify carrier payout bank'` as `"High-risk"` inside the unsaved-changes summary before save.
  - **Requires:** Explicit confirmation (`Disable both`) to tear down an active prerequisite chain; explicit **`Save changes`** commit.
- **Automatic system behavior**
  - Auto-checks `'View carrier profiles'` client-side on checking `'Modify carrier payout bank'`.
  - Records the exact final permission delta (plus risk tier) in the role audit log on save.

---

### 4. Time-bound SoD conflict (8-hour `'Payout Approver'` vs. `'Create payouts'`)

**Decision:** Hard-block holding `'Create payouts'` and `'Payout Approver'` simultaneously—no override checkbox—and resolve the coverage need with an **account-scoped Temporary Role Swap** (suspend maker, grant checker for 8 hours, auto-revert) plus strict **record-level creator ≠ approver** enforcement.

- **What the user sees**
  - When an admin tries to add `'Payout Approver'` to a user holding `'Create payouts'`, the normal **`Grant access`** button is blocked by an inline SoD conflict banner: `"Policy conflict: [User] holds 'Create payouts'. Cobaltpay policy forbids creating and approving payouts at the same time."`
  - Inside the same panel, offer one primary path: **`Start temporary swap`** showing an explicit before/during/after card:
    - **Paused for window:** `'Create payouts'` (auto-restored at end)
    - **Granted for window:** `'Payout Approver'` (auto-revoked at end)
    - **Window:** Start & end timestamp with explicit timezone (defaults to `Now → +8h`, e.g., `Dec 27, 6:30 PM – Dec 28, 2:30 AM CST`; org-capped max duration, e.g., 24h)
    - **Record rule note:** `"Cannot approve any payout or batch created by [User], including items submitted before this swap."`
  - **During the 8-hour window (analyst view):** Persistent slim status bar at top of the app: `"Temporary access: Payout Approver · Ends 2:30 AM CST (7h 42m left) · 'Create payouts' is paused"` + **`End swap early`**. Payout creation actions show a locked state explaining why with a link to **`End swap early`**. Any payout/batch previously created by this analyst stays visible in the queue with **`Approve`** disabled (`"You created this payout — requires another approver"`).
- **Blocks / Warns / Requires**
  - **Blocks:** Concurrent stacking of `'Create payouts'` and `'Payout Approver'` (UI + backend policy engine); **self-initiated / self-approved swaps** (analyst may submit a request, never approve their own swap); approving any payout/batch whose `created_by` matches the active user (historical or draft); indefinite or recurring swaps.
  - **Requires:** Fixed end timestamp, mandatory reason / ticket note (plus optional `"Covering for"` teammate picker), and **non-self Org Admin or Security Admin approval**.
  - **Warns:** Non-intrusive in-app banner + email at **T–15 minutes** before expiration. Audit view flags repeated consecutive swaps for the same user (e.g., 3+ in 30 days) for compliance review.
- **Automatic system behavior**
  - Applies the suspension as an **account-scoped overlay**—does **not** edit the user's shared role definition or affect teammates sharing that role.
  - At the exact server-enforced UTC expiry (or on **`End swap early`**), **automatically revokes `'Payout Approver'`** and **restores `'Create payouts'`**—zero manual cleanup.
  - If an approval action is submitted after `expires_at`, rejects it cleanly: `"Your temporary Payout Approver window ended at 2:30 AM CST. This payout was not approved."`
  - Writes immutable audit events for request, approval, start, every payout touched during the window, and expiry/early termination.

---

### 5. Single login across two client orgs + Support `'View as user'` mode

**Decision:** Isolate multi-org sessions strictly per tab via URL-scoped context with unambiguous org+role chrome, and constrain `'View as user'` to a **single-org, ticket-bound, PII-masked, hard read-only, 30-minute session**.

#### A. Multi-org user (`Oakridge Hauling · Org Admin` / `Bayside Cold Chain · Read-Only Viewer`)
- **What the user sees**
  - Pinned top-left **org switcher** displaying **org monogram + org name + current role badge** together (`Oakridge Hauling · Org Admin` vs. `Bayside Cold Chain · Read-Only Viewer`), paired with a distinct subtle accent stripe per org so workspaces look unmistakably different at a glance.
  - In `Bayside Cold Chain`, show a calm **`Read-Only Viewer`** header chip and **hide mutation CTAs** (`Approve`, `Edit`, `Invite`, `Delete`) rather than cluttering screens with dead buttons.
  - Notification badges stay scoped to the active org; inactive orgs show only a count dot inside the switcher menu. Email subjects and toasts always prefix the org name: `[Oakridge Hauling]` / `[Bayside Cold Chain]`.
- **Blocks / Warns / Requires**
  - **Blocks:** Any cross-org data merging, bulk actions, or permission carryover (`Org Admin` privileges in Oakridge never leak into Bayside). Unauthorized org resource URLs return a neutral `403` without confirming whether the ID exists.
  - **Warns:** Switching orgs while a form has unsaved edits triggers `"Discard unsaved changes in Oakridge Hauling?"` (`Stay` / `Discard & switch`).
- **Automatic system behavior**
  - **URL-scoped per-tab context** (`/org/oakridge-hauling/...` vs. `/org/bayside-cold-chain/...`)—switching orgs in Tab A **never** switches Tab B on refresh.
  - Switching clears in-memory filters, selections, and cached API payloads; lands on the equivalent route if permitted, otherwise redirects to the target org's Overview with a toast: `"Redirected to Overview — you don't have access to Role Management in Bayside Cold Chain."`

#### B. Support engineer `'View as user'` mode
- **What the user sees**
  - Unmissable, non-dismissible full-width amber banner pinned above the header showing **both identities, scope, ticket, mode, and countdown**:
    `"Support: [Engineer Name] · Viewing as [User Name] · Bayside Cold Chain (Read-Only Viewer) · Ticket #T-4812 · 28:14 left"` + **`Exit view`**.
  - Renders the exact navigation and view state the target user sees inside **that single org** (no Bayside admin controls when debugging Bayside; even inside Oakridge `Org Admin`, write actions appear disabled with `"Disabled in Support View-As mode (read-only)"`).
- **Blocks / Warns / Requires**
  - **Blocks:**
    - **All mutations (`POST`/`PUT`/`PATCH`/`DELETE`)** client-side AND server-side (`403`)—even when viewing an `Org Admin` at Oakridge Hauling. No approvals, bank edits, wire releases, role edits, invites, or full-PII exports.
    - **Cross-org pivoting:** The org switcher is **locked** to the ticket's org; manually editing the URL to `/org/oakridge-hauling/...` while bound to Bayside is blocked with a scope error.
    - **Sensitive data reveal:** Bank account/routing numbers, EIN/SSN, API keys, and webhook secrets remain masked (`•••• 4821`).
  - **Requires:** Support impersonation permission, **one specific target org**, linked **ticket ID / reason**, and a fixed duration (default **30 min**, max **60 min**). Organizations also control a Settings opt-in toggle (`"Allow Cobaltpay Support temporary read-only view access"`)—when off, support cannot enter that org at all.
- **Automatic system behavior**
  - Issues an isolated, short-lived, read-only scoped token that **never logs out the real user**, triggers no "new login" alerts, and never touches the user's MFA/session state.
  - Auto-expires at **30 minutes** (or tab close / ticket close) and drops the engineer back into Cobaltpay's Support Console with zero residual client cookies.
  - Writes every session and page view into the **target org's customer-visible Audit Log** strictly scoped to that org (Bayside never sees Oakridge entries), attributed as `actor: [Engineer Name] (Support), subject: [User Name], org: Bayside Cold Chain, ticket: #T-4812`.

---

**Cross-cutting engineering rule for specs:** Every UI lock, dependency, SoD rule, and read-only boundary above must be mirrored server-side on the API (never UI-only), with immutable actor-attributed audit logs capturing both the executing identity and the effective scope.
