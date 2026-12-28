# Strataflow — SCIM 2.0 Mapping, Temporary Access & Audit UX Specification

> **Assumptions:** Enterprise multi-tenant B2B analytics workspace at the **Regulated Enterprise** RBAC tier (external Okta IdP pushing department membership via standard SCIM 2.0, local external guests, incident-driven 12-hour JIT admin elevation, and compliance-grade auditing). Bracketed tokens (e.g., `[Customer Org Name]`, `[N]`, `[Retention Policy]`) represent tenant-specific values; numeric durations and thresholds are labeled **starting points**, not rigid policy mandates.

---

## Global Chrome & Shared Authorization Model

### Persistent multi-tenant context
Because enterprise users and incident responders can belong to multiple Strataflow organizations or workspaces with different privileges, keep all three items permanently visible in the top header across every screen below (never tucked inside a profile menu):
- **Active organization / workspace name** + **workspace switcher trigger** (switcher rows display each workspace alongside the user's role in it, marking the active row).
- **Current role badge** for the active workspace (e.g., `Org Owner`, `Workspace Admin`, `Analyst`, `External Guest`).
- **Role transition & stale-tab handling:** Switching workspaces updates the badge immediately (with a polite live-region announcement) and redirects cleanly if an admin route does not exist in the target workspace—never showing stale tenant data or a raw 403 screen. If permissions drop mid-session in an open tab, preserve safe read-only context where possible and explain the change calmly on the next action.

### Effective-permission precedence & states
State this rule wherever layered permissions appear (Member Directory drawer, Effective-Permission Explainer, SCIM mapping preview):

> **Precedence rule:** Explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default.

Every permission lookup, matrix row, and diff uses **symbol/icon + text label + color** (never color alone):

| State | Visual cue (icon + label) | Meaning | Editability |
|---|---|---|---|
| **Direct allow** | Filled check + `Allowed (Direct)` | Granted locally to this user at this scope (e.g., external guest or 12h override) | Editable locally if non-escalation passes |
| **Inherited allow** | Link arrow + `Allowed (Inherited)` | Granted via Okta-mapped group, org default, or parent scope | Locked when IdP-owned; edit the Okta group or role mapping |
| **Implicit deny** | Dash + `Not granted` | Default-deny baseline; no matching rule | Grant via an appropriate role or Okta group |
| **Explicit deny** | Block slash + `Denied (Policy)` | Restriction policy forbids access; **overrides any allow** | Editable only by the governing policy owner |

### Source-of-truth boundary

| Field / Assignment | System of Record | Behavior |
|---|---|---|
| Core employee identity, active/suspended status, department group membership, mapped baseline role | **Okta (SCIM 2.0 push)** | Read-only in Strataflow; locked with lock icon and plain-language provenance naming the Okta group. |
| External guest accounts, unmapped local workspace assignments, custom local overrides | **Strataflow (Local)** | Tagged `External guest — Local` or `Local override`; SCIM does not overwrite or auto-deprovision them. |
| 12-hour incident admin grants | **Strataflow (JIT override)** | Layered over the baseline role for a bounded window; SCIM updates the baseline underneath *unless* Okta deactivates/suspends the user (which immediately revokes the override). |

---

## 1. SCIM Group-to-Role Mapping Screen

**Location:** `Settings → Access & Governance → Identity & SCIM (Okta)`

### 1.1 Screen structure (top to bottom)
1. **Persistent alert slot (conditional):** Renders high-priority, non-dismissible banners for unresolved **blocked last-owner removal**, **failing provisioning**, or **deleted Okta groups**. Renders a calm, dismissible advisory nudge when the org has **exactly 1 active human/break-glass Org Owner** (recommending a second owner before an emergency).
2. **Push-based SCIM 2.0 health strip:**
   - Connection badge: `Active`, `Degraded`, `Stale`, or `Disconnected` (icon + text + contrast-safe tint).
   - **Last push received:** `[YYYY-MM-DD HH:MM:SS UTC]` (explicit timezone, `tabular-nums`; local time secondary on hover/line 2).
   - **Last successful write:** `[YYYY-MM-DD HH:MM:SS UTC]`.
   - **SCIM 2.0 endpoint URL:** `readonly` selectable/copyable input (for legitimate read/copy only).
   - **Bearer token status:** Masked identifier + status (`Active` / `Expiring soon` / `Rejected`) + link `Manage token` (never renders raw secret; token rotation/SSO setup deferred to Auth/Security settings with step-up re-auth).
   - **Protocol accuracy notice:**
     > *"Standard SCIM 2.0 is push-based: Okta sends membership updates to Strataflow. To re-run provisioning or retry missing pushes, open Okta Admin Console → Applications → Strataflow → Provisioning and trigger a push or check Okta system logs."*
   - **No pull-only controls:** Strictly omit `Sync now`, `Pull from Okta`, or `Fetch groups` buttons (reserve manual `Sync now` exclusively for pull-based connectors). Provide only truthful local actions: `Copy endpoint URL`, `View provisioning log` (opens Audit Log pre-filtered to `Source: SCIM`), and `Setup checklist`.
3. **Mapped Roles summary strip (role cards before detail):** Compact cards for Strataflow roles referenced by SCIM (name, source badge `System` / `Custom`, one-line plain-language capability summary, mapped Okta group count, total assigned members + service accounts if any). Clicking a card opens a read-only/edit role drawer listing permissions grouped by domain resource (`Dashboards`, `Datasets`, `Exports`, `Workspace Settings`, `Members`) ordered lowest-to-highest risk (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`) with plain-language verb phrases and `High impact` / `Sensitive` badges (raw scope tokens muted or behind a toggle). Never dump a raw checkbox matrix on this landing screen.
4. **Source-separated tabs / sections (never mixed into one ambiguous table):**
   - **Okta-Managed Mappings (`[N]`)** *(primary table)*
   - **Unmapped Okta Groups (`[N]`)** *(pushed by Okta with zero access granted — deny-by-default until mapped)*
   - **Local-Only & External Guests (`[N]` summary view)** *(explicit callout + breakdown of `[N]` external guests and `[N]` local overrides untouched by Okta, with `Open in Member Directory →` pre-filtered link)*
   - **Active Temporary Overrides (`[N]` summary view)** *(active 12h incident grants layered over Okta/local baselines, earliest expiry UTC timestamp, with `Manage in Member Directory →` link)*

### 1.2 Okta-Managed Mappings table

| Column | Content & behavior |
|---|---|
| **Okta Group** | Current Okta `displayName` + muted immutable SCIM Group ID (`[scim-group-id]`). If renamed, displays `Renamed from "[Old Name]"` inline tag. |
| **Mapped Strataflow Role** | Role name + `System` or `Custom` badge + lock/info tooltip. Editable *only* via `Edit mapping` (enters staged draft; never an instant-save inline dropdown). |
| **Target Scope** | `Org-wide` or specific `[Workspace Name]` (never hidden). |
| **Matched Members** | Active human count (plus separate count if service accounts/integrations hold the role, and link to inspect members). |
| **Sync Status** | Icon + text: `Synced`, `Renamed`, `Blocked — Last Owner`, `Group deleted in Okta`, `Stale`, or `Error`. |
| **Last Update** | Full timestamp with timezone (`2026-12-27 19:02 UTC`, `tabular-nums`). |
| **Actions** | Keyboard-accessible buttons (never hover-only): `Edit mapping`, `Unmap`, or state-specific `Resolve` / `Inspect`. |

### 1.3 Editing mappings: staged draft, blast-radius preview & safeguards
- **No auto-save on live mappings:** Creating, editing, or unmapping a rule stays in a draft state with an unsaved-change bar (`[N]` pending changes, `Discard draft`, explicit `Review & save mapping`).
- **Pre-save blast-radius preview (modal or inline review panel):** Before applying any live mapping change, display:
  1. **Plain-language permission diff** (added and removed verbs; flags `High impact` / `Sensitive` grants and any dependency notes if a custom role prerequisite was auto-enabled or blocks disabling).
  2. **Exact affected principals** broken down separately: **active human members**, **service accounts / machine integrations**, and **pending invitations** (explicitly stating whether pending invites are affected).
  3. **Active temporary overrides interaction:** Count of mapped members currently holding a 12h temporary override (noting their reverted baseline role will change when the window expires).
  4. **Timing & reversibility:** States whether access changes immediately (or on next token refresh) and that remapping is reversible.
  5. **Specific CTA verb:** `Update mapping`, `Remove group mapping`, or `Map Okta group` (never generic `OK` or `Save`).
- **Non-escalation & SoD checks:**
  - Admins cannot map an Okta group to a role containing permissions they do not personally hold; unavailable roles render `aria-disabled="true"` with `aria-describedby` explaining `Unavailable — requires higher role`.
  - Check **Separation of Duties (SoD)** conflicts before save; if combining a mapped group role with another role violates an active policy, block inline, cite the rule name, and require suspending the conflicting role or obtaining documented exception approval with expiry.
- **Confirmation friction ladder:**
  - *Low* (mapping an empty/unmapped group to Viewer): inline confirmation naming group and role.
  - *Moderate* (remapping a populated non-admin group): blast-radius review modal + specific action verb.
  - *High* (mapping to `Workspace Admin` / `Org Owner`, unmapping a populated group, converting a group to local): full blast-radius modal + required reason field + **type-to-confirm** exact group or workspace name.
  - *Critical* (disabling SCIM provisioning/enforcement, transferring Org Ownership): step-up re-authentication and/or dual-admin approval (auth mechanism delegated to Auth UX).
- **Retiring a mapped role:** Deleting a Strataflow role used in an active SCIM mapping is blocked until the admin chooses a valid replacement role (defaulting to same-or-lower privilege, never higher) or explicitly unmaps the group.

### 1.4 Edge-case handling matrix

| Edge case | Detection & system state | UI presentation | Admin recovery actions & audit |
|---|---|---|---|
| **Push would strip or demote the last Org Owner** | Incoming SCIM `PATCH`/`DELETE` targets the final **active human (or designated break-glass) Org Owner**. *(Pending invites and suspended accounts do NOT count toward the minimum of 1.)* | **Quarantine/block only the last-owner removal** — never leave the org ownerless. Keep existing Org Owner intact. Display persistent high-priority alert banner across SCIM & Org Overview with timestamp (`UTC`), affected user, and Okta group. Row status: `Blocked — Last Owner`. *(Reconcile exact HTTP status returned to Okta with backend docs so Okta retry behavior is handled accurately.)* | Direct guided buttons in banner: `Promote another member to Org Owner`, `Transfer Org Ownership`, `Inspect blocked push`. Logs `Blocked last-owner removal` in Audit Log (`Actor: SCIM Sync — Okta`, `Outcome: Blocked`). |
| **Renamed Okta group** | Okta updates `displayName` while keeping stable SCIM group `id`. | **Zero access lost.** Auto-update display name in place; attach calm `Renamed` badge (`Renamed from "[Old Name]" on [YYYY-MM-DD HH:MM UTC]`). | One-click `Acknowledge` clears badge; preserves mapping and member access. Logs `Okta group renamed` (`Before` → `After` display names). |
| **Deleted Okta group** | Okta sends `DELETE` on group `id` (or removes the group mapping upstream). | **Do NOT silently strip access with zero notice.** Hold affected members' current roles in a quarantined warning state (`Group deleted in Okta`), displaying exact affected member count, scope, and timestamp. | Explicit `Resolve` drawer with 3 choices (all run blast-radius preview): **(1) Remap to another Okta group** (keeps SCIM ownership); **(2) Convert to local assignments** (tags each member `Local override` and warns SCIM will no longer auto-deprovision them; defaults to same or lower role); **(3) Remove synced role** (requires explicit confirmation / fallback role + type-to-confirm when broad). Logs `Okta group deleted` + subsequent admin resolution event. |
| **Unmapped incoming Okta group** | Okta pushes a new group `id` with no Strataflow role rule. | Placed in `Unmapped Okta Groups` tab with member count and `Not granted` badge (deny-by-default). Never auto-grants access. | `Assign role mapping` (runs staged preview + non-escalation check) or `Ignore group` (records explicit no-access decision). |
| **Stale provisioning** | No successful push received past threshold (**starting point:** `[24 hours]`). | Amber `Stale` badge in health strip & affected rows: `Stale — last successful push [YYYY-MM-DD HH:MM UTC]`. **Retain last-known-good roles**; never wipe access on silence. | Directs admin to inspect Okta provisioning job logs / trigger a push from Okta. Emergency manual suspension of a compromised user remains available as a high-friction Security Override (warns of potential state conflict when pushes resume). |
| **Failing provisioning** | Incoming SCIM calls failing (e.g., rejected/expired bearer token, schema mismatch, payload error, rate limit). | High-contrast `Failing` badge in health strip showing: last-known-good sync (`UTC`), last failure (`UTC`), sanitized error summary (e.g., `SCIM bearer token rejected` — **zero raw tokens, headers, or stack traces**), affected group/user count. Retain last-known-good state labeled `Stale — last synced [timestamp]`. | `Inspect error log` (pre-filtered SCIM failures), `Rotate SCIM token` (Org Owner + step-up auth, hidden from unauthorized roles), `Okta troubleshooting guide`. |

### 1.5 Hide vs disable vs read-only on this screen

| Persona / Control | Treatment | Rationale & Accessibility |
|---|---|---|
| Viewer / Analyst / External Guest navigating to SCIM | **Hide** nav entry; neutral redirect on direct URL | Prevents clutter and avoids exposing admin topology. |
| Workspace Admin (non-Org Owner) needing context on synced members | **Upfront read-only view** with `View only` banner; **hide** `Manage token` / `Disable SCIM` | Lets admins diagnose department mappings without inviting failed edits. |
| Org Owner viewing an Okta-synced user's baseline role picker | **`aria-disabled="true"`** (focusable, never native `disabled`) + lock icon + text | Preserves keyboard discovery; `aria-describedby` points to `"Synced from Okta group '[Group Name]'. Update membership in Okta to change this role."` Sibling links (e.g., `View in mapping table`, `Grant 12h temporary access`) sit **outside** the `aria-describedby` target element. |

---

## 2. Member Directory — Temporary Access & Pending Invitations

**Location:** `Settings → Access & Governance → Members`

### 2.1 Directory tabs & separation
Use one unified Member Directory with explicit segmented views so pending invitations and local/temporary records are never confused with active Okta-synced employees:
- **`All active ([N])`** — active Okta-synced members, local members, external guests, and members holding active temporary overrides. *(Excludes pending invites by default so invited users are never counted or mistaken as active members.)*
- **`Okta-managed ([N])`** — directory-owned baseline accounts.
- **`External guests & local ([N])`** — accounts unaffected by Okta SCIM (with optional `Review due` filter for guest recertification; **starting point:** `[90 days]`).
- **`Temporary access ([N])`** — sub-filters: `Active`, `Expiring soon (≤ 1h)`, `Recently expired` (**starting point:** `[7–30 days]`).
- **`Pending invites ([N])`** — sub-filters: `Pending`, `Expired`, `Revoked`.

*(If an admin searches across the directory and hits a pending invite, surface it under a distinct `Pending invitations` section divider with the `Pending invite` badge.)*

### 2.2 Status badge taxonomy (icon + text + contrast-safe color)

| Badge | Icon + Label | Notes |
|---|---|---|
| **Okta-synced** | Lock + `Okta-synced` | Paired with group provenance in detail panel |
| **External guest** | User-globe + `External guest · Local` | Explicitly signals SCIM will not overwrite or deprovision |
| **Local override** | Pin + `Local override` | Assigned outside Okta (e.g., converted from deleted group) |
| **Temporary access** | Clock + `Temporary · [Xh Ym] left` | Countdown + full expiry timestamp with timezone |
| **Expiring soon** | Alert-clock + `Expiring soon · [Xm] left` | Threshold **starting point:** `≤ 1h` remaining |
| **Pending invite** | Mail + `Pending invite` | Never counted in active seats or sole-owner checks |
| **Expired invite** | Mail-x + `Invite expired` | Inactive; token dead; requires explicit `Re-invite` |
| **Revoked invite** | X-circle + `Invite revoked` | Cancelled prior to acceptance; token invalidated |
| **Quarantined** | Shield-alert + `Held — Last Owner` | Blocked from SCIM removal pending transfer |
| **Suspended** | Ban + `Suspended` | Deactivated locally or via Okta SCIM push |

### 2.3 Temporary 12-hour incident admin access (JIT elevation)

#### Granting flow (modal / drawer)
- **Trigger:** `Grant temporary access` on member row/detail panel (visible only to authorized grantors; `aria-disabled="true"` with explanation if non-escalation blocks self-elevation or higher roles).
- **Required & optional fields:**
  - **Target member** (shows current baseline role + source badge).
  - **Elevated role & scope** (e.g., `Workspace Admin` on `[Workspace Name]`). Blocks granting permissions the grantor does not hold and blocks self-approval/self-elevation by default.
  - **Duration / expiry:** Bounded presets (**starting point:** `1h`, `4h`, **`12h (Incident)`** [highlighted default for incident workflow], `24h max cap`, or custom timestamp within cap). Displays computed absolute expiry: `[YYYY-MM-DD HH:MM UTC]` (with local equivalent secondary).
  - **Reason** *(required, plain language)* + **Incident / ticket reference** *(optional or tenant-required, e.g., `[INC-XXXX]`)*.
  - **Approver** *(required when self-approval is disallowed or policy mandates peer/Org Owner approval for incident admin elevation)*.
- **Pre-grant checks & preview:**
  - **SoD check:** Inline block if combining the baseline role and elevated role triggers a Separation of Duties conflict (names the policy and conflicting capabilities; exception path requires suspending the conflicting role or secondary approval + reason + expiry).
  - **Reversion preview:** Explicit line: `Grants [Elevated Role] on [Scope] until [YYYY-MM-DD HH:MM UTC]. Automatically reverts to [Baseline Role] ([Source]) with zero manual cleanup.`
  - **Confirm button verb:** `Grant 12h temporary access` (specific, never `Save` or `OK`).

#### Directory row & detail panel display
- **Row:** Shows **both** baseline and elevated role (`Analyst · Okta-synced` → `Workspace Admin · Temporary · 11h 42m left`), expiry column (`2026-12-28 00:30 UTC`, `tabular-nums`), and keyboard-accessible action trigger (`Manage`).
- **Slide-over detail panel:**
  - Effective-permission summary + quick `"Check permission"` lookup showing the provenance chain (`Allowed (Direct)` from 12h JIT override layered over `Allowed (Inherited)` from Okta group `[Group Name]`, noting any `Denied (Policy)` explicit deny still wins).
  - Metadata: Granted by, Approved by (if separate), Started (`UTC`), **Expires (`YYYY-MM-DD HH:MM:SS UTC` + remaining countdown; `aria-live="off"` on ticking timer, polite announcement only at `15 min` remaining and on expiry)**, Baseline role to revert to, Reason, Incident/ticket ID.
  - Actions (outside any `aria-describedby` wrapper):
    - **`Revoke now`** (one-click trigger → moderate confirmation dialog showing restored baseline role, immediate permission drop, optional revocation reason, button `Revoke temporary access`).
    - **`Extend`** (bounded — cannot exceed configured max continuous window `[24h]` without a fresh request/secondary approval; never silently converts to permanent access; requires fresh reason/ticket note; re-runs non-escalation & SoD checks; logs `Before` → `After` expiry timestamps).
    - Once expired, replace `Extend` with **`Request new temporary access`** (fresh grant + approval).

#### Automatic expiration & Okta interaction edge cases
- **Automatic reversion (zero cleanup):** Strictly enforced **server-side** at the exact expiry timestamp (client countdown is display-only). Access drops cleanly to the current baseline role (or `No access` if baseline was removed), triggers a calm in-session notice if active (redirecting cleanly out of admin-only routes, never a raw 403 crash), and writes an immutable `System` audit event.
- **Okta baseline change mid-window:** Routine group change updates the *underlying* baseline (`Reverts to: [New Role]`) while leaving the active 12h grant running. If Okta promotes the baseline to **equal or exceed** the temporary grant, auto-close/mark `Superseded by Okta role` so expiry never mistakenly downgrades the user.
- **Okta deactivation/suspension mid-window:** Deactivation immediately **wins** — terminate active sessions, force-revoke the active 12h elevation, and record both the SCIM deactivation and the forced JIT revocation in the Audit Log.

### 2.4 External guests & Pending Invitations

#### Inviting an external guest
- Check entered email against Okta-verified domains before sending: if it matches an Okta-managed domain or active synced user, show an inline guardrail recommending provisioning in Okta (allowing a `Local override` only if workspace policy explicitly permits it, flagged with a warning).
- Collect: Email, target role & scope (non-escalation enforced — cannot invite above grantor's own permissions), guest type (`External guest — Local`), optional **guest access expiry/review date** (**starting point:** `[90 days]`), and invite expiry notice (**starting point:** `[7 days]`).
- Clearly mark invited role as `Local` so admins know Okta SCIM will not revoke this guest automatically.

#### Pending Invitations table & actions

| Column | Content |
|---|---|
| **Invitee** | Email address + `External guest — Local` (or `Local member`) sub-label |
| **Invited Role & Scope** | Role name (`System`/`Custom`) + scope (`[Workspace Name]`) |
| **Invited By** | Admin name & email |
| **Sent** | `[YYYY-MM-DD HH:MM UTC]` (`tabular-nums`) |
| **Expires** | `[YYYY-MM-DD HH:MM UTC]` (`tabular-nums`) + remaining time (or `Expired [X] ago`) |
| **Status** | `Pending invite`, `Invite expired`, or `Invite revoked` (icon + text) |
| **Actions** | State-specific, keyboard-accessible (never hover-only) |

- **When `Pending invite`:**
  - `Resend`: Re-sends invite notification honoring non-escalation (explicitly states whether it keeps the existing token or rotates it and resets expiry).
  - `Revoke`: Immediately invalidates token; confirmation dialog names email + role (`Revoke invitation`).
- **When `Invite expired`:**
  - Visually muted and clearly marked `Invite expired` (icon + text); old invite link/token returns a neutral invalid-link message server-side.
  - **Never silently revive or auto-extend stale invitations.** Replace `Resend` with **`Re-invite`**, which generates a **brand-new token** and fresh expiry timestamp, links `Supersedes expired invite [Invite ID]` in the audit record, and re-runs **both** non-escalation and role-existence checks (if the originally invited role was retired, force picking a valid equal-or-lower replacement role before sending).
- **Sole-owner safeguard reminder:** Pending invitations for `Org Owner` **never** count as an active owner for last-owner checks.

---

## 3. Immutable Audit Log — SCIM Updates & Automatic Expirations

**Location:** `Settings → Access & Governance → Audit Log`

### 3.1 Immutability & framing
- Persistent header cue: shield/lock icon + **`Append-only log — records cannot be edited or deleted`** (+ neutral policy text `Retained per workspace policy`; prose spec placeholder: `[Retention Period]`).
- **Zero destructive controls:** Never render `Delete`, `Edit`, or `Clear log` buttons.

### 3.2 Layout: Split-view table + forensic detail inspector
- **Toolbar:** Search input, filter controls (`Actor`, `Action / Event Type`, `Source`, `Target / Role`, `Date range`), removable active-filter chips + `Reset filters`, and explicit **`Export CSV`** and **`Export JSON`** buttons (displaying `"Exports current filtered view ([N] events)"`).
- **Left/primary table:** Strictly newest-first sorted by exact timestamp down to the second (`YYYY-MM-DD HH:MM:SS UTC`, `tabular-nums`, local equivalent on secondary/hover only — never bare clock times). Selected row highlighted via left accent border + label/tint (never color alone), supporting keyboard arrow keys + Enter.
- **Right/split detail inspector** (keeps table scroll position and filters intact):
  - Metadata grid: Timestamp (`UTC`), Actor (typed — see below), Source badge (`Admin UI`, `SCIM`, `API`, or `System`), Target + workspace/scope, Affected count (humans + service accounts), Outcome (`Succeeded` / `Blocked` / `Failed` / `Quarantined`), Correlation / SCIM request ID or incident ticket ID, Reason / ticket note.
  - **Plain-language before-and-after diff:** Uses explicit **symbols + labels** (`+ Added`, `- Removed`, `Before` → `After`, `Retained`) alongside accessible tinting (never red/green color alone), leading with plain-language role/permission verbs and optional secondary machine scope keys.
  - **Optional raw payload:** Collapsible `Inspect raw JSON payload` disclosure (masked — never exposes raw bearer tokens, invite tokens, or secrets).
  - **Empty states:** Distinct copy for `"No events recorded yet"` vs `"No events match your current filters"` (with one-click `Reset filters`).

### 3.3 Actor attribution types
- **Human admin:** `[Admin Name] · [email]`
- **Directory sync:** `SCIM Sync — Okta` (`Source: SCIM`, includes Okta request/correlation ID)
- **Automated system:** `System — temporary access expired` or `System — invitation expired` (`Source: System`, links to originating grant/invite event ID)
- **API token / service account:** `[Masked Token Name / ID]` (`Source: API`)
- **Support impersonation / on-behalf-of:** Distinct dual-actor badge (`Impersonated`) showing **both** identities: `[Support Agent Name] (acting as [Admin Name])` + session/ticket ID.

### 3.4 Representative audit log entries (strictly newest-first, UTC)

| Timestamp (UTC) | Actor | Source | Action (plain language) | Target | Outcome |
|---|---|---|---|---|---|
| `2026-12-28 00:30:00 UTC` | `System — temporary access expired` | `System` | Automatically reverted 12h temporary access *(key: `jit_access.expired`)* | `[Analyst Name]` · `[Workspace Name]` | `Succeeded` |
| `2026-12-27 23:48:19 UTC` | `SCIM Sync — Okta` | `SCIM` | Blocked removal of last active Org Owner *(key: `scim.last_owner.blocked`)* | `[Owner Name]` · `[Customer Org Name]` | `Blocked` |
| `2026-12-27 21:14:07 UTC` | `SCIM Sync — Okta` | `SCIM` | Quarantined members of deleted Okta group *(key: `scim.group.deleted`)* | `[Group Name]` (`[N]` members) · `[Workspace Name]` | `Quarantined` |
| `2026-12-27 19:02:41 UTC` | `SCIM Sync — Okta` | `SCIM` | Updated Okta group membership *(key: `scim.group_member.removed`)* | `[Member Name]` · `[Group Name]` | `Succeeded` |
| `2026-12-27 12:30:00 UTC` | `[Admin Name] · [email]` | `Admin UI` | Granted 12h temporary Workspace Admin access *(key: `jit_access.granted`)* | `[Analyst Name]` · `[Workspace Name]` | `Succeeded` |

**Inspector before-and-after diff examples:**

*1. Automatic temporary-access expiration (`2026-12-28 00:30:00 UTC`):*
- **Originating event:** `jit_access.granted` (`2026-12-27 12:30:00 UTC`, Ticket `[INC-XXXX]`, Approved by `[Approver Name]`)
- **Diff:**
  - `Before` → `Workspace Admin` *(Temporary — expired `2026-12-28 00:30:00 UTC`)*
  - `After` → `Analyst` *(Inherited via Okta group `[Group Name]`)*
  - `- Removed:` Manage workspace members, Manage data connectors, Export workspace audit views *(plain-language verbs; optional scope keys tucked in secondary text)*
  - `Retained:` View dashboards, Run queries, Export own reports *(from baseline `Analyst` role)*

*2. Blocked last-owner SCIM removal (`2026-12-27 23:48:19 UTC`):*
- **SCIM correlation ID:** `[req-id]` · **Policy triggered:** `Org Owner minimum (≥ 1 active human/break-glass owner)`
- **Diff:**
  - `Attempted by Okta` → `- Removed:` `Org Owner` (`active: false` / group removal)
  - `Retained` → `Org Owner` *(Quarantined — org has 0 other active owners)*
  - **Next action link:** `Promote replacement Org Owner` / `Inspect member`

*3. Deleted Okta group quarantined (`2026-12-27 21:14:07 UTC`):*
- **Diff:**
  - `Before` → Group `[Group Name]` (`[scim-group-id]`) mapped to `[Role Name]` (`[N]` active members) — `Synced`
  - `After` → Group deleted in Okta; `[N]` member roles held as `Quarantined — awaiting admin resolution` *(no access silently stripped)*

---

## Cross-Cutting Enforcement & Accessibility Checklist

- **Server-side enforcement (mandatory):** UI locks, `aria-disabled` controls, hidden navigation items, countdown timers, and disabled invite links are UX guidance only. Strataflow's backend must independently enforce RBAC/explicit-deny precedence, non-escalation, SoD rules, sole-owner protection on SCIM writes, JIT expiry revocation, Okta deactivation precedence, single-use invite-token expiration, and append-only audit persistence on every API call.
- **No leaked secrets or private metadata:** Sanitize SCIM error banners and raw audit payloads (never expose bearer tokens, invite tokens, or stack traces); denial copy shown to unauthorized users must never reveal private admin names, emails, or confidential workspace existence.
- **Accessible disabled controls:** Never pair native `disabled` with hover-only tooltips for controls whose restriction users need to understand. Use `aria-disabled="true"` (preventing activation in script), keep the control keyboard-focusable, link `aria-describedby` to a concise plain-language reason, and place sibling actions (e.g., `Request access`, `View in mapping table`, `Promote Org Owner`) **outside** the `aria-describedby` target element.
- **No color-only meaning:** Every status badge, permission state, alert banner, selected audit row, and diff line pairs **icon/symbol + text label + WCAG AA contrast**.
