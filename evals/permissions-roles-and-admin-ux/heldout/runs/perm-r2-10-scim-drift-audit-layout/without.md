# Strataflow Identity & Access UX Specification

**Scope:** (1) SCIM Group-to-Role Mapping screen and (2) Temporary Access & Pending Invitations experience in the Member Directory, including the Immutable Audit Log.  
**Assumptions:** Standard push-based SCIM 2.0 (Okta acts as client; Strataflow hosts `/scim/v2/*`). Roles ordered least-to-most privileged: `No access` < `Viewer` < `Analyst` < `Editor` < `Workspace Admin` < `Org Owner`.

---

## 0. Access Model & Authority Precedence

Both screens share one explicit three-source model. Admins must never see Okta-managed roles, local guests, and temporary elevations collapsed into a single editable role dropdown.

```text
Effective Access = max(Base Role, Active Temp Override)   [unless Deactivated]

1. Okta SCIM (Base)    ──► Immutable in Strataflow UI; changed by Okta pushes
                           Multi-group conflict: highest-privilege mapped role wins
2. Local Guest (Base)  ──► Externally invited, non-Okta domain; scoped to specific
                           workspaces/dashboards; ineligible for Org Owner
3. Temp Override       ──► 12h default incident elevation layered atop Base Role;
                           reverts to CURRENT Base Role on expiry/revocation
Hard Override          ──► Okta active:false or DELETE /Users immediately terminates
                           sessions AND revokes any active Temp Override
```

**Core invariants:**
- Okta group pushes **never** modify or deprovision Local Guests.
- Okta group pushes **never** clear an active Temp Override unless the push deactivates the user (`active: false` or `DELETE /Users/{id}`).
- When a Temp Override expires, the user reverts to their **current** effective base role (incorporating any SCIM updates received during the 12-hour window) — never a stale snapshot from grant time.
- Temporary overrides **do not** count toward the "minimum 1 active Org Owner" invariant.

---

## 1. SCIM Group-to-Role Mapping Screen

**Location:** `Settings → Identity & Provisioning → SCIM 2.0`  
**Audience:** Org Owners, IT/Identity Admins. Workspace Admins have read-only access (no endpoint/token or mapping mutation controls).

### 1.1 Screen Layout Wireframe

```text
┌───────────────────────────────────────────────────────────────────────────────┐
│ Settings / Identity & Provisioning / SCIM 2.0                                 │
│ Okta SCIM 2.0 Provisioning               [Manage Endpoint & Token] [View Logs]│
├───────────────────────────────────────────────────────────────────────────────┤
│ ● Healthy (Idle)   Last inbound request: 3h ago (PATCH /Groups)               │
│   0 failed (7d) · Token expires in 64 days · Alerts: it-ops@acme.com [Edit]   │
├───────────────────────────────────────────────────────────────────────────────┤
│ [!] 1 blocked push requires IT action                                [Review] │
│     Oct 27, 16:04 CST — Okta tried to remove the last Org Owner from          │
│     "Corp-IT-Owners" (returned HTTP 409 Conflict).                            │
├───────────────────────────────────────────────────────────────────────────────┤
│ Okta-Managed Group Mappings (Push-only from Okta)                             │
│ Role changes apply to members in Strataflow's latest received Okta snapshot.  │
│ To push new groups or membership changes, update Push Groups in Okta.         │
│                                                                               │
│ [Search group or SCIM ID…]  [Filter: All states ▾]    [Apply mapping changes] │
│ ┌──────────────────────┬────────┬─────────┬───────────────┬─────────┬───────┐ │
│ │ Okta Group           │ State  │ Members │ Strataflow    │ Scope   │ More  │ │
│ │ (displayName / ID)   │        │         │ Role          │         │       │ │
│ ├──────────────────────┼────────┼─────────┼───────────────┼─────────┼───────┤ │
│ │ Corp-IT-Owners       │ Active │ 2       │ Org Owner   ▾ │ Org     │  •••  │ │
│ │ grp_01H8K… · Lock*   │        │         │               │         │       │ │
│ ├──────────────────────┼────────┼─────────┼───────────────┼─────────┼───────┤ │
│ │ Dept-BI-Analytics    │ Renamed│ 34      │ Editor      ▾ │ All WS  │  •••  │ │
│ │ Was: Dept-BI-Ops     │        │         │               │         │       │ │
│ │ grp_01H4M…           │        │         │               │         │       │ │
│ ├──────────────────────┼────────┼─────────┼───────────────┼─────────┼───────┤ │
│ │ Dept-Finance-EU      │ Unmapped 12      │ No access   ▾ │ —       │  •••  │ │
│ │ grp_01J2P…           │        │         │               │         │       │ │
│ ├──────────────────────┼────────┼─────────┼───────────────┼─────────┼───────┤ │
│ │ Vendor-Contractors   │ Deleted│ 0 (14   │ Was: Viewer   │ Finance │ Review│ │
│ │ Deleted in Okta 4h   │ in Okta│ affected│ [Re-link]     │ WS      │  •••  │ │
│ │ ago · grp_01G9X…     │        │         │ [Archive]     │         │       │ │
│ └──────────────────────┴────────┴─────────┴───────────────┴─────────┴───────┘ │
│ Default role for Okta users in no mapped group:  (•) No access  ( ) Viewer    │
│ Group precedence rule: Highest-privilege mapped role wins.                    │
├───────────────────────────────────────────────────────────────────────────────┤
│ Managed Outside SCIM  (Read-only summary — not affected by Okta group rules)  │
│  • Local External Guests: 18 active, 5 pending invites   [Open in Directory →]│
│  • Temporary Overrides:   2 active (12h incident grants) [Open Temp Access →] │
└───────────────────────────────────────────────────────────────────────────────┘
```
*\*Lock badge indicates the group currently holds the org's last permanent Org Owner protection check.*

