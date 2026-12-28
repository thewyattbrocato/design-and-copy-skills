Below are committed interaction rules for all five edge cases, written to drop directly into Cobaltpay's RBAC and admin specs. Across all five, the governing rule is **show-and-lock over silently hiding**, **atomic changes over partial state**, and **strict server-side enforcement matching every UI lock**.

---

### 1. Delegated Role Management & Self-Escalation
**Decision: Show-but-lock unheld permissions (never hide them), keep any user's own assigned role strictly read-only, and enforce the same ceiling on role assignment.**

- **What the user sees**
  - **Creating a custom role:** `'Release wire batch'` stays visible in its normal category row, **unchecked and locked** (`aria-disabled="true"` so keyboard and screen-reader users can still inspect why), with a lock icon and inline caption: `Requires your account to hold this permission.` Its popover offers one secondary action: **`Request from Org Admin`**.
  - **Opening their own assigned role (`Branch Supervisor`):** The entire editor opens in **read-only mode** with a top banner: `You can't edit a role currently assigned to your account. Ask an Org Admin to make changes.` A **`Duplicate as new role`** button stays active so they can draft a variant for teammates without modifying their own access.
  - **Opening another existing role that already includes `'Release wire batch'`:** Entire role opens **read-only** with banner: `This role includes permissions above your access level ('Release wire batch'). Ask an Org Admin to edit it.` Offer **`Duplicate without restricted permissions`** to derive a narrower copy.
- **Blocks**
  - Toggling `'Release wire batch'` on when creating or editing any role.
  - Editing any role currently assigned to the actor's own account (save, rename, and toggles all disabled).
  - Assigning *any* role containing `'Release wire batch'` to themselves or to a teammate (preventing escalation via role assignment instead of role editing).
  - Tampered or stale-session API writes (`403 Forbidden`), even if `'Release wire batch'` was revoked from the supervisor mid-edit.
- **Warns**
  - Inline banner on stale-state `403`: `Your permissions changed while this editor was open. Reload to review what you can edit.`
- **Requires**
  - If the supervisor clicks **`Request from Org Admin`**, require a brief reason (min. 10 characters) before sending the request; never save the draft with the unheld permission attached.
- **Does automatically**
  - Saves custom roles cleanly **without** `'Release wire batch'` in the payload.
  - Writes `role.escalation_blocked` to the audit log on any rejected API write (does **not** spam alerts when a user merely hovers a lock icon in the UI).
  - Refreshes the editor to current server permissions after a `403` conflict.

---

### 2. Deleting a Role in Use (16 Active Staff + 4 Pending Invites)
**Decision: Hard-block deletion until both cohorts are explicitly resolved inside a single atomic modal; never silently downgrade users or leave roleless accounts.**

- **What the user sees**
  - Clicking **Delete** on `Regional Approver` opens **`Delete "Regional Approver"?`** split into two separate, expandable cohort sections — never lumped into "20 users":
    1. **16 active staff** (name, email, last active, plus an amber pill on any user holding **in-flight payout approvals**, e.g., `3 pending approvals`).
    2. **4 pending invites** (email, invited by, expiry date).
  - Beside the bulk replacement role picker, display a live **permission diff** vs. `Regional Approver` (e.g., `+2 permissions / −4 permissions`, expandable to exact permission names).
  - Provide an inline **`Assign individually`** toggle inside the active-staff section for splitting the 16 users across multiple roles without leaving the modal.
- **Blocks**
  - The destructive button stays disabled until **both** cohorts are resolved and the role name is confirmed.
  - Excluding `'Regional Approver'` itself and any role above the acting admin's permission ceiling (per Case 1) from replacement dropdowns.
  - Any bulk reassignment that triggers a Segregation of Duties conflict (per Case 4) for specific individuals (e.g., moving a user who holds `'Create payouts'` into a role containing `'Approve payouts'`), highlighting the colliding users and requiring **`Assign individually`**.
  - Deletion if any automated approval rule or API token still references `Regional Approver` (display the blocking dependency with a direct link to update it).
