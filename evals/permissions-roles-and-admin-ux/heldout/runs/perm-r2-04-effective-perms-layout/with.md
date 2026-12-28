# Bramblecare — Member Access & Effective-Permissions UX Specification

**Tier & assumptions:** Regulated multi-tenant enterprise B2B SaaS (multi-site veterinary operations, controlled-substance compliance, push-based SCIM 2.0 provisioning). Assuming customers run 1+ legal organizations containing multiple clinics, compliance policies may target account attributes (e.g., `part_time_locum`), and retention windows, clinic counts, and IdP names are customer-configured (shown as `[placeholder]` in spec prose; concrete illustrative data is used in the *Sam Rivera* UI wireframe below).

> **Hard boundary:** Every hide, disable, lock, and validation rule in this spec is UX guidance only. Backend APIs must independently enforce tenant isolation, role/permission authorization, non-escalation, separation of duties (SoD), last-owner protection, and policy immutability on every request.

---

## 1. Goals & Success Criteria

1. **Instant verdict:** An admin answers *"Can Sam approve controlled-substance logs at Oakridge Clinic, and why?"* in **< 10 seconds** from one screen without opening five separate settings pages.
2. **Zero color-only signals:** Every effective state, layer effect, diff marker, lock state, and scope boundary passes full **grayscale verification** via icon + text label + border/surface treatment.
3. **Unambiguous ownership:** Externally managed (SCIM), compliance-enforced (explicit deny), and locally editable layers are visually and structurally segregated so admins never fight silent sync overwrites.
4. **Safe blast radius:** No silent auto-saves, no privilege escalation, no sole-owner lockouts, and one-off handoffs prioritized over permanent elevation.

**Suggested success metrics (starting-point targets):** reduction in support tickets tagged `permissions/why-blocked`, median time from page load to `Copy diagnostic summary` or `Ask an approver`, and zero silent SCIM overwrite complaints.

---

## 2. Authorization & Precedence Model

### 2.1 Canonical Precedence Rule
Render this exact single-sentence rule wherever layers combine (header tooltip/banner helper, provenance inspector, and scope matrix caption):

> **Explicit deny always overrides allow. Otherwise, any matching allow grants access at that scope. With no matching grant, access is denied by default.**

### 2.2 The Five Evaluation Layers

Always preserve Bramblecare's canonical layer numbers (`1`–`5`), but display them in **highest-authority-first evaluation order (`5 → 4 → 3 → 2 → 1`)** inside the provenance inspector so the winning layer appears immediately beneath the verdict.

| Layer | Name | Typical scope | Source badge | Editable on member screen? | Notes |
|---|---|---|---|---|---|
| **5** | Explicit deny policies | Org-wide, clinic group, single clinic, or attribute rule (e.g., `employment_type = part_time_locum`) | `Compliance policy` | **No** (locked; editable only in Security/Compliance Policies by Policy Owner) | Beats every allow across Layers 1–4. |
| **4** | Optional secondary custom role | Single clinic or org-wide (must be explicitly tagged) | `Local · Custom` | **Assignment only** (subject to non-escalation & SoD); role definition edited in Roles catalog | Custom roles are created **deny-by-default** (0 permissions selected initially). |
| **3** | Direct per-clinic role assignment | Single clinic (one card per clinic assignment) | `Local · Direct` | **Yes** (subject to non-escalation, SoD, last-owner, and staged explicit Save) | Coexists with Layer 2; never silently overwritten by SCIM. |
| **2** | SCIM-synced clinic group | Named clinic(s) or org per mapping | `IdP-synced · [Provider]` | **No — locked read-only** | Push-based SCIM 2.0. Changes must happen in `[Provider]` group membership. |
| **1** | Organization-wide default staff role | Organization (`All clinics`) | `Local · System default` | **No on member screen** (links to Org Settings → Default role if actor has permission) | Baseline grant for every active member unless overridden by Layer 5. |

### 2.3 Four Effective Permission States (Non-Color-Only Encoding)

| State | Icon (`16×16` SVG, `aria-hidden="true"`) | Visible text label | Border / geometry cue | Semantic tint (supplemental only) |
|---|---|---|---|---|
| **Allowed (Direct)** | Filled check-circle (`✓`) | `Allowed (Direct)` | `1px solid` border | Calm positive green |
| **Allowed (Inherited)** | Corner-down-right link (`↳`) | `Allowed (Inherited)` + source tag (e.g., `via Layer 3`) | `1px solid` border | Neutral slate/blue |
| **Not granted** *(implicit deny)* | Minus-circle (`–`) | `Not granted` | `1px dashed` border | Muted neutral gray |
| **Denied (Policy)** *(explicit deny)* | Slash/ban-circle (`⊘`) | `Denied (Policy)` | `2px solid` border + `4px` left stripe | High-contrast crimson/brick |

**Modifiers (layered alongside state label, never replacing it):**
- **Temporary / JIT grant:** Clock icon + `Temporary · Expires YYYY-MM-DD HH:MM UTC` (reverts to named baseline role automatically).
- **Multi-clinic mixed summary** (only when scope selector is `All clinics`): Split icon + e.g., `Mixed · Allowed in 4, Denied (Policy) in 1, Not granted in 1` — never collapse mixed clinics to a single check or block.
- **High-impact / Sensitive permission:** Alert-shield icon + `Sensitive` badge (e.g., controlled-substance approvals, bulk patient exports, role changes, clinic deletion).