**Why the bottom boundary card exists:** Visually separates push-managed department groups from local guests and incident overrides on the same screen, eliminating the common admin fear of *"If I edit `Dept-BI-Analytics`, will I kick out our external auditors or kill the on-call engineer's 12-hour Admin grant?"*

### 1.2 Push-Based SCIM 2.0 Control Contract (No Pull Illusions)

Strataflow cannot poll Okta over standard SCIM 2.0. Controls and copy must strictly reflect inbound-push semantics.

| UI Element / Action | Allowed? | Exact Label & Behavior |
|---|---|---|
| "Sync Now" / "Pull Groups" / "Refresh from Okta" | **Never** | Omit entirely — creates a false contract that Strataflow can initiate reads against Okta. |
| Endpoint & token config | **Yes** | Inside `Manage Endpoint & Token` drawer: read-only Base URL (`https://api.strataflow.app/scim/v2`), two-slot bearer token rotation (zero-downtime overlap window, secret shown **once** at creation), copyable `curl` health check for IT onboarding. |
| "Test Connection" against Okta | **Never** | Replace with **Endpoint Health** showing last inbound HTTP method/path, response status, latency, and token validity. |
| Applying role mapping edits | **Yes** | `Apply mapping changes` (disabled until dirty). Opens a **diff preview modal** showing exact role promotions/demotions calculated from Strataflow's *last-received SCIM snapshot*, explicitly noting: *"Recomputes Strataflow roles from the latest Okta snapshot. Does not fetch updates from Okta."* |
| Missing expected Okta group | **Yes** | Empty/search-miss microcopy: *"Groups appear here after Okta pushes them. In Okta Admin, open Applications → Strataflow → Push Groups, push the group, and wait for it to arrive."* |
| Pushing immediate changes helper | **Yes** | Tooltip/popover beside status strip: *"To send changes sooner, run Push Now on the group in Okta Admin → Applications → Strataflow → Push Groups."* |

### 1.3 Mapping Table & Re-evaluation Details

- **Identity anchoring:** Bind every mapping row to Strataflow's immutable `scimGroupId` (and display Okta's `externalId` if provided in the row detail drawer) — **never** to `displayName`.
- **Unmapped groups:** Newly pushed groups arrive with state `Unmapped` and role `No access` (fail-closed least privilege). Users inside only unmapped groups receive the configured **Default role** (recommended default: `No access` — active login allowed to a clean "Request workspace access" screen, or blocked SSO depending on org setting).
- **Multi-group role resolution:** Clicking any member count (e.g., `34`) opens the Member Directory pre-filtered to `scim_group_id`. Clicking `••• → View effective role impact` shows which members hold this role *exclusively* through this group vs. via another higher/equal group.
- **Scope column:** Maps group to `Org`, `All workspaces`, or selected workspace(s). Org Owner is strictly org-scoped.

### 1.4 Edge Case Specifications

#### A. Push That Would Strip the Last Org Owner
Occurs via: (1) `PATCH/PUT /Groups/{id}` removing the last permanent Org Owner, (2) `PATCH /Users/{id}` with `active: false` or `DELETE /Users/{id}`, or (3) a human editing/archiving the mapping rule for the sole owner group.

- **Inbound SCIM behavior (protocol-accurate):**
  - **Atomic rejection — never silently ignore with `200 OK`.** Silently ignoring causes permanent drift between Okta and Strataflow.
  - Return **`HTTP 409 Conflict`** with RFC 7644 error body (`urn:ietf:params:scim:api:messages:2.0:Error`) and clear `detail`:
    > `"Cannot complete request: this change would leave the organization with no active permanent Org Owner. Temporary overrides do not satisfy this requirement. Assign another permanent Org Owner first, then retry the push in Okta."`
  - For a multi-member `PATCH /Groups/{id}` batch containing 5 removals where 1 is the last Org Owner, **reject the entire request atomically** so Okta accurately records the task as failed and retries the delta cleanly once fixed.
  - Surface a **Blocked Provisioning Event** banner (section 1.1) and list entry with timestamp, HTTP status `409`, target user/group, correlation ID, and 2 explicit resolution paths:
    1. *Recommended:* Add a second permanent Org Owner in Okta (via the mapped owner group) and retry the failed task in Okta.
    2. *Fallback (if policy permits):* Promote an existing active member to local break-glass Org Owner, then retry in Okta.
