**Assumptions:** Enterprise B2B tier (`Strataflow` multi-tenant org + workspaces) with Okta SCIM 2.0 push provisioning and compliance-sensitive audit requirements. All numeric thresholds (e.g., 12-hour incident window, 24-hour stale alert, 7-day invite expiry) are **starting points**, not rigid laws.

> **Server-side enforcement:** Every UI lock, hidden route, disabled control, expiry timer, and blast-radius safeguard below is strictly a UX affordance. Strataflow’s API, authorization engine, and `/scim/v2` endpoint must independently enforce sole-owner protection, non-escalation, Separation of Duties (SoD), temporary-access expiry, and read-only SCIM boundaries on every request.

---

### Shared Framing: Persistent Multi-Tenant Context & Access Rules

- **Top chrome (persistent on both screens):** Display the active organization name, workspace switcher trigger, and the signed-in user's **current role badge** in that workspace (e.g., `Org Owner`, `Workspace Admin`). Inside the switcher dropdown, show each workspace alongside the user’s role there.
- **Role transitions & stale tabs:** Switching workspaces updates the role badge immediately (via a subtle accent change and polite `aria-live` announcement) and redirects cleanly if an admin route is unavailable in the target workspace—never showing a raw 403 crash or stale tenant data. If a user’s role is revoked mid-session in another tab, re-check server-side on submit and explain the change calmly.
- **Precedence statement** (shown inline wherever sources combine): *Explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default.*
- **Status visual rule:** Every role source, sync state, permission verdict, and audit diff pairs **icon + text label + subtle color**—never color alone.

---

## 1. SCIM Group-to-Role Mapping Screen

**Location:** `Organization Settings → Provisioning → Okta (SCIM 2.0)`

**Visibility (hide vs read-only):**
- `Org Owner`: Full access (edit mappings, resolve edge cases, link to token rotation).
- `Workspace Admin` (non-owner): Upfront **read-only view** limited to mappings scoped to their workspace (`View only — Org Owners manage SCIM mappings`); org-wide token/security controls are **hidden**.
- `Analyst`, `Viewer`, `External Guest`: **Hide** the Provisioning nav item completely.

### A. Push-Honest Connection Health Strip

Standard SCIM 2.0 is **push-based** (Okta calls Strataflow’s `/scim/v2` endpoint; Strataflow cannot pull on demand).

- **Do not include** a `Sync now`, `Pull from Okta`, or `Refresh directory` button.
- **Display instead:**
  - **Connection state badge** (icon + text): `Connected — Receiving pushes`, `Degraded — Recent push failures`, `Stale — No push received recently`, or `Paused / Disconnected`.
  - **Timestamps (full date + explicit timezone, `tabular-nums`):**
    - `Last push received`: e.g., `2026-12-27 18:10:04 UTC`
    - `Last successful update`: e.g., `2026-12-27 18:10:04 UTC`
  - **Endpoint & token health:** Masked/copyable SCIM base URL (`Copy SCIM URL`) and token status (`Active — expires [YYYY-MM-DD]`, `Expiring soon`, or `Revoked`). Never expose raw bearer tokens; link `Manage token` to Auth/Security settings (Org Owners only).
  - **Action controls:** `View push log` (opens Audit Log pre-filtered to `Source: SCIM`) and `How to re-push from Okta` (popover/drawer directing IT admins to Okta Admin Console → `Provisioning` / `Push Groups` job logs to trigger a re-push).

### B. Preventive Single-Owner Advisory

When the org has only **1 active human (or designated break-glass) `Org Owner`**, show a calm, non-blocking advisory banner recommending adding a second `Org Owner` or break-glass owner before a SCIM change occurs. Pending invitations and suspended accounts do **not** satisfy the owner count.

### C. Three-Zone Source-of-Truth Separation

Separate directory-managed roles from local access so admins never confuse what Okta owns with what Strataflow manages locally. Role names link to plain-language role summary cards (resource-grouped verb phrases; raw scope tokens stay secondary/toggleable—no checkbox wall).

