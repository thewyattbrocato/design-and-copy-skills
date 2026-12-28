# Strataflow UX Specification: SCIM 2.0 Role Mapping, Temporary Access & Invitations

## 0. Foundational Role & Precedence Model

Every screen in this specification depends on a single, explicit precedence rule so admins never have to guess why a user has a given level of access:

| Source | Managed By | Touched by Okta SCIM? | Examples |
| --- | --- | --- | --- |
| **Okta SCIM (Automated)** | Okta IT (inbound push) | Yes — authoritative for assigned users/groups | Department groups mapped to `Viewer`, `Editor`, `Workspace Admin`, `Org Owner` |
| **Local External Guest (Manual)** | Strataflow Workspace Admin | **No** — isolated unless email collides with a pushed SCIM user | External contractors, clients, advisors |
| **Temporary Override (Time-bound)** | Strataflow Workspace Admin / Org Owner | **Read-only baseline** — Okta cannot lower the active override early, *except* account deactivation (`active: false`) kills it immediately | 12-hour incident elevation to `Workspace Admin` |

**Effective-role formula**
- `effective_role = max(all mapped Okta SCIM roles, active temporary override role)` (highest-privilege wins; additive across multiple Okta groups).
- On temporary override expiry or early revocation, access reverts to the user's **live** SCIM-computed baseline—not a stale snapshot taken at grant time. If Okta promoted a user from `Viewer` to `Editor` mid-incident, expiry drops them to `Editor`.
- **Role floor invariant:** Org Owner count must remain `≥ 1` at all times. **Temporary overrides never satisfy the Org Owner floor**, and temporary elevation caps at `Workspace Admin` by default (no temporary Org Owner grants, no self-elevation).

---

## 1. SCIM Group-to-Role Mapping Screen

**Location:** `Settings → Identity & Access → Provisioning (SCIM 2.0)`
**Sub-tabs:** `Group Mappings` (default) · `Connection & Tokens` · `SCIM Request Log`
**Access:** Org Owners have full edit rights; Workspace Admins see read-only mappings scoped to their workspace (token controls hidden).

### 1.1 Layout Wireframe

```text
+------------------------------------------------------------------------------+
| Provisioning (SCIM 2.0)                  [Refresh view]  [Connection setup]  |
| Group Mappings (active)  |  Connection & Tokens  |  SCIM Request Log         |
+------------------------------------------------------------------------------+
| STATUS: ● Healthy — receiving pushes          Last request: 14m ago (UTC)    |
| Last membership change: 2h ago · Token: tok_8f3a… (active) · Org Owners: 2/1 |
+------------------------------------------------------------------------------+
| [!] ACTION REQUIRED (conditional — stacked by severity)                      |
|  1. Critical: Okta push blocked — removing maya@acme.com would leave 0       |
|     Org Owners (HTTP 409 · 11m ago).  [View details]  [Assign backup Owner]  |
|  2. Info: 2 newly pushed Okta groups are unmapped (no access granted).       |
+------------------------------------------------------------------------------+
| Sources: [Okta SCIM: Automated] · [Local Guests: Untouched] · [Temp: Auto]   |
| Rule: Highest role wins. Unmapped groups grant no access.                    |
+------------------------------------------------------------------------------+
| OKTA-MANAGED GROUP MAPPINGS (Push-only — membership edited in Okta)          |
| Filter: [Needs mapping (2)] [Active (4)] [Renamed/Deleted (1)] [All (7)]     |
|------------------------------------------------------------------------------|
| Okta Group (ID)       | Status          | Members | Strataflow Role  | Last  |
|------------------------------------------------------------------------------|
| Data-Platform         | Renamed in Okta |   24    | Editor (All WS)  | 1h ago|
|  grp_01J9… (was Eng)  |                 |         | [Edit mapping]   |       |
| FinOps-Admins         | Mapped          |    5    | WS Admin (Fin)   | 2h ago|
| Sec-OnCall            | Mapped          |    8    | Org Owner        | 11m ! |
| New-BI-Team           | Unmapped        |   11    | No access (▼)    | 14m   |
| Legacy-Analysts       | Deleted in Okta |    0    | Was: Viewer      | 3d ago|
|                       |                 |         | [Review/Archive] |       |
+------------------------------------------------------------------------------+
| MANAGED IN STRATAFLOW — NOT CONTROLLED BY OKTA (Read-only summary)           |
| +-----------------------------------+  +-----------------------------------+ |
| | Local-Only External Guests        |  | Active Temporary Overrides        | |
| | 14 active · 3 pending · 2 expired |  | 2 active (soonest: in 3h 42m)     | |
| | Never modified by SCIM pushes.    |  | Auto-revert to live Okta role.    | |
| | [Manage guests in Directory →]    |  | [View overrides in Directory →]   | |
| +-----------------------------------+  +-----------------------------------+ |
+------------------------------------------------------------------------------+
```