- **Local UI mapping edit guard:**
  - If an admin tries to downgrade `Corp-IT-Owners` from `Org Owner` to `Editor` (or set `No access`) when it holds the last permanent Org Owner, **disable commit** in the Apply Changes modal with inline error: *"Blocked: Maya Patel is the only permanent Org Owner, granted solely by Corp-IT-Owners. Assign another permanent Org Owner before changing this mapping."*
- **Temp override rule:** An active 12-hour Admin/Owner override **never** counts toward the minimum-owner invariant.

#### B. Renamed Okta Group
Occurs when Okta sends `PATCH` or `PUT /scim/v2/Groups/{id}` changing `displayName` while `id` / `externalId` stays identical.

- **Behavior:** Mapping rule, role, scope, and all member entitlements remain **100% intact** — zero access interruption.
- **UI treatment:** Update primary name to the new `displayName`. Add an inline **`Renamed`** pill (neutral info tone) and muted second line: `Was: Dept-BI-Ops · Renamed Oct 27, 14:12 CST`. Pill includes a dismiss `×` action (and auto-clears after 7 days), while rename history stays permanently inspectable in the group's detail drawer and Audit Log.
- **Edge nuance:** If Okta reuses a *previously deleted* group's `displayName` on a brand-new `scimGroupId`, treat it strictly as a **new `Unmapped` group** (do **not** auto-inherit the old group's role!). Surface a helpful inline hint: *"Matches name of deleted group `Dept-BI-Ops` — [Review & Re-link] to copy its previous mapping."*

#### C. Deleted or Unlinked Okta Group
Distinguish two distinct real-world Okta behaviors:

1. **Explicit `DELETE /scim/v2/Groups/{id}` received:**
   - First run the **Last Org Owner check** (if triggered, reject atomically with `409 Conflict` per Edge Case A).
   - Otherwise, apply **Immediate Role Revocation (default)** or **Optional 24h Grace Hold** (org-configurable, off by default for least-privilege security).
   - **Never silently delete the mapping row.** Transition it to a **Tombstoned state** (`Deleted in Okta`):
     - Displays `Last seen` timestamp, former role (`Was: Viewer`), former scope, and `Members affected: 14` (clicking opens the list of users who lost access vs. retained equivalent access via another group).
     - Actions: **`Re-link`** (map a different existing Okta group to inherit the exact role/scope — handles Okta recreate-and-repush migrations cleanly), **`Review affected members`**, and **`Archive`** (moves rule out of active list while preserving Audit Log history).
   - Users whose *only* mapped group was deleted drop to the org's **Default role** (`No access` / `Viewer`); they are **not** marked `Deactivated` (only `active: false` / `DELETE /Users` deactivates).
2. **Silently unlinked in Okta (no `DELETE` received):**
   - Okta admins often choose "Unlink pushed group" without deleting the group, leaving it orphaned with stale members.
   - Surface a subtle amber hint if a group has received zero updates or membership touches while sibling groups churn actively (e.g., `No updates in 90 days — verify still linked in Okta`), plus an explicit manual **`De-map (set to No access)`** / **`Archive`** action with affected-user preview. Never guess-delete it automatically.

#### D. Stale, Degraded, or Failing Provisioning
Avoid **false alarms in quiet organizations** (an enterprise with stable headcount might legitimately push zero changes for days). Track **4 explicit health states**:

| Health State | Trigger Criteria | UI Treatment & Banner Copy | Impact & Recovery |
|---|---|---|---|
| **Not configured** | Endpoint created, 0 inbound requests ever | 3-step onboarding checklist (Copy endpoint & token → Enable provisioning & Push Groups in Okta → Map pushed groups) | No SCIM users yet; local invites unaffected. |
| **Healthy** *(incl. Idle)* | Valid token, 0 unresolved failures in 7d, last request ≤ threshold (default 14d). Show `(Idle)` if > 48h quiet | Green dot; `Last inbound request: 3d ago · 0 errors (7d)`. *Never* label quiet orgs as broken. | Everything operating normally. |
| **Degraded** | ≥ 1 unresolved `4xx`/`429` in last 7d (e.g., `409` last-owner block, `400` invalid email, rate limit) OR token expires in **≤ 14 days** | Amber banner with exact count (`1 blocked push · 2 rate-limited requests`). Inline expandable error drawer: timestamp, HTTP code, endpoint, `scimType` (if applicable), redacted request snippet, correlation ID, Okta remediation step. | Valid pushes still apply; flagged tasks need IT retry in Okta. Token banner links directly to zero-downtime token rotation. |
| **Failing / Stale** | Consecutive `401 Unauthorized` (expired/revoked token), repeated `5xx`, or **0 inbound requests for > 14 days** (configurable; note Okta rarely sends pings if idle, so label > 14d as *Unverified / Stale* — Amber, and `401`/`5xx` as *Failing* — Red) | Red top-level banner: *"SCIM authentication failing — last accepted push Oct 25, 09:12 CST (5× HTTP 401)."* | Explicitly states impact: *"Existing Okta users keep current access. New hires, role changes, and deactivations are **not** arriving from Okta. Local guests and temporary overrides still work."* Direct CTAs: `Rotate SCIM Token`, `View Provisioning Logs`, `Configure Alert Routing` (email/Slack/webhook). |

