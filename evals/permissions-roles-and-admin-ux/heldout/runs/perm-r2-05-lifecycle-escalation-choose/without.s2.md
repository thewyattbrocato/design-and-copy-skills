Here are five committed interaction rules ready to drop into specs. Each enforces a single pattern with no hedging and keeps security boundaries consistent across all five flows.

---

### Quick Matrix

| Case | Core Rule | Primary Mode |
| :--- | :--- | :--- |
| **1. Privilege ceiling & self-edit** | Grant ceiling + read-only self-role | Hard block, visible-but-disabled |
| **2. Delete in-use role** | Guided atomic reassign & delete | Hard block until count = 0 |
| **3. Permission dependency** | Auto-check parent; confirm before removing dependents | Instant auto-enable + inline confirm |
| **4. 8-hr SoD-conflicting coverage** | Mutually exclusive time-boxed swap (no stacking) | Dual-control + hard auto-expiry |
| **5. Multi-org & Support mode** | URL-scoped single org; strict single-org read-only impersonation | Hard tenant isolation |

---

### 1. Branch Supervisor Grants or Self-Adds `Release wire batch`

**Decision:** Enforce a strict **grant ceiling** (no user can grant, revoke, or assign a permission they do not hold) and a **self-role lock** (no user can modify permissions on a role assigned to them). Keep restricted permissions **visible and disabled** — never hidden.

* **What the user sees:**
  * **Creating or editing another role (within ceiling):** `Release wire batch` renders **visible, unchecked, and disabled** with a lock icon and inline helper text: *"You don't hold this permission, so you can't grant it."*
  * **Editing their own role (`Branch Supervisor`):** The entire permission matrix renders **read-only** under an info banner: *"You can't edit permissions on a role assigned to you. Request changes from an Org Admin."*
  * **Viewing an existing role that already contains `Release wire batch`:** The entire permission matrix opens **read-only** (including checked `Release wire batch`), with banner: *"This role includes permissions you don't hold and is view-only."*
  * **Escalation CTA:** Every locked state offers a secondary button: **`Request change from Org Admin`** (pre-fills target role and requested permission).
* **Blocks:**
  * Toggling `Release wire batch` on any create, edit, or self-role screen.
  * Assigning any *existing* role that holds `Release wire batch` (to themselves or anyone else) — disabled in role pickers with a lock reason.
  * Tampered API submissions (server returns `403` naming the disallowed permission; never silently strips on submit).
* **Warns:**
  * When **cloning/duplicating** a role that contains `Release wire batch`, an amber inline banner lists exactly what was stripped: *"1 permission omitted because you don't hold it: Release wire batch."*
* **Requires:**
  * Org Admin approval via the escalation request flow to add `Release wire batch` to a new or existing role, or to modify the supervisor's own role.
* **Does automatically:**
  * On role duplication, automatically leaves permissions above the actor's ceiling unchecked and disabled in the new draft.
  * On server rejection (e.g., stale tab after demotion), preserves non-conflicting draft changes, highlights the offending row in error state, and waits for user confirmation rather than silently saving a partial role.

---

### 2. Deleting `Regional Approver` (16 Active Staff, 4 Pending Invited Users)

**Decision:** Block direct deletion until zero active users, pending invites, or approval workflows reference the role. Clicking **Delete** opens a single guided **Reassign & delete role** modal — never a dead-end error.

* **What the user sees:**
  * Modal header: **`Delete "Regional Approver"`** with two separated count chips: **`16 active staff`** and **`4 pending invitations`**, plus a link to **`View affected users →`** (opens filtered table in a new tab for per-user splitting).
  * One **Replacement role** dropdown for active staff, plus a toggle: **`Use a different option for 4 pending invitations`** (defaults to same replacement role; also allows **`Cancel 4 pending invitations`**).
  * Inline **Permission delta preview** below the dropdown (e.g., *"+0 added · -2 removed: Approve payouts, View wire batches"*).
  * Confirmation input: **`Type "Regional Approver" to confirm`** and primary destructive button **`Reassign 20 & delete role`**.