---

## 3. Data Contract (Frontend View Model / API Response)

Single endpoint backing the screen: `GET /api/v1/orgs/:orgId/members/:memberId/effective-access?clinicId=:clinicId|all&perm=:permKey`

```ts
type SourceKind = 'local_system' | 'local_direct' | 'local_custom' | 'scim_idp' | 'compliance_policy';
type EffectiveVerdict = 'allow_direct' | 'allow_inherited' | 'implicit_deny' | 'explicit_deny' | 'mixed';
type LayerEffect = 'allow' | 'deny' | 'no_grant' | 'not_applicable' | 'not_assigned';

interface MemberEffectiveAccessDTO {
  tenant_context: {
    org_id: string;
    org_name: string;
    active_clinic_id: string | 'all';
    actor_role_label: string;          // Persistent header badge
    actor_is_impersonating: boolean;
    impersonation?: {
      acting_admin_name: string;
      mode: 'read_only' | 'write_enabled';
      expires_at_utc: string;          // ISO-8601 UTC
      ticket_id: string;
    };
  };
  member: {
    id: string;
    display_name: string;
    email: string;
    status: 'active' | 'pending_invite' | 'suspended' | 'temporary_access';
    account_attributes: Array<{ key: string; label: string; drives_policy: boolean }>; // e.g. "Part-time locum"
    is_last_active_owner: boolean;
    is_scim_managed: boolean;
    scim_provider_name?: string;       // e.g. "Okta"
  };
  precedence_rule: string;
  scim_health?: {
    provider_name: string;
    protocol: 'scim_2_push' | 'pull_connector';
    status: 'healthy' | 'stale' | 'error' | 'group_unmapped' | 'last_owner_quarantined';
    last_successful_sync_utc: string;  // Full ISO UTC
    last_error_summary?: string;       // Sanitized; no tokens/secrets
    affected_member_count?: number;
    mapping_url?: string;
  };
  clinics: Array<{ id: string; name: string; code: string }>;
  layers: AccessLayerDTO[];            // Ordered 5 -> 1 in API or sorted by layer_number desc
  effective_permissions: EffectivePermissionDTO[];
  actor_capabilities: {                // UX hints only — never trusted by backend
    can_edit_direct_roles: boolean;
    can_assign_custom_roles: boolean;
    can_request_exception: boolean;
    can_initiate_handoff: boolean;
    can_inspect_technical_rules: boolean;
    can_view_org_default_settings: boolean;
    can_view_audit_log: boolean;
  };
}

interface AccessLayerDTO {
  layer_id: string;
  layer_number: 1 | 2 | 3 | 4 | 5;
  layer_type: 'org_default' | 'scim_group' | 'direct_clinic_role' | 'secondary_custom_role' | 'explicit_deny_policy';
  name: string;                        // e.g. "Clinic Lead", "Locum Controlled-Substance Hold"
  summary: string;                     // Plain-language one-liner
  source_kind: SourceKind;
  provider_name?: string;
  external_group_name?: string;
  external_group_id?: string;
  scope_type: 'org_wide' | 'clinic_set' | 'single_clinic' | 'account_attribute';
  scope_clinic_ids: string[];          // Empty when org_wide or attribute-only
  scope_label: string;                 // e.g. "Oakridge Clinic only", "All 6 clinics"
  condition_prose?: string;            // e.g. "Applies when account type is Part-time locum"
  is_local_override_alongside_scim: boolean;
  is_locally_editable: boolean;
  locked_reason?: string;              // Shown inline, never hover-only
  edit_route?: string;
  policy_owner_label?: string;         // Team/role label only — avoid leaking private emails
  expires_at_utc?: string;             // Present for temporary/JIT grants
  reverts_to_role_name?: string;
  approver_label?: string;
  jit_reason?: string;
}

interface EffectivePermissionDTO {
  permission_key: string;              // Secondary metadata / API dev toggle only
  resource_group: string;              // e.g. "Controlled substances"
  action_label: string;                // Plain verb phrase: "Approve controlled-substance logs"
  risk_order: number;                  // 1=View, 2=Create, 3=Edit, 4=Approve, 5=Export, 6=Delete
  is_sensitive: boolean;
  verdict: EffectiveVerdict;
  winning_layer_id?: string;           // Null for implicit_deny or mixed
  winning_reason_prose: string;        // Plain sentence answering "why?"
  clinic_breakdown: Array<{            // Always populated for multi-site verification
    clinic_id: string;
    clinic_name: string;
    verdict: Exclude<EffectiveVerdict, 'mixed'>;
    winning_layer_id?: string;
  }>;
  contributing_layers: Array<{
    layer_id: string;
    layer_number: 1 | 2 | 3 | 4 | 5;
    effect: LayerEffect;
    status_vs_verdict: 'winner' | 'overridden' | 'supporting' | 'not_applicable' | 'inactive';
    note_prose: string;                // e.g. "Overridden by Layer 5 explicit deny"
  }>;
  prerequisites: Array<{ permission_key: string; action_label: string; satisfied: boolean; via_layer_number?: number }>;
  dependents: Array<{ permission_key: string; action_label: string; active: boolean }>;
  next_action:
    | { kind: 'edit_layer'; label: string; layer_id: string }
    | { kind: 'handoff_approver'; label: string; target_scope_label: string }
    | { kind: 'request_exception'; label: string; policy_name: string }
    | { kind: 'view_scim_mapping'; label: string; external_group_name: string }
    | { kind: 'contact_policy_owner'; label: string; owner_label: string }
    | { kind: 'none' };
  technical_rule_json?: Record<string, unknown>; // Omitted unless can_inspect_technical_rules === true
}
```

