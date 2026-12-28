**Assumptions & Tier:** This spec assumes Strataflow operates at the **Regulated Enterprise** tier (multi-workspace analytics SaaS, Okta pushing via standard SCIM 2.0, local external guests, incident-driven JIT elevation, and compliance audit needs). All numeric windows (such as 12-hour grants, 24-hour caps, 7-day invites, and 24-hour inactivity advisories) are **starting-point defaults**, not rigid laws; unknown customer values use bracketed placeholders (`[N]`, `[retention period]`, `<group-id>`). **UI controls are UX guidance only—Strataflow's backend must independently enforce authorization, SCIM write-locks, non-escalation, sole-owner protection, token/expiry invalidation, and append-only audit logging on every API and SCIM request.**

---

## Global Chrome & Permission Model

### Persistent Multi-Tenant Context
- Keep **active organization / workspace name**, a **workspace switcher trigger**, and the **signed-in user's current role badge** inside that workspace persistently visible in the top header (never inside a collapsed profile menu).
- Inside the switcher dropdown, list each workspace alongside the user's role in it (for example, `Workspace Admin` vs. `Viewer`) and mark the active row with a checkmark + `Current` label.
- During a 12-hour temporary elevation, update the header badge to reflect the active elevated role plus remaining window (e.g., `Workspace Admin · Temp · 9h 14m left`).
- On workspace switch, update the header badge immediately, announce the change via an `aria-live="polite"` region, and redirect cleanly off admin-only routes that do not exist in the destination workspace—never showing a raw `403` crash or stale data from the previous tenant.

