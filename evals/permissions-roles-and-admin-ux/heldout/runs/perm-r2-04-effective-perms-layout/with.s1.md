# UX Specification: Member Access & Effective Permissions View — Bramblecare

**Assumptions:** Bramblecare operates at the **Regulated enterprise** tier (multi-site org, external SCIM 2.0 identity provider, controlled-substance compliance controls, part-time locum accounts, and append-only audit requirements). Customer-specific values use bracketed placeholders (e.g., `[Provider]`, `[Clinic Name]`, `[Policy Owner]`); numeric thresholds are labeled starting-point defaults.

> **Security note:** Every UI gate, lock, disabled button, and client-side check in this spec is strictly UX guidance. Bramblecare’s backend must independently enforce authorization, scope boundaries, non-escalation, SoD rules, sole-owner protection, and explicit deny policies on every API request.

---

## 1. Goals & Core Precedence Model

An org or clinic admin opening `Organization → Members → [Member] → Access & Permissions` must be able to:
1. See at a glance what the member **can** and **cannot** do at a specific clinic (or across clinics).
2. Diagnose in one lookup **why** a specific action is allowed, not granted, or blocked—eliminating *"I gave Sam Clinic Lead, why can't he approve controlled-substance logs?"* tickets.
3. Distinguish **locally editable** layers from **externally managed / policy-locked** layers without trying edits that silently revert or fail to unblock.
4. Verify **scope boundaries** and **permission states** without relying on color alone.

### Canonical 5-Layer Model & Evaluation Rule

Display this plain-language rule inline wherever layers combine (e.g., above the Effective Permissions table and inside the Provenance Inspector):

> **Precedence rule:** *Explicit deny always overrides allow; otherwise any matching allow at this clinic or org-wide grants access; with no match, access is denied by default.*

| Layer ID | Name | Evaluation Priority | Scope Types | Default Source | Editable in Bramblecare? |
|---|---|---|---|---|---|
| `layer_5_explicit_deny` | Explicit deny policy | **1 (Highest — wins over all allows)** | Org-wide or Selected clinics | Compliance / Org policy | Read-only for clinic managers; editable only by `[Policy Owner]` in Policies |
| `layer_4_custom_role` | Secondary custom role | **2 (Additive allow)** | Org-wide or Single/Selected clinics | Custom · Local (or Group-attached) | Yes, if admin holds all permissions in role & passes non-escalation |
| `layer_3_direct_clinic` | Direct per-clinic role | **2 (Additive allow)** | Single clinic | System / Custom · Local | Yes, if local & admin holds equal/higher scope |
| `layer_2_scim_group` | SCIM-synced clinic group | **2 (Additive allow)** | Single or Selected clinics | IdP-synced · `[Provider]` | **No — Read-only.** Must update membership in `[Provider]` |
| `layer_1_org_default` | Org-wide default staff role | **2 (Additive allow · Baseline)** | Org-wide (all clinics) | System · Local | Role assignment follows org default; edit org default only in Org Settings |

*Engineering rule:* Never short-circuit evaluation in the UI payload when `layer_5_explicit_deny` matches. Always evaluate and return **all 5 layers** so the admin sees both the blocking policy and any overridden allow grants (e.g., `Clinic Lead`).

---

## 2. Non-Color Visual Grammar & Accessibility Tokens

Every authorization state, scope boundary, source type, and risk flag **must** encode meaning through **3 redundant channels**: (1) distinct SVG glyph geometry, (2) explicit text label, and (3) border/pattern or contrast-safe token (WCAG AA: `>= 4.5:1` text, `>= 3:1` icons/borders; verified under Windows High Contrast / `forced-colors` and monochrome).

All inline `<svg>` icons require explicit `width`, `height`, `flex-shrink: 0`, and `aria-hidden="true"` when paired with visible text.

### 2.1 Effective Permission States

| State Key | Glyph | Text Label (Full / Compact Matrix) | Border / Pattern | Meaning & Editability |
|---|---|---|---|---|
| `allow_direct` | Filled check-circle (`✓`) | `Allowed (Direct)` / `✓ Direct` | Solid 1px border | Granted via `layer_3_direct_clinic` or directly assigned `layer_4_custom_role` at this scope. Editable locally if permitted. |
| `allow_inherited` | Link/corner-arrow (`↳`) | `Allowed (Inherited)` / `↳ Inherited` | Solid 1px border | Granted via `layer_1_org_default`, `layer_2_scim_group`, or group-attached custom role. Edit source role/group or `[Provider]`, not this row. |
| `implicit_deny` | Horizontal dash (`—`) | `Not granted` / `— None` | Subtle neutral hairline | Default-deny baseline; no layer grants access at this scope. Grant by assigning an appropriate role. |
| `explicit_deny` | Circle-slash (`⊘`) | `Denied (Policy)` / `⊘ Policy` | Thick 2px double/left-bar border | Blocked by ≥1 `layer_5_explicit_deny` policy; **overrides all allows**. Editable only via governing policy owner/exception flow. |
| `mixed_scope` | Half-filled circle (`◐`) | `Varies by clinic (N of M)` | Dashed 1px border | Shown **only** in `All clinics` summary mode when effective verdict differs across sites. Clicking opens per-clinic breakdown. |