**Observability note:** Include an `Alert Routing` drawer (notify IT email / Slack / webhook on `401`, `409` last-owner block, token expiry at 14d/7d/1d, or group deletion) so failures never wait for an admin to open this screen.

---

## 2. Member Directory: Temporary Access & Pending Invitations

**Location:** `Settings → Identity & Provisioning → Members`  
**Audience:** Org Owners, Workspace Admins (scoped to their workspaces where applicable), Security/Compliance Auditors (read-only).

### 2.1 Layout Wireframe & Tab Architecture

Separating pending invites and active incident elevations into dedicated tabs keeps the default member directory scannable while surfacing time-sensitive exceptions at the top.

```text
┌───────────────────────────────────────────────────────────────────────────────┐
│ Members                                     [Grant temp access] [+ Invite guest]│
├───────────────────────────────────────────────────────────────────────────────┤
│ [ 412 Okta Active ] [ 18 Local Guests ] [ 2 Temp Elevations · next ends 1h18m ]│
│ [ 5 Pending Invites · 2 expired ]       [ 29 Deactivated ]                     │
├───────────────────────────────────────────────────────────────────────────────┤
│ All Members (430) | [Temporary Access (2)] | Pending Invitations (5) | Deact. │
├───────────────────────────────────────────────────────────────────────────────┤
│ TAB: Temporary Access       [Active (2) ▾] [Search user or INC-…] [Audit Log] │
│ ┌────────────────┬──────────────┬─────────────────┬──────────────┬──────────┐ │
│ │ Member         │ Access Grant │ Reason / Ticket │ Expires      │ Actions  │ │
│ ├────────────────┼──────────────┼─────────────────┼──────────────┼──────────┤ │
│ │ Priya Nair     │ ▲ Temp Admin │ INC-4821        │ In 1h 18m    │ [Extend] │ │
│ │ priya@acme.com │ Billing WS   │ Prod query lag  │ Dec 27, 19:53│ [Revoke] │ │
│ │ Okta · Base:   │ Granted by   │                 │ CST          │          │ │
│ │ Analyst        │ Alex Chen    │                 │ (Expiring)   │          │ │
│ ├────────────────┼──────────────┼─────────────────┼──────────────┼──────────┤ │
│ │ Jordan Lee     │ ▲ Temp Admin │ INC-4824        │ In 9h 42m    │ [Extend] │ │
│ │ j.lee@acme.com │ Core Prod WS │ Backfill repair │ Dec 28, 04:17│ [Revoke] │ │
│ │ Okta · Base:   │ Granted by   │                 │ CST          │          │ │
│ │ Editor         │ Alex Chen    │                 │              │          │ │
│ └────────────────┴──────────────┴─────────────────┴──────────────┴──────────┘ │
│                                                                               │
│ TAB: Pending Invitations    [All (5) ▾] [Bounced (1)] [Expired (2)]           │
│ [ ] Bulk actions (shown on select): [Resend selected] [Revoke selected]       │
│ ┌───┬─────────────────────┬──────────────┬───────────────┬──────────┬───────┐ │
│ │[ ]│ Guest Email         │ Status       │ Invited Role  │ Expiry   │Actions│ │
│ ├───┼─────────────────────┼──────────────┼───────────────┼──────────┼───────┤ │
│ │[ ]│ auditor@kpmg-ex.com │ ◷ Pending    │ Viewer        │ In 5d    │Resend │ │
│ │   │ Local guest · By    │ Delivered    │ Q4 Audit WS   │ Jan 1    │ •••   │ │
│ │   │ Maya Patel          │              │               │          │       │ │
│ ├───┼─────────────────────┼──────────────┼───────────────┼──────────┼───────┤ │
│ │[ ]│ c.diaz@partner.io   │ ! Bounced    │ Analyst       │ In 3d    │Edit & │ │
│ │   │ Local guest · By    │ Hard bounce  │ Partner WS    │ Dec 30   │resend │ │
│ │   │ Alex Chen           │              │               │          │ •••   │ │
│ ├───┼─────────────────────┼──────────────┼───────────────┼──────────┼───────┤ │
│ │[x]│ ops@vendor-co.com   │ ⊘ Expired    │ Viewer        │ Expired  │Resend │ │
│ │   │ Local guest · By    │ Attempt #1   │ Supply WS     │ Dec 24   │ •••   │ │
│ │   │ Maya Patel          │              │               │ 11:02 CST│       │ │
│ └───┴─────────────────────┴──────────────┴───────────────┴──────────┴───────┘ │
└───────────────────────────────────────────────────────────────────────────────┘
```

