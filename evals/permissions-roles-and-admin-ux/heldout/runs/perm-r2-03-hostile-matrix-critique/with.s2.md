**Assumption:** Because Cinderpost handles B2B commercial roofing bids, legal lien documents, ACH payments, service accounts, and Microsoft Entra ID SCIM provisioning, this spec is reviewed at the **regulated enterprise / multi-tenant B2B** tier. Numeric thresholds below are starting points, not rigid laws.

> **Do not ship v1 as specified.** The right primitives exist (custom roles, Entra ID SCIM sync, activity log), but every safeguard around them is missing or inverted. Fix items #1–#5 before shipping, and pair every UI rule below with **independent server-side enforcement**—UI guards never replace backend authorization checks on API requests or SCIM payloads.

---

### Ranked Problems (Worst-First by Security & Operational Risk)

| Rank | Issue | Severity | Why it ranks here |
|---|---|---|---|
| **1** | Sole Owner can be demoted or deleted silently | **Critical** | Total, unrecoverable tenant lockout with zero in-app recovery |
| **2** | Instant auto-save on live roles (26 staff + 5 service accounts) | **Critical** | One misclick immediately causes a production/integration outage or live privilege exposure |
| **3** | `New Custom Role` clones full Owner (all 68 permissions checked) | **High–Critical** | Systematically mints near-Owner roles by omission (`pay:ach:snd`, `usr:adm:set`, `job:bid:del`) |
| **4** | Mutable Activity tab with `Purge history`, clock-only times, no diff | **High** | Destroys forensic integrity, blocks compliance defense, and prevents rollback after #1–#3 or #5 |
| **5** | Editable local role dropdowns for Entra ID SCIM users | **High** | Silent 20-minute overwrite creates false revocations and breaks admin trust |
| **6** | Flat 68-checkbox matrix with raw internal tokens only | **Medium–High (force multiplier)** | Alone doesn't bypass a guard, but guarantees admins misread what they toggle or leave checked in #2 and #3 |

---

### 1. Sole-Owner Removal or Deletion Succeeds Silently
**Risk:** Demoting, suspending, removing, or deleting the final active Owner leaves the contractor unable to manage billing, revoke compromised accounts, approve access changes, or recover from an incident without vendor database intervention.

**Concrete UX fixes:**
- **Block removal with a guided recovery path:** Intercept any action that would remove, demote, suspend, or delete the final active Owner. Never show a dead-end error or an `OK` button that proceeds anyway—present a blocked state linking directly to **Transfer ownership** or **Promote another member to Owner**.
- **Count only active human (or designated break-glass) Owners:** Do not let a pending invite, suspended account, or service account satisfy the "at least one Owner" rule.
- **Add a self-demotion guard:** Even when other Owners exist, warn any admin removing their own Owner/Admin access that they will immediately lose access to Access Control and cannot undo it themselves.
- **Guard SCIM-triggered lockouts:** If an Entra ID sync update would strip or demote the final Owner, block/quarantine that specific change, keep the Owner or break-glass account intact, raise a persistent high-priority banner, and log the blocked attempt.
- **Preventive nudge & friction:** Show a calm, non-blocking advisory whenever an org has only one active Owner recommending a backup Owner. Route ownership transfers through step-up re-authentication and/or dual-admin approval (delegate auth mechanism to authentication UX).
- **Accessible blocked controls:** Use `aria-disabled="true"` (not native `disabled` with hover-only tooltips) plus `aria-describedby` explaining why; place the `Transfer ownership` / `Promote another member` button **outside** the `aria-describedby` target so screen readers do not absorb nested button text.

---

### 2. Instant Auto-Save on Live Roles (26 Staff + 5 Service Accounts)
**Risk:** Auto-save is safe only for low-stakes personal preferences, never shared authorization. One stray click on a live role immediately alters access for 26 staff and 5 automated service accounts (potentially breaking bid, lien, or accounting pipelines—or instantly granting ACH send access) behind a fleeting `Saved` toast with no preview or rollback.

**Concrete UX fixes:**
- **Stage all edits in a draft state:** Remove auto-save completely on live roles. Track toggles locally until the admin clicks an explicit primary action button paired with `Cancel` / `Discard draft` and an unsaved-change counter (e.g., `3 unsaved changes`).
- **Require a pre-save blast-radius preview** showing:
  1. **Exact permission diff:** Counts and plain-language names of added and removed permissions (highlighting high-impact additions and prerequisite removals).
  2. **Affected principals split by type:** Separate counts for **26 active staff**, **5 service accounts / integrations**, and **pending invitations**, with an expandable list so admins can verify which integrations or staff are impacted.
  3. **Timing & reversibility:** State plainly whether the change applies immediately (or on next token refresh) and whether permissions can be restored by editing again.
  4. **Specific action verbs:** Replace generic `OK`/`Save` with `Update role`, `Apply changes`, or `Remove permissions`.
