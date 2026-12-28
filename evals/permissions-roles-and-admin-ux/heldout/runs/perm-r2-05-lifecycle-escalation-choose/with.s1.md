**Scope assumption:** Cobaltpay is a regulated multi-tenant B2B freight factoring and vendor payout platform requiring separation of duties, non-escalation safeguards, and an append-only authorization audit log. All UI rules below define client behavior only—**every check must be independently enforced server-side on every API request.** Numeric windows (`1–24 hours`, `30–60 minutes`) are labeled starting-point defaults.

---

### 1. Branch Supervisor attempts to grant `'Release wire batch'` (not held) or edit their own role

- **What the user sees:**
  - **Creating a custom role:** The drawer opens **blank / deny-by-default** (zero permissions checked—never cloned from an admin role). Permissions are grouped by resource (e.g., `Payouts & wires`) using plain-language verb labels; `'Release wire batch'` carries an icon + text **`Sensitive`** badge (raw scope keys stay muted/secondary or behind a technical-keys toggle). Because the Branch Supervisor does not hold it, the checkbox stays **visible** (catalog predictability) using `aria-disabled="true"`—never native `disabled` or a hover-only padlock—so keyboard and screen-reader users can focus it and read the inline note linked via `aria-describedby`: `Unavailable — requires a role that holds Release wire batch`. A sibling **`Request access`** link sits *outside* the `aria-describedby` element. Denial copy never exposes private admin names or emails.
  - **Editing their own role:** Opening their assigned `Branch Supervisor` role displays the drawer in **upfront read-only mode** with a top banner (`Read-only — you cannot edit your own role to expand access`) plus a sibling **`Request role change`** button routed to an Org Admin.
- **Blocks:** Checking or granting `'Release wire batch'` in any new or existing custom role, assigning any pre-existing role that holds permissions the supervisor lacks, and **any** permission expansion (or self-assignment to a higher role) on their own account. If they attempt to *remove* permissions from their own role, trigger a self-demotion warning first (and hard-block if they are the last active Owner).
- **Requires:** Explicit **`Create role`** submit (never auto-save). Any request for higher-privilege access must go through a higher-authority approver.
- **Does automatically:** Keeps any unheld permission unchecked even if the user picks an optional narrow starter template. Logs any blocked API escalation/self-elevation attempt to the immutable audit log (UTC timestamp, actor, target role, attempted permission, `Blocked`).

---

### 2. Admin clicks Delete on `'Regional Approver'` (16 active staff, 4 pending invites)

- **What the user sees:** Clicking **`Delete`** opens a **`Delete role and reassign`** modal—never an instant delete or generic confirm dialog—showing:
  - Separate, exact blast-radius counts: **`16 active staff`**, **`4 pending invited users`**, and **`service accounts / API integrations`** (showing `0` if none exist, or exact live count so machine credentials are never orphaned).
  - An expandable member list distinguishing `Active` staff from **`Pending`** invites (with invite sent date and expiry + timezone).
  - A **replacement role picker** for the 16 active staff, starting **unselected** (never defaulting to a higher-privilege role), sorting lower-or-equal-privilege roles first and tagging any broader role with an icon + text **`Grants more access`** badge plus its added high-impact permissions.
  - An **explicit radio choice** for the 4 pending invites: `Move pending invites to the selected replacement role` or `Revoke all 4 pending invites (must be re-invited)`.
  - Timing/reversibility line: `Applies immediately on confirmation. Historical audit records retain "Regional Approver" as an archived role.`
  - A type-to-confirm input requiring **`Regional Approver`** (justified because 20 principals are impacted).
- **Blocks:** Instant deletion, and keeps the danger button **`Delete role and reassign`** `aria-disabled="true"` (with `aria-describedby` explaining what is incomplete) until a replacement role is picked, a pending-invite option is chosen, and `Regional Approver` is typed exactly. Also blocks any reassignment that violates non-escalation, leaves zero active Owners, or introduces a separation-of-duties (SoD) conflict for any of the 16 active staff (naming affected users inline).
- **Warns:** Flags if the chosen replacement role expands privileges beyond `'Regional Approver'` or drops permissions relied on by any active service account/integration.
- **Does automatically:** On confirmation, atomically reassigns the 16 active staff, moves or revokes the 4 pending invites per choice, **soft-deletes / archives** `'Regional Approver'` so historical audit records remain intact, and records an append-only audit event (UTC timestamp, actor, source `Admin UI`, counts, disposition, before/after diff).