*Secondary layer-row statuses inside the Provenance Inspector:*
- **Overridden allow:** Hollow check + `Allow (Overridden by policy)` — distinguishes an active grant suppressed by Layer 5 from a missing grant, directly preventing *"my Clinic Lead edit didn't save"* tickets.
- **Out of scope:** Dotted target/off-pin icon + `Out of scope — applies to [Clinic B]` — visually distinct from `No grant` and `Denied (Policy)`.
- **No grant:** Dash + `No grant` — layer is in scope but does not include this permission.

### 2.2 Scope Boundary Badges

| Scope | Icon | Text Format | Container Shape |
|---|---|---|---|
| Organization-wide | Globe / grid | `Org-wide · All clinics` | Pill (`999px` radius), solid 1px border |
| Single clinic | Map-pin / clinic | `Clinic · [Clinic Name]` | Rounded rect (`4px`), **3px solid left accent bar** |
| Selected clinics subset | Multi-pin / stack | `Selected clinics (N)` *(button opening clinic list popover)* | Rounded rect (`4px`), dashed 1px border |

### 2.3 Source & Editability Badges

| Source | Icon | Text Format | Visual Distinction |
|---|---|---|---|
| Local system role | User/building | `System · Local` | Solid neutral border |
| Local custom role | Sliders | `Custom · Local` | Solid neutral border |
| SCIM / IdP-synced | Cloud + Padlock | `IdP-synced · [Provider]` | **Dashed border** + padlock + read-only indicator |
| Compliance / deny policy | Shield-slash | `Policy · Locked` *(or `Policy · Editable` for `[Policy Owner]`)* | **2px solid border** + shield |

### 2.4 Lifecycle & Risk Indicators
- `Sensitive` / `High impact`: Warning diamond/shield icon + text (e.g., controlled-substance approvals, role changes, sensitive exports, clinic deletion).
- `Temporary`: Clock icon + text + expiry countdown (`Expires 2026-12-28 17:00 UTC`).
- `Pending`: Envelope/clock icon + text (never rendered identically to `Active`).
- `Stale`: Triangle-alert icon + `Stale — last synced [YYYY-MM-DD HH:MM:SS UTC]`.
- `SoD conflict`: Split-arrows-blocked icon + `Conflict — [Rule Name]`.

---

## 3. Persistent Multi-Tenant Context & Information Architecture

### 3.1 Persistent Top Chrome
Whenever an admin can manage multiple orgs or holds different roles across clinics, keep both cues **always visible** in the top header (never collapsed into an avatar menu):
1. **Active org & clinic switcher:** Displays `[Org Name]` + optional clinic filter + switcher dropdown. Each dropdown row lists the workspace/clinic name **alongside the signed-in admin's role there** (e.g., `[Org Name] — Org Owner`, `[Clinic B] — Read-Only Auditor`). Active item uses checkmark + `aria-current="true"`.
2. **Signed-in user's role badge:** Shows the admin's exact role in the active context (`Org Owner`, `Clinic Manager · [Clinic A]`, etc.).
3. **Role transition & stale-tab safety:** Switching workspaces updates the role badge immediately with an `aria-live="polite"` announcement (e.g., *"Switched to Northside Clinic. Your role is Clinic Manager."*). If the current route does not exist or is unauthorized in the destination context, redirect cleanly to the destination overview—never a raw 403 crash or stale tenant flash. Re-verify permissions server-side on stale-tab form submissions; preserve safe view state and calmly explain any revocation.

### 3.2 Route & Deep-Link State
```text
/orgs/:orgId/members/:memberId/access?clinic=:clinicId|all&perm=:permKey&tab=effective|layers|history&filter=:filterKey
```
Deep-linking lets support and clinic managers share an exact diagnostic view (e.g., `...access?clinic=northside&perm=controlled_substances:approve`).

### 3.3 Screen Layout Blueprint (Desktop `>= 1024px`)

