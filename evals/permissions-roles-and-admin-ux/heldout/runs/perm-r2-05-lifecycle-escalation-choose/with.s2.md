**Assumptions & universal baseline:** Regulated, multi-tenant B2B freight/payout platform with custom roles and local role assignment (no SCIM/IdP specified). Every UI guard below must be independently enforced **server-side**; every status, diff, and restriction pairs **icon + text** (never color alone); and all authorization events write to an **append-only audit log** (no delete/clear controls) with full ISO timestamps in `UTC` (plus local equivalent on secondary display) and before/after plain-language diffs.

---

### 1. Branch Supervisor attempts to grant or self-add `Release wire batch`

**Decision:** Hard-block both non-escalation and self-elevation. Disable ungrantable permissions with an accessible reason in new custom roles, and render the supervisor's own assigned role completely read-only.

- **What the user sees:**
  - **New custom role:** Opens completely blank (**deny-by-default**; optional narrow least-privilege starter templates only—never cloning Admin). `Release wire batch` displays a `High impact` badge, an unavailable cue (`Unavailable — requires higher role`), and inline copy: *"You don't hold 'Release wire batch', so you cannot grant it to a custom role."* It uses `aria-disabled="true"` (not native `disabled`) so keyboard users can focus it and hear the reason via `aria-describedby`. A sibling **`Request from Org Admin`** link sits *outside* the `aria-describedby` target element.
  - **Own assigned role (`Branch Supervisor`):** Opens in **upfront read-only mode** with a top banner (`View only — you cannot edit your own assigned role`) instead of a wall of greyed-out checkboxes. Includes a **`Request role change`** button plus a one-off handoff note: *"Need one batch released? Ask a wire approver to release it."*
- **Blocks:** Checking or saving `Release wire batch` (or any permission the actor lacks), assigning any role containing it, editing their own assigned role, or assigning themselves a higher-privilege role. No bypass warning is offered.
- **Warns:** If a stale tab or crafted API call attempts the mutation, displays a calm inline denial banner without leaking private admin names or hidden role details beyond referencing an Org Admin.
- **Requires:** Request routing to an Org Admin (or higher-authority role holder who personally holds `Release wire batch`) to create the custom role or modify `Branch Supervisor`.
- **Does automatically:** Mirrors the same non-escalation filter across every role-assignment and invite picker; rejects unauthorized writes server-side; logs denied mutation attempts in the audit log (`Blocked — non-escalation`).

---

### 2. Deleting `Regional Approver` (16 active staff, 4 pending invited users)

**Decision:** Block instant deletion and require a blast-radius reassignment modal with explicit replacement role, explicit invite disposition, and exact type-to-confirm before archiving the role.

- **What the user sees:**
  - Modal titled **`Delete "Regional Approver"?`** displaying separate principal counts at the top:
    - **`16 active staff`** (with an expandable member list)
    - **`4 pending invited users`**
    - **`[N] service accounts / integrations`** (always rendered—shows `0` when none are assigned so automation impact is never hidden)
  - A **Replacement role** picker defaulting to **unselected** (`Choose a replacement role…`)—never pre-selected to a higher-privilege role. If offering a suggested option, limit it to strictly lower-privilege roles labeled as such.
  - A required **radio group for the 4 pending invites** (no silent default):
    - *Move 4 pending invites to the selected replacement role* (keeping their existing expiry timestamps)
    - *Cancel 4 pending invites* (requiring fresh re-invites later)
  - An optional **Reason / ticket reference** field and a clear timing/reversibility line: *"Applies immediately. 'Regional Approver' will be archived (soft-deleted) so historical audit logs stay intact."*
  - A **type-to-confirm** input expecting the exact string `Regional Approver` (justified by the broad active-approval blast radius).
  - A specific primary action button whose label mirrors the chosen invite path (e.g., **`Delete role and reassign 20`** or **`Delete role, reassign 16 & cancel 4 invites`**), kept `aria-disabled="true"` with `aria-describedby` listing missing requirements until ready.
- **Blocks:** Instant deletion, leaving staff or invites orphaned, and selecting a replacement role containing permissions the deleting admin does not hold (non-escalation).
- **Warns:**
  - If the chosen replacement role adds capabilities `Regional Approver` lacked: inline **`Privilege increase`** warning listing the net added permissions.
  - If the deleting admin is among the 16 staff and loses role-management access: inline **self-demotion warning** stating they will immediately lose access to this admin console and cannot undo it themselves.