| Zone / Section | Source Badge | What It Shows | Editability & Okta Boundary |
|---|---|---|---|
| **1. Okta-Managed Group Mappings** *(primary table)* | Lock icon + `Synced from Okta (SCIM)` | Okta `displayName` (primary) + immutable SCIM Group `id` (monospace secondary); mapped Strataflow role; target scope (`Org-wide` or `[Workspace Name]`); matched active member count (noting if any also hold an active temp override); sync status badge | **Group → Role mapping** is editable via `Edit mapping` / `Unmap` (explicit save + blast-radius preview). **Membership inside the group is read-only**—locked with `aria-disabled="true"` (keyboard focusable) and `aria-describedby` pointing to visible text: `Membership synced from Okta group "[group-name]". Update members in Okta.` |
| **2. Local-Only External Guests** *(summary card / expandable strip)* | Globe icon + `Local only — Not managed by Okta` | Count of external guests, workspace-scope summary, link to `Member Directory → External guests` | Managed strictly in Strataflow. Explicit copy: *"Okta SCIM pushes will not modify, demote, or deprovision external guests."* |
| **3. Active Temporary Overrides (JIT)** *(summary card / expandable strip)* | Clock icon + `Temporary override — Local` | Count of active time-bound incident elevations, nearest expiry timestamp (UTC), link to `Member Directory → Temporary access` | Clarifies layering: *"A SCIM push updates the user's baseline role underneath. It does not erase an active incident override—except Okta deactivation (`active: false`), which terminates elevated access immediately."* |

### D. Explicit Save, Blast-Radius Preview & SoD Checks

Never auto-save changes to a live SCIM mapping.

1. **Draft state:** Editing a group's mapped role/scope or clicking `Unmap` stages changes (`Unsaved changes ([N])`, `Discard draft`, and a specific action button such as `Update mapping` or `Unmap group`).
2. **Inline SoD conflict check:** Before confirming, detect whether the new role conflicts with another permanent or temporary role held by any matched member. Cite the conflicting rule name and block by default (or require documented exception workflow).
3. **Pre-save blast-radius preview** (scaled by confirmation friction ladder):
   - **Plain-language permission diff:** Grouped verbs being `+ Added` and `- Removed`.
   - **Exact affected principals:** Separate counts for **active human members**, **service accounts / integrations** (highlighting any SCIM exclusions), and **pending invitations** (expandable list on demand).
   - **Timing & reversibility:** States that updates apply immediately (tokens re-checked server-side) and can be reversed by editing the mapping again.
   - **Friction scaling:**
     - Empty/new group mapping → compact inline confirmation.
     - Active non-owner mapping edit → review dialog with diff + counts + specific button (`Update mapping`).
     - Mapping to/from `Org Owner` or disabling SCIM enforcement → full modal, required reason, type-to-confirm workspace/role name, and step-up/dual-admin approval (auth mechanism delegated to auth UX).
   - **Self-demotion guard:** If an Org Owner edits a mapping that removes their own `Org Owner` access (even when another owner exists), display a distinct warning that they will immediately lose admin access and cannot undo it themselves.

### E. Edge-Case Handling