**Backend rule:** Redact confidential policy names, internal org structures, or private admin identities when `actor` lacks scope visibility; return neutral text (`Restricted by an organization compliance policy. Contact your Organization Admin.`).

---

## 4. Information Architecture & Route Structure

- **Deep-linkable URL:** `/org/:orgId/members/:memberId/access?clinic=:clinicId|all&perm=:permissionKey&tab=effective|layers|matrix|history`
  - Support tickets can link straight to a clinic + diagnosed permission so managers land with the provenance inspector already open.
- **Persistent Top Chrome (all pages):**
  1. Active **Organization** name + switcher listing every org the signed-in user belongs to alongside their role in each (e.g., `Bramble Vet Group · Org Admin`, `Northside Relief · Viewer`).
  2. Active **Clinic** scope switcher (`All 6 clinics (compare)` or specific clinic). Switching org or clinic immediately updates the **role badge**, announces via `aria-live="polite"`, and redirects cleanly to the landing dashboard if the current admin route is unauthorized in the destination tenant (never a raw 403 crash or stale cross-tenant rows).
  3. **Signed-in actor's current role badge** in the active org/clinic (e.g., `Your role: Org Admin`).
  4. **Support Impersonation Banner** *(only when active)*: full-width high-contrast sticky strip pinned above top chrome naming `Viewing as [Target User] in [Org] · Read-only · Expires in 24m (2026-12-27 23:45 UTC)` + ticket ID + prominent one-click `Exit view-as`. Default to read-only inspection; write-capable view-as requires consent/emergency ticket, short timeout (starting point: 30–60 min), and dual-actor logging.

- **Page Structure — 4 Tabs inside Member Access:**
  1. **`Effective permissions`** *(default)*: Diagnostic "Check permission" lookup + resource-grouped permission list + split-pane 5-layer Provenance Inspector.
  2. **`Assigned layers`**: 5-layer summary cards explicitly grouped into **Externally managed (IdP)**, **Compliance-enforced (Policies)**, and **Locally managed (Bramblecare)** — never a raw checkbox wall on load.
  3. **`Scope matrix`**: Clinic × Permission comparison table answering *"Why does this work at Cedar Creek but not Oakridge?"*
  4. **`Access history`**: Member-scoped append-only audit log with filters, before/after plain-language diffs, and CSV/JSON export.

---

## 5. Detailed Component Specifications

### 5.1 Member Access Header
- **Identity & Status:** Name, email, avatar/initials, status badge (`Active`, `Pending invite`, `Temporary access`, `Suspended`), and SCIM badge (`SCIM · Okta`) when externally synced.
- **Policy-Driving Attribute Pills:** Prominently display any member attribute evaluated by Layer 5 (e.g., `Account type: Part-time locum` with subtle info text `Used by 1 compliance policy`).
- **Role/Group Summary Strip:** Compact chips showing each active layer assignment tagged with **scope** and **source** (e.g., `Org default: Clinic Staff · All clinics · Local`, `Okta: bc-oakridge-techs · Oakridge`, `Direct: Clinic Lead · Oakridge · Local`, `Policy: Locum Hold · All clinics · Protected`). Max 4 chips visible, then `+N more` link jumping to `Assigned layers`.
- **Preventive Advisories (contextual, non-blocking unless critical):**
  - Single-owner org advisory (calm note recommending a second active Owner or break-glass Owner).
  - SCIM quarantine alert if an incoming push tried to remove the last active Owner (persistent high-priority banner with `Review blocked sync` action).
  - SCIM health alert (`Stale — last synced YYYY-MM-DD HH:MM UTC`) while **preserving** last-known-good roles rather than wiping them.
- **Header Actions:** `Assign clinic role` (primary only if editable), `Grant temporary access` (if permitted), overflow menu (`Copy profile access link`, `Suspend member` / `Remove member` — hidden if actor lacks permission; blocked with transfer path if member is last active Owner).

### 5.2 "Check Permission" Diagnostic Bar (Always Pinned on Default Tab)
- **Controls:**
  1. **Searchable action combobox** (`aria-label="Check a specific permission"`): matches plain-language verbs (`Approve controlled-substance logs`), domain synonyms (`DEA`, `narcotics`, `schedule II`, `countersign`), resource group (`Controlled substances`), or technical key (`controlled_substances:logs:approve`).
  2. **Clinic scope picker**: defaults to the active clinic from global chrome (or `All clinics (compare)`).
  3. **Quick filter chips** (single-click toggles, displayed when catalog exceeds ~15 permissions): `Denied (Policy)`, `Not granted`, `Differs across clinics`, `Sensitive`, `Direct overrides`, `Temporary`.
  4. **Developer toggle:** `Show technical keys` (off by default; reveals muted monospace tokens beneath plain-language verbs).