- **Warns**
  - **Loss of approval coverage:** If the replacement role lacks `'Approve payouts'` while any of the 16 staff hold pending approval tasks, show an amber warning naming the affected count (`3 users have pending payout approvals that will need reassignment`).
  - **Privilege expansion:** Show a red warning banner if the replacement role grants broader money-movement or bank-edit permissions than `Regional Approver`.
  - **Invite impact:** State explicitly that existing emailed invite links will grant the **new role** upon acceptance (or stop working if revoked).
- **Requires**
  - **Active staff (16):** Unselected-by-default role picker (or individual assignments). No pre-selected fallback role.
  - **Pending invites (4):** Explicit unselected radio choice between **`Move 4 invites to [role]`** and **`Cancel & revoke 4 pending invites`**.
  - **Pending approval acknowledgment checkbox** (only when approval tasks are affected).
  - **Typed confirmation:** Type `Regional Approver` exactly to enable the final button, whose label states the exact transaction (e.g., **`Reassign 16, revoke 4 invites & delete role`**).
- **Does automatically**
  - Commits all reassignments, invite updates/revocations, and role deletion in **one atomic transaction** (all or nothing).
  - Invalidates cached permissions / forces immediate token refresh for all 16 active staff on their next request — no waiting for session expiry.
  - Sends an automated role-change email to the 16 active staff and updated invite emails (or marks revoked invite URLs to render `This invitation was cancelled`).
  - Removes `Regional Approver` from active selectors while writing an immutable **read-only role + member snapshot** to the Audit Log with a **`Download snapshot CSV`** action.

---

### 3. Implicit Permission Dependency
**Decision: Auto-enable `'View carrier profiles'` immediately on check, soft-lock it while any dependent stays enabled, and only auto-uncheck it if it was auto-enabled during the same unsaved editing session.**

- **What the user sees**
  - Checking **`Modify carrier payout bank`** (which displays an inline `High risk · Bank changes` tag) immediately checks **`View carrier profiles`** without jump-scrolling the page.
  - Under `'Modify carrier payout bank'`, show: `Includes 'View carrier profiles' (required).`
  - On `'View carrier profiles'`, show a brief highlight flash, lock icon (`aria-disabled="true"`), badge `Auto-enabled · Required by 1 permission`, and inline action **`Turn off both`**. (If multiple dependents rely on it, show `Required by N permissions`, with a popover listing each dependent and a **`Turn off all N & View carrier profiles`** confirm step.)
  - Show a non-blocking toast at the bottom of the editor: `Enabled 'View carrier profiles' — required by 'Modify carrier payout bank'.` with an **`Undo`** action that reverts both checkboxes together.
  - Screen-reader live region (`aria-live="polite"`) announces both changes in one sentence.
  - The editor's **Save bar** explicitly enumerates the full unsaved delta (e.g., `+2 permissions: Modify carrier payout bank, View carrier profiles (auto-added)`).
- **Blocks**
  - Unchecking `'View carrier profiles'` directly into an orphaned invalid state while `'Modify carrier payout bank'` remains checked.
  - Checking `'Modify carrier payout bank'` if (due to legacy drift) the acting admin does **not** hold `'View carrier profiles'` (lock with tooltip per Case 1).
  - Backend rejects any payload missing prerequisites with HTTP `422`, highlighting the missing row.
- **Warns**
  - When clicking **`Turn off all N & View carrier profiles`** for multiple dependents, show an inline confirmation popover naming every permission about to be removed.
- **Requires**
  - Explicit **`Save role`** click (no autosave in the role editor) so implicit visibility grants are always reviewed in the delta summary before committing.
- **Does automatically**
  - **Checks** `'View carrier profiles'` when `'Modify carrier payout bank'` is checked.
  - **Reverse uncheck tracks provenance:**
    - If `'View carrier profiles'` was **only auto-enabled in the current unsaved session**, unchecking `'Modify carrier payout bank'` **automatically unchecks** `'View carrier profiles'` and shows a toast with **`Keep View carrier profiles`**.
    - If `'View carrier profiles'` was **previously saved or manually checked before**, unchecking `'Modify carrier payout bank'` **leaves it checked** and simply removes the lock badge.

---

### 4. Time-Bound `'Payout Approver'` Access & Segregation of Duties
**Decision: Never allow additive dual access — even temporarily. Provide a structured 8-hour *temporary role swap* that pauses `'Create payouts'` for the window, enforces maker-checker isolation on prior drafts, and reverts automatically server-side.**