### Role Model & Four Permission States
Built-in roles stay **immutable** (read-only inspection; never editable directly): `Org Owner`, `Workspace Admin`, `Analyst` (or Editor), `Viewer`, and `External Guest`. If custom roles exist, new custom roles start **blank (deny-by-default)**—never cloned from an Admin role—and group permissions by resource (`Dashboards`, `Datasets`, `Exports`, `Members`, `Billing`, `Settings`) using plain-language action verbs (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`). Raw scope keys appear only as muted secondary text or behind a toggle.

Whenever Okta-synced roles, temporary overrides, and restriction policies combine (in role drawers or member effective-permission lookups), show one of four distinct states using **icon + text + color** (never color alone):

| State | Visual Cue | Meaning | Editable Here? |
|---|---|---|---|
| **Direct allow** | Filled check + `Allowed (Direct)` | Granted specifically to this user at this scope | Yes (if permitted & non-escalating) |
| **Inherited allow** | Link arrow + `Allowed (Inherited)` | Granted via Okta group push, org default, or parent scope | No — edit the group mapping or Okta |
| **Implicit deny** | Dash/minus + `Not granted` | Default-deny baseline; no rule grants this action | Yes, by assigning an eligible role |
| **Explicit deny** | Block slash + `Denied (Policy)` | Restriction policy forbids this action; **overrides all allows** | Only by editing the governing policy |

State the precedence rule in plain text wherever layers combine: *Explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default.*

---

## 1. SCIM Group-to-Role Mapping Screen

**Route:** `Settings → Identity & Access → SCIM Group Mapping (Okta)`

### 1.1 Information Architecture & Layout
```text
┌────────────────────────────────────────────────────────────────────────────┐
│ [Org / Workspace Switcher ▾]   [Role: Org Owner]                           │
├────────────────────────────────────────────────────────────────────────────┤
│ SCIM Group Mapping                                 [Okta provisioning guide]│
│ [Health Strip: ● Healthy · SCIM 2.0 (Push from Okta) · Last received: ...  │
│  Last successful push: ... · Token: sf_scim_••• (expires ...)              │
│  Endpoint URL (readonly + Copy) · [View push errors] [View SCIM audit log]]│
├────────────────────────────────────────────────────────────────────────────┤
│ [!] Persistent Alert Banner (shown ONLY when active: e.g., Last-owner drop │
│     quarantined, deleted group awaiting resolution, or failing pushes)     │
├────────────────────────────────────────────────────────────────────────────┤
│ Tabs: [Okta Group Mappings ([N])]   [Local-Only Access ([N])]              │
│                                     (Guests, Temp Overrides, Break-Glass)  │
├────────────────────────────────────────────────────────────────────────────┤
│ Section A: Okta-Managed Mappings (SCIM push)            [+ Add mapping]    │
│ ┌────────────────────┬──────────────────┬───────────┬───────┬────────────┐ │
│ │ Okta Group & ID    │ Strataflow Role  │ Scope     │ Users │ Status/Act │ │
│ └────────────────────┴──────────────────┴───────────┴───────┴────────────┘ │
│ (Draft bar appears ONLY when unsaved edits exist: [N] unsaved · [Discard]  │
│  [Save mapping changes → Blast-radius preview])                            │
├────────────────────────────────────────────────────────────────────────────┤
│ Section B: Local-Only Access (Not managed by Okta) — Summary Strip         │
│ ┌─────────────────────┐ ┌────────────────────────┐ ┌─────────────────────┐ │
│ │ External Guests [N] │ │ Temp Overrides [N]     │ │ Break-Glass [N]     │ │
│ │ Managed locally     │ │ Auto-revert on expiry  │ │ Excluded from SCIM  │ │
│ │ [View in Directory] │ │ [View active grants]   │ │ [Review owners]     │ │
│ └─────────────────────┘ └────────────────────────┘ └─────────────────────┘ │
└────────────────────────────────────────────────────────────────────────────┘
```

*(For organizations with fewer than ~10 mappings, Sections A and B stay visible on one screen; at larger scale, keep Section B accessible via both the summary strip and dedicated tab so local-only accounts remain unmistakable.)*

### 1.2 Push-Based SCIM 2.0 Health Strip
Standard SCIM 2.0 is **strictly push-based** (Okta pushes membership and group updates to Strataflow). **Do not render a pull-style `Sync now` button anywhere on this screen.**

| Field / Control | Specification |
|---|---|
| **Connection state** | Icon + text badge (`Healthy`, `Warning`, `Failing`, `Stale`, or `Paused`). Never color alone. |
| **Protocol label** | `SCIM 2.0 · Push from Okta` with inline note: *"Strataflow receives updates pushed by Okta. To re-push users or inspect job status, run Provisioning actions in Okta Admin Console."* |
| **Last received push** | Full timestamp with explicit timezone (e.g., `2026-12-27 18:10:04 UTC`; local equivalent on secondary line/tooltip). Tabular numerals. |
| **Last successful push** | Separate timestamp (`YYYY-MM-DD HH:MM:SS UTC`) so partial or failing pushes never disguise when clean data last arrived. |
| **SCIM Base URL** | `<input readonly>` with explicit `Copy URL` button and confirmation feedback (appropriate use of `readonly` for selectable/copyable text). |
| **Bearer token health** | Masked prefix (`sf_scim_••••`), created/expiry date, and `Manage token` link (hands off secret reveal/rotation mechanics to Auth UX; never renders full tokens here). |
| **Diagnostic links** | `View push errors ([N])`, `View SCIM audit events` (deep-links to Audit Log pre-filtered to `Source: SCIM`), and `Open Okta provisioning guide`. |

*Optional diagnostic utility:* If a connectivity check is desired, label it `Verify endpoint status` (checks Strataflow's own endpoint reachability and token validity only—explicitly stating *"Does not pull users from Okta"*).

### 1.3 Separating Okta-Managed Mappings from Local-Only Access

#### A. Okta-Managed Group Mapping Table
- **Columns:**
  1. **Okta group** — Display name (primary) + Okta group ID / `externalId` (secondary monospace) + rename badge if recently renamed.
  2. **Mapped role** — Strataflow role + `Okta-synced` source badge (or `System` role badge).
  3. **Target scope** — `Org-wide` or specific `[Workspace name]`.
  4. **Matched members** — Active count `[N]` linking to Member Directory filtered by that group. (Show `—` if group is unlinked/awaiting push, never ambiguous `0` during an error.)
  5. **Last group update** — Full date + UTC timezone of the last push affecting this group.
  6. **Status** — Icon + text (`Synced`, `Renamed in Okta`, `Group deleted`, `Quarantined`, `Stale`).
  7. **Actions** — Always visible, keyboard-accessible buttons: `Edit mapping`, `Unmap`. (No hover-only menus.)
- **Source-of-truth boundary copy:** Place one crisp line above the table: *"Strataflow owns the group-to-role rule below. Okta owns who belongs to each group. Individual role dropdowns on synced members are locked read-only."*
- **Draft-only edits (never auto-save):** Changing a mapped role or target scope enters draft mode—no live change occurs on selection. A sticky bar shows `[N] unsaved mapping change(s)`, `Discard draft`, and an explicit action button (`Update mapping` / `Save mapping changes`).
- **Pre-save blast-radius preview modal:** Triggered before applying any live mapping edit, remap, or unmap:
  1. **Exact permission diff** — Grouped plain-language permissions `+ Added` and `- Removed` (flagging `High impact` permissions with icon + text).
  2. **Exact affected principals** — Separate counts for **active human members**, **service accounts / machine integrations** (if tied to the role/workspace), and **overlapping pending invites** (with expandable inspection list).
  3. **Timing & reversibility** — State whether changes apply immediately (invalidating affected cached sessions) and whether reversing the mapping restores prior access.
  4. **Specific button label** — `Update mapping`, `Remove mapping & reassign`, etc. (never `OK` or `Save`).
- **Add mapping guardrails:**
  - Unmapped Okta groups confer **zero access by default** (`Not granted`).
  - **Non-escalation:** Admins cannot map an Okta group to a role containing permissions they do not hold (`Unavailable — requires higher role`).
  - **SoD check:** If mapping a group would create a separation-of-duties conflict for current group members, surface the conflict inline (rule name, conflicting capabilities, affected count) and block by default.

#### B. Local-Only Access Summary (Outside Okta Management)
Visually separated below the mapping table (and via the `Local-Only Access` tab) with explicit non-overwrite copy:
- **External guests (`Local`):** Count `[N]` · *"Invited locally in Strataflow. Okta SCIM pushes will not overwrite or automatically deprovision these accounts."* · Action: `Manage guests →`
- **Temporary overrides (`Active JIT`):** Count `[N]` · *"Time-bound elevations (e.g., 12-hour incident admin access) layered above a member's baseline role. Automatically revert on expiry."* · Action: `View temporary access →`
- **Break-glass / direct local Org Owners:** Count `[N]` · *"Excluded from Okta SCIM lifecycle so an IdP outage or misconfiguration cannot lock out the organization."* · Action: `Manage owners →`

*(Clicking into any individual Okta-synced user's access panel shows their baseline role locked read-only with a padlock icon + visible explanation: `Synced from Okta group "<group-name>". Update membership in Okta to change this role.`)*

### 1.4 SCIM Edge-Case Specifications

#### Edge Case A: Incoming Push Would Strip the Last Active Org Owner
Applies to any event that would leave zero **active human (or designated break-glass)** Org Owners—whether Okta deprovisions/suspends the user, removes them from the Owner-mapped group, or a Strataflow admin tries to unmap/downgrade the sole Owner's group locally. *Pending invites and suspended accounts never count toward the minimum of 1 active owner.*

1. **System behavior:** Intercept and **quarantine** the single last-owner demotion/deprovisioning event. Keep the current Org Owner's access intact. Process unrelated safe member updates in the batch normally rather than breaking the whole org's sync (or clearly report partial batch success vs. 1 quarantined item).
2. **Persistent high-priority alert banner:** Displayed across SCIM Mapping, Member Directory, and Org Overview (shield-alert icon + text, cannot be permanently dismissed until resolved):
   > **Last-owner removal blocked.** On `YYYY-MM-DD HH:MM:SS UTC`, an Okta push from group `<group-name>` attempted to remove `<member-email>`, your only active Org Owner. Access was retained to prevent lockout.
3. **Guided resolution actions (no dead ends):**
   - `Promote another member to Org Owner` / `Transfer ownership` (also lets admins designate a local break-glass Org Owner excluded from SCIM).
   - `Inspect quarantined event` (opens the immutable Audit Log record directly).
   - Once at least one *other* active Org Owner exists, show `Acknowledge & instruct Okta re-push` (plus an optional `Apply quarantined removal` button gated by high-friction confirmation, reminding IT to keep Okta aligned so the next push doesn't conflict).
4. **Preventive nudge:** When exactly `1` active Org Owner exists (even with no pending error), render a calm, non-blocking advisory recommending a second Org Owner or local break-glass account.
5. **Local unmap/downgrade block:** Intercept local edits that would remove the last Org Owner with the same inline block + `Transfer ownership` link (and warn on self-demotion even when other owners exist: *"You will lose access to this admin console and cannot undo this yourself."*).
6. **Audit record:** Log `Blocked last-owner removal` (`Source: SCIM`, Actor: `SCIM Sync — Okta`, outcome `Quarantined — access retained`).

#### Edge Case B: Renamed or Deleted / Missing Okta Group
Distinguish strictly by Okta's stable **group ID / `externalId`**, not display name alone.

| Condition | Detection | UI State & Behavior | Admin Action |
|---|---|---|---|
| **Group renamed in Okta** | Same `externalId` / group ID; new `displayName` | Auto-update displayed name cleanly—**no access disruption**. Show info chip `Renamed` (`Previously "<old-name>"`) for `[7 days]` (starting point) or until dismissed. Log metadata update in audit log. | Optional `Dismiss notice`; if new name collides with another mapped group, elevate to `Warning — Name conflict` and ask admin to confirm labels. |
| **Group deleted / missing in Okta** | Okta sends `DELETE /Groups/{id}` or removes group push assignment | **Never silently strip access with zero notice.** Keep members' previous role held in a clearly flagged grace/warning state (`Warning — Group deleted in Okta`) showing exact timestamp (UTC) and exact count `[N]` of affected members (plus any service accounts tied to the workspace/role). Flag org policy note if auto-deprovision is strictly mandated by customer security policy (in which case require explicit opt-in during setup and still log + banner). | Admin opens **`Resolve missing group`** drawer with 3 explicit choices (each displaying blast-radius preview): |

**Three Resolution Choices for a Deleted/Missing Group:**
1. **Remap to another Okta group** — Preserves Okta SCIM ownership; picks a replacement group and updates provenance tags for `[N]` members (checks non-escalation and SoD).
2. **Convert to local role assignment** — Explicitly warns: *"These [N] members will no longer be managed by Okta and must be updated or offboarded manually in Strataflow."* Requires checkbox acknowledgment + `Convert [N] members to local` button.
3. **Remove synced role** — Shows exact count losing access (or falling back to another mapped group / `Not granted`). Scales confirmation friction to blast radius (broad/high-privilege removals require **type-to-confirm** exact group or workspace name). Never defaults a fallback picker to a *higher*-privilege role.

*(Deleting or unmapping a healthy mapping locally uses the exact same reassignment/fallback preview—never silently orphaning users.)*

#### Edge Case C: Stale or Failing Provisioning
Avoid false alarms from SCIM's push-based nature: **zero pushes does not automatically mean an outage** if no employees changed departments in Okta.

- **Two distinct states:**
  1. **Push inactivity advisory (`Quiet — no pushes since [timestamp]`):** Shown calmly (neutral/info tone, *not* a critical red outage banner) if no push arrives for `[24 hours]` (configurable starting point). Copy explains: *"SCIM 2.0 only pushes when directory changes happen in Okta. If changes are expected, verify the provisioning job in Okta Admin Console."*
  2. **Confirmed provisioning failure (`Degraded — Partial failure` or `Failing`):** Triggered immediately on `4xx`/`5xx` responses (e.g., `401` invalid/expired token, `400` schema mismatch, `409` uniqueness conflict, last-owner quarantine) or repeated failed handshakes.
- **Preserve last-known-good state:** During any failure or prolonged outage, **never wipe synced roles or groups**. Continue displaying and enforcing the last successful state, stamped `Stale — last synced YYYY-MM-DD HH:MM:SS UTC` (warning icon + text) on the health strip and affected mapping rows.
- **Sanitized error drawer (`View push errors`):** Show timestamp (UTC), HTTP/SCIM error category in plain language, affected group/member count, correlation/request ID, and concrete remediation steps (e.g., `401` → *"Bearer token expired or revoked. Rotate the token in Strataflow and update Okta Provisioning settings."*). Never leak raw tokens, secrets, or unnecessary PII stack traces.
- **Offboarding safety note during failures:** Warn clearly: *"While provisioning is failing, recently offboarded employees in Okta may still retain access in Strataflow."* Provide a quick link to Member Directory and allow an emergency `Suspend user locally` action (tagged `Local emergency override — review when Okta recovers`, logged in audit log).

---

## 2. Member Directory: Temporary Access & Pending Invitations

**Route:** `Settings → Identity & Access → Members`

### 2.1 Layout, Tabs & Columns
```text
┌────────────────────────────────────────────────────────────────────────────┐
│ Members                                [+ Grant temp access] [+ Invite]    │
│ Tabs: [All active ([N])] [Temporary access ([N])] [Pending invites ([N])]  │
│       [Quarantined / Suspended ([N])]                                      │
│ Filters: [Search name/email] [Source: All ▾] [Role: All ▾] [Status: All ▾] │
├────────────────────────────────────────────────────────────────────────────┤
│ Active row example (Okta baseline + 12h temp override):                    │
│ Name / Email   | Source        | Role / Override           | Status  | Act │
│ <member-name>  | Okta-synced   | [Lock] Analyst (baseline) | [Clock] | [▾] │
│ <member-email> | (group name)  | [Clock] Temp: Workspace   | Expiring│     │
│                |               | Admin · Reverts to Analyst| soon    │     │
│                |               | Exp: 2026-12-27 18:30 UTC | 1h 42m  │     │
├────────────────────────────────────────────────────────────────────────────┤
│ Pending invites tab sub-filter: [All ([N])] [Pending ([N])] [Expired ([N])]│
│ Email          | Invited Role  | Source | Invited by | Sent / Expires | Act│
│ <guest-email>  | Viewer · [WS] | Local  | <admin>    | Exp: ... UTC   | ...│
└────────────────────────────────────────────────────────────────────────────┘
```

- **Separate tabs keep non-active accounts unmistakable:** Invited and expired people **never** appear mixed into `All active` and **never** count toward active seats or sole-owner minimums.
- **Always-visible row actions:** Keep actions (`View access`, `Extend`, `Revoke now`, `Resend`, `Re-invite`) visible or inside a labeled keyboard-accessible button—never hover-only.
- **Quick "Check permission" lookup:** Inside every member's detail drawer (`Effective permissions` tab), provide a searchable action selector showing the winning state (`Allowed Direct` / `Allowed Inherited` / `Not granted` / `Denied Policy`), full provenance chain (Okta group + temporary override + explicit deny), concrete next step, and an optional collapsed `Inspect technical rule` JSON toggle.

### 2.2 Status Badge Taxonomy (Icon + Text + Color)
Every status uses an explicitly sized inline icon + unambiguous text + WCAG AA contrast tint (**never color alone**):

| Badge Text | Icon | Scope / Meaning | Secondary Line |
|---|---|---|---|
| `Okta-synced` | Link / Lock | Role pushed from Okta group; dropdown locked read-only | Group name (locked tooltip/note) |
| `External guest` | Globe / User-plus | Local-only non-Okta account; SCIM will not overwrite | `Not managed by Okta` |
| `Break-glass` | Shield-key | Local Org Owner excluded from SCIM lifecycle | `Excluded from Okta sync` |
| `Temporary access` | Clock | Active JIT elevation above baseline role | `Reverts to [baseline] · [Xh Ym] left` |
| `Expiring soon` | Alert-clock | Active JIT grant with `< 2 hours` remaining *(starting point)* | Exact expiry date + UTC |
| `Pending invite` | Mail / Hourglass | Unaccepted local invite with active token | `Expires YYYY-MM-DD HH:MM UTC` |
| `Expired invite` | Calendar-off / X-circle | Past expiry; token dead & inactive | `Expired YYYY-MM-DD HH:MM UTC` |
| `Revoked` | Ban / Slash | Early-revoked invite or temp grant (history/audit) | Revoked timestamp + UTC |
| `Quarantined` | Shield-alert | Blocked SCIM demotion/removal (e.g., last-owner guard) | `Action blocked — review` |
| `Suspended` | Pause-circle | Access halted locally or via Okta deprovisioning | Source (`Local` or `Okta`) |
| `Stale sync` | Warning-triangle | Secondary indicator while Okta provisioning is failing | `Last synced YYYY-MM-DD HH:MM UTC` |

### 2.3 12-Hour Temporary Admin Access (JIT Elevation)

#### Granting Flow (`+ Grant temporary access` drawer/modal)
1. **Member picker:** Search active workspace members (blocks granting to `Pending`/`Expired` invites or `Suspended` accounts).
2. **Target role & scope:** E.g., `Workspace Admin` scoped to `[Workspace name]`. Honor **non-escalation**: hide or disable (`aria-disabled="true"`) roles higher than the grantor can delegate. Default scope to a single workspace, never silently `Org-wide`.
3. **Duration & computed expiry:** Presets `1h`, `4h`, `8h`, **`12h` (recommended incident default)**, `24h` *(starting-point max cap; configurable per org policy)*. Immediately display the exact computed expiry timestamp with explicit timezone (`Auto-reverts to Analyst on YYYY-MM-DD HH:MM:SS UTC`; local equivalent beneath).
4. **Mandatory reason & incident/ticket link:** Free-text justification + optional/policy-required ticket ID (e.g., `<incident-ticket-id>`). Block submit until reason is provided.
5. **Approval & self-elevation guard:** Admins cannot self-approve elevated access when dual-approval or higher-authority approval is required; show an `Approver` selector (or send into `Pending approval` state) explaining why self-elevation is blocked.
6. **Pre-grant checks (run before final submit):**
   - **Separation-of-Duties (SoD) conflict check:** Detect inline whether temporary `Workspace Admin` conflicts with any standing Okta-synced or local role/policy. Cite the rule name and explain both conflicting capabilities. Block by default; if an emergency exception policy exists, require suspending the conflicting role temporarily, reassigning the task, or secondary approval with logged reason + expiry.
   - **Explicit deny transparency:** If an org policy still denies actions even under `Workspace Admin` (e.g., `Denied (Policy): Export raw warehouse data`), list those caps upfront so responders aren't blindsided mid-incident.
   - **Impact preview:** Show plain-language permissions **added** over the member's current baseline role, confirm exact auto-reversion timestamp, and label the CTA specifically: **`Grant 12-hour Workspace Admin`** (never generic `OK`).

#### Active Display & SCIM Interaction Rules
- **Directory row:** Show baseline role locked read-only (`[Lock] Analyst · Okta-synced`) alongside the distinct `Temporary access` / `Expiring soon` badge, remaining countdown in tabular numerals (`9h 14m remaining`), and full expiry timestamp (`YYYY-MM-DD HH:MM UTC`).
- **Detail drawer:** Show target role + scope, baseline reversion role, grantor, approver, granted timestamp (UTC), expiry timestamp (UTC), countdown, reason + incident link, `+ Added` permission delta, and `View grant event in Audit Log`.
- **Interactions with Okta SCIM pushes:**
  - Regular SCIM group updates **do not overwrite or strip** an active temporary override.
  - **Dynamic baseline reversion:** If Okta moves the user from `Viewer` to `Analyst` during the 12-hour window, the temporary `Workspace Admin` grant stays active until expiry, then reverts to the **current** Okta-synced baseline (`Analyst`), not the stale pre-grant role.
  - **Emergency deprovisioning precedence:** If Okta *suspends or deprovisions* the user outright during the window, immediately terminate active temporary access and sessions (unless exempted by a local break-glass policy), and log both events in the audit log.

#### Early Revocation, Renewal / Extension & Automatic Expiry
| Lifecycle Action | UX Behavior & Controls | Safety & Copy Rules |
|---|---|---|
| **Early revocation** (`Revoke now`) | Compact confirmation dialog naming the member, elevated role removed, baseline role restored immediately, and optional reason (`"Incident resolved"`). Specific button: **`Revoke temporary access`**. | Invalidates elevated permissions and sessions server-side immediately (no waiting for TTL). Announces update via live region. |
| **Renewal / extension** (`Extend access`) | Available **only while active** (after expiry, button becomes `Grant new temporary access` / `Re-request` so expired records stay immutable). Bounded duration picker (starting point: up to `+12h` per extension; cumulative cap e.g. `24h` before requiring fresh secondary approval). | Requires updated reason (e.g., ongoing incident), shows `Current expiry UTC → New expiry UTC`, and re-runs SoD + non-escalation checks before enabling **`Extend access`**. |
| **Automatic expiry** | At expiry timestamp, backend automatically reverts the user to their current baseline role with zero manual cleanup. Row exits `Temporary access` active filter (accessible under `Recently expired` filter/history). | Records an automated `System` audit event linked to the original grant ID. If the user submits an admin action in a stale open tab right after expiry, server rejects it and UI calmly notifies *"Your temporary Workspace Admin access expired at [timestamp UTC]. Returned to Analyst view."* (preserving safe view context—no raw `403` crash). |

### 2.4 Pending & Expired Invitations (External Guests)

- **Shadow-account guardrail:** On the `+ Invite` modal, show a calm inline notice: *"Employees managed in Okta receive access automatically via SCIM. Use local invitations only for external guests, agencies, auditors, or break-glass accounts."* If an entered email matches an existing Okta-synced domain or profile, warn inline and block duplicate profile creation.
- **Columns in `Pending invites` tab:** Email/identifier · Invited role & scope (`External guest · Viewer` scoped to `[Workspace name]`, tagged `Local — not managed by Okta`) · Status (`Pending invite` or `Expired invite`) · Invited by · Sent date (UTC) · Expiry timestamp (UTC; starting-point default: **`7 days`** from send) · Actions.
- **Non-escalation:** Admins cannot invite someone to a role higher than they can grant (unavailable roles marked `Unavailable — requires higher role` via `aria-disabled="true"` + `aria-describedby`).
- **Actions for `Pending` invites:**
  - **`Resend`:** Sends a reminder email, rotates the invite token, and resets expiry to `[7 days]` from resend (explicitly noting the previous link is invalidated). Rate-limit/debounce to prevent accidental mail spam.
  - **`Revoke`:** Compact confirmation naming email + invited role (`Revoke invitation`). Invalidates the token immediately and moves record to `Revoked` history / Audit Log.
- **Expired-invite handling:**
  - Past expiry, status flips automatically to **`Expired invite`** (muted styling + calendar-off icon + text; token is dead and rejected server-side).
  - Never silently keep expired tokens valid or reactivate an old link via `Resend`.
  - Primary action label switches to **`Re-invite`** — opens a pre-filled confirmation step confirming role/scope (re-running non-escalation checks), issues a **brand-new token** and new expiry timestamp, marks the prior invite superseded, and logs a new invitation event.
  - Secondary action: `Remove from list` (clears clutter without deleting the immutable audit trail).
  - *Invitee-facing touchpoint (out of scope for Auth UX detail):* Opening an expired link shows a calm neutral screen without leaking workspace details or member lists, advising the user to ask their workspace contact for a fresh invite.
- **Okta SCIM collision:** If IT adds a pending guest's email to an Okta-managed group before acceptance, match on verified email, void the redundant local invite (or flag a reconciliation warning if scopes conflict), and log the handoff in the audit log so no duplicate account or stale guest grant survives.

### 2.5 Immutable Audit Log Experience

**Route:** `Settings → Identity & Access → Audit Log`

#### Framing, Toolbar & Layout
- **Immutability indicator:** Persistent header cue with shield/lock icon: **`Append-only log — records cannot be edited or deleted.`** Zero `Edit`, `Delete`, or `Clear log` controls anywhere. Retention note in spec prose: retained for `[retention period per customer plan/policy]` *(in UI copy, use neutral finished wording: `Retained per workspace policy`)*.
- **Toolbar:** Search input · Filters for **Actor**, **Event type**, **Source** (`Admin UI`, `SCIM`, `API`, `System`), **Target** (user/group/role/invite), and **Date range** · Active-filter chips + `Reset filters` · **`Export CSV`** and **`Export JSON`** buttons (explicitly stating *"Exports current filtered view"* or *"All matching events"*).
- **Split-view table + detail inspector:**
  - *Left/primary table:* Compact rows sorted **strictly newest-first** to the second, monospace `font-variant-numeric: tabular-nums` timestamps in **UTC** (`YYYY-MM-DD HH:MM:SS UTC`; local equivalent on hover/secondary line—never bare `2:22 PM`). Selected row uses border indicator + label/icon + subtle tint (never color alone) with full keyboard Arrow/Enter support.
  - *Right/split inspector:* Opens on row select without resetting table scroll or filters. Contains metadata grid (timestamp UTC + local, typed actor, source, target + scope, affected principal count, correlation/sync ID, reason/ticket link), **plain-language before-and-after diff**, and an expandable **`Inspect raw JSON payload`** disclosure (secrets/tokens redacted).
  - *Empty vs. no-match states:* Clearly separate `"No audit events recorded yet"` from `"No events match your current filters"` (with one-click `Reset filters`).

#### Actor Attribution Standards
- **Human admin:** Name + `<email>` / user ID (`Source: Admin UI`).
- **Okta SCIM sync:** `SCIM Sync — Okta` with distinct integration icon + sync/request ID (`Source: SCIM`; never attributed to a human admin).
- **Automated expiration / system:** `System — Temporary access expired` with distinct clock/automation icon (`Source: System`), cross-linking the **original grant event ID**, grantor, approver, and incident ticket.
- **API / service account:** Masked token name + ID (`Source: API`).
- **Support impersonation *(if enabled)*:** Dual-actor display naming **both** identities (e.g., `Support Agent (acting as <admin-name>)`) with a distinct badge and ticket/session ID.

#### Illustrative Event Ordering & Inspector Diffs
*(Format and strict descending-timestamp examples only—not customer data.)*

| Timestamp (UTC) | Actor | Action (Secondary Key) | Target | Source |
|---|---|---|---|---|
| `2026-12-27 18:30:12 UTC` | `System — Temporary access expired` | Temporary access expired automatically (`access.temporary.expired`) | `<member-email>` · `[Workspace]` | `System` |
| `2026-12-27 16:45:03 UTC` | `SCIM Sync — Okta` | Blocked last-owner removal (`scim.last_owner_removal.blocked`) | `<owner-email>` · Org-wide | `SCIM` |
| `2026-12-27 14:12:49 UTC` | `SCIM Sync — Okta` | Updated role via Okta SCIM push (`scim.group_membership.updated`) | `<analyst-email>` · `[Workspace]` | `SCIM` |
| `2026-12-27 11:05:20 UTC` | `SCIM Sync — Okta` | Renamed Okta group (`scim.group.renamed`) | `<okta-group-id>` | `SCIM` |
| `2026-12-27 06:30:12 UTC` | `<admin-name>` (`<admin-email>`) | Granted 12-hour temporary access (`access.temporary.granted`) | `<member-email>` · `[Workspace]` | `Admin UI` |
| `2026-12-26 22:18:40 UTC` | `System — Invite expiry` | Invitation expired (`invite.expired`) | `<guest-email>` · `[Workspace]` | `System` |

**Example Inspector Diffs (symbols + text labels, never red/green color alone):**

1. **Okta SCIM Membership Role Update (`2026-12-27 14:12:49 UTC`)**
   - **Metadata:** Actor `SCIM Sync — Okta` · Source `SCIM` · Sync ID `<scim-req-id>` · Okta group `<okta-group-name>` (`<okta-group-id>`) · Affected `1 member`
   - **Role change:** `Before: Viewer (Not granted via Okta)` → `After: Analyst (Allowed · Inherited from Okta)`
   - **Permission diff:**
     - `+ Added` Create and edit dashboards (`dashboards:write`)
     - `+ Added` Run ad-hoc dataset queries (`datasets:query`)
     - `= Unchanged` View shared dashboards (`dashboards:read`)

2. **Automatic Temporary-Access Expiration (`2026-12-27 18:30:12 UTC`)**
   - **Metadata:** Actor `System — Temporary access expired` · Source `System` · Trigger `Scheduled 12h expiry` · Original grant event `<grant-event-id>` (`2026-12-27 06:30:12 UTC`) · Granted by `<admin-email>` · Approved by `<approver-email>` · Ticket `<incident-ticket-id>` · Affected `1 member`
   - **Role change:** `Before: Workspace Admin (Temporary override)` → `After: Analyst (Okta-synced baseline restored)`
   - **Permission diff:**
     - `- Removed` Invite and manage workspace members (`members:manage`)
     - `- Removed` Configure workspace data sources (`datasources:configure`)
     - `= Unchanged` Create and edit dashboards (inherited from Okta group `<okta-group-name>`)
   - **Note:** `Automatic reversion completed with zero manual action. Elevated sessions invalidated.`

3. **Blocked Last-Owner Removal (`2026-12-27 16:45:03 UTC`)**
   - **Metadata:** Actor `SCIM Sync — Okta` · Source `SCIM` · Sync ID `<scim-req-id>` · Outcome `Quarantined — no access changed` · Affected `1 member (Org-wide)`
   - **Diff:**
     - `Before: Org Owner (Active · Sole owner)` → `After: Org Owner (Retained — removal blocked)`
     - `[!] Blocked` `- Attempted removal` Org Owner (`org:owner`) — *Blocked because at least 1 active Org Owner is required.*

---

## 3. Visibility Rules, Accessibility & Engineering Checks

### Hide vs. Disable vs. Read-Only Matrix
Keep the **three causes of unavailability** distinct in wording and treatment: *missing permission*, *workflow/lifecycle state* (e.g., Okta-managed or expired), and *plan/entitlement gate*.

| Control / Surface | Org Owner | Workspace Admin | Analyst / Viewer / Guest | Cause & Treatment |
|---|---|---|---|---|
| SCIM Group-to-Role Mapping screen | Full (read + edit w/ blast-radius preview) | Read-only view (if delegated) or **Hide** | **Hide** | Sensitive org security config; avoid clutter & metadata discovery. |
| Role dropdown on `Okta-synced` member | **Disable** (`aria-disabled="true"`) + lock | **Disable** (`aria-disabled="true"`) + lock | **Hide** | Workflow/source-of-truth boundary — explain `"Managed in Okta"`. |
| Unmap/demote sole active Org Owner | **Disable / Intercept** + transfer link | **Hide** (cannot touch owners) | **Hide** | Lockout guard; guide directly to `Transfer ownership`. |
| `Grant temporary access` (Workspace Admin) | Enabled (respects SoD) | **Disable** w/ reason if lacking approval authority (or routes to request) | **Hide** | Missing permission vs. approval workflow (`Request 12h access` only if requester flow exists). |
| `Resend` on `Expired invite` | Replaced by **`Re-invite`** | Replaced by **`Re-invite`** | **Hide** | Lifecycle state — expired tokens cannot be silently resent. |
| Audit Log (read & export) | Full view + export | Scoped to own workspace (if granted) or **Hide** | **Hide** | Compliance evidence; never leak org-wide event existence to unauthorized roles. |
| Audit Log `Delete` / `Clear` | **Does not exist** | **Does not exist** | **Does not exist** | Immutability guarantee (enforced server-side). |

### Accessibility & Markup Requirements
- **Focusable disabled controls:** Where users need to read *why* a control is locked (e.g., Okta-synced role, sole-owner guard, unavailable higher role), use `aria-disabled="true"` (preventing activation in script) instead of native `disabled`, keep it in keyboard Tab order, and link it via `aria-describedby` to concise visible explanation text.
- **External sibling actions:** Place interactive buttons/links (`Transfer ownership`, `Open Okta guide`, `Request access`) **outside** the element referenced by `aria-describedby` so screen readers do not concatenate nested button labels into the disabled control's description.
- **No dead links or misused `readonly`:** Never style `<a href>` as disabled (omit `href` or use `<button aria-disabled="true">`). Reserve `readonly` strictly for selectable/copyable values such as the SCIM Base URL.
- **No color-only or hover-only signals:** Every badge, permission state, and diff line pairs icon + text + accessible contrast. All row actions work via keyboard without hover; focus rings remain visible.
- **Live regions & privacy:** Announce workspace/role switches, revocations, and expiry notifications via `aria-live="polite"`. Never expose private Org Owner names/emails, secret tenant resources, or internal Okta group IDs inside denial copy shown to unauthorized users.

### Key Backend Enforcement & Starting-Point Defaults
- **Server-side enforcement (non-negotiable):** Independently enforce (1) SCIM write-locks on synced baseline assignments, (2) atomic sole-owner protection on every SCIM/API/UI mutation, (3) non-escalation and SoD checks on mapping edits, temp grants, and invites, (4) immediate server-side session/token invalidation on temp-grant revocation, automatic expiry, invite revocation, and invite expiry, (5) fresh cryptographically random tokens on `Re-invite`, and (6) strictly append-only audit persistence rejecting update/delete calls.
- **Starting-point defaults to confirm during onboarding:**
  - Temporary elevation default: `12 hours` (configurable cap, e.g., `24 hours` before fresh secondary approval)
  - `Expiring soon` warning threshold: `< 2 hours` remaining
  - Local guest invitation TTL: `7 days`
  - SCIM push-inactivity advisory threshold: `24 hours` (info-only, distinct from push errors)
  - Deleted-group grace behavior: hold-in-place with alert banner pending explicit admin resolution (confirm if customer policy requires automated deprovisioning instead)
  - Audit retention window: `[retention period per customer plan/policy]`

If you'd like, I can turn this spec into an interactive HTML desktop console prototype (`1280×800`) showing both screens side-by-side with working state toggles (quarantined last-owner alert, 12-hour grant expiry countdown, expired invite `Re-invite`, and split-view audit inspector).