```text
+---------------------------------------------------------------------------------+
| [Org Name v]  Evaluating: [Northside Clinic v]   Your role: [Clinic Manager]    |
| (Optional pinned Support View-As banner or Critical SCIM/Last-Owner Alert bar)  |
+---------------------------------------------------------------------------------+
| Sam Rivera  [Active] [Locum · Part-time] [SCIM-synced]      [Request JIT] [...] |
| sam.rivera@[domain]  ·  Evaluating access for: Northside Clinic (UTC-06:00)     |
| Active layers: [Org: Staff · Local] [🔒 IdP: northside-rvt · [Provider]]        |
|                [Clinic: Clinic Lead · Northside · Local]                        |
|                [Custom: Controlled-Sub Reviewer · Northside · Local]            |
|                [⊘ 1 Deny Policy Active]                                         |
|---------------------------------------------------------------------------------|
| [Effective permissions]   [Assigned layers (5)]   [Access history]              |
|---------------------------------------------------------------------------------|
| Precedence: Explicit deny always overrides allow; otherwise any matching allow  |
| grants access; with no match, access is denied by default.                      |
|                                                                                 |
| [🔍 Check a permission (e.g., approve controlled substances)...]                |
| Filters: [All v] [Resource: All v] [View: By resource | By clinic]              |
|          [ ] Show technical keys   Showing 18 of 18   [Reset filters]           |
+---------------------------------------------+-----------------------------------+
| LEFT PANE: Resource-grouped permissions     | RIGHT PANE: Provenance Inspector  |
| ------------------------------------------- | --------------------------------- |
| CONTROLLED SUBSTANCES                       | Controlled substances:            |
|  View logs             ↳ Inherited  Clinic… | Approve logs         [Sensitive]  |
|  Record dispensing     ✓ Direct     Clinic… | Verdict: [⊘] Denied (Policy)      |
| >Approve logs [Sens]   ⊘ Policy     Locum…  | Winning rule: Explicit deny...    |
|  Export DEA reports    — None       Default |                                   |
|                                             | Contributing layers (5 shown):    |
| PATIENTS & RECORDS                          |  1. L5 Deny · Locum policy [Lock] |
|  View patient charts   ↳ Inherited  Org…    |  2. L4 Custom · Reviewer [Overrd] |
|  ...                                        |  3. L3 Direct · Clinic Lead [Ovr] |
|                                             |  4. L2 SCIM · northside-rvt [IdP] |
|                                             |  5. L1 Org · Staff       [No grt] |
|                                             | Next steps: [Ask approver] [...]  |
|                                             | ▸ Inspect technical rule          |
+---------------------------------------------+-----------------------------------+
```

*Responsive behavior (`< 1024px` or zoomed viewports):* The Provenance Inspector opens as a bottom/side slide-over drawer triggered by selecting a row, keeping `flex-shrink: 0` on drawer header and footer actions and returning keyboard focus to the triggering row on `Escape`/close.

---

## 4. Component-by-Component Specifications