- **Precedence micro-line** directly below the bar: *"Explicit deny always overrides allow. Otherwise, any matching allow grants access at that scope. With no matching grant, access is denied by default."*

### 5.3 Resource-Grouped Permission List (Left Pane on `≥1280px`)
- Group permissions by domain resource (`Controlled substances`, `Patient medical records`, `Scheduling & shifts`, `Inventory & purchasing`, `Billing & payouts`, `Staff & roles`).
- Order verbs lowest-to-highest risk inside every group: **`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`**.
- **Row contents (≤ 2 crisp lines, no mid-line truncation of verbs):**
  - Line 1: Plain-language verb phrase + optional `Sensitive` badge (icon + text).
  - Line 2 (muted): Scope / source shorthand (e.g., `Oakridge Clinic · Overridden by Layer 5`) + optional raw key when toggle is on.
  - Right column: Verdict chip (icon + text + border treatment from §2.3).
- Selecting a row updates `?perm=...`, highlights the row with a **`3px` solid leading bar + bold label + `aria-current="true"`** (not tint alone), and loads the Provenance Inspector.

### 5.4 Five-Layer Provenance Inspector (Right Split Pane `≥1280px` / Slide-over Drawer `<1280px`)
Order top-to-bottom for <2-second diagnosis:
1. **Verdict & Scope Header:** Action label, `Sensitive` badge if applicable, Clinic scope chip (icon + `Scope: Oakridge Clinic only` — never omit scope!), and prominent Verdict badge (`⊘ Denied (Policy)`).
2. **Winning Rule Callout:** 1–2 sentences of plain prose stating *what decided the outcome* and *which conflicting grant it beat*. Include `Copy diagnostic summary` button (sanitized plain text with UTC timestamp, clinic, permission, verdict, winning layer — ready to paste into support tickets).
3. **Evaluation Chain (`Layer 5 → Layer 1`):** Five stacked cards in precedence order (highest authority first). Every card shows:
   - Layer tag (`Layer 5 · Explicit deny policy` … `Layer 1 · Org default`),
   - Rule/role/group name,
   - **Scope boundary pill** (building icon + `All 6 clinics` / `Oakridge Clinic only` / `Account attribute: Part-time locum`),
   - **Source & editability pill** (`Local · Editable`, `Okta SCIM · Read-only`, `Compliance · Protected`),
   - **Per-layer effect** (icon + text: `Deny`, `Allow`, `No grant`, `Not assigned`, `Not applicable at Oakridge Clinic`),
   - **Outcome relation label** (`WINNER`, `OVERRIDDEN BY LAYER 5`, `NOT REACHED`, `NO EFFECT`),
   - **Explicit action or lock note** (inline text, never hover-only): e.g., `Edit role` / `Read-only — manage "bc-oakridge-techs" in Okta` (+ copy group name button) / `Protected compliance rule — Owner: Compliance Team`.
   - **Never collapse away empty layers**: show `Layer 4 · Optional secondary custom role — Not assigned at Oakridge Clinic` so the admin knows with certainty no hidden custom role is missing from view.
4. **Prerequisite & Dependent Check:** Compact row noting e.g. `Prerequisite met: View controlled-substance logs (via Layer 3 — Clinic Lead)`. If missing, show inline warning.
5. **Recommended Next Action Block:**
   - Default to **least-privilege one-off handoff** when someone only needs one record signed off: `Ask an approver to sign off this log` (routes to handoff dialog rather than suggesting permanent role escalation).
   - If blocked by compliance policy and policy allows exception workflow: sibling button `Request compliance exception` (requires reason, ticket, duration, approver).
   - If blocked by missing role grant: `Assign role at Oakridge Clinic` (only if actor holds non-escalation authority).
6. **Optional Disclosure:** `<details>` collapsed by default: `Inspect technical rule` (displays monospace permission key, rule ID, evaluation trace ID, and sanitized policy JSON for authorized admins/security engineers).

### 5.5 Assigned Layers View (`Assigned layers` Tab)
Group cards into **three explicit ownership sections** so local vs. external boundaries jump off the page:

1. **Externally Managed — Read-only here (`Layer 2: SCIM-synced clinic group`)**
   - Top **SCIM Health Strip** inside this section: Provider (`Okta`), protocol (`Push-based SCIM 2.0`), connection status (`Healthy` / `Stale` / `Error`), `Last successful sync: 2026-12-27 23:10 UTC`, endpoint/token status (never raw secret), and link to `Open group mappings`.
   - **No misleading `Sync now` pull button** for push-based SCIM 2.0! Show explicit note: *"Okta pushes updates to Bramblecare automatically. To re-sync immediately, trigger provisioning in Okta."* (Reserve manual `Sync now` strictly for pull-based connectors.)
   - Locked role control styled read-only with padlock icon + `Synced from Okta group "bc-oakridge-techs". Update membership in Okta to change this assignment.`
   - **Edge states:** Deleted/renamed/unmapped group displays warning icon + count of affected members + explicit resolution link in Mapping screen (remap, convert to local with confirmation, or remove). Sync error preserves last-known-good roles marked `Stale — last synced [timestamp]`.