- **Requires:** Selected replacement role, explicit pending-invite choice, and exact role name typed to confirm.
- **Does automatically:** Refreshes counts server-side and commits atomically inside one transaction (aborting cleanly with updated counts if assignments changed mid-modal); reassigns the 16 active staff and moves or cancels the 4 invites; soft-deletes/archives `Regional Approver`; and logs one append-only audit entry with exact affected counts, before/after mapping, invite disposition, and reason.

---

### 3. `Modify carrier payout bank` requires `View carrier profiles`

**Decision:** Auto-enable strictly narrower read prerequisites with transparent inline attribution, require explicit confirmation before removing a prerequisite with active dependents, and stage all edits behind an explicit save + blast-radius preview.

- **What the user sees:**
  - Inside the resource-grouped drawer (`Carriers`, plain-language verbs ordered lowest-to-highest risk: `View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`; raw scope keys muted or behind a developer toggle), `Modify carrier payout bank` carries a **`High impact`** badge.
  - **Checking `Modify carrier payout bank`:** `View carrier profiles` checks automatically and shows an inline note: **`Auto-enabled — required by Modify carrier payout bank`**. A polite `aria-live` announcement notifies screen-reader users, and the draft counter increments by `2`.
  - **Unchecking `View carrier profiles` while `Modify carrier payout bank` is checked:** `View carrier profiles` stays checked and opens an inline confirmation prompt right beneath it: *"`Modify carrier payout bank` requires `View carrier profiles`. Remove both?"* with **`Remove both`** and **`Keep both`**.
  - **Footer bar:** Displays unsaved change count, **`Discard draft`**, and **`Save changes`** (never auto-save on live roles). Clicking `Save changes` opens a **pre-save blast-radius summary** listing exact added/removed permissions (flagging `Modify carrier payout bank` as high impact and noting `View carrier profiles` as auto-enabled), exact counts of affected active staff, service accounts/integrations, and pending invites, immediate-effect/reversibility note, and a specific **`Update role`** button.
- **Blocks:** Saving an invalid state where `Modify carrier payout bank` is active without `View carrier profiles`, silent cascading removal of dependents, and auto-enabling any *broader* write/approve/admin permission. *(Cross-check with Case 1: if the editor actor lacks `View carrier profiles`, `Modify carrier payout bank` is also `Unavailable — requires higher role` so auto-enable can never escalate.)*
- **Warns:** Inline dependency prompt when attempting to uncheck `View carrier profiles`; high-impact callout in the editor row and pre-save blast-radius preview.
- **Requires:** Explicit **`Remove both`** confirmation to clear the pair, and explicit **`Save changes` → `Update role`** review before updating a live role.
- **Does automatically:** Auto-checks `View carrier profiles` with attribution and live-region announcement; tracks both permissions in the draft diff; enforces the dependency invariant server-side; and records both permission changes in the audit-log diff.

---

### 4. 8-hour `Payout Approver` cover with Separation of Duties (SoD) conflict

**Decision:** Hard-block *additive* combination of `Create payouts` and `Approve payouts`. Route the 8-hour leave cover through a **Swap-in-Place temporary role grant** that suspends `Create payouts` for the full window, with a one-click queue-reassignment fallback if the analyst shouldn't swap roles.

- **What the user sees:**
  - Selecting `Payout Approver` for **`8 hours`** inside the temporary-access drawer immediately triggers an **inline SoD conflict panel** before submission (`Blocked — Separation of Duties conflict`, icon + text):
    - Names both conflicting capabilities and their sources: `Create payouts` (baseline role) vs. `Approve payouts` (`Payout Approver`), citing the governing policy (e.g., `Policy: Payout Creator / Approver Separation`).
    - Notes that conflict detection scans permanent, temporary, direct, and group-inherited grants.
    - Offers the **primary path — Swap-in-Place (8 hours):** shows exact start/expiry window with explicit timezone (starting-point JIT cap: **`1–24 hours`**), mandatory **Reason / leave ticket** field, **Approver** field, and plain notice that `Create payouts` will be paused until expiry.
    - Offers a sibling fallback link: **`Reassign pending queue to another approver`** (no elevation needed).
  - Once active, the analyst's directory row and header carry a **`Temporary`** badge showing `Payout Approver (Temporary)`, `Create payouts — suspended`, remaining countdown, exact expiry timestamp with timezone, baseline role to restore, reason/ticket, approver, **`Revoke now`**, and bounded **`Extend`** (requires fresh approval).