### 4.1 Member Access Header & Conditional Status Strip
- **Identity & context:** Display name, email/member ID, status badge (`Active`, `Pending invite`, `Temporary access`, `Suspended`, `SCIM-synced`), and employment-class attribute **when relevant to policy evaluation** (e.g., `Locum · Part-time`). Do not display unrelated HR metadata.
- **Scope selector (`Evaluating access for`):** Defaults to the clinic the admin navigated from (else the member's primary clinic, or `All clinics summary` if org-wide). Includes explicit timezone next to time-bound access.
- **Active Layer Summary Chips:** One chip per assigned layer, displaying layer name, scope badge, source badge, and padlock when read-only. Clicking a chip opens `Assigned layers` scrolled/focused to that layer (or filters Effective Permissions to permissions touched by that layer).
- **Conditional Banner Slots (ordered worst-first; max 1 critical banner stacked cleanly above secondary nudges):**
  1. **SCIM last-owner removal blocked/quarantined** (persistent, high priority; links to audit event and ownership transfer).
  2. **SCIM sync error or stale directory** (displays `Stale — last synced [YYYY-MM-DD HH:MM:SS UTC]`, safe error summary without tokens/secrets, affected group/user count, troubleshooting link).
  3. **Active SoD conflict** (names the two conflicting capabilities and policy rule; links to resolution).
  4. **Active JIT Temporary elevation** (`Temporary` badge, baseline revert role, exact expiry timestamp with timezone, remaining countdown, reason/ticket, approver, `Revoke now`, bounded `Extend`).
  5. **Pending invite** (`Pending` badge, inviter, sent date, expiry timestamp with timezone, `Resend` / `Revoke` honoring non-escalation).
  6. **Single-owner preventive nudge** (calm, dismissible org-level advisory when org has only 1 active human/break-glass owner).

### 4.2 Quick "Check permission" Lookup & Filter Toolbar
- **Searchable combobox:** Matches plain-language action verbs, resource group names, aliases/synonyms (e.g., *"narcotics"*, *"DEA"*, *"controlled"*, *"co-sign"*), and raw technical scope keys (e.g., `controlled_substances:approve`). Selecting a result immediately selects the row, scrolls it into view, and loads the Provenance Inspector.
- **Filter chips / dropdown:** `All`, `Denied (Policy)`, `Not granted`, `Allowed`, `Overrides & conflicts` *(allows overridden by Layer 5)*, `Sensitive / High impact`.
- **Resource group filter:** Multi-select or dropdown (`Controlled substances`, `Patients & records`, `Appointments`, `Inventory`, `Billing`, `Staff & roles`, `Reports & exports`, `Clinic settings`).
- **View switch:** `By resource` (default) vs `By clinic (scope matrix)`.
- **Technical keys toggle:** Default `OFF`. When `ON`, renders muted monospace scope keys (e.g., `controlled_substances:approve`) as secondary line below the plain-language label.
- **Result feedback:** Live count (`Showing X of Y permissions at [Clinic Name]`) inside `aria-live="polite"` plus `Reset filters` action. Distinguish empty states clearly: *"No permissions match your filters"* (+ `Clear filters`) vs *"No clinics assigned to this member"*.

### 4.3 Primary View Mode A — Resource-Grouped Effective Permissions
- **No checkbox wall on first load.** Render read-only evaluation rows grouped by domain resource.
- **Action ordering within each group:** Lowest → highest risk: `View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`.
- **Plain-language verb labels first:** e.g., `Approve controlled-substance logs`, `Export controlled-substance reports`. Append `Sensitive` icon+text badge on high-impact permissions.
- **Columns (4 crisp columns, zero horizontal clipping at `1280px`):**
  1. `Permission` (plain-language label + optional `Sensitive` badge + optional secondary tech key)
  2. `Effective access` (icon + label from §2.1)
  3. `Deciding source & scope` (single line: e.g., `Locum policy · Org-wide` or `Clinic Lead · Northside`)
  4. `Action` (`Inspect` chevron; full row acts as accessible selection target with visible focus ring + left border highlight on selected row, not color tint alone).
- Show a subtle `Overridden (N)` micro-tag in column 3 whenever `explicit_deny` overrides one or more allows—teaches the manager *before* they even open the row that a role grant exists underneath.

### 4.4 Primary View Mode B — By Clinic Scope Boundary Matrix
Designed specifically to verify *"Which clinics can Sam do this at, and where is he blocked?"* without color alone.
- **Rows:** Resource groups (collapsible; defaults to `Controlled substances` + groups with differences or overrides expanded, or pinned permissions matching search).
- **Columns:** Sticky left `Permission` column + one column per clinic (header shows `[Clinic Name]`, site code, and compact assigned clinic-role label such as `Clinic Lead` or `No direct role`).
- **Large org scaling (starting point: `> 10` clinics):** Add clinic search input, `Assigned clinics only` toggle, `Has differences / denies only` toggle, `Region` filter, and horizontal pagination/sticky scroll strip with left/right arrows.
- **Cell encoding:** Compact icon + text (never bare colored dots): `✓ Direct`, `↳ Inherited`, `— None`, `⊘ Policy`. Activating any cell switches the Provenance Inspector to `(permission, clinic)` and pins the clinic name in the inspector header.
- **Cross-clinic check:** If Sam is allowed at `[Clinic B]` and blocked at `[Clinic A]`, the clinic-scope column headers and cell labels immediately reveal the boundary with text + symbols.

### 4.5 Provenance Inspector — Worked Example (Sam's Ticket)

*Illustrative scenario:* Clinic manager opens Sam Rivera's record after assigning `Clinic Lead` at `Northside Clinic` and asks why Sam still cannot approve controlled-substance logs.

1. **Verdict Header**
   - Resource & action: `Controlled substances → Approve logs` (`[Sensitive]`)
   - Inspected scope: `[Clinic pin] Northside Clinic` *(with inline link: `Compare across all clinics`)*
   - Verdict badge: **`[⊘] Denied (Policy)`** (thick double/left border + text + icon)
   - Plain summary: *"Sam cannot approve controlled-substance logs at Northside Clinic."*
2. **Winning Rule Callout**
   - *"Blocked by **Locum — No Controlled-Substance Approvals** (Layer 5 explicit deny policy, Org-wide). This policy overrides **2 matching allow grants**: `Clinic Lead` (direct assignment) and `Controlled-Sub Reviewer` (secondary custom role)."*
3. **All 5 Contributing Layers (Precedence order: Highest → Lowest; all shown)**

| Order & Layer | Rule / Role Name | Scope | Source | Effect | Editability / Action |
|---|---|---|---|---|---|
| **Priority 1 · Layer 5** Explicit deny policy | `Locum — No Controlled-Substance Approvals` *(Condition: `Locum · Part-time`)* | `[Globe] Org-wide · All clinics` | `Policy · Locked` | **`[⊘] Deny`** *(Winning rule)* | `Read-only — managed by [Policy Owner]`. Link: `View policy` *(or redacted wording if confidential; see §7)*. |
| **Priority 2 · Layer 4** Secondary custom role | `Controlled-Sub Reviewer` | `[Pin] Clinic · Northside Clinic` | `Custom · Local` | `[✓] Allow` *(Overridden by Layer 5)* | `Edit assignment` *(inline note: editing will not unblock while Layer 5 applies)*. |
| **Priority 2 · Layer 3** Direct per-clinic role | `Clinic Lead` | `[Pin] Clinic · Northside Clinic` | `System · Local` | `[✓] Allow` *(Overridden by Layer 5)* | `Edit clinic role` *(inline note: active grant, overridden by Layer 5)*. |
| **Priority 2 · Layer 2** SCIM-synced clinic group | `idp-northside-rvt` → `Registered Vet Tech` | `[Pin] Clinic · Northside Clinic` | `[🔒] IdP-synced · [Provider]` | `[—] No grant` | `Read-only — managed in [Provider]`. Copy group ID icon. |
| **Priority 2 · Layer 1** Org-wide default staff role | `Clinic Staff` | `[Globe] Org-wide · All clinics` | `System · Local` | `[—] No grant` | `View org default` *(hidden/read-only if not Org Admin)*. |

   *(Edge case: If multiple Layer 5 explicit deny policies match, list **every** matching policy as separate rows under Layer 5 so removing one doesn't leave admins mystified by a second active block. Any role assigned only at another site renders with `Out of scope — applies to [Clinic B]`.)*

4. **Concrete Next Action Panel**
   - Suppress/disable any misleading *"Grant role to fix"* CTA when Layer 5 is active, explaining: *"Adding another role will not enable this action while `Locum — No Controlled-Substance Approvals` is active."*
   - Provide context-appropriate actions (placed outside any `aria-describedby` target):
     - **One-off handoff (preferred for urgent logs):** `Ask an eligible approver to sign a log` — avoids permanent privilege escalation.
     - **Attribute / policy fix:** `Request policy exception` (time-bound, reason/ticket required, routed to `[Policy Owner]`) and/or guidance: *"If Sam is no longer a part-time locum, update employment status in `[HR/IdP]`."*
   - For **`Not granted` (implicit deny)** outcomes instead of Layer 5: show `Assign role with this permission` (if admin can grant without escalation) or `Request temporary access` (JIT) / `Ask an approver`.
5. **Optional Technical Disclosure (`Inspect technical rule` — collapsed by default)**
   - Reveals monospace JSON: `permission_key`, `evaluation_trace_id`, `evaluated_at` (ISO-8601 UTC), `scim_sync_version`, matched `policy_id` and condition expression, `role_ids`, and `clinic_id`.

### 4.6 Assigned Layers Tab (Explicit Local vs External Boundary)
Group assignments into **two visually separated sections** so admins never confuse what Bramblecare owns with what `[Provider]` or `[Policy Owner]` owns:

1. **Externally Managed & Locked (Read-Only)**
   - **SCIM Health Strip (Layer 2):** Connection status (`Connected` / `Stale` / `Error`), last received sync timestamp (`YYYY-MM-DD HH:MM:SS UTC`), provisioning endpoint/token health (no secrets), link to sync job logs.
     - *Protocol-accurate control:* **Standard SCIM 2.0 is push-based.** Do **not** render a fake `Sync now` pull button on a push-only SCIM integration. Instead display: *"Updates are pushed automatically from `[Provider]`. To re-push Sam's groups, run provisioning in `[Provider]`."* (Reserve `Sync now` strictly for pull-based connectors.)
   - **SCIM Group Cards (Layer 2):** Role dropdown locked read-only with padlock + plain explanation: `Synced from [Provider] group "idp-northside-rvt". Update membership in [Provider] to change this role.`
   - **Explicit Deny Policies (Layer 5):** Policy name, scope badge, condition summary (e.g., `Applies to Locum · Part-time`), owner (`[Policy Owner]`), effective date, `View policy` / `Request exception`.
2. **Locally Managed in Bramblecare**
   - **Org-Wide Default Staff Role (Layer 1):** Role card with `View` (links to Org Settings if authorized; explains changing org default affects every member).
   - **Direct Per-Clinic Role Assignments (Layer 3):** Per-clinic rows tagged `Local — not managed by [Provider]` with explicit edit/remove controls (staged draft, never auto-save!).
   - **Secondary Custom Roles (Layer 4):** Cards showing scope, source (`Custom · Local`), assigned count, 1-line summary, `View` / `Edit assignment` / `Remove` (staged draft). Remind admins that **local grants and external guests are NOT overwritten—and may not be auto-deprovisioned—by SCIM group updates**.
   - **Temporary (JIT) Grants:** Distinct card section when present with expiry countdown (UTC), baseline revert role, reason/ticket, approver, `Revoke now`, bounded `Extend`.

---

## 5. Safeguards, Editing Flows, SCIM Drift & Lifecycle Rules

### 5.1 Explicit Save & Blast-Radius Previews
- **Never auto-save** edits to live member assignments or shared roles. Stage changes in draft mode with a sticky footer bar: `Unsaved changes (N)` · `Discard draft` · specific action button (e.g., `Apply access changes`, `Update clinic role` — never generic `OK` or `Save`).
- **Member-level preview** (Layer 3 / Layer 4 assignment edits): Show exact **before-and-after effective-permission delta** at the affected clinic(s), flagging:
  - Newly granted `Sensitive` permissions.
  - Any added permission that remains **blocked by Layer 5 explicit deny** (warn inline before saving!).
  - Any **SoD conflict** introduced across all 5 layers (permanent, temporary, or SCIM-inherited).
- **Shared-role preview** (editing Layer 1 or Layer 4 role definitions): Require a pre-save summary showing:
  1. Exact added/removed permission counts and plain-language names (marking `Sensitive` additions & prerequisite removals).
  2. Exact counts of affected **active human members**, **service accounts / machine integrations**, and **pending invitations** (never hide service accounts!).
  3. Timing & reversibility (`Applies immediately` or `within [token TTL]`; restorable by re-editing).

### 5.2 Confirmation Friction Ladder

| Impact Level | Bramblecare Example | Required Confirmation |
|---|---|---|
| **Low / unused** | Removing an unused Layer 4 custom role; discarding a draft | Compact inline confirmation naming the role and specific verb |
| **Moderate / live** | Changing Sam's direct `Clinic Lead` assignment; toggling non-sensitive permissions on an assigned role | Review dialog/banner showing exact diff, clinic scope, affected counts, and Layer 5 override warnings |
| **High / broad** | Elevating to `Org Owner`/`Org Admin`, granting sensitive controlled-substance exports, editing a role held by many users/services | Full blast-radius modal listing high-risk changes, optional/recommended reason field, and **type-to-confirm** exact role or org name for destructive/irreversible changes |
| **Critical / regulated** | Transferring org ownership, overriding an SoD conflict, creating a Layer 5 compliance exception, disabling SCIM enforcement | Step-up re-authentication and/or dual-admin approval (delegate auth mechanism to authentication UX) |

### 5.3 Custom Roles, Dependencies, Non-Escalation & Role Deletion
- **Role catalog sizing:** Show role summary cards (name, source badge, assigned count, 1-line summary, `View`/`Edit`) and shift to a compact table at roughly `10+` custom roles. Add search + filters (`Changed`, `Granted only`) in role drawers with roughly `15+` permissions.
- **Deny-by-default custom roles (Layer 4):** New custom roles start with **zero** permissions checked. Offer optional narrow starter presets (e.g., *Read-only Compliance Auditor*)—never clone Org Owner/Admin by default. Built-in system roles remain immutable.
- **Permission dependencies:** Checking `Approve controlled-substance logs` auto-enables the strictly narrower prerequisite `View controlled-substance logs` with inline note: `Auto-enabled — required by Approve controlled-substance logs`. Unchecking a prerequisite while dependents remain active triggers an inline warning listing affected dependents to confirm clearing together (or keeps toggle locked until cleared). Never auto-escalate to broader write/admin/cross-resource rights.
- **Non-escalation & self-elevation:** Admins cannot assign or modify roles containing permissions they do not personally hold (`Unavailable — requires higher role`), nor expand their own role or remove their own explicit deny without higher-authority approval.
- **Deleting/retiring an assigned role:** Block instant deletion; display exact counts of **active members, service accounts, and pending invites**; require selecting a replacement role defaulting to a **lower-privilege fallback** (never higher); state clearly whether pending invites move to the replacement or are cancelled. Soft-delete/archive retired roles so audit history stays intact.

### 5.4 SCIM 2.0 Edge Cases
- **Last-owner drop / demotion:** If an incoming SCIM push would remove/downgrade the final active human/break-glass Org Owner (pending invites and suspended accounts do **not** count), **quarantine/block that update**, preserve the existing owner, show a persistent high-priority alert banner, and log `Blocked last-owner removal`.
- **Deleted, renamed, or unmapped group:** Flag with exact affected member count; do **not** silently strip access. Offer explicit resolution: `Remap to another group`, `Convert to local assignment` (with confirmation), or `Remove synced role`.
- **Sync error / stale directory:** Keep displaying last-known-good state labeled `Stale — last synced [timestamp UTC]` rather than wiping roles. Mask tokens/secrets in error text.
- **Manual sole-owner & self-demotion guard:** Block removing/demoting/suspending the last active owner in UI, linking directly to `Transfer ownership` / `Promote another member to Owner`. Self-demotion (even when other owners exist) requires a distinct warning that the admin will immediately lose console access.

### 5.5 JIT Elevation, SoD & Support Impersonation
- **Just-in-time (JIT) temporary access:** Starting-point window `1–24 hours` with bounded cap. Required fields: target role, clinic scope, duration/expiry (with timezone), plain-language reason/ticket ID, approver (no self-approval). Reverts automatically to baseline role with an automated audit event. *Important:* JIT role elevation does **not** bypass Layer 5 compliance explicit deny policies; that requires a separate dual-approved compliance exception.
- **Separation of Duties (SoD):** Check conflicts inline across **all 5 layers** (including SCIM-inherited and JIT) before save—e.g., `[SoD: Controlled-Substance Dual Control]` preventing one account from holding both dispensing entry and independent reconciliation sign-off. Block by default; emergency exception requires suspending the conflicting role, reassigning, or secondary approval with logged reason and expiry.
- **Support impersonation ("view as"):** High-contrast pinned full-viewport banner showing acting support agent, impersonated user, org/clinic context, `Read-only` (default) vs `Write-enabled` mode, remaining timeout (starting point: `30–60 minutes`), consent/ticket ID, and one-click `Exit view-as`. All actions write **dual-actor** audit entries.

---

## 6. Append-Only Audit Log Integration (`Access history` Tab)

- **Header framing:** Shield/lock icon + `Append-only log — records cannot be edited or deleted`. Never include `Edit`, `Delete`, or `Clear log` actions. State retention factually as `Retained per [Retention Policy]`.
- **Toolbar:** Search, filters (`Actor`, `Event type`, `Source`, `Target / Role`, `Clinic`, `Date range`), active-filter chips + `Reset filters`, **Export CSV** and **Export JSON** (explicitly noting when export reflects active filters).
- **Required fields (tabular numerals `font-variant-numeric: tabular-nums`):**
  - **Timestamp:** Full date + explicit timezone (`2026-12-27 18:20:04 UTC`; optional local equivalent on secondary line/hover). Never bare clock times.
  - **Actor (typed):** Human admin (`Name · email/ID`), `SCIM Sync — [Provider]`, `System — temporary access expired`, masked service account/API token, or **Impersonation dual-actor**: `Support Agent (acting as Admin Name)` with icon+text badge.
  - **Action:** Plain-language summary (e.g., `Assigned direct clinic role`, `Blocked last-owner removal`, `Evaluated access exception`) + optional secondary machine key.
  - **Target & scope:** Member / role / policy / group mapping + clinic scope.
  - **Source badge:** `Admin UI`, `SCIM`, `API`, or `System`.
- **Split-view table + detail inspector:** Keyboard-navigable newest-first rows (selected row uses left accent border + `aria-selected`, not tint alone). Inspector shows metadata, request/sync ID, reason/ticket reference, **plain-language before-and-after diff** using explicit symbols + text (`+ Added`, `- Removed`, `Before → After`), affected counts, and collapsed `Raw JSON payload` toggle.
- **Empty states:** Separate *"No access events recorded for Sam yet"* from *"No events match your current filters"* (+ `Clear filters`).

---

## 7. Hide vs Disable vs Read-Only & ARIA Contract

| Situation | Treatment | Example & Rationale |
|---|---|---|
| Admin-only area or irreversible destructive action irrelevant to user's job | **Hide** | Delete org or edit org SCIM config for a clinic-level manager. Avoids clutter & false discovery. |
| Expected workflow action blocked by permission or Layer 5 policy | **Disable with explanation** (`aria-disabled="true"`) + sibling handoff/request button | `Approve log` button in controlled-substance log view for Sam; preserves spatial mental model and explains *why*. |
| Entire view is read-only for the user's role | **Upfront read-only mode** | Read-only compliance auditor viewing member access: plain text values + subtle `View only` banner, no wall of greyed inputs. |
| Plan-gated feature | **Disable or inline gate** | Enterprise compliance exception workflow not in current tier; truthful next step, no deceptive upsell. |
| Action blocked by confidential policy or invisible site | **Hide or neutral redaction** | If viewer cannot inspect a Layer 5 policy's internals, show: `Blocked by organization compliance policy — contact [Policy Owner]`. Never leak secret clinic names, rule logic, or private admin emails. |

*Distinguish the three unavailability causes clearly in copy:*
1. **Missing permission / policy:** *"Blocked by `Locum — No Controlled-Substance Approvals` policy."*
2. **Workflow / lifecycle state:** *"Log already co-signed and locked for editing."*
3. **Plan / entitlement gate:** *"Available on [Enterprise Compliance] plan."*

### Accessible Markup Pattern (Disabled Action + Sibling CTA)
```html
<div class="action-row">
  <!-- Keep focusable with aria-disabled; guard click/Enter/Space in JS. Never native disabled. -->
  <button
    type="button"
    aria-disabled="true"
    aria-describedby="approve-block-reason"
  >
    Approve controlled-substance log
  </button>

  <!-- Explanation element contains plain text ONLY — no interactive buttons nested inside -->
  <p id="approve-block-reason" class="helper-text">
    Blocked by policy: Locum — No Controlled-Substance Approvals.
  </p>

  <!-- Sibling action buttons MUST live OUTSIDE the aria-describedby target -->
  <button type="button">Ask an eligible approver</button>
  <button type="button">Request exception</button>
</div>
```
Additional rules:
- Never leave dead `<a href>` links styled disabled (omit `href` or use `<button aria-disabled="true">`).
- Use HTML `readonly` **only** for selectable/copyable text fields (e.g., SCIM group ID), never to fake missing permissions on action buttons.
- Move/restore focus cleanly if a live permission revocation removes an element mid-view.
- Zero hover-only lock explanations: every lock icon exposes visible text or focus-accessible popover/disclosure via button.

---

## 8. UI-Facing API Response Contract (Illustrative Shape)

Represents what the Effective Permissions Inspector consumes from the evaluation endpoint (not backend policy engine code):

```json
{
  "subject": {
    "member_id": "mem_sam_01",
    "display_name": "Sam Rivera",
    "status": "active",
    "policy_attributes": ["locum_part_time"]
  },
  "scope": {
    "mode": "clinic",
    "clinic_id": "cln_northside",
    "clinic_name": "Northside Clinic",
    "timezone": "America/Chicago"
  },
  "permission": {
    "key": "controlled_substances:approve",
    "resource_group": "Controlled substances",
    "label": "Approve controlled-substance logs",
    "risk_level": "sensitive"
  },
  "verdict": "explicit_deny",
  "has_overridden_allows": true,
  "winning_layer_id": "layer_5_explicit_deny",
  "winning_summary": "Blocked by Locum — No Controlled-Substance Approvals (Org-wide policy), overriding Clinic Lead and Controlled-Sub Reviewer.",
  "evaluation_trace_id": "trc_9f8a21",
  "evaluated_at_utc": "2026-12-27T23:20:04Z",
  "scim_health": {
    "provider": "[Provider]",
    "protocol": "scim_2_0_push",
    "status": "connected",
    "last_synced_at_utc": "2026-12-27T22:55:10Z"
  },
  "layers": [
    {
      "layer_id": "layer_5_explicit_deny",
      "priority_rank": 1,
      "source_type": "policy",
      "source_label": "Policy · Locked",
      "rule_name": "Locum — No Controlled-Substance Approvals",
      "redacted": false,
      "scope_type": "org_wide",
      "scope_label": "Org-wide · All clinics",
      "effect": "deny",
      "is_winning": true,
      "is_overridden": false,
      "editable": false,
      "edit_reason": "Managed by [Policy Owner]",
      "technical_rule": { "policy_id": "pol_locum_cs", "condition": "member.employment_type == 'locum_part_time'" }
    }
  ],
  "next_actions": [
    { "type": "handoff", "label": "Ask an eligible approver to sign a log", "enabled": true },
    { "type": "request_exception", "label": "Request policy exception", "enabled": true }
  ],
  "conflicts": []
}
```

### Loading, Error & Boundary Edge Cases
- **Loading state:** Show per-pane skeletons (`aria-busy="true"`). Never flash `Not granted` before evaluation completes.
- **Evaluation outage / error:** Fail closed visually—display `Unable to verify effective access — retry` with alert icon; never render a stale `Allowed` badge without a `Stale` warning or fall back silently to allowed.
- **Member with 0 clinics assigned:** Show `No clinic assignments yet` with Org-wide default evaluation still inspectable, plus `Assign to a clinic` (if authorized).
- **Suspended member:** Pin `Suspended` status banner; show historic/configured layers marked `Inactive while suspended`, effective verdict `Not granted` (access blocked by account status, distinct from policy deny).
- **Cross-clinic mismatch:** `Clinic Lead` assigned only to `[Clinic B]` while viewing `[Clinic A]` displays `Out of scope — applies to [Clinic B]`, preventing false assumptions.
- **Confidential Layer 5 policy:** When `redacted: true`, omit rule condition, policy name, and technical disclosure from the API response—render only neutral wording (`Blocked by organization compliance policy — contact [Policy Owner]`).

---

## 9. QA & Engineering Acceptance Criteria

- [ ] Opening `...access?clinic=northside&perm=controlled_substances:approve` for Sam immediately shows **`[⊘] Denied (Policy)`**, names the winning Layer 5 policy, **and** displays both overridden allow grants (`Clinic Lead`, `Controlled-Sub Reviewer`) with `Overridden` labels rather than short-circuiting.
- [ ] All 5 layers display explicit scope badge, source badge, editability indicator, and effect using **icon + text label + border style** (passes monochrome & `forced-colors` inspection).
- [ ] Switching to `By clinic` renders non-color-only cells and `Varies by clinic (N of M)` in `All clinics` summary when access differs across sites.
- [ ] SCIM-synced Layer 2 assignments render locked read-only with `[Provider]` name and group ID, with **no** misleading pull-style `Sync now` button on push-only SCIM 2.0.
- [ ] Local Layer 3/4 edits stage in draft mode with explicit Save, blast-radius / before-after delta preview (including Layer 5 override warnings & SoD checks), and never auto-save.
- [ ] Raw scope tokens (e.g., `controlled_substances:approve`) stay hidden behind `Show technical keys` toggle by default; all primary labels use plain-language resource-grouped verbs ordered lowest → highest risk.
- [ ] Disabled/locked controls remain keyboard-focusable (`aria-disabled="true"`), link to plain explanations via `aria-describedby`, and place sibling action buttons outside the described element.
- [ ] Audit log is append-only (zero Edit/Delete/Clear controls), uses full UTC timestamps (`tabular-nums`), typed actors including dual-actor impersonation, plain-language `+ Added` / `- Removed` diffs, and CSV/JSON export.
- [ ] Backend independently enforces every verdict, scope check, non-escalation guard, SoD block, SCIM last-owner quarantine, and confidential policy redaction.
