*Assumptions: Cobaltpay operates at the regulated, multi-tenant B2B tier where money-movement permissions are high-impact/sensitive. Any numeric caps not stated in your brief (such as timeout windows and JIT bounds) are starting-point defaults to confirm with compliance.*

Across all five cases, **every UI guard is strictly UX guidance**—Cobaltpay's backend must independently enforce authorization, tenant isolation, dependency validity, separation of duties (SoD), and non-escalation on every API call. All statuses pair **icon + text label** (never color alone), and all timestamps display **full date + explicit timezone** (UTC default).

---

### 1. Branch Supervisor attempts to grant `'Release wire batch'` (new custom role) or edit their own role

**Decision:** Keep `'Release wire batch'` visible so the boundary is clear, lock it against selection with accessible inline reasons, and block both above-level delegation and self-elevation.

- **What the user sees**
  - **New custom role:** Opens **blank (deny-by-default)**—never clones Admin or Branch Supervisor. Inside the `Wire & Payout Execution` group, `'Release wire batch'` displays a **`High impact`** badge, a lock icon, and primary label **`Release wire batch`** (raw scope key muted/secondary) with the inline note: **`Unavailable — requires a permission you don't hold.`**
  - **Editing their own role (`Branch Supervisor`):** A pinned banner appears at the top of the drawer: **`Self-modification restricted — you cannot add permissions to a role assigned to you.`** All ungranted permissions in their own role are locked with that reason (and `'Release wire batch'` cites both rules).
  - **Accessibility & no metadata leaks:** Locked checkboxes use **`aria-disabled="true"`** (never native `disabled`), remain keyboard-focusable, ignore click/Space activation, and bind to their reason text via `aria-describedby`. Any sibling **`Request access`** / **`Ask Org Admin`** button sits **outside** the `aria-describedby` target so screen readers do not fold button copy into the field description. Denial copy names only the required role tier (`Org Admin`)—never specific admin names or emails.
- **Blocks**
  - Checking `'Release wire batch'` in any custom role, cloning an existing role that contains ungrantable permissions (block upfront rather than silently stripping), or inviting/assigning someone to a role holding `'Release wire batch'`.
  - Adding any permission to a role currently assigned to the actor, or creating a new role and assigning it to themselves.
- **Warns**
  - If the Supervisor removes permissions they currently hold, trigger the **self-demotion guard** warning that access loss is immediate and cannot be self-reverted (and block outright if it would remove the final active Org Owner).
- **Requires**
  - A separate higher-authority workflow (`Org Admin` approval) to create/assign roles with `'Release wire batch'` or elevate the Supervisor.
- **Backend & audit:** Reject unauthorized grants and self-elevation with HTTP `403`, and write an append-only audit entry on blocked escalation attempts (actor, attempted permission, target role, UTC timestamp).

---

### 2. Deleting `'Regional Approver'` (16 active staff, 4 pending invites)

**Decision:** Block instant deletion and gate retirement behind a high-impact blast-radius modal that requires intentional reassignment of active staff, an explicit disposition for pending invites, and type-to-confirm—archiving the role behind the scenes for audit integrity.

- **What the user sees**
  - A **blast-radius modal** separating exact affected counts: **`16 active staff`**, **`4 pending invited users`**, and **`0 service accounts / integrations`** (explicit zero reassures admins Cobaltpay checked machine principals), with an expandable link to inspect the exact people and invitees.
  - A permission-diff preview updating dynamically once a replacement role is picked (**`+ Added`** / **`- Removed`** plain-language verbs, flagging any high-impact changes).
  - If open payout/wire batches await approval *exclusively* from `'Regional Approver'`, an advisory callout flags the pending queue count so operations do not stall silently.
  - Explicit timing/reversibility copy: changes apply immediately upon confirmation, and `'Regional Approver'` is **archived (soft-deleted)** rather than purged so historical logs keep intact references.