2. **Compliance-Enforced Restrictions (`Layer 5: Explicit deny policies`)**
   - Lists active policies matching this member, plain-language condition, clinic scope, count of blocked permissions, effective/expiry UTC timestamps, and policy owner label.
   - Read-only unless actor holds Security/Compliance Owner authority; `Request exception` shown when workflow exists.

3. **Locally Managed in Bramblecare (`Layer 1`, `Layer 3`, `Layer 4`)**
   - **Layer 1 card:** Org-wide default role, scope `All clinics`, `View permissions` drawer, link to `Org Settings → Default role` (only visible if permitted).
   - **Layer 3 cards:** One card per clinic assignment showing clinic scope, role name, plain-language summary, `Local — not managed by Okta` badge (explicitly clarifying SCIM will neither overwrite nor auto-revoke it), optional `Temporary` badge + expiry countdown + `Revoke now` / `Extend`, and `Change role` / `Remove` opening staged edit drawer.
   - **Layer 4 card:** Optional secondary custom role (`Custom · Deny-by-default`), scope (`Single clinic` vs `Org-wide`), summary, `View permissions` / `Change` / `Remove`, or empty state `+ Assign secondary custom role`.

### 5.6 Scope Matrix View (`Scope matrix` Tab)
- Columns: Sticky `Permission` column + one column per clinic (horizontal scroll with visible column fade/indicators and clinic search/pinning when org has >8 clinics; start with a filter `Show only clinics where access differs`).
- Rows: Grouped by domain resource, plain-language verbs, collapsed/filtered cleanly.
- Every cell: **Icon + short label** (`Direct`, `Inh.`, `None`, `Policy`) + matching border style + full descriptive `aria-label` (e.g., `"Approve controlled-substance logs at Oakridge Clinic: Denied (Policy). Press Enter to inspect 5-layer provenance."`). Clicking/pressing Enter opens the Provenance Inspector locked to `(clinicId, permissionKey)`.
- Legend strip stays permanently visible above the table defining all 4 states + border patterns + `Mixed`.

---

## 6. Illustrative Desktop Wireframe (`1280×800`, No Bracketed Stubs)

Concrete walkthrough of the support ticket scenario (*Sam Rivera*, *Oakridge Clinic*, diagnosing *Approve controlled-substance logs*).

```text
+--------------------------------------------------------------------------------------------------------+
| [ORG] Bramble Vet Group (v)   | Clinic: Oakridge Clinic (v)    | Your role: Org Admin   | [?] Help     |
+--------------------------------------------------------------------------------------------------------+
| <- Members / Sam Rivera  | Status: Active | SCIM: Okta | Account type: Part-time locum (policy input)  |
| Roles: Org Default (All) · Okta bc-oakridge-techs (Oakridge) · Direct Clinic Lead (Oakridge) · 1 Hold  |
| [ Effective permissions* ]   [ Assigned layers (5) ]   [ Scope matrix ]   [ Access history ]           |
+--------------------------------------------------------------------------------------------------------+
| Check permission: [ Approve controlled-substance logs                  (x) ]  Scope: [Oakridge (v)]    |
| Filters: ( ) Denied (Policy)  ( ) Not granted  ( ) Differs across clinics  ( ) Sensitive  [ ] Tech keys|
| Rule: Explicit deny always overrides allow. Any matching allow grants access; no match denies.         |
+----------------------------------------------------+---------------------------------------------------+
| PERMISSIONS · Oakridge Clinic        (6 shown)     | PROVENANCE INSPECTOR                              |
|                                                    | Approve controlled-substance logs    [!] Sensitive|
| v Controlled substances                            | Scope: Oakridge Clinic only                       |
|   View controlled-substance logs   ↳ Allowed (Inh.)| Verdict: (/) DENIED (POLICY)                      |
|   Create log entries               ↳ Allowed (Inh.)|---------------------------------------------------|
| > Edit draft log entries           ↳ Allowed (Inh.)| WHY IT IS BLOCKED                                 |
| || Approve controlled-substance    (/) Denied      | Blocked by Explicit Deny Policy "Locum            |
| || logs  [!] Sensitive                 (Policy)    | Controlled-Substance Hold". Clinic Lead grants    |
|   Export DEA audit ledger          - Not granted   | approval, but explicit deny overrides all allows  |
|                                                    | for accounts tagged Part-time locum.              |
| v Staff & scheduling                               | [ Copy diagnostic summary ]                       |
|   View clinic schedule             ↳ Allowed (Inh.)|---------------------------------------------------|
|   Manage shift swaps               - Not granted   | 5-LAYER EVALUATION (Highest priority first)       |
|                                                    |                                                   |
|                                                    | 5. Explicit deny policy              (/) DENY     |
|                                                    |    Locum Controlled-Substance Hold    [WINNER]    |
|                                                    |    All 6 clinics · Compliance · Protected         |
|                                                    |    Condition: Account type = Part-time locum      |
|                                                    |    Owner: Compliance Team (read-only)             |
|                                                    |                                                   |
|                                                    | 4. Secondary custom role            – NOT SET   |
|                                                    |    None assigned at Oakridge Clinic               |
|                                                    |                                                   |
|                                                    | 3. Direct clinic role               ↳ ALLOW     |
|                                                    |    Clinic Lead                  [OVERRIDDEN BY 5] |
|                                                    |    Oakridge only · Local · Not managed by Okta    |
|                                                    |    [ Edit assignment ]                            |
|                                                    |                                                   |
|                                                    | 2. SCIM-synced clinic group         – NO GRANT  |
|                                                    |    bc-oakridge-techs · Okta · Read-only (locked)  |
|                                                    |    Last push: 2026-12-27 23:10 UTC                |
|                                                    |    Edit membership in Okta                        |
|                                                    |                                                   |
|                                                    | 1. Org-wide default staff role      – NO GRANT  |
|                                                    |    Clinic Staff · All 6 clinics · Local default   |
|                                                    |    Prerequisite met: View logs (via Layer 3)      |
|                                                    |---------------------------------------------------|
|                                                    | NEXT ACTIONS                                      |
|                                                    | [ Ask an approver to sign off ] (one-off handoff) |
|                                                    | [ Request compliance exception ]                  |
|                                                    | > Inspect technical rule                          |
+----------------------------------------------------+---------------------------------------------------+
```

