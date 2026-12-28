# Strataflow UX Specification: SCIM Group-to-Role Mapping, Temporary Access & Invitations

## 0. Shared Access Model & Invariants

Both screens operate on one deterministic authorization model so admins never wonder *why* someone has access or *what* an Okta push will overwrite.

### Role Hierarchy (Highest-Privilege Wins)
`Org Owner` (permanent only) → `Workspace Admin` → `Editor` → `Viewer` → `Guest` (external, scoped resources only)

### Three Strictly Decoupled Access Layers
| Layer | Source of Truth | Editable in Strataflow? | Overwritten by Okta SCIM? | Counts toward Last-Owner Guard? |
| :--- | :--- | :--- | :--- | :--- |
| **1. Okta-Managed Base Role** | Okta SCIM 2.0 `/Users` & `/Groups` pushes | Membership: **No**. Group-to-role mapping: **Yes**. | **Yes** (authoritative) | **Yes** (only if `active: true` & permanent) |
| **2. Local-Only Accounts & Guests** | Strataflow local invites (external guests or break-glass owner) | **Yes** (role, invite, suspend, remove) | **No**, unless Okta later pushes the exact email (triggers reconciliation; see §2.5) | Only permanent active break-glass `Org Owner` |
| **3. Temporary Access Override** | Strataflow incident elevation (default 12h; capped below `Org Owner`) | **Yes** (extend, revoke early) | **Base role updates underneath**; `active: false` kills the override immediately | **No** (never satisfies invariant) |

**Effective Role Formula:**
- If user is `Deactivated` (via Okta `active: false` or local suspend) → **No access** (overrides everything, terminates active temp grants and sessions).
- Otherwise → `max(Okta-mapped base role or local role, active temporary override)`.

---

## 1. Screen 1: SCIM Group-to-Role Mapping

**Location:** `Settings → Identity & Access → SCIM Provisioning → Group Mapping`  
**Audience:** Org Owners, Workspace Admins (read-only view for non-owner Workspace Admins on token rotation and `Org Owner` mapping changes).

### 1.1 Layout & Wireframe

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Settings / Identity & Access / SCIM Provisioning & Group Mapping             │
│                                                                              │
│ ┌─ Provisioning Health Strip (Passive Push Status) ────────────────────────┐ │
│ │ ● Healthy (Active)   Last Okta push received: 17m ago (Dec 27, 18:18 CST)│ │
│ │ SCIM 2.0 · 6 pushed groups · 1 warning · Token expires in 42 days        │ │
│ │ [View inbound event log]  [Connection & tokens]  [Copy IT handoff note]  │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│ ┌─ ⚠ Action Required (only visible when alerts exist) ─────────────────────┐ │
│ │ 1. Blocked push (14m ago): Okta tried to remove the last active Org Owner│ │
│ │    (Maya Patel) via group "IT-Platform-Owners". Change rejected (HTTP 409)│ │
│ │    [Inspect blocked request]  [Copy IT handoff note]  [Manage Org Owners]│ │
│ │ 2. Deleted in Okta (2d ago): "Corp-BI-Legacy" (grp_01H9...) was deleted. │ │
│ │    14 users lost derived access; 12 retained via other groups.           │ │
│ │    [Review affected users]  [Dismiss orphaned mapping]                   │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│ SECTION A · Okta-Managed Role Mappings (Push-Only)            [Refresh view] │
│ Subcopy: Groups appear here only after IT pushes them from Okta.             │
│          Multiple mapped groups resolve to the highest-privilege role.       │
│                                                                              │
│ [Search group name or SCIM ID...]  [Filter: All | Needs attention | Unmapped]│
│ ┌──────────────────────┬──────────┬───────────────┬────────────┬───────────┐ │
│ │ Okta Group & SCIM ID │ Members  │ Mapped Role   │ Last Push  │ Status    │ │
│ ├──────────────────────┼──────────┼───────────────┼────────────┼───────────┤ │
│ │ IT-Platform-Owners   │ 2 active │ [Org Owner ▾] │ 14m ago    │ ⚠ Guard   │ │
│ │ grp_01H8...9A2F      │          │  🔒 Protected │            │   triggered│ │
│ │ Analytics-Editors    │ 48 active│ [Editor    ▾] │ 17m ago    │ ● Mapped  │ │
│ │ grp_01H8...3C1B      │ ↳ Renamed from "BI-Core" on Dec 21                │ │
│ │ Exec-Leadership      │ 11 active│ [Viewer    ▾] │ 9d ago     │ ● Idle    │ │
│ │ grp_01H8...7E0D      │          │               │            │           │ │
│ │ Dept-TempContractors │ 6 active │ [Unmapped  ▾] │ 3h ago     │ ○ No role │ │
│ │ grp_01H8...4F88      │          │ (no access)   │            │           │ │
│ │ Corp-BI-Legacy       │ 0 active │ — (Disabled)  │ 2d ago     │ ⊘ Deleted │ │
│ │ grp_01H9...11D4      │          │               │            │   in Okta │ │
│ └──────────────────────┴──────────┴───────────────┴────────────┴───────────┘ │
│  Role changes save immediately after impact preview (or draft→Save batch).   │
│  [Re-evaluate local mappings]  (Applies rules to cached Okta membership;     │
│                                 does not contact Okta.)                      │
│                                                                              │
│ ──────────────────────────────────────────────────────────────────────────── │
│ SEPARATE NON-SCIM SECTIONS (Explicitly read-only summaries, distinct bg tint)│
│                                                                              │
│ SECTION B · Local-Only Guests & Break-Glass (Not managed by Okta)            │
│ │ 9 active external guests · 3 pending invites · 1 local break-glass Owner │ │
│ │ Okta pushes never modify or remove these accounts.                       │ │
│ │                                    [Manage in Member Directory →]        │ │
│                                                                              │
│ SECTION C · Active Temporary Access Overrides (Layered above Okta roles)     │
│ │ 2 active 12h Admin overrides (next expiry in 3h 41m · Dec 27, 22:16 CST) │ │
│ │ Overrides expire automatically and revert to the user's current Okta role│ │
│ │                                    [View temporary access →]             │ │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Separation of Okta-Managed vs. Local & Temporary Access
- **Visual boundary:** Section A sits on the primary white canvas with an Okta/IdP lock marker (`Managed by Okta SCIM 2.0`). Sections B and C sit below a horizontal divider inside muted neutral summary cards with explicit non-SCIM labels (`Not managed by Okta` / `Layered override — does not modify Okta`).
- **No mixed rows:** Local guest groups, pending invite counts, or temporary incident Admins **never** appear as rows inside the SCIM Group-to-Role table.
- **No misleading member count inflation:** The `Members` column in Section A shows only **active Okta-pushed users** currently in that group (hover tooltip breaks down *e.g., "48 active · 2 deactivated excluded · 1 currently elevated to Temp Admin"*).