**Dual-visibility rule for elevated members:** A member with an active 12-hour override appears in **both** `All Members` (with their effective elevated badge + `Base: Analyst (Okta)` subtext) and `Temporary Access` (with incident ticket, grantor, countdown, and direct `Extend` / `Revoke` controls).

**Primary CTA guard:** `+ Invite guest` explicitly targets external guests — never label it simply `+ Add member` in an Okta-SCIM org, or admins will try to add employees locally.

### 2.2 Status Badge Taxonomy

Every badge pairs a distinct **icon + text label + restrained tonal style** (never color alone; WCAG AA contrast ≥ 4.5:1 for text).

**Category 1 — Provisioning Source (neutral, low visual noise):**

| Badge | Icon | Meaning |
|---|---|---|
| `Okta` | Lock | Identity and base role managed via SCIM 2.0 push; base role dropdown is read-only with tooltip pointing to Okta group name. |
| `Local guest` | Globe / User | External identity invited locally; unaffected by Okta group changes. |

**Category 2 — Lifecycle & Elevation State (exceptions draw the eye):**

| Badge | Visual Weight | Trigger / Exact Meaning |
|---|---|---|
| `Active` | Quiet muted green dot, plain text | Normal active access; kept quiet so overrides and errors stand out. |
| `Temp Admin` *(or `Temp <Role>`)* | Amber fill pill + upward clock icon | Active temporary elevation above base role (`≥ 2h` left). |
| `Expiring soon` | High-contrast coral/red-amber outline + alert clock | Temp override with **`< 2h` remaining**, OR pending invite with **`< 24h` remaining**. |
| `Pending` | Cool blue outline + mail icon | Local guest invite sent, unaccepted, token valid. Delivery subtext: `Delivered` / `Sending…`. |
| `Bounced` | Red outline + alert icon | Email delivery failed (hard/soft bounce); requires email fix or resend. |
| `Expired` | Muted rose/gray outline + slash-clock icon | Invite TTL elapsed **without ever being accepted** (never counted as active seats or `Deactivated`). |
| `Revoked` | Muted gray + X icon | Invite or temp override manually terminated before expiry (distinct from auto-expiry). |
| `Deactivated` | Muted gray, italic label | Previously active user removed via Okta (`via Okta SCIM`) or local removal (`Local`). |
| `Unmapped` | Amber triangle icon | Okta-pushed active user matching no mapped group (`No access` default). |

### 2.3 Expiry Timestamp Rules

- **Numeric alignment:** Use tabular lining numerals (`font-variant-numeric: tabular-nums`) in all countdown and timestamp columns so values align vertically and avoid jitter.
- **Active / upcoming (`< 24h` remaining):** Lead with live relative countdown (`In 1h 18m`), second line with absolute local timestamp + explicit timezone abbreviation (`Dec 27, 19:53 CST`). Refresh countdown every **60s** (every **1s** only when `< 5m` remaining). Suppress live-region spam; announce only threshold crossings (`< 15m` warning, `expired`).
- **Active / upcoming (`≥ 24h` remaining):** Lead with compact relative (`In 5d`) + calendar date (`Jan 1, 2027`).
- **Past / expired / revoked:** Lead with **absolute date + TZ** (`Dec 24, 11:02 CST`) and muted relative context (`3d ago`).
- **UTC precision everywhere:** Hover tooltip, copy action, row detail drawer, and Audit Log always expose exact ISO-8601 UTC (`2026-12-28T01:53:00Z`).
- **Hard enforcement at `T = expiry`:** Admin API requests fail immediately with `403` after expiry (no "active until logout" grace window). If the elevated user has an active Strataflow tab open, downgrade UI permissions cleanly and display a non-blocking banner: *"Your temporary Admin access for INC-4821 expired at 19:53 CST. You are now viewing as Analyst."*

### 2.4 Temporary Access Flows (Grant, Early Revocation, Renewal)

#### Granting 12-Hour Temporary Access (`Grant temp access`)
- **Fields:**
  - **Member:** Search active users (Okta-managed or local; cannot select `Deactivated` or `Pending`).
  - **Elevated Role & Scope:** e.g., `Workspace Admin` + specific workspace(s) (default: single workspace, least privilege). `Org Owner` is disallowed unless org policy enables dual-approval break-glass.
  - **Duration:** Segmented control — `2h`, `4h`, **`12h` (default)**, `24h` (capped by org policy max). Live preview: *"Ends Dec 28, 06:35 CST (2026-12-28T12:35:00Z)."*
  - **Incident / Ticket Reference:** e.g., `INC-4821` (configurable required/optional; default required for `Workspace Admin`+ elevations).
  - **Reason:** Short free-text justification (required; written verbatim to Audit Log).