---

## 7. Editing, Safeguards, Lockouts & Lifecycle Flows

### 7.1 Explicit Save & Pre-Save Blast-Radius Preview
- **Never auto-save** live role edits or assignments. Hold changes in a draft state showing `N unsaved changes`, `Discard draft`, and an explicit action-named CTA (`Update Sam's clinic role`, `Assign custom role`, `Remove permissions`).
- **Pre-save impact preview** (required before saving any role definition or bulk edit affecting assignees):
  1. Grouped plain-language **permission diff** (`+ Added`, `- Removed`, flagging `Sensitive` items and prerequisite auto-enables / dependents).
  2. **Separate affected counts:** Active human members, **service accounts / integrations**, and pending invitations (expandable list on demand).
  3. **Timing & reversibility:** e.g., *"Applies immediately (active sessions re-evaluated on next request). Reversible by editing this role."*

### 7.2 Confirmation Friction Ladder (Bramblecare Calibration)

| Impact level | Example | Required confirmation |
|---|---|---|
| **Low / unused** | Removing an unlinked note or deleting an unused custom role | Inline confirmation naming the role and specific action |
| **Moderate / live** | Assigning/changing Sam's clinic role (`Clinic Lead`), updating a role held by a few staff | Review dialog/banner with plain-language diff, blast-radius counts, and specific verb button |
| **High / broad** | Granting `Org Admin` / `Controlled-substance approver`, exporting bulk patient/DEA records, editing a widely held role | Full blast-radius modal + required reason/ticket field; **type-to-confirm** exact role or org name for destructive/irreversible deletes |
| **Critical / regulated** | Overriding an explicit deny / SoD policy, transferring org ownership, disabling SCIM guard | Step-up re-authentication and/or dual-admin approval (auth flow delegated to Auth UX) |

### 7.3 Deny-by-Default, Dependencies & Non-Escalation
- **New custom role (Layer 4):** Opens with **0 permissions checked**. Optional narrow starter dropdown (e.g., *Read-only auditor*, *Inventory clerk*) — never pre-select `Clinic Lead` or `Org Admin`. Built-in system roles stay immutable (read-only inspect; clone only narrow non-admin roles).
- **Dependencies:** Checking `Approve controlled-substance logs` auto-checks strictly narrower prerequisite `View controlled-substance logs` with inline tag `Auto-enabled — required by Approve controlled-substance logs`. Unchecking a prerequisite while dependents remain checked warns inline and lists dependents that will also turn off (or locks the toggle until dependents clear). Never auto-enable broader write/admin/cross-clinic permissions.
- **Non-escalation:** Admins cannot assign any role or check any permission they do not hold (`aria-disabled="true"` + visible note `Unavailable — requires higher role`), nor expand their own role / assign themselves a higher-privilege role.

### 7.4 Sole-Owner, Self-Demotion & Role Deletion Guards
- **Last remaining Owner:** Count only **active human (or designated break-glass)** Owners — never pending invites or suspended accounts. Block demotion, suspension, removal, or deletion with a direct guided path (`Transfer ownership` or `Promote another member to Owner`). Quarantine incoming SCIM pushes that would remove the last Owner, keep the existing Owner active, raise a persistent banner, and log `Blocked last-owner removal`.
- **Self-demotion guard:** Warn explicitly if an admin removes their own admin/owner privilege (even when other owners exist), stating they will lose console access and cannot undo it themselves.
- **Role deletion:** Unused roles need concise confirmation. Assigned roles **block instant deletion**, display exact counts (**active members, service accounts, pending invitations**), require selecting a **lower-privilege default replacement** (never pre-selecting a higher-privilege role), clarify whether pending invites move or cancel, and soft-delete behind the scenes so historical audit logs stay intact.