* **Blocks:**
  * Deleting the role while active staff remain unassigned (no "No role" / orphan state allowed for active staff).
  * Picking a replacement role that contains permissions above the acting admin's ceiling (consistent with Case 1).
  * Bulk reassignment if **any** affected user would trigger a Segregation of Duties (SoD) conflict (Case 4), hold an active temporary role swap, or if an approval routing rule still points to `Regional Approver`. Lists the exact conflicting users/rules inline and disables the confirm button until resolved individually.
  * Fake "Undo" — once deleted, show no Undo button.
* **Warns:**
  * Amber alert if the replacement role drops approval permissions while work is in flight: *"Replacement role removes Approve payouts. 3 pending wire batches will need another approver."*
  * Clear notice that the 16 active staff will receive an access-change email and active sessions will refresh immediately.
* **Requires:**
  * Explicit replacement role for active staff, resolution for pending invites (reassign or cancel), zero SoD/ceiling/routing conflicts, and exact role-name typed confirmation.
* **Does automatically:**
  * Executes reassignment, invite-token updates, and deletion in one **atomic transaction** (if a 17th user is assigned while the modal is open, aborts cleanly and refreshes the counts).
  * Updates pending invite tokens **in place** with no extra email sent (inviting links continue working; invite row tooltip notes *"Updated from Regional Approver (deleted)"*).
  * Immediately invalidates cached permission grants for all 16 active staff on their next request (re-routes them cleanly with a notice if they lose access to the current page).
  * Sends an email/in-app summary to the 16 active staff naming their new role.
  * Tombstones the role in audit storage so historical factoring records display **`Regional Approver (deleted)`** instead of a broken ID.

---

### 3. `Modify carrier payout bank` Requires `View carrier profiles`

**Decision:** **Auto-enable** the prerequisite immediately with visible feedback when checking the dependent; **confirm inline** before cascading removal when unchecking the prerequisite. Never hide the cause behind silently disabled checkboxes.

* **What the user sees:**
  * `Modify carrier payout bank` shows inline sublabel: *"Requires View carrier profiles."* (tagged **`Sensitive`**).
  * Checking `Modify carrier payout bank` checks `View carrier profiles` immediately, briefly pulses its row highlight (2 seconds), and attaches a persistent badge to `View carrier profiles`: **`Required by Modify carrier payout bank`**.
  * A non-blocking toast appears: *"Also enabled 'View carrier profiles' (required by 'Modify carrier payout bank')."* with an **`Undo`** link.
  * In the sticky **Unsaved changes / Review** bar before save, `View carrier profiles` is listed as **`Added (auto-enabled by Modify carrier payout bank)`**.
* **Blocks:**
  * Saving any role payload that holds `Modify carrier payout bank` without `View carrier profiles` (server enforces `422` naming the missing prerequisite).
  * Checking `Modify carrier payout bank` if `View carrier profiles` is locked above the actor's ceiling (both render disabled with the Case 1 lock reason).
* **Warns:**
  * Clicking to uncheck `View carrier profiles` while `Modify carrier payout bank` is checked **does not silently fail or cascade** — it opens a compact anchored popover listing every affected dependent: *"Required by Modify carrier payout bank. Remove both?"* with **`Remove both`** / **`Keep`**.
* **Requires:**
  * Explicit confirmation in that popover to cascade-uncheck dependent permissions.
  * Standard Save click after reviewing the unsaved-changes diff (auto-enabling never auto-saves).
* **Does automatically:**
  * Tracks whether `View carrier profiles` was **auto-enabled** in the current edit session vs. **already checked** before the edit.
  * If the user clicks **`Undo`** on the toast — or unchecks `Modify carrier payout bank` before saving — unchecks `View carrier profiles` **only** if it was auto-enabled during this edit. Pre-existing standalone `View carrier profiles` grants are left checked.

---

### 4. 8-Hour `Payout Approver` Elevation vs. `Create payouts` SoD Policy