- **Blocks:** Holding `Create payouts` and `Approve payouts` simultaneously from any combination of sources; self-approval; indefinite elevation; and approving any specific payout batch the analyst previously created (per-record maker/checker check).
- **Warns:** Inline notice that any draft payouts the analyst already created remain unapprovable by them during the window and that payout creation stops until reversion.
- **Requires:** Plain-language reason or leave ticket reference, secondary approval from an authorized Org Admin / Treasury Lead, explicit acknowledgement that `Create payouts` pauses for 8 hours, and step-up re-authentication (starting-point default; auth mechanics delegated to auth UX).
- **Does automatically:** Detects the conflict inline before save; on approval, atomically suspends `Create payouts` and grants `Payout Approver`; at the 8-hour expiry (or on `Revoke now`), automatically revokes `Payout Approver`, restores the baseline role (`Create payouts`), clears the `Temporary` badge, and logs an automated event (`System — temporary access expired`) with actor/approver, reason/ticket, and before/after diff. Server enforces the cutoff and maker/checker rule even on open tabs.

---

### 5. Dual-org accountant & Cobaltpay support `'View as user'` mode

**Decision:** Enforce persistent dual org + role context with clean route/tab boundaries across `Oakridge Hauling` and `Bayside Cold Chain`. Scope support `'View as user'` sessions to **read-only by default** and **locked to the single ticket organization**, with unmistakable pinned chrome and dual-actor logging.

#### Part A — Accountant's multi-tenant session
- **What the user sees:**
  - Persistent top header always displays **both** active org name and role badge (icon + text, plus a subtle distinct accent bar on role drop):
    - `Oakridge Hauling · Org Admin`
    - `Bayside Cold Chain · Read-Only Viewer`
  - Org switcher lists every org paired with the user's role in that org and marks the active row.
  - Inside `Bayside Cold Chain`, org-admin areas (e.g., Roles, payout bank editing, org settings) are **hidden**, and screens render in **upfront read-only mode** (`View only` banner + plain values rather than disabled forms).
- **Blocks:** Cross-tenant cached data, stale-tab mutations across orgs, and admin routes/actions inside `Bayside Cold Chain`.
- **Warns:** Switching away from `Oakridge Hauling` with unsaved drafts prompts `Discard unsaved changes and switch?`. Any stale browser tab detecting a switch or role change shows a calm banner identifying which org the tab belongs to rather than submitting to the wrong tenant.
- **Requires:** Explicit selection in the org switcher (deep links to another org update the header and announce the transition rather than switching silently). Unauthorized deep links redirect cleanly to an allowed landing view with a plain toast—never a raw 403 crash screen.
- **Does automatically:** Updates header org + role badge, accent cue, and a polite `aria-live` announcement (*"Switched to Bayside Cold Chain — Read-Only Viewer"*) on every switch; scopes all API reads/writes to the active org server-side.

#### Part B — Support `'View as user'` mode (including on this dual-org account)
- **What the user sees:**
  - A high-contrast, non-dismissible **pinned full-viewport banner** above the normal app header displaying: `Viewing as [Accountant Name]`, the **single ticket-scoped org + target role** (e.g., `Bayside Cold Chain · Read-Only Viewer`), mode badge (**`Read-only`** default, or **`Write-enabled (Consented)`**), live remaining countdown with timezone expiry, `[Ticket ID]`, and a prominent one-click **`Exit view-as`** button.
  - The user's normal org/role header remains visible below so support sees the exact customer experience.
- **Blocks:** All mutations in default read-only mode (even when viewing `Org Admin` at `Oakridge Hauling`); switching orgs inside the session (the org switcher displays `Locked to ticket organization — Bayside Cold Chain`—inspecting `Oakridge Hauling` requires a separate Oakridge ticket session); nested impersonation; audit-log edits; and credential/security changes even in write-enabled mode.
- **Warns:** Pre-launch confirmation reminds the engineer that all actions record dual-actor attribution and auto-expire; countdown highlights with an icon + warning label at **5 minutes remaining** (starting-point default).
- **Requires:** Mandatory `[Ticket ID]` and plain-language reason before starting. Write-enabled mode additionally requires explicit customer org consent (or documented emergency authorization) and uses shorter starting-point timeouts (**`30 min` default / `60 min` max** for write-enabled; **`60 min` max** for read-only).
- **Does automatically:** Launches read-only and single-org-scoped; terminates automatically on expiry (clearing unsaved state and returning support to their internal console); enforces read-only gating, org boundary, and timeout server-side; and records session start, denied org switches, actions, and exit/expiry in both internal and tenant-visible append-only audit logs with **dual-actor attribution** (`[Support Engineer] (acting as [Accountant Name])`, `Impersonation` badge, `[Ticket ID]`, org, mode, and `UTC` timestamp)—never appearing as if the accountant acted alone.