- **Scale confirmation friction to impact** (so admins don't click past warnings blindly):
  - *Low / unused role:* Compact inline confirmation naming the role and action.
  - *Moderate / live non-admin role:* Dialog or review banner with diff + blast-radius counts.
  - *High / broad (e.g., ACH send, admin settings, or roles with 26 staff + 5 service accounts):* Full blast-radius modal, optional reason/ticket field, and **type-to-confirm** the exact role name for destructive or broad changes.
  - *Critical (ownership transfer, SoD override, disabling SCIM):* Step-up re-authentication and/or dual-admin approval.

---

### 3. `New Custom Role` Clones Full Owner (All 68 Checkboxes Checked)
**Risk:** Cloning Owner inverts least privilege. Every custom role (e.g., Regional Estimator, Lien Coordinator) starts as a super-admin; missing a single box out of 68 cryptic tokens leaves behind dangerous capabilities like `pay:ach:snd`, `usr:adm:set`, or `job:bid:del`.

**Concrete UX fixes:**
- **Start blank (deny-by-default):** Opening `New Custom Role` must start with **0 of 68 permissions checked** so every capability is an intentional grant.
- **Offer narrow starter templates only:** Provide an optional, explicit `Start from a template` picker seeded with least-privilege presets tailored to commercial roofing (e.g., `Read-only Auditor`, `Field Estimator`, `Lien Clerk`), displaying a summary of pre-selected permissions before saving. Never pre-select Owner or Admin.
- **Keep built-in system roles immutable:** Leave Owner, Admin, Editor/Estimator, and Viewer read-only for predictability; allow cloning only from narrow non-admin roles if cloning is offered.
- **Add transparent permission dependencies:** Checking a dependent action (e.g., *Edit bids*) auto-enables its strictly narrower prerequisite (*View bids*) with an inline note (`Auto-enabled — required by Edit bids`). Unchecking a prerequisite with active dependents warns inline or holds the toggle until dependents are cleared. Never silently auto-escalate to broader write, admin, or cross-resource rights.
- **Enforce non-escalation & Separation of Duties (SoD):**
  - Disable permissions the delegating admin does not personally hold (`Unavailable — requires higher role`, keyboard-accessible via `aria-disabled` + `aria-describedby`), and block expanding one's own assigned role without higher-authority approval.
  - Flag SoD conflicts inline before save (e.g., combining vendor/job creation with *Send ACH payments*, or preparing and approving lien waivers) across direct, temporary, and group-inherited roles.

---

### 4. Mutable Activity Tab (`Purge history`, Bare Clock Times, No Diff)
**Risk:** For a platform handling ACH payouts and legal lien waivers, the audit log is forensic evidence—not a notification feed. A compromised admin or insider can escalate permissions, trigger a payment, and click `Purge history`. Even for accidental edits, `Marco changed sales role · 4:08 PM` provides no date, timezone, previous state, or recovery clue.

**Concrete UX fixes:**
- **Make the log strictly append-only:** Delete the red `Purge history` button and any edit/delete control. Place an unmistakable indicator in the header: lock/shield icon + `Append-only log — records cannot be edited or deleted` (paired with neutral copy such as `Retained per workspace policy`; document the exact `[retention window]` in written specs, not as a raw stub in UI).
- **Show full timestamps with explicit timezone:** Replace `4:08 PM` with unambiguous `tabular-nums` timestamps (e.g., `2026-12-27 16:08:14 UTC`, with local time optional as secondary text/hover).
- **Require typed actors & source attribution:** Distinguish human admins (name + email/ID), `SCIM Sync — Microsoft Entra ID`, `System — temporary access expired`, API/service accounts (masked ID), and **on-behalf-of impersonation** (`Support Agent (acting as Admin Name)` with icon + text badge). Tag source (`Admin UI`, `SCIM`, `API`, `System`). Log **blocked** attempts too (e.g., blocked last-owner drop or failed non-escalation).
- **Use a split-view table + detail inspector:**
  - *Toolbar:* Search, filters (actor, event type, source, target/role, date range), active-filter chips with `Reset filters`, and **Export CSV** / **Export JSON** (noting when export reflects current filters). Distinguish *"No events recorded yet"* from *"No events match your current filters."*
  - *Table:* Sorted strictly newest-first, keyboard arrow/Enter selectable, selected state indicated by border/indicator + subtle tint (never color alone).
  - *Inspector:* Exact metadata (timestamp with TZ, actor, source, target/scope, affected staff + service-account count, request/sync ID, reason/ticket reference) plus a **plain-language before-and-after diff** using **symbols + text labels** (`+ Added`, `- Removed`, `Before` → `After`) alongside subtle tint—never red/green color alone. Tuck raw JSON payload behind an expandable toggle.

---

### 5. Editable Role Dropdowns on Entra ID SCIM-Synced Users
**Risk:** An admin who urgently downgrades a departing employee locally believes access is revoked—until Microsoft Entra ID silently restores it 20 minutes later. Conversely, promotions vanish mid-bid. Admins lose trust in the entire console.

**Concrete UX fixes:**
- **Lock SCIM-managed roles read-only:** Show a lock icon + plain-language explanation naming the provider and mapped group (e.g., `Synced from Microsoft Entra ID group "Cinderpost-Sales". Update membership in Entra ID to change this role.`). Keep dropdowns editable **only** for local-only assignments, visibly tagged `Local override` or `External guest — not managed by Microsoft Entra ID` so admins know SCIM will neither overwrite nor auto-deprovision them.
- **Add a Group-to-role mapping screen & health strip:** List Entra group name/ID, mapped Cinderpost role, scope, matched member count, sync status, and `Edit mapping` / `Unmap` controls. Top strip displays connection status, last successful sync timestamp (with timezone), endpoint/token health, and recent sync errors.
- **Match controls to SCIM's push protocol:** Standard SCIM 2.0 is **push-based** (Entra pushes to Cinderpost). Do **not** add a misleading `Sync now` pull button; direct admins to inspect provisioning job logs or trigger re-provisioning inside Entra ID.
- **Handle sync edge cases safely:**
  - *Last-owner drop:* Quarantine and alert (see #1).
  - *Deleted/renamed/unmapped group:* Flag with affected member count and explicit resolution choices (remap, convert to local with confirmation, or remove synced role)—never silently strip access.
  - *Sync error or stale directory:* Preserve last-known-good roles tagged `Stale — last synced [timestamp UTC]` rather than wiping access.
- **Add an effective-permission explainer ("Check why"):** When layers overlap (Entra groups, direct overrides, explicit deny policies), show one searchable lookup displaying the **4 states with icon + text + color**—`Allowed (Direct)`, `Allowed (Inherited)`, `Not granted`, `Denied (Policy)`—with one-line precedence copy (*explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default*) and the full provenance chain plus next action. Tuck raw rule JSON behind an expandable disclosure.

---

### 6. Flat 68-Checkbox Matrix Labeled Only with Raw Internal Tokens
**Risk:** Dumping 340 unlabeled cells (`68 × 5`) with backend scope tokens forces admins to guess what `doc:lien:exp` or `pay:ach:snd` actually authorizes—directly amplifying mistakes in #2 and #3.

**Concrete UX fixes:**
- **Lead with role summary cards (not a checkbox wall):** Show each role as a scannable card with role name, source badge (`System`, `Custom`, or `IdP-synced — Microsoft Entra ID`), assigned counts (active staff and service accounts separately), a one-line plain-language summary, and an action (`View` for locked system roles, `Edit` for custom roles). Switch to a compact role table once an org reaches roughly 10+ custom roles.
- **Reveal permissions on demand in a slide-over drawer:** Keep role-list context visible while editing. Because 68 permissions exceed the ~15-permission threshold, include **search** and quick filters (`Granted only`, `Changed`, `High impact`).
- **Group by domain resource & order actions low-to-high risk** (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`):

| Raw token (secondary metadata / toggle) | Domain group | Plain-language primary label | Risk badge (icon + text) |
|---|---|---|---|
| `job:bid:del` | Jobs & Bids | Delete job bids | `High impact` |
| `doc:lien:exp` | Lien Documents | Export lien waivers and documents | `Sensitive` |
| `pay:ach:snd` | Payments & ACH | Send ACH payments | `High impact` |
| `usr:adm:set` | Team & Admin Settings | Manage admin settings | `High impact` |

- **Demote raw tokens:** Place scope tokens in muted secondary metadata or behind an optional `Show technical keys` toggle for API developers—never as the only label. Ensure every checkbox/toggle is keyboard-reachable with visible focus rings and an accessible name combining both resource and action.

---

### Adjacent Pre-Ship Gaps to Verify (Not Detailed Above)
- **Role deletion / retirement:** Block instant deletion of any assigned role; show exact counts of active staff, service accounts, and pending invites; require choosing a replacement role (defaulting to a lower-privilege fallback, never higher); clarify whether pending invites move or cancel; soft-delete/archive retired roles so audit logs retain valid references.
- **Multi-tenant workspace & role context:** If customers manage multiple branches or legal entities, keep the active workspace name, switcher, and current role badge persistently visible in the header, and handle admin-route redirects and stale tabs cleanly on switch.
- **Temporary (JIT) elevation & pending invites:** Give urgent coverage a time-bound window (starting point: 1–24 hours) with reason, approver, `Temporary` badge, timezone-qualified expiry, early revoke, and automatic reversion logged to the audit trail. Keep `Pending invites` visually separated from active staff with explicit expiry and re-invite rules.
- **Support impersonation ("view as"):** If support staff can inspect contractor accounts, require a persistent high-contrast banner, default read-only, short timeout (starting point: 30–60 minutes), consent/ticket reference, one-click exit, and dual-actor audit logging.
- **What to keep as-is:** Supporting custom roles, Entra ID SCIM sync, and an Activity tab matches Cinderpost's enterprise risk profile—keep the feature scope, fix the safeguards and information architecture.