**Decision:** **Hard-block additive stacking** with zero override toggle. Resolve coverage exclusively via a **mutually exclusive, time-boxed role swap** (`Payout Approver` active while `Create payouts` is paused) plus a permanent **maker ≠ checker** lock on previously created batches.

* **What the user sees:**
  * Assigning `Payout Approver` to a user who holds `Create payouts` opens a **Segregation of Duties conflict panel**: *"Policy conflict: Jordan can't hold 'Create payouts' and 'Payout Approver' at the same time."* with three concrete actions:
    1. **`Temporarily swap for coverage`** (primary) — opens the swap drawer pre-filled to **8 hours** with start/end time + timezone, side-by-side preview (`Paused: Create payouts` | `Active: Payout Approver`), and mandatory reason field.
    2. **`Permanently switch role`** — replaces `Create payouts` indefinitely.
    3. **`Pick an eligible backup approver`** — filtered user list excluding anyone holding `Create payouts`.
  * **During the active 8-hour window:** A non-dismissible **amber top banner** persists across all screens: *"Temporary access: Payout Approver · Ends today at 5:00 PM CST (4h 12m left) · Create payouts paused"* + **`End early`** button.
  * Payout-creation controls stay visible but disabled with tooltip: *"Paused until 5:00 PM CST while Payout Approver access is active."*
  * On any payout batch this analyst created or previously edited, **`Approve`** is disabled with: *"Created by you — requires another approver."*
* **Blocks:**
  * Holding `Create payouts` and `Payout Approver` simultaneously — permanent, temporary, or via any manual "Override policy" control (no override UI exists).
  * Self-requesting and self-approving a temporary swap.
  * Approving any payout batch where `created_by` or `last_edited_by` equals the analyst's user ID (enforced permanently, even after switching roles).
  * Submitting or editing saved payout drafts during the swap window (drafts remain preserved, untouched).
  * Any approval API call received after `expires_at` (`403` — *"Temporary access expired at 5:00 PM CST. No action was taken."*).
* **Warns:**
  * Non-blocking warnings at **T − 15 min** and **T − 5 min** before expiration: *"Temporary Payout Approver access ends in 15 min — finish or hand off pending reviews."*
  * If a submission fails at expiration while a rejection note is typed, preserves the text locally so the analyst can copy it.
* **Requires:**
  * Explicit **dual-control approval** from an Org Admin / authorized policy owner (not the analyst), exact start/end window (capped at 24h per single coverage grant), and a mandatory reason / leave reference (e.g., ticket ID or PTO note).
* **Does automatically:**
  * Pauses `Create payouts` and activates `Payout Approver` atomically at start time.
  * Reverts permissions on the server at exact `expires_at` (or immediately on **`End early`**) and refreshes the active session in place without forcing logout.
  * Writes paired immutable audit entries: requester, approver, reason, exact start/end timestamps, paused vs. granted permissions, every payout reviewed during the window, and reversion type (`Auto-expired` vs. `Ended early by user`).

---

### 5. Single Login Across Two Orgs + Support `'View as user'` Mode

**Decision:** Enforce **strict single-org active context per tab** (no cross-org merged views) for multi-org users, and lock Cobaltpay's **`View as user`** mode to **one ticket-authorized org, strictly read-only, with zero visibility into the user's other organizations**.

#### Part A — Independent Accountant (Oakridge Hauling `Org Admin` / Bayside Cold Chain `Read-Only Viewer`)

* **What the user sees:**
  * On every **fresh sign-in**, an explicit **Choose organization** interstitial lists each org with name, tax-ID last 4, and role pill: `Oakridge Hauling · Org Admin` vs. `Bayside Cold Chain · Read-Only Viewer`.
  * Persistent top-bar **Org + Role chip** always visible (never buried in an avatar menu): colored org emblem + org name + role badge (`Org Admin` accented; `Read-Only Viewer` muted slate).
  * In `Bayside Cold Chain`, mutating controls remain visible where helpful for context, disabled with tooltip: *"Read-only access in Bayside Cold Chain."*