### 7.5 Temporary (JIT) Elevation, Separation of Duties & Pending Invites
- **Temporary / JIT elevation:** Fields: clinic scope, target role, bounded duration/expiry (**starting point: 1–24 hours max**), required reason/ticket, and approver (self-approval disallowed for sensitive roles). Displays `Temporary` badge (clock icon + text), UTC expiry, remaining time, baseline role, `Revoke now`, and bounded `Extend`. Auto-reverts on expiry with an automated `System` audit event.
- **Separation of duties (SoD):** Check across **all 5 layers** before saving (permanent, temporary, or SCIM-inherited). Example: blocking one user from both `Prepare/log controlled-substance adjustment` and `Countersign/approve own adjustment`. Inline alert names conflicting capabilities and policy rule; blocks by default unless routed to explicit exception workflow (dual approval + logged reason + expiry).
- **Pending invitations:** Separate `Pending invites` directory tab/filter + `Pending` badge. Show identifier, invited role + clinic scope, inviter, sent & expiry UTC timestamps, `Resend` / `Revoke` (honoring non-escalation). `Expired` invites require explicit re-invite generating a fresh token.

---

## 8. Control Visibility (Hide vs. Disable vs. Read-Only) & Accessibility

### 8.1 Visibility Decision Matrix

| Situation | Treatment | Example copy / behavior |
|---|---|---|
| Out-of-scope admin area or irreversible destructive action irrelevant to role | **Hide** | Hide `Delete organization` and `Billing` from Clinic Managers |
| Expected workflow action user sees in their job but lacks permission for | **Disable with explanation** (`aria-disabled="true"`) + sibling handoff button | `Approve log` — *"Requires approval permission. Blocked by Locum Controlled-Substance Hold."* + sibling `Ask an approver` |
| Read-only auditor / viewer mode | **Upfront read-only view** | Subtle `View only` banner + plain text values instead of greyed-out controls |
| Plan / entitlement gate | **Disable or calm inline gate** | *"Multi-site SCIM provisioning is included on Enterprise."* |
| Confidential policy / hidden resource | **Hide or neutral wording** | *"Restricted by organization policy. Contact your Organization Admin."* (never reveal hidden clinic names or private admin identities) |

**Never blur the three unavailability causes:**
1. **Missing permission / policy deny:** *"Blocked by Locum Controlled-Substance Hold."*
2. **Workflow / lifecycle lock:** *"Log already countersigned — locked for editing."*
3. **Plan / entitlement gate:** *"Available on Enterprise plan."*

### 8.2 Keyboard, ARIA & Layout Engineering Contract
- **Disabled controls needing explanation:** Use `aria-disabled="true"` (NOT native `disabled`), block activation in JS/handler, keep keyboard-focusable, and link via `aria-describedby` to a concise visible reason text. **Place sibling action buttons (`Ask an approver`, `Request exception`) *outside* the element referenced by `aria-describedby`** so screen readers do not concatenate nested button labels into the control's description.
- **No dead links:** Do not style `<a href>` as disabled; render a `<button aria-disabled="true">`. Use `readonly` strictly for selectable/copyable text field values.
- **Keyboard traversal:**
  - Tabs: standard `role="tablist"` with Left/Right arrow navigation.
  - Permission list & Scope matrix: Up/Down (and Left/Right in matrix) focus movement, `Enter`/`Space` opens Provenance Inspector, `Escape` closes slide-over drawer and restores focus to triggering row/cell.
  - Zero hover-only actions or hover-only lock icons.
- **Live regions:** `aria-live="polite"` announces clinic scope switch, permission verdict updates (*"Approve controlled-substance logs at Oakridge Clinic: Denied by policy — Locum Controlled-Substance Hold"*), and filter count updates. Use `role="alert"` only for blocked saves, last-owner guards, and SoD blocks.
- **Visual & responsive hygiene:**
  - All inline `<svg>` icons require explicit `width`, `height`, and `flex-shrink: 0`.
  - Use `box-sizing: border-box`, `min-width: 0`, `min-height: 0`, and `flex-shrink: 0` on drawer headers/footers; budget `1280×800` vertical rhythm so header, diagnostic bar, visible rows, inspector layers, and action footer fit cleanly with zero mid-line clipping.
  - Contrast: `≥ 4.5:1` for text and badge labels; `≥ 3:1` for focus rings, icons, and state borders.
  - Use `font-variant-numeric: tabular-nums` on UTC timestamps, member counts, and layer numbers; honor `prefers-reduced-motion`.
  - At `<1280px`, collapse split pane to single-column list + slide-over Provenance Drawer; at `<768px`, stack header metadata, collapse clinic matrix to card-per-clinic switcher, and preserve ≥44px touch targets.

---

## 9. Scoped Immutable Audit Log (`Access history` Tab)