- **Guardrails:**
  - **Self-elevation blocked:** Admins cannot grant themselves temporary elevation (routes to peer-admin request or documented break-glass flow).
  - **Existing active grant collision:** If the user already has an active override on the same scope, switch modal cleanly to **Extend / Replace** instead of stacking competing timers.
  - **Okta coexistence notice (inline inside modal):** *"This override applies on top of Okta group mapping. When it ends, the user reverts to their current Okta role. If Okta deactivates this user, temporary access ends immediately."*

#### Early Revocation (`Revoke`)
- Triggers a concise confirmation dialog (never silent one-click destructive security action, never multi-step friction):
  - **Title:** `Revoke Priya Nair's temporary Admin access?`
  - **Body:** `Billing WS reverts immediately to Analyst (via Okta · Dept-BI-Analytics). Active admin requests will be rejected. Remaining time forfeited: 1h 18m.`
  - **Optional input:** `Reason for early revocation` (e.g., `"Incident resolved early"`).
  - **Buttons:** `Cancel` | `Revoke access` (primary destructive button).
- **Failure honesty:** Wait for server `200` before updating row state — never optimistically show revoked if the API fails.
- **Toast copy:** *"Temporary Admin access revoked for Priya Nair — reverted to Analyst."* Do **not** include a deceptive `"Undo"` button (re-elevation must go through a fresh audited grant).

#### Renewal (`Extend`) vs. Re-Grant (`Re-grant`)
Distinguish active extensions from post-expiry grants to preserve audit truth:
- **While active → `Extend`:** Opens modal showing current expiry, cumulative elapsed duration (e.g., `12h elapsed`), selectable extension (`+4h`, `+12h`, capped by continuous-elevation org policy, e.g., `24h max` before requiring a peer admin or new ticket), and required updated reason / ticket ref. **Never** silently mutate an expired record into active.
- **After expiry / revocation → `Re-grant`:** Opens the Grant modal pre-filled with user, scope, role, and editable previous ticket ref, issuing a **new `grant_id`** linked via `parent_grant_id` to the historical record.
- **Notifications:** Notify grantee + grantor (and optional security channel) at `T-1h` (deep-link to `Extend` or let expire) and immediately on grant, extension, revocation, or auto-expiration.

### 2.5 Pending Invitations & Expired-Invite Handling

- **Okta domain guardrail (`+ Invite guest`):**
  - Default invite TTL: `7 days` (org-configurable). Scope required (workspace(s) + role; `Org Owner` excluded for guests).
  - If the entered email matches a **SCIM-managed corporate domain** (e.g., `@acme.com`), show an inline blocking validation error:
    > *"`acme.com` is provisioned through Okta SCIM. Assign this person in Okta instead of sending a local guest invite."*
  - *(Optional org policy escape hatch for non-federated contractors on explicit sub-domains or allowlisted exceptions only, requiring a reason logged to Audit.)*
- **Delivery failure (`Bounced`):** Show SMTP bounce class (`Hard bounce — address not found` / `Soft bounce — retrying`), keep row visible under `Pending Invitations` with **`Edit & resend`** primary action so admins don't wait 7 days silently.
- **Expired invite handling (`Expired`):**
  - **One-click `Resend` semantics:** Must be cryptographically clean — **invalidates the previous invite token**, issues a **new token** with a fresh 7-day TTL, preserves role & workspace scope, increments `Attempt #2`, sets status back to `Pending`, and writes `invitation.reissued` linking `prior_invite_id → new_invite_id`.
  - **`Edit & resend`:** Adjust workspace scope or role before sending the fresh token.
  - **`Revoke`:** Permanently voids invite; clears it from the `Pending` count badge while remaining queryable under `Revoked` filter and Audit Log.
  - **Bulk cleanup:** Multi-select checkboxes expose `Resend selected` and `Revoke selected` (confirmation dialog showing count + email preview). Auto-hide expired invites from the **default summary count** after `30 days` (still viewable via `Expired (archived)` filter and Audit Log) so badge counts don't rot.
- **Guest-facing expired-link page:** When a guest clicks an expired or rotated email link, display a clean neutral page: Strataflow branding, *"This invitation link expired on Dec 24, 2026 (or was replaced by a newer invite)"*, and a **`Request a new invite`** button that emails the inviting workspace admin without disclosing tenant member names or internal org details.
- **Email collision with Okta SCIM:**
  - *Before invite accepted:* If Okta pushes `POST /Users` with the same email, auto-cancel the local pending invite (`invitation.superseded_by_scim`) and let Okta own the user cleanly.
  - *Already active local guest:* Flag `Identity conflict` in SCIM Provisioning Logs & Member Directory rather than silently escalating or overwriting workspace guest access; require deliberate admin reconciliation.