- **Blocks**
  - Instant delete and generic `OK` confirms. The final danger button—labeled **`Delete role and reassign`**—stays **`aria-disabled="true"`** until all required fields are complete.
  - Assigning a replacement role that violates **non-escalation** (holds permissions the acting admin lacks) or triggers an **SoD conflict** for any of the 16 active staff (lists the affected users so the admin resolves them first).
- **Warns**
  - If the chosen replacement role is **higher-privilege** than `'Regional Approver'`, show a prominent warning banner listing every newly gained sensitive permission and require explicit acknowledgment before confirming.
  - If **lower-privilege**, state clearly which approval capabilities the 16 staff will immediately lose.
- **Requires**
  - **Replacement role picker for the 16 active staff:** Starts **unselected** (never defaults to a higher-privilege role such as Admin/Owner).
  - **Pending-invite disposition radio (for the 4 pending invites):** Starts **unselected** with two explicit choices—**`Reassign pending invites to [replacement role]`** (blocked if above the actor's grant authority) or **`Cancel pending invites (must be re-sent with a new token)`**.
  - **Type-to-confirm:** Admin must type `Regional Approver` exactly (paired with an optional reason/ticket reference field).
- **Does automatically:** On confirm, executes role archival, staff reassignment, and pending-invite update in a single **atomic server-side transaction** (all succeed or all roll back) and records an immutable audit event with actor, UTC timestamp, deleted-role permission snapshot, before/after diff, ticket/reason, and exact affected counts (`16`, `4`, `0`).

---

### 3. Checking `'Modify carrier payout bank'` (requires `'View carrier profiles'`)

**Decision:** Auto-enable the strictly narrower read prerequisite in draft state with a clear inline note and live-region announcement, intercept later attempts to remove the prerequisite with a cascade confirmation, and never auto-save live roles.

- **What the user sees**
  - `'Modify carrier payout bank'` carries a **`High impact`** badge (icon + text) to signal fraud/ACH-diversion risk.
  - Immediately upon checking it while `'View carrier profiles'` is off, `'View carrier profiles'` checks itself and displays a persistent inline note: **`Auto-enabled — required by "Modify carrier payout bank".`**
  - A polite **ARIA live region** announces the off-row change for keyboard and screen-reader users (*"View carrier profiles was automatically enabled because Modify carrier payout bank requires it."*).
  - An explicit unsaved-changes footer/bar tracks the staged draft (`2 unsaved changes` — **`Save changes`** / **`Discard draft`**).
- **Does automatically**
  - Checks `'View carrier profiles'`—and **only** strictly narrower prerequisite view/read rights (never auto-enables broader write, approval, wire-release, or admin permissions).
  - If `'View carrier profiles'` was *already* granted before editing, leaves it marked as existing (not `Auto-enabled` or `Added`).
  - If the admin later **unchecks `'Modify carrier payout bank'`**, leaves `'View carrier profiles'` **checked** (legitimate read-only access may be intended), clears the `Auto-enabled` label, and shows a quiet optional hint: *"No longer required by another permission."*
- **Warns (when attempting to uncheck the prerequisite)**
  - Unchecking `'View carrier profiles'` while `'Modify carrier payout bank'` remains checked intercepts the click with an inline confirmation prompt naming the dependent: **`"Modify carrier payout bank" requires "View carrier profiles".`** Choices: **`Turn off both`** (unchecks both in draft) or **`Keep enabled`** (cancels the uncheck).
- **Blocks**
  - Auto-saving permission toggles on a live role.
  - Saving a partial/invalid state via API (backend rejects payloads containing `'Modify carrier payout bank'` without `'View carrier profiles'`).
  - Auto-enabling a prerequisite the acting admin does not hold (mirrors Case 1 non-escalation).
- **Requires**
  - Clicking **`Update role`** after reviewing the **pre-save blast-radius preview** (exact added/removed permissions, separate counts of active staff, service accounts/integrations, and pending invites, plus immediate/next-token timing).

---

### 4. Temporary 8-hour `'Payout Approver'` elevation vs. SoD (`Create payouts` ≠ `Approve payouts`)

**Decision:** Block simultaneous creator + approver access even for an 8-hour window. Offer a **Temporary Role Swap** as the primary path (pausing `'Create payouts'` for the exact 8 hours), alongside a one-off handoff option—never silently overriding SoD.

- **What the user sees**
  - On selecting `'Payout Approver'` for the analyst, an inline **SoD Conflict callout** appears immediately before save/submit, naming the two conflicting capabilities (**`Create payouts`** vs **`Approve payouts`**), the governing rule (**`Dual-control payout segregation`**), and the exact source role/group granting `'Create payouts'` (provenance).
  - Three explicit paths appear in order of safety:
    1. **Primary (recommended): `Request 8-hour temporary role swap`** — suspends `'Create payouts'` and activates `'Payout Approver'` for 8 hours, preserving dual control continuously.
    2. **Alternative (preferred when only specific batches need coverage): `Hand off pending payouts to an existing Approver`** — avoids privilege elevation altogether.
    3. **Exceptional (not default): `Emergency SoD exception`** — hidden from standard request flow; requires step-up re-auth, dual-admin approval, mandatory incident ticket, and a hard short expiry.
  - While the 8-hour swap is active, the analyst's directory row, detail panel, and header display a **`Temporary`** badge (icon + text), **`Create payouts — Temporarily paused`**, exact remaining countdown, expiry timestamp **with timezone** (e.g., `2026-12-28 02:00 UTC`), baseline role to restore, stated reason, and approver—plus **`Revoke now`** and bounded **`Extend / Re-request`** controls.
  - An inline advisory notes that any pending payouts the analyst previously drafted remain locked from their approval (*"X payouts you created remain ineligible for your approval during this window."*).
- **Blocks**
  - Granting `'Payout Approver'` alongside active `'Create payouts'` (permanent, temporary, or inherited from a group).
  - Self-approval of the elevation request, and approving any payout the analyst personally created (even after swapping roles).
  - Silently extending past the configured cap (starting point: 1–24 hours bounded window).
- **Requires**
  - Target role & exact scope (org/branch), explicit **8-hour duration** with start/expiry timestamps (`UTC`), plain-language **reason** (covering teammate on leave) + ticket/reference ID, and **separate authorized approver**.
- **Does automatically**
  - At hour 8, **reverts** the analyst to baseline (removes `'Payout Approver'`, restores `'Create payouts'`) with zero manual cleanup. Open browser tabs re-validate server-side on next action and display a calm role-updated notice instead of a raw 403 crash.
  - Logs immutable audit entries for request, approval, manual early revoke, and **`System — temporary access expired`** with before/after diffs, exact UTC timestamps, reason/ticket, and approver.

---

### 5. Multi-tenant accountant login & Cobaltpay support `'View as user'` mode

**Decision:** Keep active org and current role persistently visible in the header with clean tenant isolation on switch; default support `'View as user'` to single-org read-only sessions with pinned high-contrast chrome, strict timeout, blocked money-movement actions, and dual-actor audit logging.

#### A. Independent accountant (`Oakridge Hauling · Org Admin` ↔ `Bayside Cold Chain · Read-Only Viewer`)
- **What the user sees**
  - **Persistent header dual cue** on every page: active org name, switcher trigger, **and** current role badge with icon + text (**`Org Admin`** at Oakridge Hauling vs **`Read-Only Viewer`** at Bayside Cold Chain)—optionally paired with a subtle distinct accent bar, never buried in a profile menu and never color alone.
  - Inside the **org switcher dropdown**, every row shows org name + that org's role badge, with a checkmark + `Active` text on the current org.
  - In **Bayside Cold Chain**, views open in **upfront read-only mode** (plain values + subtle `View only` banner) and Oakridge-only admin areas (Roles & Permissions, Wire Release, Billing/Member Admin) are **hidden** rather than displayed as dead locked buttons.
- **Does automatically**
  - Switching immediately updates the header org name, role badge, and accent strip, firing a polite **ARIA live-region announcement** (*"Switched to Bayside Cold Chain. Role: Read-Only Viewer."*).
  - Flushes/partitions client-side tenant state and cached data so zero Oakridge records linger in memory or DOM.
  - If switching from an admin-only route (e.g., Oakridge `Roles & Permissions`), **redirects cleanly** to Bayside's Overview with a calm notice (*"Roles & Permissions isn't available with Read-Only Viewer access in Bayside Cold Chain. Showing Overview."*)—never a raw 403 crash.
- **Warns / blocks**
  - If the accountant has unsaved drafts in Oakridge when attempting to switch, warns **`Discard unsaved changes and switch, or stay?`**
  - Across multiple browser tabs, every request carries the target tenant ID and re-checks RBAC server-side—if access changed or expired in another tab, block the mutation calmly without leaking cross-tenant state.

#### B. Cobaltpay support engineer `'View as user'` mode
- **What the user sees**
  - A **high-contrast, viewport-wide pinned banner** anchored above the tenant/role header (cannot be dismissed or scrolled past) showing:
    - **`Viewing as [Accountant Name]`**
    - Single target org + target role (e.g., **`Oakridge Hauling · Org Admin`** or **`Bayside Cold Chain · Read-Only Viewer`**)
    - Access mode badge (icon + text): **`Read-only`** (default) or **`Write-enabled`**
    - Remaining countdown + expiry with timezone (e.g., `42m remaining — ends 2026-12-27 19:15 UTC`)
    - `[Ticket ID]` and a prominent keyboard-reachable one-click **`Exit view-as`** button.
- **Blocks**
  - Cross-org bleed: a `'View as user'` session is scoped to **one explicitly selected org** (e.g., debugging a Bayside ticket never grants implicit access into Oakridge). Inspecting the other org requires exiting and initiating a new scoped session.
  - Default write access: sessions start **`Read-only`** unless gated write access is explicitly authorized.
  - **Irreversible money-movement and credential/security mutations even during write-enabled sessions** (e.g., `'Release wire batch'`, `'Modify carrier payout bank'`, deleting roles, editing MFA/passwords/API secrets), returning an explicit impersonation-policy reason distinct from a user-permission error.
- **Requires**
  - Before starting any session: `[Ticket ID]` and plain-language reason.
  - Before starting a **write-enabled** session: **explicit customer consent** (or documented break-glass emergency ticket with secondary approval) and a stricter timeout (starting-point defaults: **60 min max** for read-only, **30 min max** for write-enabled).
- **Does automatically**
  - At timeout, terminates the session immediately, clears tenant-scoped client state, and returns the engineer to the internal support console with a confirmation banner (`View-as session ended`).
  - **Dual-actor immutable audit logging:** Logs session start, exit/timeout, blocked attempts, and any write-enabled mutations with **both identities**—`Support: [Engineer Name] (acting as [Accountant Name])`—plus an **`Impersonation`** badge (icon + text), target org, `[Ticket ID]` / session ID, UTC timestamp, and before/after diff. Support actions never appear attributed to the accountant alone.

---

### Spec cross-check before drafting
If you turn these five rules into engineering specs next, carry over one shared checklist:
1. Every restricted or high-impact control defines its **server-side rejection contract** (`403` / atomic rollback / tenant-scoped auth check).
2. Every role mutation, SoD swap, blocked escalation, and impersonation action writes to the **append-only audit log** (UTC timestamps, no edit/delete/clear controls, before/after plain-language diffs, actor/source/impersonation attribution, CSV/JSON export).
3. Keep raw permission keys tucked into secondary metadata or a developer toggle; lead every card, drawer, and diff with plain-language verbs.