### 1.3 Push-Based SCIM 2.0 Truthfulness Matrix
Standard SCIM 2.0 is **unidirectional push** (Okta is the client; Strataflow is the server exposing `/scim/v2/Users` and `/scim/v2/Groups`). The UI must never imply Strataflow can call Okta.

| Forbidden (Misleading Pull-Only Controls) | Accurate Replacement (Push-Only) |
| :--- | :--- |
| `"Sync now"` / `"Pull from Okta"` | **Remove.** Replace with `"Refresh view"` (explicitly refreshes Strataflow's local DB table) and `"Last Okta push received: <relative> (<exact>)"`. |
| `"Import groups from Okta"` / `"Add Okta group"` search picker | **Remove.** Empty/helper state: *"Waiting for Okta to push groups. In Okta Admin Console, go to Applications → Strataflow → Push Groups."* |
| `"Last synced"` (implies bidirectional freshness) | **`"Last SCIM event received"`** (on the health strip) and **`"Last push for this group"`** (per row). |
| Editable member list inside an Okta group drawer | **Read-only member list** with lock icon and helper copy: *"Membership is controlled in Okta. To add or remove people, update `<group>` in Okta."* |
| `"Test connection to Okta"` button | **Remove.** Replace with copyable **SCIM Base URL**, **Bearer Token** generator/rotator, and status indicator of the last inbound `GET`/`POST`/`PATCH`/`PUT`/`DELETE` request (including Okta's own `Test Connector Configuration` ping). |
| Live spinner implying background polling of Okta | **Remove.** Static status badge + explicit timestamp; optional auto-refresh badge for *Strataflow's own* event stream only (`"Auto-refreshing view"`). |

*Allowed local-only control:* **`Re-evaluate local mappings`** (secondary/overflow action). Re-runs Strataflow's role computation against **already-stored** SCIM memberships (useful after recovering from a partial failure or policy toggle). Tooltip explicitly states: *"Does not contact Okta or fetch new group changes."*

### 1.4 Mapping Edits & Conflict Resolution
- **Immutable binding:** Every mapping rule keys on the **SCIM Group `id`** (opaque server ID returned on `POST /scim/v2/Groups`), never on `displayName`.
- **Save behavior:** Changing a row's `Mapped Role` dropdown opens a compact **Impact Preview Modal** before applying (never silent auto-save for RBAC changes):
  - Displays: `34 users gain Editor` · `9 users unchanged (already Editor or higher via another group)` · `5 users demoted from Editor → Viewer` · `1 user has active Temp Admin (fallback updates to Viewer)`.
  - Offers **Cancel** or **Apply mapping change** (immediately persists, invalidates affected privilege scopes, writes `mapping.updated` to the audit log).
- **Unmapped groups:** Newly pushed Okta groups default to **`Unmapped (No role assigned)`** — **fail-closed**, never silently granting `Viewer` or `Editor`. Banner badge gently surfaces unmapped groups with active members so IT/admins assign intent explicitly.

### 1.5 Edge Case Playbook

| Edge Case | Backend / SCIM 2.0 Contract | Screen 1 UX Behavior & Copy | Recovery Path |
| :--- | :--- | :--- | :--- |
| **1a. Okta push would strip the last Org Owner** (`PATCH /Users/{id}` `active: false`, `PATCH /Groups/{id}` removing last owner, `PUT /Groups/{id}` omitting last owner, or `DELETE /Groups/{id}`) | **Atomic reject** with HTTP **`409 Conflict`** (SCIM error payload, `scimType: "mutability"`, `detail: "Operation blocked: would leave organization with zero active permanent Org Owners."`). **State unchanged** (zero drift between Strataflow and Okta's failed-task queue). Check invariant using *only* permanent `active: true` Org Owners (from any group or local break-glass); **exclude** temporary overrides, pending invites, and deactivated users. | • Persistent red **Action Required** banner at top of Screen 1.<br>• Affected group row shows `⚠ Guard triggered` badge.<br>• **Copy:** *"Okta tried to remove or deactivate Maya Patel, the last active Org Owner. Request blocked (HTTP 409) so your organization isn't locked out. Maya's access is unchanged."*<br>• Logs `scim.guard.last_owner_blocked` (Outcome: `Blocked`) to the audit log. | Admin promotes a second permanent Org Owner (via another mapped group in Okta, or a temporary break-glass local Org Owner), **then** IT retries the failed task in Okta Admin Console (or pushes the next update).<br>*Caveat shown on drawer:* Rejecting a bulk `PUT /Groups/{id}` holds that entire group update until resolved; drawer lists any other pending membership deltas Okta included. |
| **1b. Strataflow admin edits/removes the mapping of the last Org Owner group** | Server-side validation rejects (`409`); no state change. | Dropdown / delete action shows inline block before confirm: *"Can't change this role: `IT-Platform-Owners` provides the only permanent Org Owner. Assign another Org Owner first."* Confirm button disabled. | Link: `Manage Org Owners →` (opens Member Directory filtered to `Org Owner`). |
| **1c. Okta group renamed (same immutable SCIM `id`)** | Okta sends `PATCH` or `PUT /Groups/{id}` updating `displayName`. Strataflow updates display name while keeping the mapping bound to `id`. | • **No access interruption.** Mapping and active members remain intact.<br>• Sub-line under group name for **30 days**: `↳ Renamed from "BI-Core" on Dec 21`.<br>• Logs `scim.group.renamed` with old & new `displayName` + immutable `id`. | No action required; informational only. Tooltip notes: *"Mapping stayed linked automatically by SCIM ID."* |
| **1d. Okta group renamed via unlink + re-create (new SCIM `id`)** | Arrives as `POST /Groups` with a **new `id`** (+ optional `DELETE /Groups/{oldId}`). Strataflow **never auto-matches by similar name** (prevents silent privilege hijacking). | • New group enters as **`Unmapped (No role assigned)`** with info chip `New SCIM group`.<br>• If an old group was deleted within 48h, show non-prescriptive hint banner: *"A new unmapped group `Analytics-Core-V2` arrived shortly after `BI-Core` was deleted. Verify before copying its mapping."* | Admin explicitly inspects members and chooses role (or clicks **"Copy mapping from deleted group..."** with full Impact Preview confirmation). |
| **1e. Okta group deleted (`DELETE /Groups/{id}`)** | **Security-first default:** Immediately remove the SCIM-derived role for affected members (recomputing each user's role from any *other* mapped groups; if none remain, drop to org default `No workspace access` — **never** delete user audit history or break Org Owner guard!). Retain the mapping row as a tombstone until dismissed. | • Row moves to **Attention Required** or stays pinned with muted style & **`⊘ Deleted in Okta`** badge; role selector disabled.<br>• Subtext: *"Deleted via Okta on Dec 25. 14 users affected (12 kept access via other groups; 2 dropped to No access)."*<br>• If deleting would strip the last Org Owner, **1a** takes precedence (request rejected with `409`). | **`Review affected users`** (opens filtered Member Directory snapshot) and **`Dismiss orphaned mapping`** (archives rule from Screen 1 while preserving audit trail). |
| **1f. Okta group unlinked with "Leave in target app" (no `DELETE` sent)** | Okta sends **nothing**; SCIM server cannot distinguish an unlinked group from an unchanged group. | Do **not** fabricate a "Deleted" alert. Show the group's exact **`Last push`** timestamp (e.g., `92d ago`) with helper tooltip: *"Okta does not notify Strataflow when a group is unlinked without deleting it. If membership looks out of date, check Push Groups in Okta."* | Optional **`Copy IT handoff note`** containing exact group name + SCIM `id` so IT can verify Push Groups linkage in Okta. |
| **1g. Stale or failing provisioning** | Track inbound request telemetry (`timestamp`, `endpoint`, `status`, `error_code`, token expiry). **Never** alert merely because a quiet org has zero headcount changes! | **5 distinct health states:**<br>1. **Healthy (Active)** — green dot; successful requests within 14d, 0 unresolved errors.<br>2. **Healthy (Idle / No recent changes)** — slate dot; >14d since last push, valid token, 0 errors. Copy: *"Okta only pushes when membership changes. Silence is normal if no updates occurred."*<br>3. **Degraded (Partial errors)** — amber dot; ≥1 `4xx`/`5xx` in last 24h while other pushes succeed (e.g., blocked owner guard, `429`).<br>4. **Failing (Auth / Outage)** — red dot; repeated `401 Unauthorized` (expired/revoked token) or `5xx`, or token expired.<br>5. **Token expiring soon** — amber warning banner at 14d / 7d / 24h before bearer token expiry.<br><br>**Security warning on Degraded/Failing:** *"Existing member access stays active, **but Okta offboardings aren't reaching Strataflow.** Manually suspend departing users in the Member Directory until IT resolves the error."* | • **`View inbound event log`** (exact timestamp, HTTP status, endpoint, sanitized error, remediation hint).<br>• **Dual-token rotation** (mint secondary bearer token with overlap window so IT rotates in Okta with zero downtime; revoke old token after first `200` on new token).<br>• **`Copy IT handoff note`** (formatted plain-text block: tenant URL, token expiry/error code, failed request ID, SCIM group ID, Okta remediation path). |

---

## 2. Screen 2: Member Directory — Temporary Access & Pending Invitations

**Location:** `Settings → Identity & Access → Members`  
**Core design principle:** During an incident or access review, admins answer *"Who has elevated access right now?"* and *"Which invites are pending or expired?"* in **one directory**, with **Base Role / Source** visually separated from **Effective Role / Temporary Override**.

### 2.1 Layout & Wireframe

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Members                                [+ Grant temp access] [+ Invite guest]│
│                                                                              │
│ Tabs:  All active (71)  │  Temporary access (2)  │  Pending invites (5)  │   │
│        Deactivated (14)                                                      │
│                                                                              │
│ [Search name, email, group, INC-ID...]                                       │
│ Filter chips: [Source: All ▾] [Role: All ▾] [Status: All ▾] [Expiring soon] │
│                                                                              │
│ ── TAB: Temporary access (2 active) ──────────────────────────────────────── │
│ ┌──────────────────┬─────────────────┬─────────────────┬───────────────────┐ │
│ │ Member           │ Okta / Base Role│ Active Override │ Expires           │ │
│ ├──────────────────┼─────────────────┼─────────────────┼───────────────────┤ │
│ │ Jordan Lee       │ Editor          │ ⏱ Temp Admin    │ in 3h 41m         │ │
│ │ j.lee@acme.com   │ 🔒 Okta SCIM    │ INC-4821 · DB   │ Dec 27, 22:16 CST │ │
│ │                  │ (Analytics-Ed.) │ outage triage   │ (Dec 28, 04:16 UTC│ │
│ │                  │                 │                 │ [Extend] [Revoke] │ │
│ ├──────────────────┼─────────────────┼─────────────────┼───────────────────┤ │
│ │ Sam Rivera       │ Viewer          │ ⏱ Temp Admin    │ in 47m  (⚠ <1h)   │ │
│ │ s.rivera@acme.com│ 🔒 Okta SCIM    │ INC-4829 · Cost │ Dec 27, 19:22 CST │ │
│ │                  │ (Finance-View)  │ dashboard check │ (Dec 28, 01:22 UTC│ │
│ │                  │                 │                 │ [Extend] [Revoke] │ │
│ └──────────────────┴─────────────────┴─────────────────┴───────────────────┘ │
│                                                                              │
│ ── TAB: Pending invites (3 pending · 2 expired) ──── [Clear expired (2)] ─── │
│ ┌──────────────────┬─────────────────┬─────────────────┬───────────────────┐ │
│ │ Invitee          │ Target Role     │ Invite Status   │ Expiry / Actions  │ │
│ ├──────────────────┼─────────────────┼─────────────────┼───────────────────┤ │
│ │ Priya Nair       │ Guest           │ ○ Pending       │ in 5d 18h         │ │
│ │ p.nair@audit.co  │ Local guest     │ Sent Dec 26 by  │ Jan 2, 12:35 CST  │ │
│ │                  │ 2 boards scoped │ M. Patel        │ [Resend] [Revoke] │ │
│ ├──────────────────┼─────────────────┼─────────────────┼───────────────────┤ │
│ │ Dana Kim         │ Guest           │ ⚠ Expiring soon │ in 14h 10m        │ │
│ │ dana@vendor.io   │ Local guest     │ Sent Dec 21 by  │ Dec 28, 08:45 CST │ │
│ │                  │ 1 board scoped  │ M. Patel        │ [Resend] [Revoke] │ │
│ ├──────────────────┼─────────────────┼─────────────────┼───────────────────┤ │
│ │ Alex Chen        │ Guest           │ ⊘ Expired       │ Expired Dec 25,   │ │
│ │ a.chen@agency.co │ Local guest     │ Sent Dec 18     │ 09:12 CST         │ │
│ │                  │                 │                 │ [Send new invite] │ │
│ └──────────────────┴─────────────────┴─────────────────┴───────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
```

*(In `All active`, members with active overrides display both columns side by side: e.g., Base `Editor · 🔒 Okta SCIM` and Override chip `⏱ Temp Admin · 3h 41m left`, with a subtle amber left row accent so elevated accounts stand out immediately during visual scans.)*

### 2.2 Status Badge System
Every badge pairs **icon + color + text label** (WCAG-safe; never color alone):

| Category | Badge Label | Icon | Semantic Tone | Usage & Tooltip |
| :--- | :--- | :--- | :--- | :--- |
| **Source / Membership** | `Okta SCIM` | Lock | Neutral slate | *"Managed by Okta. Base role comes from mapped SCIM groups."* |
| | `Local guest` | User | Cool blue-gray | *"External guest invited locally. Not modified by Okta SCIM."* |
| | `Local (break-glass)` | Key | Purple/indigo | *"Permanent local Org Owner kept outside Okta for recovery."* |
| | `Deactivated · Okta` | Slash circle | Muted gray | *"Disabled via Okta SCIM (`active: false`). All sessions ended."* |
| | `Suspended · Local` | Pause | Muted gray | *"Manually suspended in Strataflow (takes priority until lifted)."* |
| **Temporary Access** | `Temp Admin · <time>` | Clock | Amber | *"Elevated above Okta base role. Reverts automatically at expiry."* |
| | `Expiring soon · <min>` | Alert clock | Strong amber / orange | *"Less than 1 hour left. Extend now if incident is ongoing."* |
| | `Expired` | History | Muted gray | *History/drawer state only; active row already reverted to base role.* |
| | `Revoked` | X circle | Muted gray | *Manually ended early; tooltip shows actor & timestamp.* |
| **Invitations** | `Pending` | Mail | Blue | *"Awaiting acceptance. Invite link valid until expiry."* |
| | `Expiring soon` | Alert clock | Amber | *"Less than 24 hours left before invite link expires."* |
| | `Expired` | Calendar X | Muted gray | *"Invite link no longer works. Send a new invite to re-engage."* |
| | `Revoked` | Ban | Muted gray | *"Cancelled by admin; original link invalidated."* |
| | `Superseded by Okta` | Link | Neutral slate | *"User was later provisioned by Okta SCIM; local invite cancelled."* |
| **Protection** | `Last Org Owner` | Shield | Outline crimson/slate | *"Removal or deactivation blocked while sole permanent owner."* |

### 2.3 Expiry Timestamp Rules
- **Dual format always visible for active timers:** Relative countdown (`in 3h 41m` or `in 5d 18h`) on line 1; exact **local + UTC** timestamp (`Dec 27, 22:16 CST · Dec 28, 04:16 UTC`) on line 2 or inline compactly (critical for global IT teams & incident postmortems).
- **Precision scaling:**
  - `≥ 24h`: days + hours (`in 5d 18h`).
  - `1h–23h 59m`: hours + minutes (`in 3h 41m`).
  - `< 1h`: minutes (`in 47m`), flips badge to `Expiring soon`.
  - `< 2m`: `< 2m` + auto-poll/refetch once epoch crosses zero so UI flips cleanly to reverted base role.
- **Formatting discipline:** Use `tabular-nums` so countdowns never jitter horizontally; compute relative text against **server UTC `expires_at`** (corrected for client clock skew via response `Date` header). Never display negative timers like `"-14m"` — past items switch immediately to **`Expired Dec 27, 14:20 CST`** or **`Revoked Dec 27, 16:02 CST by M. Patel`**.

### 2.4 Temporary Access Flows (Grant, Early Revocation, Renewal & SCIM Interactions)

#### A. Granting 12-Hour Temporary Admin Access
- **Entry:** `+ Grant temp access` header button or row overflow action on any **active member** (local external guests blocked from incident Admin elevation by default unless policy override enabled).
- **Role ceiling:** Grants `Workspace Admin` (or incident-scoped Admin role). **Cannot** grant permanent or temporary `Org Owner`.
- **Drawer fields:**
  1. **Member** (displays current base role & source, e.g., `Editor · Okta SCIM · Analytics-Editors`).
  2. **Elevated role** (default: `Workspace Admin`).
  3. **Duration** (default pre-selected: **`12 hours`**; optional presets `4h`, `8h`, `12h`, `24h` capped by org policy). Live preview shows exact expiry in local + UTC (`Dec 28, 06:35 CST / 12:35 UTC`).
  4. **Incident ID / Reason** *(required)* — e.g., `INC-4821 — Inspect failed billing pipeline permissions`. Written verbatim into the audit log.
  5. **Notify** *(checked by default)* — sends email/Slack alert to the recipient and configured security/owner channel.
- **Explicit reassurance copy:** *"Does not change Okta group membership. Access automatically reverts to **Editor** (or their latest Okta role) at Dec 28, 06:35 CST."*

#### B. Early Revocation
- **Action:** `Revoke` inline button on the `Temporary access` tab, or `Revoke temp access` in the member row menu / detail drawer.
- **Confirmation dialog:** Concise and exact:
  - Title: `Revoke temporary Admin for Jordan Lee?`
  - Body: *"Jordan immediately loses Workspace Admin privileges and reverts to **Editor** (`Okta SCIM`). Active admin-scoped tokens/sessions are invalidated immediately."*
  - Optional `Reason` field (pre-filled placeholder: *"e.g., Incident resolved early"*).
  - Primary destructive-neutral button: **`Revoke override`**.
- **Post-revoke behavior:**
  - Server invalidates elevated claims immediately (does **not** wait for SSO logout or token refresh).
  - User remains in `All active` with their restored base role (`Editor · Okta SCIM`); disappears from `Temporary access` active count.
  - Toast: *"Temporary Admin revoked for Jordan Lee. Reverted to Editor."*
  - **No `Undo` button** on security revocations — copy offers `"Need access again? Grant a new override."` (preserving clear grant/revoke separation in the audit log).

#### C. Renewal / Extension vs. Re-Grant
- **While active (`Extend`):**
  - Modal shows **side-by-side comparison**: `Current expiry: Dec 27, 22:16 CST` → `New expiry: Dec 28, 10:16 CST (+12h from now)` *(note: extend from **now**, not stacked silently beyond 24h without explicit warning!)*.
  - Org policy guard: enforces optional **max consecutive duration** (e.g., `24h` without Org Owner co-approval, or max 2 extensions per incident). If hit, explains exact cap and offers `"Request Org Owner approval"` or `"Contact Org Owner"`.
  - Requires brief `Extension reason` (pre-fills original `INC-4821` reference). Audit records `temp_access.extended` **linked to the same `grant_id`**.
- **After expiry (`Grant new temp access`):**
  - Never offer `"Extend"` on an expired grant — prevents implying continuous uninterrupted privilege. Creates a **fresh `grant_id`** so the audit log accurately reflects the gap between expiry and re-grant.

#### D. Mid-Override Okta SCIM Events (Critical Edge Cases)
- **Okta upgrades/downgrades user's base role (`Viewer → Editor`) while Temp Admin is active:** Effective role stays `Temp Admin`; `Okta / Base Role` column updates live to `Editor`; expiry preview dynamically updates to *"Reverts to Editor"*.
- **Okta deactivates user (`active: false`) while Temp Admin is active:** **Immediate kill-switch.** Override terminates immediately, all active sessions end, user moves to `Deactivated`, and audit logs `temp_access.terminated_by_idp` (distinct from normal TTL expiry or human revoke!).

### 2.5 Pending Invitations & Expired-Invite Handling

#### Creating a Local Invite (`+ Invite guest`)
- **Domain guard:** If the admin types an email matching the customer's **Okta/SSO-verified domain** (e.g., `@acme.com`), show an inline warning banner:
  - *"`@acme.com` is managed by Okta. Add this person in Okta so their access stays synced with offboarding, or continue only if this is a break-glass exception."*
  - Configurable org policy: `Warn only` (default) vs `Block local invites on SSO domains`.
- Defaults to `Guest` role with explicit resource/dashboard scoping and a **7-day invite TTL** (display exact computed expiry timestamp before sending).

#### Managing Pending & Expiring Invites
- **`Resend`** (available while `Pending` or `Expiring soon`; 2-minute rate-limit cooldown shown on button tooltip):
  - **Token rotation policy:** Resending invalidates the previous email link, mints a fresh token, and **resets the 7-day TTL** (clearly stated in the toast: *"New invite sent to p.nair@audit.co. Previous link disabled; expires Jan 3, 18:35 CST."*).
- **`Edit role / scope`** (before acceptance): updates the pending invite record and optionally re-emails invitee; audit logs `invite.updated`.
- **`Copy link`** *(hidden if org disables link-sharing in Security Settings)*: shows subtle note that anyone with the link can claim access prior to acceptance/expiry (recommended: email-bound SSO/OTP verification).
- **`Revoke`**: immediate confirmation dialog showing email & invited boards; invalidates token immediately; moves row to revoked/archived view and logs `invite.revoked`.

#### Expired-Invite Handling
- **Never silently auto-delete expired invites** — retain in the `Pending invites` tab (grouped below active pending rows or filterable via `Expired` chip) for **30–90 days** before archiving out of the directory view (always preserved in the audit log).
- **Disable `"Resend"`** on expired invites — use the unambiguous action **`Send new invite`** so admins recognize the old link is dead.
- **Renewal modal (`Send new invite`):** Pre-populates the original email, role, and scoped boards (editable before sending), mints a fresh token + new 7-day expiry, marks the old row superseded (linked via `replaces_invite_id` in the audit log), and removes the stale expired row from the active queue.
- **Housekeeping:** **`Clear expired (N)`** button bulk-dismisses expired rows from the directory queue (audit trail remains intact).
- **Collision with Okta SCIM:** If an email has a `Pending` local invite and Okta subsequently pushes that exact email via `POST /scim/v2/Users`, auto-reconcile: mark the local invite **`Superseded by Okta`** (invalidating the invite link), provision the Okta-mapped role, notify the inviting admin, and log `invite.superseded_by_scim`.
- **Invitee dead-end pages (recipient UX):**
  - *Expired link:* Shows workspace name + *"This invitation expired on Dec 25."* + **`Request new invite`** button (notifies workspace admins, rate-limited, reveals no internal user lists).
  - *Revoked / superseded link:* Neutral message: *"This invitation link is no longer valid. Sign in via your company SSO or contact your Strataflow workspace admin."* (never leaks *why* it was revoked).

---

## 3. Immutable Audit Log Integration

**Location:** `Settings → Security & Governance → Audit Log` (also deep-linked from Screen 1's health strip & Screen 2's member drawer: `View audit history for Jordan Lee →`).

### 3.1 Immutability & Actor-Truthfulness Rules
- **Append-only guarantee:** Persistent header strip shows `🔒 Immutable · Append-only · Retention: [Plan TTL]`. **Zero** edit, delete, or archive actions exist on any row or detail drawer. Exported CSV/JSON bundles include a SHA-256 checksum; supports SIEM streaming note (if configured).
- **Three distinct Actor types** — never conflate them:
  1. **`Okta SCIM Integration`** *(service identity)* — sub-label `SCIM 2.0 · tok_9f2a`. **Honesty rule:** Standard SCIM 2.0 requests from Okta typically omit the upstream human IT admin who clicked the button in Okta; **never fabricate or guess a human name**, and never attribute pushes to the admin who originally set up the token! Provide `External Request ID` + tooltip: *"Check Okta System Log using this request time and SCIM Group ID to see which IT admin made the change."*
  2. **`System (Auto-expiry)`** *(automated policy actor)* — used specifically when a 12h temporary-access TTL or 7d invite TTL expires. Distinct from a human revoking early, and **always linked** via `grant_id` to the human admin who originally granted it + their `INC-ID` reason.
  3. **Authenticated human admin** — name, email, role at action time, IP / session ID.
- **Noisy bulk pushes:** If Okta sends a `PUT`/`PATCH /Groups/{id}` modifying multiple members at once, render a **single parent summary row** (`scim.group.members_updated · +42 added, -3 removed, 0 blocked`) that expands inline into individual immutable per-user child records (`role.recomputed`). Keeps incident events (`temp_access.expired`, `scim.guard.last_owner_blocked`) readable without dropping forensic fidelity.

### 3.2 Sample Audit Log Table

**Quick Filter Presets:** `All events` · `SCIM & Provisioning` · `Temporary Access` · `Invitations` · `Blocked & Security`  
**Search:** user/email, SCIM Group `id`, `grant_id`, `INC-ID`, or request/correlation ID. **Time toggle:** `UTC` (default for compliance exports) / `Local (CST)`.

| Timestamp (UTC) | Event | Actor | Target | Change Summary | Outcome | Ref / Correlation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-28 00:18:42.310` | `scim.group.members_updated` | Okta SCIM (`tok_9f2a`) | `Analytics-Editors` (`grp_01H8...3C1B`) | `+1 added, 0 removed` *(expandable: J. Lee → Editor)* | `Applied` | `req_scim_88b1` |
| `2026-12-28 00:21:05.118` | `scim.guard.last_owner_blocked` | Okta SCIM (`tok_9f2a`) | `Maya Patel` via `IT-Platform-Owners` | Blocked removal of last permanent Org Owner (HTTP 409) | `Blocked` | `req_scim_88c4` |
| `2026-12-27 20:15:00.041` | `temp_access.expired` | System (`Auto-expiry`) | `Jordan Lee` (`j.lee@acme.com`) | `Workspace Admin → Editor` (12h TTL ended; reverted to Okta base) | `Applied` | `grant_01JQ...` (`INC-4821`) |
| `2026-12-27 19:40:12.882` | `temp_access.terminated_by_idp` | Okta SCIM (`tok_9f2a`) | `Riley Gomez` (`r.gomez@acme.com`) | `active: false` ended Temp Admin early; 2 sessions killed | `Applied` | `grant_01JP...` / `req_scim_87f0` |
| `2026-12-27 18:10:03.504` | `temp_access.revoked` | Maya Patel (`Org Owner`) | `Devon Brooks` (`d.brooks@acme.com`) | `Workspace Admin → Viewer` · *"Incident resolved early"* | `Applied` | `grant_01JM...` (`INC-4817`) |
| `2026-12-27 16:02:19.009` | `temp_access.extended` | Maya Patel (`Org Owner`) | `Jordan Lee` (`j.lee@acme.com`) | Extended expiry `+12h`: `12:15 → 20:15 UTC` | `Applied` | `grant_01JQ...` (`INC-4821`) |
| `2026-12-27 08:15:00.200` | `temp_access.granted` | Maya Patel (`Org Owner`) | `Jordan Lee` (`j.lee@acme.com`) | `Viewer → Temp Workspace Admin` (12h) · *"INC-4821 triage"* | `Applied` | `grant_01JQ...` |
| `2026-12-26 15:00:01.004` | `invite.superseded_by_scim` | Okta SCIM (`tok_9f2a`) | `chris@acme.com` (`inv_01JA...`) | Local invite cancelled; matched Okta user (`Viewer`) | `Superseded` | `req_scim_81a2` |
| `2026-12-25 15:12:00.000` | `invite.expired` | System (`Auto-expiry`) | `a.chen@agency.co` (`inv_01HZ...`) | 7d invite TTL reached; link invalidated | `Applied` | `inv_01HZ...` |
| `2026-12-21 14:04:33.775` | `scim.group.renamed` | Okta SCIM (`tok_9f2a`) | `grp_01H8...3C1B` | `displayName`: `"BI-Core"` → `"Analytics-Editors"` (mapping kept) | `Applied` | `req_scim_62d9` |

*(Note: Jordan Lee's example illustrates mid-override drift clearly — granted while `Viewer`, Okta bumped them to `Editor` at `00:18` in a separate timeline step, or if bumped prior to expiry, `temp_access.expired` captures `okta_base_role_at_expiry` verbatim so auditors never wonder why the post-expiry role differs from the pre-grant role!)*

### 3.3 Detail Drawer & Immutable Payload Shape
Clicking any audit row opens a read-only right drawer showing a formatted **Before / After diff**, linked timeline events (all events sharing the same `grant_id`, `inv_id`, or `req_scim_*`), and a copyable redacted JSON payload:

```json
{
  "event_id": "evt_01JR9X4K2P8M7V",
  "occurred_at": "2026-12-27T20:15:00.041Z",
  "event_type": "temp_access.expired",
  "outcome": "applied",
  "actor": { "type": "system", "id": "policy.temp_access_expiry", "label": "System (Auto-expiry)" },
  "target": { "type": "user", "id": "usr_01H4N2...", "email": "j.lee@acme.com" },
  "correlation": { "grant_id": "grant_01JQ7M...", "ticket_ref": "INC-4821", "granted_by": "usr_01H1P8..." },
  "before": { "effective_role": "workspace_admin", "override_active": true, "base_role_source": "okta_scim" },
  "after": { "effective_role": "editor", "override_active": false, "okta_base_role_at_expiry": "editor" },
  "reason": "12h temporary access TTL reached; reverted to current Okta-mapped role",
  "redacted_fields": []
}
```
*(For SCIM events, bearer tokens/auth headers are always scrubbed and listed in `redacted_fields`, and the drawer includes `scim_endpoint`, `http_status`, `scim_group_id`, and `scim_error_type` when blocked or failed.)*

---

## 4. Acceptance Criteria & Non-Negotiable Guardrails

1. **Zero pull illusions:** Automated copy audit confirms Screen 1 contains no `"Sync now"`, `"Pull"`, `"Import from Okta"`, `"Last synced"`, or `"Test connection to Okta"` labels, and no editable membership list for Okta-managed groups.
2. **Idempotent, server-authoritative timers:** Temporary-access revocation happens via server-side authorization checks at `now >= expires_at` (never solely a cron job or UI timer), so a 1-minute scheduler lag can never grant extra Admin time; audit writes `temp_access.expired` at actual enforcement time with `expires_at` alongside it.
3. **Owner-lockout impossibility:** Every mutation path (`PATCH/PUT/DELETE /Groups`, `PATCH /Users`, local mapping edit/delete, local suspend) runs the exact same permanent-active-Org-Owner check inside a DB transaction. Temp overrides and pending invites never satisfy it.
4. **Timezone & accessibility:** Every expiry and audit timestamp renders both relative + exact local/UTC (with `tabular-nums`); every badge pairs icon + color + text label; all drawers/modals trap focus and announce live countdown thresholds (`<1h`, expired) politely via `aria-live="polite"` (only on state transition, not every second!).
5. **Dual-admin reality:** Both Screen 1's blocked/failing alerts and `Copy IT handoff note` assume the Strataflow Workspace Admin is *not* the Okta IT Admin and give them everything IT needs in one clipboard paste without exposing secrets.
6. **RBAC visibility:** Non-owner Workspace Admins can manage local guest invites and view SCIM health/mappings, while **token rotation**, **Org Owner mapping edits**, and **max-temp-duration policy** require `Org Owner`.