- **What the user sees**
  - **Grant / request modal:** Selecting `'Payout Approver'` for a treasury analyst who holds `'Create payouts'` immediately replaces the default grant preview with a **`Conflict: Segregation of duties`** card offering two paths:
    1. **Primary:** **`Swap access for 8 hours`** with a visual 3-step timeline (**Before**: `Create payouts` active · **During (e.g., 9:00 AM–5:00 PM CT)**: `Create payouts` paused, `Approve payouts` active · **After (5:00 PM CT)**: automatically restored). Timezone is always explicit.
    2. **Secondary:** **`Choose a different teammate`** (filters to eligible staff who do not hold `'Create payouts'`).
    - Explicitly state: `Temporary overrides that allow both creating and approving payouts aren't available in Cobaltpay.` (No "Override anyway" control.)
  - **During the 8-hour window (analyst view):**
    - Persistent, non-dismissible header strip: `Temporary coverage active: Payout Approver · 'Create payouts' is paused until 5:00 PM CT (6h 12m left) · [End early]`.
    - All `Create payout` controls appear **disabled** (not hidden) with tooltip explaining the pause and end time.
    - Any payout previously created, drafted, or edited by the analyst remains visible in the Approval Queue with **`Approve` disabled** and label: `You created this payout — requires another approver.`
- **Blocks**
  - Stacking `'Payout Approver'` alongside `'Create payouts'` (permanent or temporary).
  - Self-granting or self-approving temporary `'Payout Approver'` access.
  - Assigning any additional role containing `'Create payouts'` to the analyst while the swap window is active.
  - Approving any payout where `created_by === actor_id` (enforced server-side regardless of active role).
  - Open-ended durations ("No expiration") or silent extensions; cap leave-coverage swaps at **24 hours** (preset `8 hours`).
  - Late approval submissions arriving after `end_at` (rejected with `Your temporary Payout Approver window ended at 5:00 PM CT. Approval was not recorded.`).
- **Warns**
  - In the grant modal: flags any **open draft payouts** owned by the analyst (`3 draft payouts by [Name] will stay locked and unapprovable by [Name] during this window`).
  - At **T−15 minutes** before expiry: in-app toast/banner warns that coverage ends shortly and unfinished approvals stay queued.
- **Requires**
  - Explicit start/end time with timezone, mandatory **reason** (min. 10 chars, e.g., leave coverage context), and approval from a **separate** Org Admin / authorized manager if self-requested.
  - Explicit acknowledgment checkbox: `I confirm 'Create payouts' will be paused for [Name] for the entire 8-hour window.`
- **Does automatically**
  - Reverts **server-side** at exact `end_at` (or immediately on **`End early`** by the analyst or an Org Admin): revokes `'Payout Approver'`, restores `'Create payouts'`, updates the live UI banner, and leaves unfinished approvals untouched in the shared queue.
  - Stamps every approval executed inside the window in the audit log with `grant_mode: temporary_swap`, `swap_grant_id`, `approving_admin_id`, and `reason`.

---

### 5. Multi-Org Single Login & Support `"View as user"` Mode
**Decision: Isolate every session, tab, cache, and URL strictly to one active organization with persistent org + role chrome; restrict support `'View as user'` to a single ticket-bound, strictly read-only org view that hides all other client organizations.**

#### A. Independent Accountant (Oakridge Hauling · Org Admin / Bayside Cold Chain · Read-Only Viewer)
- **What the user sees**
  - **URL- and tab-scoped context:** Every path includes the org slug (`/orgs/oakridge-hauling/...`, `/orgs/bayside-cold-chain/...`) and browser `<title>` names the active org (`Payouts · Bayside Cold Chain · Cobaltpay`).
  - **Always-visible top-bar switcher + role pill:** Displays org monogram, org name, and role in **this** org side-by-side (`Oakridge Hauling · Org Admin` in cobalt accent vs. `Bayside Cold Chain · Read-Only Viewer` in neutral muted tone with eye icon and distinct subtle top-edge tint). Switcher dropdown lists every org with its corresponding role.
  - **Read-Only Viewer parity (Bayside):** Hide admin-only navigation (`Roles & Permissions`, bank edit settings); keep operational read views visible with mutating buttons (`Create payout`, `Approve`, `Edit bank`) **disabled** and tooltip: `Read-only access in Bayside Cold Chain.`