---

### 3. Admin checks `'Modify carrier payout bank'` (requires `'View carrier profiles'`)

- **What the user sees:** Inside the `Carriers` resource group, actions are ordered lowest-to-highest risk: **`View carrier profiles`** above **`Modify carrier payout bank`** (tagged with an icon + text **`Sensitive`** badge). When the admin checks `'Modify carrier payout bank'`, **`View carrier profiles`** switches to checked with an inline icon + text label: `Auto-enabled — required by Modify carrier payout bank`. A polite screen-reader live region announces the automatic dependency change. A sticky draft footer appears showing the staged edit count (e.g., `2 unsaved changes`), **`Discard draft`**, and an explicit **`Update role`** button.
- **Blocks:** Silently committing edits to a live role (never auto-save on checkbox toggle). Auto-enabling is strictly limited to narrower read/view prerequisites—**never** broader write, approve, export, or admin permissions. Server rejects any API payload granting `'Modify carrier payout bank'` without `'View carrier profiles'`.
- **Warns:** If the admin subsequently attempts to uncheck **`View carrier profiles`** while **`Modify carrier payout bank`** remains checked, show an inline confirmation naming the dependent permission (`Removing View carrier profiles will also disable Modify carrier payout bank`) with two explicit actions: **`Disable both`** and **`Keep both`**.
- **Requires:** Clicking **`Update role`** opens a pre-save blast-radius preview listing exact additions/removals (`+ Added` / `- Removed` with symbols + text, not color alone), affected active staff, service accounts/integrations, pending invites, timing, and reversibility before committing.
- **Does automatically:** Stages both permission changes in draft state on check; once saved, writes an append-only audit event with full UTC timestamp and plain-language before/after diff.

---

### 4. Treasury analyst needs `'Payout Approver'` for 8 hours (SoD forbids creating + approving payouts)

- **What the user sees:** Entering **`Payout Approver`** with an **`8 hours`** window (within a starting-point bounded cap of `1–24 hours`) runs a real-time SoD check across all layers (standing roles, inherited groups/IdP sync, direct overrides, and active temporary grants). An inline conflict callout (icon + text, never color alone) names the exact policy and conflicting pair: `Separation of duties conflict — [Payout Maker-Checker Policy]: Cannot combine "Create payouts" (source: Treasury Analyst) with "Approve payouts" (source: Payout Approver). No single person may both initiate and approve the same payout flow.`
- **Blocks:** Combining both permissions simultaneously—**even for 8 hours** (temporary elevation never bypasses SoD)—and blocks self-approval. The **`Grant temporary access`** button stays `aria-disabled="true"` with `aria-describedby` pointing to the conflict rule. If the conflicting `'Create payouts'` role is **SCIM/IdP-synced**, local suspension is locked read-only (naming the provider/group) so the UI never creates a silent sync-overwrite trap; the admin is directed to use a non-creator backup or update the IdP.
- **Requires:** Choose one valid resolution:
  1. **Default coverage path (local role) — Temporary swap:** Explicitly check `Temporarily pause "Create payouts" role for this 8-hour window` so the analyst only holds `'Payout Approver'` during coverage and never holds both simultaneously.
  2. **Non-role alternative:** One-off batch approval handoff or assigning a colleague who does not create payouts.
  - Approval requires a **distinct authorized approver**, exact expiry timestamp with timezone (UTC default, local secondary), and a mandatory **plain-language reason / `[ticket ID]`**. (Emergency dual-holding SoD overrides, if ever permitted outside routine leave, require a separate break-glass path with dual-admin approval, step-up re-auth, logged reason, and short expiry.)
- **Does automatically:** Shows a **`Temporary`** badge (icon + text) on the analyst's directory row and detail drawer with active role (`Payout Approver`), paused baseline role (`Treasury Analyst`), exact expiry timestamp (with timezone), live remaining countdown, reason/ticket reference, and approver, plus one-click **`Revoke now`** and bounded **`Extend / Re-request`** (which re-runs SoD + approval). At 8 hours, **automatically reverts** to `Treasury Analyst` (restoring `Create payouts`, removing `Payout Approver`), rejects any stale in-flight approvals server-side, and logs distinct immutable audit events for grant/swap, any early revoke, and automated expiry (`Source: System — temporary access expired`).