### 1.2 Screen Sections & Component Behavior

1. **Push-Only Status Header**
   - Displays **passive telemetry only**: `Connection State`, `Last Inbound Request` (any HTTP call, including Okta read/filter checks), `Last State Change` (mutating `POST`/`PUT`/`PATCH`/`DELETE`), active Bearer Token prefix (`tok_8f3a…`) + expiry, and `Active Org Owners: N (min 1)`.
   - Timestamps show relative time plus absolute UTC on hover.
   - `Refresh view` strictly re-queries Strataflow's database (tooltip: *"Checks for pushes Okta has already sent. Strataflow cannot pull updates from Okta."*).

2. **Okta-Managed Group Mappings Table**
   - Contains **only** groups pushed via `/scim/v2/Groups`. Local guests and temporary overrides never appear as rows in this table.
   - **Identity binding:** Rules bind strictly to Strataflow's immutable server-assigned `scim_group_id` (not `displayName` or optional `externalId`). Display names are shown prominently with truncated copyable `scim_group_id` underneath.
   - **Fail-closed default:** Newly pushed groups land in `Needs mapping` with role **`No access`**. They never grant a default seat or role until an Org Owner explicitly maps them.
   - **Pre-staging caveat:** If an admin wants to prepare a mapping before IT pushes a group, offer a secondary action (`Pre-map by exact name`) clearly tagged `Waiting for first Okta push`—matching exact `displayName` once on initial `POST /scim/v2/Groups`, then permanently locking to `scim_group_id`.
   - **Columns:**
     - `Okta Group` (`displayName`, `scim_group_id`, previous name subtitle if renamed)
     - `Status` badge (`Mapped`, `Unmapped`, `Renamed in Okta`, `Deleted in Okta`, `Blocked — Owner floor`)
     - `Pushed Members` (tabular integer; click deep-links to Member Directory filtered to that group)
     - `Strataflow Role & Scope` (inline role selector + workspace multi-select; saves via explicit bar or confirm dialog showing impact, e.g., *"24 users will change from Viewer → Editor"*)
     - `Last Push Event` (relative + event type, e.g., `PATCH · 2h ago`; click opens drawer with recent push history)
     - `Actions` (`View details`, `Remove mapping rule` — *copy explicitly states this removes only Strataflow's role mapping, not the group in Okta*)

3. **Separated Strataflow-Managed Summary Panels**
   - Placed below a clear divider titled **Managed in Strataflow — Not Controlled by Okta** so admins never assume external guests or 12-hour overrides are governed by Okta Push Groups.
   - **Local-Only External Guests** card: active/pending/expired counts, protection note, CTA deep-linking to Directory (`Source = Local Guest`).
   - **Active Temporary Overrides** card: active count, soonest expiry countdown, auto-revert note, CTA deep-linking to Directory (`Override = Active`).

### 1.3 Intentionally Excluded Controls (Push-Only SCIM 2.0 Fidelity)

Standard SCIM 2.0 makes Strataflow the **server** and Okta the **client**. Strataflow has no API credentials to read or trigger Okta. Do **not** build:
- `Sync now`, `Force sync`, `Pull from Okta`, or `Import groups` buttons
- Live Okta group autocomplete / `"Browse Okta groups"` pickers
- `"Next scheduled sync in 38m"` countdowns or fake sync progress spinners
- Controls to create, rename, or delete Okta groups from Strataflow
- Controls to add/remove users inside an Okta-pushed group (if attempted in Member Drawer, show locked field with tooltip: *"Managed by Okta group 'Data-Platform'. Changes made here would be overwritten by the next push."*)
- A `"Test connection"` button that claims to query Okta (Okta owns **Test API Credentials**; Strataflow provides `Copy SCIM Base URL`, `Generate/Rotate Token`, and `SCIM Request Log`).

### 1.4 Edge-Case Specifications

#### A. Push That Would Strip the Last Org Owner
- **Triggers:**
  - `PATCH` or `PUT /scim/v2/Groups/{id}` removing the final Org Owner from an Org Owner–mapped group
  - `DELETE /scim/v2/Groups/{id}` for the sole Org Owner–mapped group
  - `PATCH /scim/v2/Users/{id}` setting `active: false`, or `DELETE /scim/v2/Users/{id}`, on the final Org Owner
  - In-app attempt by an Org Owner to change/remove the mapping rule supplying the last Org Owner
- **Server & Protocol Handling (Atomic Reject — no silent divergence):**
  - Return **HTTP `409 Conflict`** with RFC 7644 error body:
    ```json
    {
      "schemas": ["urn:ietf:params:scim:api:messages:2.0:Error"],
      "status": "409",
      "scimType": "mutability",
      "detail": "Blocked: this update would leave 0 active Org Owners. Assign another active Org Owner in Strataflow or Okta before retrying."
    }
    ```
  - **Why atomic `409` instead of partial accept:** Partial acceptance leaves Okta believing the user was removed/deactivated while Strataflow keeps them active—creating silent compliance drift. Atomic rejection surfaces a failed task in Okta so IT knows to intervene.
  - **Note on multi-user `PUT`/`PATCH`:** Reject the offending group mutation atomically and log which member(s) triggered the floor check so IT isn't guessing.
  - **In-app rule edit:** Disable saving with inline error: *"Cannot remove or downgrade this mapping: it grants the only active Org Owner. Promote a backup Org Owner first (temporary overrides do not count)."*
- **UI & Recovery Flow:**
  - Critical persistent red banner on the Provisioning screen + `Blocked — Owner floor` badge on the affected mapping row + immediate email/webhook alert to existing Org Owners.
  - Banner actions: **View blocked event** (drawer showing HTTP `409`, timestamp, affected user, `request_id`) and **Assign backup Org Owner** (links to Directory filtered to active members).
  - Recovery instructions inside drawer: *(1) Grant Org Owner to a second member (local break-glass or Okta group), (2) In Okta, open **Provisioning → Tasks** and retry the failed task (or push again). Banner auto-clears once the retry succeeds or Org Owner count reaches ≥ 2.*

#### B. Renamed or Deleted (or Silently Unlinked) Okta Group
| Scenario | Okta Signal | System Behavior | UX Treatment |
| --- | --- | --- | --- |
| **Renamed in Okta** | `PATCH`/`PUT /Groups/{id}` with new `displayName` (same `scim_group_id`) | Mapping preserved via immutable `scim_group_id`. Member roles unchanged. Logs `scim.group.renamed`. | Updates title immediately; shows dismissible **`Renamed in Okta`** badge with subtitle `Previously "Eng-Analytics" · Renamed Dec 24`. |
| **Deleted in Okta** | `DELETE /Groups/{id}` (unless blocked by Org Owner floor → `409`) | **Fail-closed on the group's role** (removed immediately). **User accounts are NOT deleted/deactivated**—users keep roles from other mapped groups and active temp overrides. Mapping row is retained as an archived record rather than disappearing silently. | Row moves to `Renamed/Deleted` tab (also flagged via info banner) with badge **`Deleted in Okta`**, showing previous role, deleted timestamp, and count of users who dropped to `No access` vs retained another role. Actions: **Inspect affected users**, **Archive & clear rule**. |
| **Unlinked in Okta (silent stop)** | **None** — standard SCIM 2.0 emits no unlink event | Cannot be distinguished from a quiet period automatically. | Show muted age indicator when a group has `0` pushes for `> 90 days` with tooltip: *"If this group was unlinked in Okta Push Groups, Strataflow receives no notification. Verify status in Okta."* Provide manual `Detach stale mapping` (with confirm explaining that if Okta pushes that group ID again later, it arrives unmapped). |
| **Local Guest email collision** | `POST /Users` matches an existing `Local Guest` email | **Never duplicate or silently drop.** Recommend auto-linking when email matches a verified corporate domain: convert `source` to `Okta SCIM` (preserving workspace history and audit trail), log `scim.user.linked`, flag role delta. If domain is external/unverified, hold in a conflict banner for manual Org Owner resolution. | Subtle inline indicator on Member row (`Converted from Local Guest`) and info banner if role changed during link. |

#### C. Stale or Failing Provisioning
Separate **quiet periods (normal)** from **actual errors (actionable)** using five explicit connection states:

| State | Trigger Condition | Banner Tone | Existing User Access | Primary CTA |
| --- | --- | --- | --- | --- |
| **Not yet connected** | Token created; `0` inbound requests ever received | Neutral / Setup | N/A | Setup checklist (`Copy Base URL`, `Copy Token`, reminder to enable Okta Push Groups) |
| **Healthy — Active** | Valid inbound requests; `0` errors in last 24h | Subtle green | Live | `View request log` |
| **Idle — No recent pushes** | No mutating pushes in `> 14 days`; `0` auth/schema errors | Neutral info (**never red**) | Live | Tooltip & text: *"Normal if no Okta membership changed. Strataflow only updates when Okta pushes."* + link to Okta troubleshooting doc |
| **Degraded — Request errors** | Intermittent `4xx` / `429` / `5xx` in last 24h (e.g., malformed `PATCH` ops, attribute mismatch, rate limits) | Amber warning | Live (applied pushes stay applied) | `Inspect failed requests` (pre-filtered Request Log with error code + Okta fix hint) |
| **Failing — Provisioning blocked** | Consecutive `401`/`403` (invalid/revoked/expired token) or sustained `5xx` (≥ 3 failures or 15 min) | Red critical | **Fail-open for existing access** (never mass-revoke during an outage; active temp overrides still expire on schedule) | `Rotate token` / `View request log` + note: *"Okta changes are not reaching Strataflow right now. Existing access remains unchanged."* |

- **Zero-downtime token rotation:** Support **2 concurrent active Bearer Tokens** during rotation (e.g., generate `new` token, paste into Okta, confirm `200` requests arriving on new token prefix, then revoke `old` token—optional auto-expiry grace period of 24h).
- **SCIM Request Log (`SCIM Request Log` tab):** Read-only inbound HTTP log showing `Timestamp (UTC + local)`, `Method & Path`, `HTTP Status`, `Outcome` (`Applied`, `No-op`, `Blocked — Owner floor`, `Auth failed`), `Token Prefix`, `Request ID`, and expandable sanitized payload (secrets/PII tokens masked). Explain clearly: *"To retry failed updates, use Okta's provisioning tasks queue."*

---

## 2. Temporary Access & Pending Invitations in the Member Directory

**Location:** `Settings → Identity & Access → Members`

### 2.1 Directory Layout & Views

- **Filter tabs** (lean, task-focused):
  - `All active` (default — Okta members, active Local Guests, and active Temp Overrides; **hides expired invites** to prevent clutter, with a subtle footer link: `"5 expired invitations · View"`)
  - `Temporary access (N)` (sorted soonest-expiring first)
  - `Pending invites (N)` (sorted soonest-expiring first)
  - `Deactivated & expired (N)` (SCIM-deactivated users, expired invites, revoked invites)
- **Facet filters:** `Source` (`Okta SCIM`, `Local Guest`, `Local Internal`), `Effective role`, `Workspace`, `Group` (populated when deep-linked from Mapping screen).
- **Primary actions:** `Invite external guest` (primary) · `Grant temporary access` (secondary).

```text
+------------------------------------------------------------------------------+
| Members                          [Grant temporary access]  [+ Invite guest]  |
| All active (142) | Temporary access (2) | Pending invites (3) | Deactivated  |
| [Search name or email...]  Source: [All ▼]  Role: [All ▼]  Workspace: [All ▼]|
+------------------------------------------------------------------------------+
| Member            | Source     | Role              | Status          | Expires / Timing               | ··· |
|------------------------------------------------------------------------------|
| Jamie Lee         | Okta SCIM  | WS Admin (Prod)   | ⏱ Expiring soon | in 1h 18m · Dec 28, 01:54 CST  | [Extend] [Revoke] |
|  jamie@acme.com   |            | Base: Viewer      |                 | (UTC: 2026-12-28T07:54Z hover) |     |
|------------------------------------------------------------------------------|
| Priya Nair        | Okta SCIM  | WS Admin (All)    | ⏱ Temp Admin    | in 9h 42m · Dec 28, 10:18 CST  | ··· |
|  priya@acme.com   |            | Base: Editor      |                 |                                |     |
|------------------------------------------------------------------------------|
| Sam Rivera        | Local Guest| Viewer (Analytics)| ✉ Pending invite| in 18h · Dec 28, 18:36 CST     | [Resend] ··· |
|  sam@partner.co   |            | (invited)         |                 | Sent 2/5 · Last: 6d ago        |     |
|------------------------------------------------------------------------------|
| Devon Brooks      | Okta SCIM  | Org Owner         | ● Active        | —                              | ··· |
+------------------------------------------------------------------------------+
```

### 2.2 Status Badge Taxonomy (Orthogonal, WCAG-Accessible)

**Keep `Source` separate from `Status`** so badges never explode into combinations like `Okta-Temp-Expiring-Admin`. Every badge pairs **icon + text + color** (never color alone):

| Badge | Column | Tone / Icon | Trigger Condition | Meaning & Allowed Actions |
| --- | --- | --- | --- | --- |
| `Active` | Status | Subtle green dot | Permanent active account | Normal member; actions per role ceiling |
| `Temp Admin` | Status | Amber clock | Active override (`> 2h` remaining) | Elevated above base role (shown on line 2 of `Role`); actions: `Extend`, `Revoke early` |
| `Expiring soon` | Status | Orange alert-clock | Active override (`< 2h` remaining) | Needs extend-or-let-expire decision during active incident; surfaces inline `Extend` + `Revoke` |
| `Pending invite` | Status | Slate/blue envelope | Unaccepted invite (`≥ 24h` left) | Token live, **0 billable seats**; actions: `Resend`, `Edit role/scope`, `Revoke` |
| `Invite expiring` | Status | Amber envelope | Unaccepted invite (`< 24h` left) | Same as above; prioritizes `Resend` inline |
| `Expired invite` | Status | Muted gray dash-circle (not red) | Passed `expires_at` unaccepted | Token invalidated server-side, **0 billable seats**; actions: `Re-invite`, `Archive` |
| `Revoked` | Status | Muted gray slash | Cancelled invite before acceptance | Token invalidated; **not** used for members whose temp override ended (those return to `Active`!) |
| `Deactivated` | Status | Muted gray lock | SCIM `active: false` (or local off) | Sessions terminated, seat freed, audit history kept; Okta controls reactivation |
| `Blocked — Owner floor` | Status | High-contrast red shield | Last-Owner push rejected (`409`) | Rare alert badge matching Provisioning banner; click opens resolution drawer |

### 2.3 Expiry Timestamp & Enforcement Rules

- **Format:** Always display **relative countdown + exact local timestamp with timezone abbreviation**, using `tabular-nums` for vertical alignment (e.g., `in 1h 18m · Dec 28, 01:54 CST`).
- **UTC precision:** Hover tooltip and Member Detail Drawer always expose exact ISO-8601 UTC (`2026-12-28T07:54:00Z`) for incident timelines and SIEM correlation.
- **Live ticks:** Count down per minute when `> 5m` left, per second when `≤ 5m` left. At `0`, display `Expiring…` until server confirmation flips status back to `Active` (base role).
- **Hard server-side enforcement:** Every authorized request checks `now() < override.expires_at` (never rely solely on a delayed background job to cut off access). Background sweeper writes the immutable `temp_access.expired` event promptly and pushes UI refresh.

### 2.4 Temporary Access Flows (Grant, Renew, Early Revoke, Mid-Window Changes)

#### Grant Temporary Access (Modal / Drawer)
- **Eligibility:** Existing active members only (Okta or Local). **Cannot** grant temporary `Org Owner`, and admins cannot self-elevate (default policy).
- **Fields:**
  - `Member` (searchable picker; if already elevated, redirects straight to **Extend** rather than stacking overrides)
  - `Elevated role` (default `Workspace Admin`, capped at grantor's ceiling minus `Org Owner`)
  - `Workspace scope` (defaults to narrowest relevant workspace, not org-wide)
  - `Duration` (preset chips: `2h`, `4h`, `8h`, **`12h` [default]**, `24h` max; no `"Never"` option—permanent promotions belong in Okta)
  - `Incident reason & reference` (**required**, min 10 chars + optional ticket field e.g. `INC-4082` for postmortem hygiene)
  - `Notifications` (checked by default: email/Slack member + Org Owners)
- **Live summary preview:** *"Elevates Jamie Lee from Viewer (Okta) → Workspace Admin in Analytics Prod until Dec 28, 01:54 CST (2026-12-28T07:54:00Z). Automatically reverts to their live Okta role on expiry."*

#### Early Revocation
- Available from `Temporary access` tab, inline on `Expiring soon`, row `⋯`, and Member Detail Drawer.
- **Lightweight confirmation dialog** (prevents accidental mid-outage cutoff):
  - Shows user, workspace, current elevated role, and exact revert target (`live Okta role: Viewer`).
  - Optional short note (e.g., *"INC-4082 resolved"*).
  - Copy: *"Admin permissions end immediately. Active admin pages or API calls requiring Admin will fail on the next request. Jamie Lee remains signed in with Viewer access."*
- **No Undo button** after revocation—if needed again, issue a fresh grant so the immutable audit trail stays clean. Toast confirms: `"Temporary Admin revoked for Jamie Lee. Reverted to Viewer (Okta)."`

#### Renewal / Extension
- Available from `Extend` button on active or `Expiring soon` override rows.
- **Increment chips:** `+2h`, `+4h`, `+6h`, `+12h`, showing computed new expiry (local + UTC) anchored to current `expires_at`.
- **Anti-drift guardrail:** Enforce org-configured ceiling (recommended default: **max 24h cumulative** or **2 extensions per grant**). Once reached, `Extend` disables with helper text: *"Maximum extension reached (24h). To continue access, issue a new approved grant—or update the user's group in Okta for permanent access."*
- Requires short continuation note; links `extends_grant_id` in audit log.

#### Mid-Window Okta SCIM Interactions
- **Okta changes base role (`Viewer → Editor`) during the 12h window:** Override stays intact until `expires_at`, and the drawer's `Base role` updates live. On expiry, user reverts to **`Editor`** (not `Viewer`).
- **Okta promotes base role to match/exceed override (`Viewer → WS Admin`):** Override becomes redundant; UI notes `"Base role now matches elevated role"` and clears override early or on schedule with zero downgrade.
- **Okta deactivates user (`active: false`) during the 12h window:** **Kill-switch wins.** Account is immediately deactivated, sessions revoked, and the temporary override is forcibly terminated (`temp_access.terminated_by_deactivation`, linked to `scim.user.deactivated` correlation ID).

### 2.5 Pending & Expired Invitations Handling

- **Invite External Guest modal:** Email, workspace scope, role (defaults to `Viewer`), expiry window (**default 7 days**, configurable 24h–30d), optional note.
  - **Corporate-domain guard:** If email domain matches a verified Okta/SCIM domain, show inline warning (*"This domain is managed by Okta. Confirm this user should be invited locally rather than provisioned in Okta."*)—warn rather than hard-block if contractor subdomains exist.
- **Pending invite actions:**
  - `Resend invitation`: rotates invite token (invalidates prior email link), resets expiry timer, increments send counter (`2 of 5`), 60-second cooldown.
  - `Copy invite link`: hidden/disabled by default if enterprise org policy enforces email-verified acceptance; tooltip explains policy when disabled.
  - `Edit role / workspace`: updates pending record prior to acceptance.
  - `Revoke invitation`: invalidates token immediately; moves row to `Deactivated & expired` as `Revoked`.
- **Expired invite handling:**
  - **Recipient-facing expired link page:** Safe generic copy—*"This invitation expired on Dec 25, 2026. Contact your Strataflow workspace admin to request a new invitation."* (Never leaks workspace names, member counts, or admin emails.)
  - **Admin Directory:** Hidden from `All active` by default; visible in `Deactivated & expired` (and surfaced via subtle footer link).
  - **Actions:** **`Re-invite`** (primary—opens pre-filled Invite modal, mints a **brand-new token** and fresh expiry, records `replaces_invite_id` rather than resurrecting the expired token) and **`Archive`** (removes from working queue; audit log retains record permanently). Bulk `Archive selected expired` supported.
  - **Lifecycle hygiene:** Auto-archive expired invites out of the directory queue after 30 days (read-only audit log unaffected). Pending and expired invites consume **0 billable seats**.

### 2.6 Member Detail Drawer (Single Source of Truth)
Clicking any row opens a right-side drawer with three concise sections:
1. **Effective Access Summary:** Current effective role, source lock indicator (if Okta-managed), and plain-English breakdown (*"WS Admin via active 12h override · Base: Editor via Okta group `Data-Platform` + `All-Hands`"*).
2. **Active Override / Invite Panel:** Exact local + UTC timestamps, ticket/reason, grantor, extension count, contextual buttons (`Extend`, `Revoke early`, `Resend`, `Re-invite`).
3. **Member Activity Snippet:** Last 5 immutable audit events for this user + `View full history in Audit Log →` (pre-filtered).

---

## 3. Immutable Audit Log

**Location:** `Settings → Security & Compliance → Audit Log`

### 3.1 Trust & Noise-Control Guarantees
- **Strictly append-only:** Zero edit, delete, or override controls for any role (including Org Owners). Header displays: `Append-only · Tamper-evident · Retention: <org policy, e.g., 7 years>` plus `Export CSV / JSON` and SIEM streaming link.
- **Noise separation:** Routine SCIM polling/keepalive checks (`GET /scim/v2/Users?filter=...`, unchanged no-op `PUT`s) stay in the **SCIM Request Log**—only *state changes, blocked mutations, and auth failures* enter the Audit Log so security reviewers get high-signal history.
- **Actor attribution taxonomy (never blur humans, IdP, and system):**
  - **Human Admin:** e.g., `Ava Chen (Org Owner)` — manual mappings, invites, temp grants, extensions, early revocations.
  - **External IdP (`Okta · SCIM 2.0`):** Displays token prefix (`tok_8f3a…`), source IP, and `request_id`. **Crucial standard SCIM 2.0 caveat:** standard SCIM payloads do *not* identify which Okta admin made the change in Okta. Surface a subtle tooltip/note: *"Okta SCIM requests do not include the upstream Okta operator. Correlate the timestamp and Request ID with your Okta System Log."*
  - **Automated Policy Engine (`Strataflow System · Automated`):** Used strictly for **automatic temporary-access expirations**, **automatic invite expirations**, and **forced override terminations on SCIM deactivation**. Never misattribute an automatic expiry to the admin who granted it—instead link `granted_by` and `grant_event_id` in event metadata.

### 3.2 Required Event Taxonomy

| Event Type | Actor | Key Diff / Metadata Fields | Outcome Values |
| --- | --- | --- | --- |
| `scim.user.created` / `reactivated` / `deactivated` | `Okta (SCIM 2.0)` | `scim_user_id`, `active: true↔false`, `token_prefix`, `request_id`, `sessions_revoked` | `Succeeded` · `Blocked` |
| `scim.user.linked` | `Okta (SCIM 2.0)` | `previous_source: local_guest`, `new_source: scim`, `role_delta` | `Succeeded` |
| `scim.group.created` | `Okta (SCIM 2.0)` | `scim_group_id`, `display_name`, `assigned_role: none` | `Succeeded` |
| `scim.group.renamed` | `Okta (SCIM 2.0)` | `old_display_name → new_display_name`, `mapping_preserved: true` | `Succeeded` |
| `scim.group.deleted` | `Okta (SCIM 2.0)` | `scim_group_id`, `previous_role`, `users_dropped_count`, `users_retained_via_other_group` | `Succeeded` · `Blocked` |
| `scim.group.membership_updated` | `Okta (SCIM 2.0)` | Added/removed members + **computed effective role delta per user** (`Viewer → Editor`) | `Succeeded` |
| `scim.mapping.updated` | Human Admin | `scim_group_id`, `old_role → new_role`, `affected_users_count` | `Succeeded` · `Blocked` |
| `scim.mutation.blocked` | `Okta (SCIM 2.0)` or Human | `http_status: 409`, `rule: min_org_owners`, `attempted_target`, `request_id` | `Blocked` |
| `temp_access.granted` | Human Admin | `grant_id`, `elevated_role`, `scope`, `base_role_at_grant`, `expires_at`, `reason`, `ticket_id` | `Succeeded` |
| `temp_access.extended` | Human Admin | `grant_id`, `extends_grant_id`, `old_expires_at → new_expires_at`, `extension_num`, `reason` | `Succeeded` |
| `temp_access.revoked_early` | Human Admin | `grant_id`, `reverted_to_role` (live), `remaining_cut`, `reason` | `Succeeded` |
| `temp_access.expired` | `Strataflow System (Automated)` | `grant_id`, `granted_by`, `scheduled_expires_at`, `enforced_at`, `reverted_to_role` (note if shifted mid-window) | `Succeeded` |
| `temp_access.terminated_by_deactivation` | `Strataflow System (Automated)` | `grant_id`, `linked_event: scim.user.deactivated`, `correlation_id` | `Succeeded` |
| `invite.created` / `resent` / `accepted` / `revoked` / `expired` | Human Admin / Invitee / `Strataflow System` | `invite_id`, `replaces_invite_id` (on re-invite), `role`, `scope`, `expires_at` (`expired` = System actor) | `Succeeded` |

### 3.3 Sample Rendered Audit Rows & Expandable Detail

| Timestamp (UTC) | Event | Actor | Target | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| `2026-12-28T07:54:00Z` | `temp_access.expired` | Strataflow System (Automated) | `jamie@acme.com` | Temp WS Admin expired → reverted to **Editor** *(promoted from Viewer by Okta mid-window)* | Succeeded |
| `2026-12-28T01:12:04Z` | `scim.group.membership_updated` | Okta (SCIM 2.0) · `tok_8f3a` | `Data-Platform` | Added `jamie@acme.com` (`Viewer → Editor`) | Succeeded |
| `2026-12-27T19:54:00Z` | `temp_access.granted` | Ava Chen (WS Admin) | `jamie@acme.com` | Granted 12h WS Admin (Prod) · Ref: `INC-4082` | Succeeded |
| `2026-12-27T19:31:18Z` | `scim.mutation.blocked` | Okta (SCIM 2.0) · `tok_8f3a` | `devon@acme.com` | HTTP `409`: removing last Org Owner blocked | Blocked |
| `2026-12-24T16:08:52Z` | `scim.group.renamed` | Okta (SCIM 2.0) · `tok_8f3a` | `grp_01J9…` | `Eng-Analytics` → `Data-Platform` (mapping kept) | Succeeded |
| `2026-12-25T14:00:00Z` | `invite.expired` | Strataflow System (Automated) | `alex@vendor.co` | 7-day Guest invite expired; token invalidated | Succeeded |

**Expanded row pattern (human summary first, machine truth below):**
```text
▾ 2026-12-28T07:54:00Z · temp_access.expired · jamie@acme.com · Succeeded
  Summary: 12h temporary Workspace Admin access expired automatically.
           Effective role reverted to Editor (live Okta baseline; was Viewer when granted).
  Chain:   [granted 19:54 UTC by Ava Chen] ──► [expired 07:54 UTC (enforced in 0.4s)]
  Diff:    role: "ws_admin (temporary)" → "editor (okta: Data-Platform)"
           scheduled_expires_at: "2026-12-28T07:54:00Z" | enforced_at: "2026-12-28T07:54:00.412Z"
  Context: grant_id: "tmp_01JG4…" · ticket_id: "INC-4082" · request_id: "sys_exp_9c12" [Copy]
```

**Cross-linking & filters:**
- Filters: `Date range`, `Actor type` (`Human`, `Okta SCIM`, `System Automated`), `Event category` (`SCIM`, `Temporary Access`, `Invitations`, `Mappings`), `Outcome` (`Succeeded`, `Blocked`, `Failed`), `User / Group / Ticket ID`.
- Clicking a `grant_id` highlights the complete override lifecycle (`granted → extended → expired` or `revoked_early`); clicking a `scim_group_id` opens that row on the Group Mappings screen; clicking a user opens their Member Detail Drawer.

---

## 4. Open Policy Decisions to Confirm Before Build

1. **Temporary-access ceiling & approval:** Should Workspace Admins be able to grant `Workspace Admin` unilaterally to peers (no self-elevation), or require Org Owner approval / cap extension at 24h cumulative?
2. **Corporate-domain guest invites:** Warn-only or hard-block when a Workspace Admin tries to invite an email matching an Okta-verified domain locally?
3. **Email-collision handling:** Auto-link local guest emails matching a verified corporate domain to incoming SCIM users, or always hold in a manual conflict queue?
4. **Local break-glass Org Owner:** Confirm whether onboarding recommends at least 1 local non-SCIM Org Owner alongside Okta-managed Owners so an IdP outage or accidental group delete cannot stall recovery.
5. **Token rotation overlap & audit retention:** Set default overlap grace period for dual SCIM bearer tokens (recommended: 24h) and verify customer audit retention / SIEM webhook format requirements.