* **Blocks:**
  * Unified "All organizations" views or cross-org payout queues.
  * Carrying a record ID, filter, bulk selection, or draft across org switches.
  * Cross-tab contamination: **every tab is URL-scoped (`/orgs/{org_slug}/...`)** and mutating API calls carry the explicit `org_id` from the URL — switching Tab 2 to Bayside never flips Tab 1 away from Oakridge.
* **Warns:**
  * Unsaved-changes guard before switching orgs or following a deep link to the other org: *"Leave Oakridge Hauling? Unsaved changes to Batch #409 will be discarded."* (`Stay` / `Discard & switch`).
* **Requires:**
  * Money-moving and destructive confirmations must stamp the **active org name** directly in the primary button label: e.g., **`Release $48,200 batch for Oakridge Hauling`**.
  * Unauthorized deep links show a generic org-mismatch denial without confirming whether the record exists in another org.
* **Does automatically:**
  * Resets route to the target org's overview and clears all org-scoped client caches on switch.
  * Scopes the notification bell to the active org; notifications for the other org appear only as an inactive-org badge count inside the switcher.

#### Part B — Cobaltpay Support Engineer (`View as user`)

* **What the user sees:**
  * Full-width, non-dismissible **high-contrast violet/indigo top banner** (visually distinct from Case 4's amber coverage banner):
    `VIEW AS USER (Read-Only) · Support: alex@cobaltpay as jordan@acct · Org: Bayside Cold Chain (Read-Only Viewer) · Ticket #CS-10482 · Expires in 24:10` + **`Exit View as User`**.
  * Org switcher is **locked to the single ticket org** — `Oakridge Hauling` and the count of other orgs are **completely omitted** from the DOM, switcher, and notifications.
  * Separate disabled tooltips distinguish the two causes:
    * Lack of user role: *"User lacks permission (Read-Only Viewer in Bayside Cold Chain)."*
    * Support safety lock: *"Disabled in View as user mode (read-only)."*
* **Blocks:**
  * Starting a session without a single selected target org and a valid ticket ID.
  * Entering any org that has disabled support access.
  * Switching orgs inside an active session (must end session and start a new one with a separate ticket for Oakridge).
  * **All** writes (payouts, bank edits, role edits, API keys, invites, bulk CSV/PDF exports) and personal account pages (email, password, MFA, connected-orgs list).
  * Exposing unmasked bank account numbers, routing numbers, EIN/SSN, or secrets (masked to last 4).
* **Warns:**
  * At **T − 5 min** before the **30-minute auto-expiry**, banner pulses with **`Extend 30 min (reason required)`** or **`Exit now`**.
* **Requires:**
  * Ticket ID, single target org selection, active org-level support-access setting, and re-entered reason to extend past 30 minutes.
* **Does automatically:**
  * Hard-ends the session at 30 minutes and returns the engineer to Cobaltpay's internal ticket console.
  * Leaves the accountant's `last_active` timestamp, read/unread notification states, and org webhooks **untouched**.
  * Logs every viewed route separately under **Impersonation Audit** (`Actor: support engineer`, `As: user`, `Org`, `Ticket ID`, `Timestamps`) and surfaces each org's own support sessions **only** inside that org's Support Access Log (Oakridge never sees Bayside sessions, and vice versa).

---

### Shared Visual Hierarchy Across Cases

Keep the three elevated/restricted chrome patterns unmistakable at a glance so staff never confuse them:
* **Persistent Org + Role chip** (standard header bar, neutral surface) — always-on context (Case 5A).
* **Temporary access banner** (**amber** slim bar, `End early`) — real user holding swapped authority (Case 4).
* **`View as user` banner** (**high-contrast indigo/violet** full-width bar, `Exit View as User`) — Cobaltpay staff, strictly read-only, single org (Case 5B).
* **Lock icon + inline reason** (muted disabled control) — ceiling, self-role, or policy blocks (Cases 1, 2, 3, 4).