| Edge Case | System Behavior | UI State & Copy | Recovery Path & Audit |
|---|---|---|---|
| **Push would strip, demote, or deactivate the last Org Owner** | **Block and quarantine** only the owner-stripping operation server-side (unrelated valid updates in the batch may still apply). Keep the final active human / break-glass Org Owner intact. | Persistent, high-priority alert banner on both SCIM Mapping and Member Directory (not silently dismissible until resolved). Affected row tagged `Blocked — Last owner guard` (shield-alert icon + text). Shows affected user, triggering Okta group, and push timestamp (UTC). | No dead-end error and **no** "remove anyway" button. Guided CTAs: `Promote another member to Org Owner` / `Transfer ownership` (active human or break-glass accounts only) and `View blocked SCIM event`. Once a second Owner exists, display ok-to-re-push instructions for Okta. Log `Blocked last-owner removal` in Audit Log. |
| **Renamed Okta group** *(same immutable SCIM `id`, new `displayName`)* | Match automatically by immutable SCIM Group `id` so member access is **not interrupted**. Update displayed name and preserve mapping. | Calm informational badge: `Renamed in Okta` showing `Previously "[old-group-name]"` (dismissible after review; starting point: auto-clears notice after 14 days). | Optional `Acknowledge rename` action; no re-mapping required. Audit Log records `Okta group renamed` with `Before → After` display names and unchanged Group `id`. |
| **Deleted / unlinked Okta group** *(`DELETE /Groups/{id}` or push linkage removed)* | **Default safe UX:** Flag immediately and hold last-known-good assignments in a flagged grace state awaiting explicit admin resolution rather than silently stripping access with zero notice. *(Note: orgs with strict fail-closed offboarding policy may configure immediate revocation while still surfacing the alert below.)* | Warning badge `Orphaned — Removed in Okta` showing affected **active member count** (plus service accounts / pending invites if any) and deletion timestamp (UTC). Surface in top health strip. | `Resolve group` modal with blast-radius preview and **3 explicit choices**: **(1) Remap to another Okta group** (keeps SCIM provenance); **(2) Convert to local role** (switches badge to `Local — Converted from Okta`, requires reason and warns Okta will no longer auto-deprovision); **(3) Remove synced role from `[N]` members** (subject to last-owner guard; falls back to implicit deny unless another group grants access). |
| **Stale or failing provisioning** | **Preserve last-known-good state**—never wipe synced roles on error or silence. Distinguish **failing pushes** (recorded `401`/`403`/`4xx`/`5xx`/schema errors) from a **quiet/stale window** (no pushes received past starting-point `[24 hr]` threshold; quiet orgs with no changes shouldn't trigger false outages—label softly as `No recent changes` unless errors occurred or heartbeat failed). | Health strip flips to `Degraded — Recent push failures` or `Stale — last synced [YYYY-MM-DD HH:MM:SS UTC]`. Show plain-language error summary (e.g., `Bearer token expired`, `Invalid group schema`—**never** raw secrets, tokens, or stack traces), failed attempt count, and affected group/user count. Mapping rows carry `Stale` badge + last-known-good UTC timestamp. | Actions: `View error details` (sanitized failure drawer with correlation/request ID & UTC time), `Manage token` (Org Owners only), and `How to check Okta job logs`. |

---

## 2. Temporary Access & Pending Invitations (Member Directory)

**Location:** `Organization Settings → Members`

### A. Directory Structure, Filters & Status Badges

Separate unaccepted invitations and temporary overrides from standing membership using tabs with live counts so guests, pending invites, and active elevated admins are never confused.

- **Tabs:** `All active ([N])` · `Okta-synced ([N])` · `External guests ([N])` · `Temporary access ([N])` *(toggle: `Include recently expired`)* · `Pending invites ([N])` *(sub-filter: `Expired ([N])`)*
- **Filters:** Search (name/email), Source (`Okta SCIM`, `Local`, `Converted from Okta`), Role, Scope (`Org-wide`, `[Workspace]`), Status.
- **Effective-permission explainer (`Check why` drawer on any member row):** Shows the member's status/source header, a searchable permission lookup returning one of four distinct states (`Allowed (Direct)`, `Allowed (Inherited)`, `Not granted`, `Denied (Policy)` — icon + text + color), the winning-rule callout, the full precedence chain (Okta baseline → temporary override → explicit deny), and the next editable action (`Edit in Okta`, `Revoke now`, etc.), with raw rule JSON tucked behind `Inspect technical rule`.

**Status Badge Taxonomy** (always icon + text + accessible contrast, never color alone):

| Badge | Icon + Text | Meaning / Usage |
|---|---|---|
| Active | Check-circle + `Active` | Standing active member; always paired with `Okta SCIM` (lock) or `Local` (user) source badge |
| External guest | Globe + `External guest` | Local-only non-SCIM guest; tooltip/sub-label notes `Not managed by Okta` |
| Temporary | Clock + `Temporary [Role]` | Active JIT override; always paired with baseline badge (e.g., `Baseline: Analyst · Okta`) |
| Expiring soon | Alert-clock + `Expiring soon` | Starting point: `<2 hr` remaining on a 12-hour incident grant |
| Pending | Envelope + `Pending invite` | Unaccepted invite; **never** counted as active member or `Org Owner` |
| Expired | Slash-clock + `Expired` | Past expiry; token dead server-side, row visually muted/inactive |
| Suspended | Pause-circle + `Suspended` | Access halted (local or Okta `active: false`) |
| Guarded | Shield-alert + `Last owner protected` | Active SCIM quarantine preventing ownerless org |

### B. Temporary Access Workflow (12-Hour Incident Elevation)

**1. Granting flow (`Grant temporary access` modal)**
- Standing access stays least privilege. Only `Org Owner` or authorized `Workspace Admin` may grant, bounded by **non-escalation** (cannot grant permissions they do not hold themselves; ungrantable roles/permissions show `Unavailable — requires higher role`).
- **Required fields:**
  - Target member & scope (`Org-wide` or specific `[Workspace]`).
  - Elevated role (default: `Workspace Admin`; `Org Owner` gated behind stricter policy/approval).
  - Explicit duration presets (starting points: `1 hr`, `4 hr`, `12 hr — Incident default`, `24 hr` cap) or custom expiry timestamp within the cap, displaying the computed **exact expiry timestamp in UTC** (+ optional local equivalent).
  - Required plain-language reason + optional incident/ticket ID (e.g., `[INC-XXXX]`).
  - Approver (when self-approval is disallowed; or documented break-glass policy flag requiring post-incident review).
- **Inline SoD conflict detection:** Blocks combining mutually exclusive roles before saving, citing the rule name (with explicit exception/approval workflow only if enabled).
- **Action button:** `Grant 12-hour access` (explicit verb + duration, never `OK`/`Save`), stating the baseline role that will be restored automatically.

**2. Directory row & detail drawer**
- **Row:** Member identity · Baseline role (locked with Okta icon if SCIM-managed) · `Temporary [Role]` badge · **Remaining countdown** (`Expires in [Xh Ym]`) · **Exact expiry timestamp with timezone** (`2026-12-28 06:35:48 UTC` — never bare clock times like `6:35 AM`) · Keyboard-accessible `Revoke now` and `Extend` / `More` controls (never hover-only).
- **Detail drawer adds:** Grant start time (UTC), reason / ticket link, approver identity, exact reversion line (`Automatically reverts to [Baseline Role] — [Source]`), and reminder notice (`Notifies grantee & approver [30 min] before expiry`).

**3. Early Revocation (`Revoke now`)**
- One-click trigger on the row and drawer. Opens a **compact confirmation** (low friction, since revoking *reduces* risk) naming the member, elevated role, baseline role to restore, and immediate effect, plus an optional reason field (e.g., `Incident resolved early`).
- Action button: `Revoke temporary access`.
- Immediately revokes elevated permissions/sessions server-side, removes the `Temporary` badge, restores the user's **current** baseline role (if removed from Okta mid-incident, reverts to `Not granted / No access`, never a stale cached role), shows a crisp confirmation toast, and logs an audit event (`Source: Admin UI`).

**4. Renewal / Extension (`Extend` vs `Request new elevation`)**
- **No auto-renew and no indefinite toggle.**
- While active and within the org's maximum continuous elevation cap (starting point: max `24 hr` total or `[1]` extension up to `12 hr`), `Extend` opens a bounded modal showing remaining headroom (`Up to +[N] hr remaining before re-approval`), requiring an updated reason/ticket note and peer approver where self-approval is disallowed.
- Once the cap is reached or after expiry, replace `Extend` with `Request new elevation` (runs a fresh approval + audit cycle; never silently reactivates an expired grant).

**5. Automatic Expiry**
- Server-side scheduler terminates the elevated role/sessions precisely at expiry with zero manual cleanup and restores the member's **current** baseline role (Okta-managed or local).
- Removes the row from active `Temporary access` (visible under `Include recently expired` toggle with status `Expired — reverted to [Baseline Role]`) and writes an automated `System` audit event.
- If Okta sends `active: false` while a 12-hour override is active, terminate the temporary override **immediately** as part of offboarding (unless blocked by the last-owner guard).

### C. Pending Invitations & Expired-Invite Handling

- **Separation:** Pending invites live in `Pending invites ([N])` (excluded from active seat and `Org Owner` counts). If surfaced in global search, they always display an unmistakable `Pending invite` badge.
- **Columns:** Email/identifier + type (`External guest — Local only` or `Local member`) · Invited role & scope · Invited by (admin name + email) · Sent timestamp (`YYYY-MM-DD HH:MM:SS UTC`) · Expiry timestamp (`YYYY-MM-DD HH:MM:SS UTC`, starting point: `7 days` from send) + remaining time · Status badge (`Pending` or `Expired`).
- **Non-escalation:** Inviters cannot select a role higher than they can grant; ineligible roles render `Unavailable — requires higher role`.
- **Actions (keyboard-accessible, never hover-only):**
  - **`Pending` invites:**
    - `Resend invite` — rotates the invite token, resets expiry (`+[7 days]` from resend), confirms plainly (`Send reminder and issue new link?`), and logs in Audit Log.
    - `Revoke invite` — immediately invalidates the invite link after compact confirmation naming email + role; logs revocation in Audit Log.
  - **`Expired` invites:**
    - Marked unmistakably `Expired` (muted icon + text + exact UTC expiry time). Old invite link returns a calm invalid/expired landing page server-side and **never** auto-extends or silently stays live.
    - `Resend` is replaced by **`Re-invite`**, opening a pre-filled invite modal requiring explicit confirmation of role, scope, and expiry; issues a **fresh token** and creates a new invite audit record referencing the prior expired invite ID.
    - `Dismiss from queue` removes the stale entry from the active pending list only—never deletes it from the immutable Audit Log.
- **Okta SCIM collision guard:** If Okta later pushes `POST /Users` for an email with an active or expired local guest invite, **do not silently merge** them—flag the conflict for admin review (or follow org domain-matching policy) and log it.

### D. Immutable Authorization Audit Log

**Location:** `Organization Settings → Audit Log` (also linked from SCIM push log and member detail drawers with pre-applied filters). Hidden for non-admins; `Workspace Admin` view (if permitted by policy) is strictly scoped to their workspace.

**Immutability & framing:**
- Header displays a lock/shield icon + `Append-only log — records cannot be edited or deleted`.
- **Zero** `Delete`, `Edit`, or `Clear log` controls anywhere. Retention stated factually in prose only (`Retained for [retention period] per workspace policy`).
- **Timestamps:** Full unambiguous ISO-style date, seconds, and explicit timezone (`YYYY-MM-DD HH:MM:SS UTC`), monospace `tabular-nums`, optional local time on hover/secondary line. **Never** bare clock times.

**Layout (split-view table + inspector):**
- **Toolbar:** Search · Filters (`Actor`, `Event type`, `Source`: `Admin UI` / `SCIM` / `API` / `System`, `Target / Role`, `Date range`) · Active filter chips + `Reset filters` · `Export CSV` and `Export JSON` (labeled `Exports [N] matching events` when filtered).
- **Left/primary table:** Compact, newest-first rows sorted strictly by UTC timestamp; selected row marked with left accent border + tint + `aria-selected` (not color alone); keyboard arrow/Enter navigation.
- **Right/split inspector** (preserves table scroll & filters):
  - Metadata: exact UTC timestamp, actor (type-tagged), source badge, target (user/group/workspace scope), affected principal count, correlation/sync/request ID, reason/ticket note (if recorded).
  - **Plain-language before-and-after diff:** Uses explicit symbols + text (`+ Added`, `- Removed`, `Before → After`, unchanged baseline context) with subtle accessible tinting—never red/green alone. Secondary scope keys stay tucked underneath or behind a toggle.
  - **Expandable `Inspect raw JSON`:** Keeps compliance payload accessible without burying the human-readable diff.
- **Empty states:** Distinct messages for `"No events recorded yet"` vs `"No events match your current filters"` (with one-click `Reset filters`).

**Actor attribution types:**
- Human admin (`[admin@customer.example]`) — `Source: Admin UI`
- Directory sync (`SCIM Sync — Okta`) — `Source: SCIM`
- Automated system (`System — Temporary access expired` / `System — Invite expired`) — `Source: System`
- Service account / API token (masked name/ID) — `Source: API`
- Support impersonation ("view as"): **dual-actor attribution** (`[Support Agent] (acting as [Target Admin])` + distinct badge + session/ticket ID)—never logged as if the customer acted alone.

**Illustrative Audit Log Rows (strictly newest-first, UTC, placeholder identities):**

| Timestamp (UTC) | Actor | Source | Event Summary | Target | Inspector Diff Preview (Plain Language) |
|---|---|---|---|---|---|
| `2026-12-28 06:35:48 UTC` | `System — Temporary access expired` | `System` | Automatically expired 12-hour temporary elevation *(Ticket: `[INC-XXXX]`, Grant ID: `[grant-id]`)* | `[responder@customer.example]` · `[Analytics Workspace]` | **Before → After:** `Workspace Admin (Temporary)` → `Analyst (Okta SCIM)`. `- Removed:` Manage workspace members, Edit workspace settings, *(+ remaining Admin perms)*. **Unchanged:** Baseline `Analyst` from Okta group `[dept-analytics]`. |
| `2026-12-27 21:14:09 UTC` | `SCIM Sync — Okta` | `SCIM` | Blocked last-owner removal *(Push ID: `[scim-req-id]`)* | `[owner@customer.example]` · `Org-wide` | **Status:** `Quarantined — Last Org Owner protected`. **Before → After:** `Org Owner (Active)` → `Org Owner (Active — Okta removal blocked)`. Attempted change: remove from `[org-owners]`. |
| `2026-12-27 19:02:31 UTC` | `SCIM Sync — Okta` | `SCIM` | Updated group membership *(Push ID: `[scim-req-id]`)* | `[user@customer.example]` · `[Analytics Workspace]` | **Group:** `[dept-analytics]` (ID: `[okta-group-id]`). **Before → After:** `Viewer (Inherited)` → `Analyst (Inherited)`. `+ Added:` Create & edit dashboards, Run saved queries. |
| `2026-12-27 18:35:48 UTC` | `[admin@customer.example]` | `Admin UI` | Granted 12-hour temporary access *(Ticket: `[INC-XXXX]`, Approver: `[approver@customer.example]`)* | `[responder@customer.example]` · `[Analytics Workspace]` | **Before → After:** `Analyst (Okta SCIM)` → `Analyst (Okta SCIM)` + `Workspace Admin (Temporary until 2026-12-28 06:35:48 UTC)`. `+ Added:` Manage workspace members, Edit workspace settings. |
| `2026-12-27 17:48:12 UTC` | `SCIM Sync — Okta` | `SCIM` | Detected deleted Okta group *(Push ID: `[scim-req-id]`)* | `[old-dept-group]` · `[N]` active members | **Status:** `Orphaned — Removed in Okta`. Last-known-good mappings held pending admin resolution (`Remap`, `Convert to local`, or `Remove synced role`). |
| `2026-12-27 16:20:05 UTC` | `[admin@customer.example]` | `Admin UI` | Re-invited expired external guest *(Prior invite: `[inv-old-id]`, New invite: `[inv-new-id]`)* | `[guest@partner.example]` · `[Client Workspace]` | **Before → After:** `Expired` (old token invalid) → `Pending invite` (`Viewer — Local only`, expires `2027-01-03 16:20:05 UTC`). |