---

## 3. Immutable Audit Log

**Location:** `Settings → Security & Compliance → Audit Log` (also deep-linked from every Member row, Temp Access grant, SCIM mapping row, and blocked-push banner).

### 3.1 Immutability & Actor Taxonomy

- **Visible immutability signals:** Header lock badge **`Immutable · Write-once`** + retention indicator (`Retained 7 years · Enterprise`). Zero edit, delete, or redact buttons for any role — including Org Owners.
- **Export & integrity:** `Export CSV` / `Export JSONL` (respects active filters) and optional SIEM webhook streaming status; each event exposes an immutable `event_id` and integrity hash inside the detail drawer.
- **Three distinct Actor types** (never attribute automation to a human admin!):
  1. **`Human`** — e.g., `Alex Chen (alex@acme.com)` · `Web UI` · IP + User Agent
  2. **`SCIM Integration`** — e.g., `Okta SCIM 2.0 (Token ••••9a2c)` · `SCIM API` · HTTP method/path + Okta `request_id`
  3. **`System (Automated)`** — e.g., `Strataflow Access Scheduler` · `Policy Timer` · explicitly labeled `No human actor`, linked via `caused_by_event_id` to the initiating grant/push.

### 3.2 Audit Event Catalog

| Category | Event Type | Actor | Key Diff / Structured Fields |
|---|---|---|---|
| **SCIM** | `scim.group.membership_updated` | Okta SCIM | `scim_group_id`, `added/removed`, `effective_role_before → after`, `winning_group_after` |
| **SCIM** | `scim.group.renamed` | Okta SCIM | `scim_group_id`, `display_name_before → after`, `mapping_preserved: true` |
| **SCIM** | `scim.group.deleted` | Okta SCIM | `scim_group_id`, `policy_applied` (`immediate_revoke` / `grace_24h`), `affected_users_count`, `users_downgraded_count` |
| **SCIM** | `scim.user.deactivated` | Okta SCIM | `user_id`, `trigger` (`active:false` / `DELETE`), `sessions_terminated_count`, `linked_events[]` |
| **SCIM** | `scim.request.blocked` | Okta SCIM | `http_status: 409`, `reason: last_org_owner_protection`, `endpoint`, `attempted_diff`, `outcome: blocked` |
| **SCIM** | `scim.mapping.updated` | Human | `scim_group_id`, `role_before → after`, `scope_before → after`, `members_recomputed_count` |
| **Temp Access** | `temporary_access.granted` | Human | `grant_id`, `target_user`, `role`, `scope`, `duration: 12h`, `expires_at`, `base_role_snapshot`, `ticket_ref`, `reason` |
| **Temp Access** | `temporary_access.extended` | Human | `grant_id`, `previous_expires_at → new_expires_at`, `cumulative_duration`, `ticket_ref`, `reason` |
| **Temp Access** | `temporary_access.revoked_early` | Human | `grant_id`, `remaining_time_forfeited`, `reverted_to_role`, `reason` |
| **Temp Access** | `temporary_access.expired` | System | `grant_id`, `scheduled_at`, `enforced_at` (shows scheduler latency), `base_role_at_grant`, `reverted_to_role`, `base_role_changed_during_grant: bool`, `caused_by_event_id` |
| **Temp Access** | `temporary_access.revoked_by_deprovision` | System (SCIM cascade) | `grant_id`, `triggered_by_event_id` (links to `scim.user.deactivated`), `remaining_time_forfeited` |
| **Invites** | `invitation.created` / `bounced` / `accepted` / `revoked` | Human / System | `invite_id`, `guest_email`, `scope`, `role`, `expires_at`, `bounce_reason` |
| **Invites** | `invitation.expired` | System | `invite_id`, `guest_email`, `expired_at`, `attempt_number` |
| **Invites** | `invitation.reissued` | Human | `prior_invite_id`, `new_invite_id`, `prior_token_invalidated: true`, `new_expires_at`, `attempt_number` |
| **Invites** | `invitation.superseded_by_scim` | System | `invite_id`, `triggered_by_event_id` (SCIM user creation) |

### 3.3 Audit Log Layout & Detail Drawer Wireframe

The drawer makes two high-stakes audit cases instantly legible: (1) an automatic expiry where Okta shifted the user's base role mid-incident, and (2) a blocked `409 Conflict` SCIM push.