- **Immutability chrome:** Shield/lock icon + `Append-only log — records cannot be edited or deleted`. **Zero** `Edit`, `Delete`, or `Clear log` actions. Retention prose: `[retention window per compliance policy / contract]` (in rendered UI, display neutral copy: `Retained per workspace policy`).
- **Required fields per row:**
  - **Timestamp:** Full unambiguous ISO/UTC (`2026-12-27 23:10:04 UTC`; optional local equivalent secondary). Never bare clock times.
  - **Actor (typed):** Human admin (`Name · email/ID`), `SCIM Sync — Okta`, `System — temporary access expired`, API/service account (masked ID), or **Impersonation / dual-actor** (`Support Agent Name (acting as Org Admin Name)` + ticket/session badge).
  - **Action:** Plain-language event (e.g., `Updated clinic role`, `SCIM group sync applied`, `Blocked last-owner removal`, `Compliance exception granted`) with optional machine key secondary.
  - **Target:** Member + clinic scope / policy / group mapping.
  - **Source badge:** `Admin UI`, `SCIM`, `API`, or `System`.
- **Layout:** Split-view table (toolbar: search, filters for actor / event type / source / clinic / date range, active-filter chips, `Reset filters`, **Export CSV** and **Export JSON** noting current filter scope) sorted strictly newest-first + right detail inspector.
- **Detail inspector:** Metadata block (timestamp UTC, actor + on-behalf-of if impersonated, source, target, affected count, request/sync ID, reason/ticket) + **plain-language before/after diff** using explicit symbol + label (`+ Added`, `− Removed`, `Before → After`) — never red/green alone — + collapsed raw JSON disclosure.
- **Empty states:** Separate *"No access events recorded yet for Sam Rivera"* from *"No events match your current filters"* (+ one-click `Reset filters`).

---

## 10. Edge Cases & Error Handling Matrix

| Edge case | Required UI & system behavior |
|---|---|
| **Mixed clinics under `All clinics`** | Row displays `Mixed` chip with counts (`Allowed in 4, Denied in 1, Not granted in 1`); Provenance Inspector displays per-clinic breakdown selector rather than picking one silently. |
| **SCIM stale / unreachable / error** | Show `Stale — last synced YYYY-MM-DD HH:MM UTC` banner with sanitized error summary and affected count; preserve last-known-good synced roles instead of wiping access. |
| **SCIM group renamed / deleted / unmapped** | Warn with affected member count; block silent stripping; prompt resolution in mapping view (remap, convert to local with confirmation, or remove). |
| **SCIM tries to remove last active Owner** | Quarantine the specific deprovisioning/demotion; keep Owner active; raise persistent high-priority alert; write `Blocked last-owner removal` audit record. |
| **Local Layer 3/4 alongside SCIM Layer 2** | Tag `Local — not managed by [Provider]` so admins know SCIM neither overwrites nor auto-revokes it on offboarding; filterable in directory review. |
| **Role revoked mid-session (stale tab submit)** | Backend rejects submit with structured error; UI preserves safe draft view context, refreshes role badge, displays calm explanation of the change, and avoids silent loss or raw 403 crash. |
| **Unauthorized deep-link (`?perm=...`)** | Redirect or render neutral `You don't have access to inspect this clinic or policy` without leaking whether the policy or clinic exists. |
| **Large org (>8 clinics / >10 custom roles)** | Scope matrix supports clinic search, pinning, and `Differs across clinics` default filter; Roles catalog switches from cards to compact searchable table around ~10+ custom roles. |
| **Pending invite with pre-mapped SCIM group** | Label `Pending invite` (never `Active`), preview expected effective roles on acceptance, and include expiry timestamp UTC. |

---

## 11. Engineering & QA Acceptance Checklist

- [ ] Loading `?clinic=<oakridge>&perm=controlled_substances:logs:approve` renders Verdict, Winning Rule callout, and all 5 layers (`5 → 1`) above the fold at `1280×800` with zero mid-line clipping.
- [ ] Every effective state, layer effect, lock cue, and audit diff remains 100% distinguishable under **macOS/CSS grayscale filter** (zero color-only indicators).
- [ ] All `<svg>` icons have explicit `width`, `height`, and `flex-shrink: 0`; no raw bracketed placeholders appear in rendered UI.
- [ ] SCIM-synced Layer 2 assignments are read-only with provider + exact group name, and **no `Sync now` pull button** appears on push-based SCIM 2.0.
- [ ] All live role edits stage drafts with explicit Save and pre-save blast-radius counts separating human members, **service accounts**, and pending invites.
- [ ] Keyboard-only pass reaches diagnostic combobox, tabs, rows, matrix cells, `aria-disabled` controls (reading `aria-describedby` reason without nested button text), inspector actions, and Escape focus restore.
- [ ] Non-escalation, SoD cross-layer checks, last-owner block (incl. SCIM quarantine), and tenant isolation are verified via **negative API tests** (bypassing UI).
- [ ] Audit log shows zero edit/delete/clear controls, strict newest-first UTC timestamps, dual-actor impersonation attribution, non-color-only before/after diffs, and filtered CSV/JSON export.
- [ ] Analytics events emitted (without PII/raw tokens): `access_diagnostic_queried`, `access_summary_copied`, `access_handoff_initiated`, `access_exception_requested`, `scim_locked_field_viewed`, `sod_conflict_blocked`, `last_owner_block_triggered`.