---

### 5. Multi-tenant accountant (`Oakridge Hauling` Org Admin / `Bayside Cold Chain` Viewer) + support `'View as user'`

- **Accountant's multi-tenant UX:**
  - **What the user sees:** Persistent top chrome shows **both** the active organization name, switcher trigger, and **current role badge** (icon + text): `Oakridge Hauling` · **`Org Admin`** vs `Bayside Cold Chain` · **`Read-Only Viewer`**. Inside the switcher dropdown, each org lists its name alongside the user's role badge and marks the active row with a checkmark + label (not color alone). In `Bayside Cold Chain`, views render **upfront in read-only mode** with a subtle `View only` banner, and out-of-scope admin/destructive areas (e.g., `Roles`, `Invite staff`, `Modify carrier payout bank`, `Delete org`) are **hidden**—not left as greyed-out buttons.
  - **Blocks:** Cross-tenant cache leaks and stale-tab mutations. Every request re-validates organization ID + role server-side; if an open `Oakridge Hauling` tab attempts a mutation after switching or losing access, the UI rejects it calmly (`Your active organization or role changed — refresh to confirm context before submitting`) while preserving safe unsaved context.
  - **Does automatically:** Switching orgs updates the header org name and role badge immediately (with a distinct visual badge/accent cue and a polite screen-reader announcement). If switching from an admin-only route in `Oakridge Hauling` (e.g., role settings) to `Bayside Cold Chain`, automatically redirects to `Bayside Cold Chain`'s permitted overview page with a calm notice—**never** a raw 403 error screen.
- **Support engineer `'View as user'` UX:**
  - **What the user sees:** A high-contrast, pinned, full-width top banner (non-dismissible except by exiting) showing: `Viewing as [Accountant Name] · Bayside Cold Chain (Read-Only Viewer)`, **`Read-only session`** badge (icon + text), remaining session time + expiry timestamp (with timezone), `[ticket ID]`, and a prominent one-click **`Exit view-as`** button.
  - **Blocks:** **Tenant-hopping across the shared login.** Starting `'View as user'` from a `Bayside Cold Chain` ticket **scopes the session strictly to `Bayside Cold Chain`**—switching into `Oakridge Hauling` (a separate customer org with separate confidential data) is blocked/omitted from the switcher unless authorized by a separate ticket and consent. Defaults strictly to **read-only mode** even when viewing as `Oakridge Hauling` `Org Admin`: all mutating/money-movement controls (`Release wire batch`, `Modify carrier payout bank`, role changes) are intercepted and blocked with an inline reason (`Disabled during read-only support view`).
  - **Requires:** Mandatory **reason / `[ticket ID]`**, explicit selection of the **single authorized target org**, **customer consent** (or documented emergency-access approval), and a short bounded timeout (starting-point default: **`30–60 minutes`**; e.g., `30 minutes`). If rare write-capable impersonation is ever enabled, require explicit customer consent + step-up approval, change the banner badge to high-warning **`Write-enabled session`**, and keep irreversible money-movement actions hard-blocked unless explicitly permitted by policy.
  - **Does automatically:** Terminates cleanly on timeout or **`Exit view-as`**, clears tenant state/caches, returns the engineer to Cobaltpay's internal console, and writes **dual-actor immutable audit entries** in the *target tenant's* log—showing both identities (`[Support Engineer] (viewing as [Accountant Name])`), source (`Impersonation`), org, read-only vs write flag, `[ticket ID]`, and UTC timestamp—never appearing as if the accountant acted alone.

---

### Quick verification

- All five cases assign concrete UI states (seen, blocked, warned, required, automatic) aligned with server-side enforcement and non-color-only cues.
- Should Cobaltpay treat `'Payout Approver'` emergency break-glass overrides as *strictly forbidden* even with dual-admin approval, or keep them scoped to incident policy only? Let me know if you want to lock that policy before turning this into screen-level specs or a visual flow review.