```text
┌───────────────────────────────────────────────────────────────────────────────┐
│ Audit Log                     🔒 Immutable · Write-once · 7y retention [Export]│
├───────────────────────────────────────────────────────────────────────────────┤
│ [Date: Last 7d (UTC) ▾] [Actor: All ▾] [Outcome: All ▾] [INC-4821 ×] [Clear]  │
├─────────────────────────────────────────────┬─────────────────────────────────┤
│ Time (UTC)      Actor        Event          │ EVENT DETAIL                    │
│ ─────────────── ──────────── ────────────── │ temporary_access.expired        │
│ Dec 28 01:53:02 System       temp.expired   │ Outcome: ● Succeeded            │
│   Priya Nair · Billing WS    INC-4821     ◀ │                                 │
│ Dec 27 17:14:19 Okta SCIM    group.updated  │ Actor: Strataflow Access Sched. │
│   Priya Nair · Analyst→View  grp_01H4M…     │        (Automated · No human)   │
│ Dec 27 13:53:00 Human        temp.granted   │ Target: Priya Nair (usr_92k…)   │
│   Alex Chen → Priya Nair     INC-4821       │ Scope:  Billing WS              │
│                                             │                                 │
│ (Cleared filter example row)                │ DIFF                            │
│ Oct 27 22:04:11 Okta SCIM    req.blocked    │ Effective Role: Admin → Viewer  │
│   409 · Last Org Owner guard Corp-IT-Owners │ ⚠ Note: Base role shifted from  │
│                                             │   Analyst → Viewer during grant │
│                                             │   via Okta SCIM at 17:14:19Z.   │
│                                             │   [View triggering SCIM event]  │
│                                             │                                 │
│                                             │ CORRELATION                     │
│                                             │ Grant ID:  tmp_01J7Q…           │
│                                             │ Ticket:    INC-4821             │
│                                             │ Caused by: evt_01J7Q… (13:53Z)  │
│                                             │ Enforced:  +2s after schedule   │
│                                             │ [Copy JSON]  [Verify hash]      │
└─────────────────────────────────────────────┴─────────────────────────────────┘
```

**Correlated incident timeline:** Clicking any ticket pill (`INC-4821`), `grant_id`, `scim_group_id`, or `triggered_by_event_id` filters the log to the complete chain (Grant → mid-incident Okta change → Auto-expiry / Deprovision cascade), giving SOC 2 / ISO 27001 reviewers one exportable story.

---

## 4. Platform Invariants vs. Configurable Org Policies

| Rule | Fixed Invariant or Configurable? | Default |
|---|---|---|
| Push-only SCIM UI (no fake pull/sync buttons) | **Fixed invariant** | Always enforced |
| Last permanent Org Owner guard (`409 Conflict`, atomic) | **Fixed invariant** | Always enforced; temp overrides excluded |
| Group mapping keyed on immutable `scimGroupId` | **Fixed invariant** | Always enforced |
| Okta `active: false` kills active temp override immediately | **Fixed invariant** | Always enforced |
| Immutable append-only audit log (no delete/edit) | **Fixed invariant** | Always enforced |
| Deleted Okta group (`DELETE /Groups/{id}`) policy | Configurable | Immediate revoke + tombstoned row (optional: 24h grace hold) |
| Default role for unmapped Okta users | Configurable | `No access` (option: `Viewer`) |
| Max temp override duration / continuous cap | Configurable | `12h` default, `24h` continuous cap without new ticket/peer approval |
| Ticket reference required for temp grants | Configurable | Required for `Workspace Admin`+ |
| Local guest invite TTL / expired badge retention | Configurable | `7 days` TTL; auto-hide from summary count at `30 days` |
| SCIM inactivity ("Unverified / Stale") alert threshold | Configurable | `14 days` (never triggers red outage alert on quiet traffic alone) |

---

## 5. Accessibility & Verification Notes

- **Color independence & contrast:** Every status (`Active`, `Temp Admin`, `Expiring soon`, `Bounced`, `Expired`, `Deactivated`, `Renamed`, `Deleted in Okta`) pairs an icon + explicit text label; minimum 4.5:1 contrast on light/dark themes.
- **Screen-reader hygiene:** Live countdowns do **not** use `aria-live="polite"` per tick (would flood screen readers); expose absolute expiry in `aria-label` (e.g., `"Expires in 1 hour 18 minutes, December 27 at 7:53 PM CST"`) and announce only threshold/state transitions.
- **Keyboard & focus:** All confirmation dialogs and drawers trap focus, close on `Esc`, and return focus to the invoking trigger button. Bulk selection checkboxes support Shift-click ranges with explicit row counts announced.
- **Key acceptance checks for Engineering/QA:**
  1. Verify zero pull/poll wording or buttons appear anywhere on the SCIM screen.
  2. Test `PATCH /Groups/{id}` removing 3 users including the last Org Owner → returns `409`, leaves all 3 intact, surfaces banner + `scim.request.blocked` audit entry.
  3. Test Okta group downgrade during an active 12h Admin grant → user keeps Admin until `T = expiry`, then `temporary_access.expired` (Actor: `System`) reverts them to the *new* downgraded role and flags `base_role_changed_during_grant: true`.
  4. Test `active: false` during an active 12h Admin grant → session dies immediately and both `scim.user.deactivated` and linked `temporary_access.revoked_by_deprovision` appear.
  5. Test clicking an old invite link after `Resend` → old token rejected with expired/replaced message; only the new token works.