- **Blocks**
  - Blended cross-org views, search, exports, or notification text (switcher may show at most a neutral unread dot/count beside inactive orgs — never amounts, counterparty names, or subjects).
  - Cross-tab org bleed: API requests send `X-Org-Id` matching the tab URL (never relying on a mutable global cookie); mismatches return a reload banner (`Context mismatch — reload to stay in Bayside Cold Chain.`).
  - Org switching mid-upload, and sharing form drafts or local recent searches across orgs (client state is keyed by `user_id + org_id`).
- **Warns**
  - Non-blocking toast when switching **into** a higher-privilege org: `Switched to Oakridge Hauling · Org Admin. Changes here affect live payouts.`
  - Interstitial prompt when opening an org-less link belonging to the non-active org, or switching away with unsaved edits (`Discard unsaved Oakridge draft?`).
- **Requires**
  - Independent org-level security checks (e.g., if Oakridge requires MFA/SSO and Bayside doesn't, switching into Oakridge triggers step-up verification inline without logging the user out of Bayside).
- **Does automatically**
  - On cold login with no deep link, routes to last-used org **only** if unambiguous/active; otherwise lands on an **Org Selector** displaying org name + role badge.
  - Prefixes exported filenames and print headers with the active org slug (`bayside-cold-chain-payouts-2026-12-27.csv`).

#### B. Cobaltpay Support `"View as user"` Mode
- **What the user sees**
  - **Support engineer:** High-contrast, non-dismissible top bar across the entire app: `VIEW ONLY · Viewing as [Accountant Name] · Bayside Cold Chain (Read-Only Viewer) · Ticket #CP-48192 · 28m left · [Exit session]`.
  - Org switcher is **locked** to the single ticketed org — it does **not** display the name, existence, or unread count of `Oakridge Hauling` (preventing cross-client disclosure).
  - **Customer (target org only):** Sees an immutable entry inside **Bayside Cold Chain's** Audit Log (never in Oakridge's) recording engineer identity, Ticket ID, timestamp, duration, and read-only scope.
- **Blocks**
  - Launching `"View as user"` at the global login level — **must** bind to a single client org before launch.
  - **All mutations at both UI and API layers** via `impersonation_mode=read_only` (even if the engineer views Oakridge Hauling under a separate ticket where the accountant is Org Admin).
  - Revealing full bank routing/account numbers, API keys, MFA/password controls, or billing/email settings; also blocks navigating via deep link to any other org (`Exit View-as-user session to inspect another organization`).
  - Launching into an org that has opted out of support access until an Org Admin clicks **`Allow 1-hour support view`**.
- **Warns**
  - Tooltip on any blocked action: `Blocked in View-as-user mode (read-only).`
- **Requires**
  - `Support Tier 2+` permission, validated **Ticket ID**, single target org matching the ticket, reason note, time box (default `30 min`, hard max `60 min`), and confirmation checkbox (`I am authorized to view Bayside Cold Chain only for Ticket #CP-48192`).
- **Does automatically**
  - Auto-expires server-side at session end with no silent renewal and returns the engineer to the support console.
  - Sends an automated email to the impersonated user stating which single org was viewed (read-only), by Cobaltpay Support, for which Ticket ID.
  - Suppresses all side effects: does **not** mark notifications read, alter `last_active_at` or last-used org, trigger new-device login alerts, or overwrite saved filters/preferences.

---

### Cross-Case Consistency Summary
| Rule | Applies to |
|---|---|
| Disabled-with-reason (`aria-disabled="true"`) over hidden controls for permissions/actions users expect to find | Cases 1, 3, 4, 5 |
| Atomic server-side transaction; zero partial/orphaned states on Save, Delete, or Expiry | Cases 2, 3, 4 |
| Explicit attribution & immutable audit record on blocked API calls, deletions, swaps, and impersonation | Cases 1, 2, 4, 5 |
| Ceiling & SoD checks re-run on **role assignment** and **bulk reassignment**, not just the role editor | Cases 1, 2, 4 |
| Strictly scoped to one org & zero silent side effects across tenant boundaries | Case 5 |
