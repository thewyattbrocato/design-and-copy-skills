# Bramblecare — Member Access & Effective-Permissions View
**UX & Engineering Specification** · Version 1.0  
**Target route:** `/org/:orgId/people/:memberId/access`  
**Primary problem solved:** Eliminates "I gave Sam the Clinic Lead role—why can't he approve controlled-substance logs?" tickets by surfacing effective permissions at an explicit clinic scope, evaluating all five layers transparently, separating editable vs. externally managed/locked sources, and encoding every state without relying on color alone.

---

## 1. Access Model, Precedence & Running Example

### 1.1 Deterministic Evaluation Rules
Effective access is **always evaluated for a tuple**: `(member_id, permission_key, target_clinic_id, at_timestamp)`.

1. **Default posture:** Implicit deny (`not_granted`).
2. **Layers 1–4 are additive grant sources** (union). A grant counts at `target_clinic_id` only if the assignment is active, not expired, and its scope covers `target_clinic_id`.
3. **Layer 5 is explicit deny override.** Any active Layer 5 policy whose scope covers `target_clinic_id` and whose account/context conditions match the member **unconditionally overrides all grants from Layers 1–4**, unless an active time-bound exception bypasses that specific policy.
4. **Never short-circuit during explanation.** Collect *every* matching grant, non-matching grant (e.g., wrong clinic scope), matching deny, and unmet condition across all five layers so the trace never hides a second blocking rule or redundant grant.
5. **Fail-closed on partial failure.** If Layer 5 or attribute evaluation fails, never render `Allowed`. Return `check_failed` for affected permissions and block optimistic claims.

```
[ L1: Org default ] ─┐
[ L2: SCIM group  ] ─┼─► Union of grants covering target clinic ─┐
[ L3: Clinic role ] ─┤                                           ├─► Apply L5 denies ─► Effective Decision
[ L4: Custom role ] ─┘                                           │   (unconditional     (Allowed / Blocked /
                                                                 │    override unless    Not granted here /
[ Account status  ] ──► If suspended/deactivated, overrides all ─┘    active exception)  Not granted / Error)
```

### 1.2 Layer Governance Matrix (Mutability & Ownership)

| Layer | Name | Default Evaluation Role | Locally Editable? | Typical Owner | Allowed Actions in UI (by Viewer Role) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **L1** | Org-wide default staff role | Grant (all clinics) | **Conditional** (Org Admin only; locked for Clinic Managers) | Org Admin | **Org Admin:** Edit default role in Org Settings (affects all staff — link out, never silent single-user edit). **Clinic Manager:** Read-only + copy reference. |
| **L2** | SCIM-synced clinic group | Grant (mapped clinic(s)) | **No — Externally managed (IdP)** | Customer IT / IdP Admin | Read-only for all roles. Offer `Copy IT request snippet`, sync freshness status, and (Org Admin) `View SCIM mapping` / `Retry sync`. |
| **L3** | Direct per-clinic role | Grant (selected clinic(s)) | **Yes** (within viewer's clinic scope) | Clinic Manager / Org Admin | `Edit role / scope`, `Remove assignment`, `+ Assign clinic role` with live pre-save diff. |
| **L4** | Optional secondary custom role | Grant (selected clinic(s) or org-wide) | **Yes** (within viewer's authority; custom role definition edited in Roles) | Org Admin / authorized Clinic Manager | `Assign / change / remove` custom role on member; link to role definition if Org Admin. |
| **L5** | Explicit deny policies | **Override Deny** (all or scoped clinics + optional attribute conditions) | **No on member screen** (Compliance-locked; policy rules live in Compliance Policies) | Org Admin / Compliance Officer | **Clinic Manager:** Read-only + `Request exception`. **Org Admin:** `View policy rule` / `Manage exceptions`. |

### 1.3 Running Walkthrough Case (Used Throughout Spec)
* **Member:** Sam Rivera (`sam.rivera@northside-example.vet`), `account_status: active`, `employment_type: locum_part_time`, `dea_verified: true`.
* **Inspected clinic:** `Northside Vet` (`cl_04`).
* **Permission queried:** `Approve controlled-substance logs` (`controlled_substances.log.approve`, risk tier: `DEA-regulated`).
* **Layers evaluated at Northside Vet:**
  * L1 (`Staff — Standard`, Org-wide): Does not include permission.
  * L2 (`SCIM: Relief-Vet-Float`, synced from Okta, mapped to `Northside Vet` + `West End Vet`): Does not include permission.
  * L3 (`Clinic Lead`, `Northside Vet` only): **Grants** permission.
  * L4 (`Secondary custom role`): None assigned.
  * L5 (`Locum Controlled-Substance Restriction`, Org-wide, condition `employment_type == locum_part_time`): **Denies** permission (wins over L3).
* **Result:** `Blocked · Deny policy` (overrides L3 grant).

---

## 2. Information Architecture & Layout Specification

### 2.1 URL State Contract (Deep-Linkable for Support & IT)
Every diagnostic state must be serializable into query parameters so a clinic manager can paste a link directly to IT or Support:

```
/org/:orgId/people/:memberId/access
  ?view=permissions|matrix            // default: permissions
  &clinic=cl_04                       // required; defaults to referring clinic, else member's primary clinic
  &q=controlled                       // search query (matches label, key, synonym)
  &filter=all|blocked|allowed|other_clinic|not_granted
  &permission=controlled_substances.log.approve   // opens inspector trace on load
  &domain=controlled_substances       // optional domain filter
  &showKeys=0|1                       // toggles monospace permission keys in table
```

* If `clinic` is omitted on entry and the member belongs to ≥ 1 clinic, auto-select the referrer's clinic context (if the member has a role there), else the member's primary clinic, and replace-state the URL with `clinic=<id>`.
* Never leave the user in a hidden "unscoped" or "merged global" view—permissions can only be accurately evaluated at a specific clinic (or explicitly inside the multi-clinic Matrix view).

### 2.2 Desktop Layout (≥ 1100 px) — Master/Detail Split

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ Org › People › Sam Rivera › Effective Access                                             │
│ Sam Rivera  [● Active]  [⏱ Part-time locum]  [✓ DEA verified]     [Compare clinics] [Export]│
│ sam.rivera@northside-example.vet                                                         │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│ [!] OVERRIDE ALERT: 1 explicit deny policy is blocking permissions granted by Clinic     │
│     Lead at Northside Vet.                                      [Inspect blocked access] │
│ (Conditional: SCIM sync overdue / account suspended / policy-service error banner here)  │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│ Viewing access at: [📍 Northside Vet (#04) ▾]   [Search permissions or "DEA", "logs" / ] │
│ Filters: [✓ All 48] [⯃ Blocked 1] [● Allowed 29] [◐ Other clinic 4] [○ Not granted 14]  │
├──────────────────────────────────────────────────┬───────────────────────────────────────┤
│ ACCESS SOURCES AT NORTHSIDE VET     [Collapse ▴] │ DECISION TRACE (sticky)      [Copy ⧉] │
│ ┌ Additive grants (any match allows) ──────────┐ │ Approve controlled-substance logs     │
│ │ L1  Staff — Standard   [🏢 Org-wide] [🔒 Lock]│ │ controlled_substances.log.approve     │
│ │ L2  SCIM: Relief-Vet   [▦ 2 clinics] [☁ Sync]│ │ [🛡 DEA-regulated] at Northside Vet    │
│ │ L3  Clinic Lead        [📍 Northside][✎ Edit]│ ├───────────────────────────────────────┤
│ │ L4  None assigned              [+ Add custom]│ │ ╔═══════════════════════════════════╗ │
│ └──────────────────────────────────────────────┘ │ ║ ⯃ BLOCKED · DENY POLICY         ║ │
│ ── THEN CHECK DENY OVERRIDES ─────────────────── │ ║ Overrides L3 grant (Clinic Lead)  ║ │
│ │ L5  Locum CS Restriction [🏢 Org-wide][🛡 Lock]│ ╚═══════════════════════════════════╝ │
│                                                  │ Plain-language reason:                │
│ ┌─ OVERRIDDEN & BLOCKED (1) ───────────────────┐ │ Sam is granted this permission by     │
│ │ Permission         │ Status   │ Source │Scope │ │ Clinic Lead (L3, Northside Vet),    │
│ │ Approve controlled │ ⯃ Blocked│ L5 over│All 12│ │ but Locum Controlled-Substance      │
│ │ -substance logs ▸  │ · Deny   │ L3     │clin. │ │ Restriction (L5, Org-wide) blocks it  │
│ ├─ CONTROLLED SUBSTANCES (5) ──────────────────┤ │ because Employment = Part-time locum. │
│ │ View CS log        │ ● Allowed│ L3 + L1│North.│ ├───────────────────────────────────────┤
│ │ Record CS waste    │ ● Allowed│ L3     │North.│ │ FULL 5-LAYER TRACE                    │
│ │ Adjust inventory   │ ◐ Other  │ L3 @   │Oakrdg│ │                                       │
│ │  count             │   clinic │ Oakrdg │ only │ │ [L5] DENY · WINS            [🛡 Lock]│
│ │ Export DEA audit   │ ○ Not    │ —      │ —    │ │ Locum Controlled-Substance Restriction│
│ │  report            │   granted│        │      │ │ Scope: 🏢 Org-wide (✓ covers Norths.) │
│ └─ PRESCRIPTIONS & PHARMACY (9) ───────────────┘ │ Cond: employment_type = locum_part_tm │
│                                                  │ Sam:  employment_type = locum_part_tm │
│ [ ] Show technical permission keys               │ Match: ● MET — blocks all grants      │
│                                                  │ [Request exception] [Copy ref]        │
│                                                  │                                       │
│                                                  │ [L1] No grant                 [🔒Lock]│
│                                                  │ [L2] No grant        [☁ Sync · Okta] │
│                                                  │   Synced 14m ago · Read-only          │
│                                                  │ [L3] Grants (Overridden)      [✎ Edit]│
│                                                  │   Clinic Lead · 📍 Northside Vet only │
│                                                  │ [L4] Not assigned         [+ Add role]│
│                                                  │                                       │
│                                                  │ Last evaluated: 2m ago · [View audit] │
└──────────────────────────────────────────────────┴───────────────────────────────────────┘
```

#### Key Structural Rules
1. **Default inspector selection:** On load, automatically select the permission in `?permission=...`; if absent, select the first `blocked_override` permission; if none exist, select the first high-risk permission in the table. Never render an empty "Select a row" placeholder when actionable conflicts exist.
2. **Column widths (≥ 1100 px):** Primary pane `minmax(540px, 1.55fr)`, Inspector pane `minmax(360px, 1fr)` (max `480px`, sticky below toolbar with independent internal scroll).
3. **Access Sources Strip ordering:** Visually group **Additive Grants (L1–L4)** first, followed by a crisp horizontal rule labeled **`THEN CHECK DENY OVERRIDES`**, followed by **L5**. This preserves API layer numbers (`L1`–`L5`) while making precedence unmistakable.
4. **In the Decision Trace:** Place **the winning/deciding layer(s) first** (L5 if blocked, or matching grant layers if allowed), followed by a compact divider **`Other checked layers`** listing remaining layers in numeric order (`L1`–`L5`). Always render **all 5 layers** so admins have proof none were skipped.
5. **Pinned Overrides Group:** When filter is `All` or `Blocked`, float any permission where an L5 deny overrides an L1–L4 grant into a pinned top group **`Overridden & Blocked (N)`**.

### 2.3 Tablet (768–1099 px) & Mobile (< 768 px)
* **768–1099 px:** Full-width Primary pane; selecting a row opens the Decision Trace in a right slide-over drawer (`width: min(460px, 92vw)`, scrim backdrop, focus trap, `Esc` to close).
* **< 768 px:**
  * Access Sources Strip collapses to a summary toggle button (`5 layers evaluated · 1 deny active [Show]`).
  * Effective Permissions table converts to stacked single-column cards: Line 1 = Permission label + risk tag, Line 2 = Effective status badge + deciding layer, Line 3 = Scope boundary pill + `Inspect trace ▸` full-width tap target (`min-height: 44px`).
  * Filter chips scroll horizontally inside a masked scroll strip with visible edge fade; counts remain visible.
  * Decision Trace opens as a full-screen sheet with a sticky back/close header.

### 2.4 Secondary View: Multi-Clinic Comparison Matrix (`?view=matrix`)
For managers checking why Sam works at *Northside* but not *Oakridge* (or auditing relief vets across 20–200 clinics):

```
Scope Matrix: Sam Rivera   [Assigned clinics (2) ▾] [Show all org clinics] [Export CSV]
┌───────────────────────────────┬──────────────────────────┬──────────────────────────┐
│ Permission                    │ 📍 Northside Vet (#04)   │ 📍 Oakridge Vet (#07)    │
│                               │ L3 Clinic Lead · L2 SCIM │ L2 SCIM only             │
├───────────────────────────────┼──────────────────────────┼──────────────────────────┤
│ Approve controlled-sub. logs  │ ⯃ Blocked (L5)           │ ○− Not granted           │
│ [🛡 DEA-regulated]            │    (overrides L3)        │    (also matches L5)     │
│ View CS log                   │ ●✓ Allowed (L3, L1)      │ ●✓ Allowed (L1)          │
│ Adjust inventory count        │ ○− Not granted           │ ●✓ Allowed (L2)          │
└───────────────────────────────┴──────────────────────────┴──────────────────────────┘
```

* Default filter: **Assigned clinics only** (any clinic covered by L2, L3, or scoped L4). Toggle `"Show all org clinics"` adds searchable/paginated unassigned sites (showing L1 + org-wide L5).
* Clinics the **viewer** does not have permission to inspect are **excluded from named columns** and summarized in a footnote (`"1 additional clinic is outside your admin scope"`).
* Clicking any cell opens the Decision Trace drawer scoped to `(member, permission, cell.clinic_id)` without losing scroll position.
* Sticky first column (`min-width: 240px`) + horizontal scroll edge shadow + `←`/`→` arrow pagination buttons for > 6 clinics.

---

## 3. Non-Color-Only Visual & Semantic Encoding Matrix

> **Hard rule:** Color may reinforce meaning, never carry it alone. Every semantic state, layer provenance type, and scope type must remain 100% distinguishable in **grayscale**, **deuteranopia/protanopia**, and **CSS `forced-colors: active`**.

### 3.1 Effective Permission States (Table & Verdict Banner)

| State Key | Icon (`lucide`) + Fallback | Exact Label | Text / Border / Surface Treatment | Min Contrast | Screen-Reader Announcement |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `allowed` | `check-circle-2` (`●✓`) | `Allowed` | Filled glyph; solid `1px` border; subtle neutral tint (`#F2F7F4` optional); regular/semibold weight | 4.5:1 text; 3:1 icon | `"Allowed at <clinic> via <layer(s)>"` |
| `blocked_override` | `octagon-x` / `shield-ban` (`⯃⊘`) | `Blocked · Deny policy` | **Heavy `4px` solid left bar** + `1.5px` solid border + subtle 45° diagonal hatch background (CSS `repeating-linear-gradient`, 5% ink opacity); **bold** label; sub-line `"Overrides <layer>"` | 4.5:1 text; 3:1 border/icon | `"Blocked by deny policy at <clinic>, overriding <grant source>"` |
| `blocked_no_grant` | `shield-alert` (`🛡!`) | `Not granted · Deny applies` | `1.5px` dashed border + sparse diagonal hatch; medium weight; sub-line `"Policy would also block grants"` | 4.5:1 text | `"Not granted at <clinic>, and an explicit deny policy also matches"` |
| `not_granted_other_scope` | `map-pin-off` (`◐`) | `Not granted here` | `1px` **dashed** border; no fill; sub-line `"Allowed at <N> other clinic(s)"` (or redacted count) | 4.5:1 text | `"Not granted at <clinic>. Allowed at <N> other clinics."` |
| `not_granted` | `circle-minus` (`○−`) | `Not granted` | `1px` **dotted** hairline border; no fill; hollow glyph; secondary ink (still ≥ 4.5:1!) | 4.5:1 text | `"Not granted at any clinic"` |
| `account_suspended` | `user-x` (`⊘`) | `Suspended` | Solid `2px` double-outline border; strikethrough on underlying `Allowed` note | 4.5:1 text | `"Account suspended; effective access disabled"` |
| `check_failed` | `triangle-alert` (`▲!`) | `Check failed` | `2px` **double-dashed** border; retry inline action | 4.5:1 text | `"Unable to verify permission due to policy service error"` |

### 3.2 Layer Provenance & Editability Badges (Distinct Visual Axis: Shape!)
Use **distinct geometry** so editability never visually collides with Allow/Deny status:

| Provenance Type | Container Shape | Icon + Exact Label | Border / Pattern | Interactive? |
| :--- | :--- | :--- | :--- | :--- |
| **Locally editable** (L3, L4, or L1 for Org Admin) | Rounded pill (`border-radius: 9999px`) | `pencil` + `Editable` | `1px solid` | Paired with `Edit` / `Add` / `Remove` button |
| **Externally managed — SCIM** (L2) | Cut-corner / notched pill (`border-radius: 4px`) | `cloud` + `lock` + `Synced · Read-only` | `1px dashed` + subtle dot pattern | No edit button; info/copy snippet action |
| **SCIM Sync Stale / Error** (L2 modifier) | Notched pill (`4px`) | `clock-alert` + `Sync overdue · 14h` | `1.5px solid` + warning left tick | Shows `Check sync` / `Retry` (Org Admin) |
| **Org / Compliance Locked** (L5, or L1 for Clinic Manager) | Sharp square tag (`border-radius: 2px`) | `shield-lock` + `Locked · Org policy` | `1.5px double` or bracketed border | No edit button; `Request exception` or `View policy` |

### 3.3 Scope Boundary Indicators
Never render a bare clinic name or bare `"All"` chip. Pair **icon + explicit scope noun + target**:

* **Org-wide:** `building-2` + `Org-wide · All 12 clinics`
* **Multi-clinic group:** `layers` + `2 clinics: Northside, West End` (if > 3 clinics, show first 2 + interactive `+N clinics` popover listing full clinic list with codes).
* **Single clinic:** `map-pin` + `Northside Vet only`
* **Conditional attribute:** `filter` + `If employment_type = locum_part_time`
* **Scope mismatch proof (inside Decision Trace):** Strikethrough on clinic chip + `x-circle` + `Does not cover Northside Vet`
* **Scope match proof (inside Decision Trace):** `check` + `Covers Northside Vet`

### 3.4 Forced Colors & Print Rules
```css
@media (forced-colors: active) {
  .status-blocked-override {
    border: 2px solid CanvasText;
    border-left: 6px solid CanvasText;
    outline: 1px solid Highlight;
    outline-offset: -3px;
  }
  .status-other-scope { border: 1.5px dashed CanvasText; }
  .status-not-granted { border: 1.5px dotted GrayText; }
  .badge-locked { border: 2px solid CanvasText; border-radius: 2px; }
  .badge-scim { border: 1.5px dashed CanvasText; border-radius: 4px; }
}

@media print {
  /* Hide toolbar search, show header metadata, target clinic, timestamp, full trace */
  .access-toolbar, .action-buttons { display: none; }
  .trace-drawer { position: static; width: 100%; break-inside: avoid; }
  .status-blocked-override::before { content: "[BLOCKED] "; font-weight: 700; }
}
```

---

## 4. Safe Editing, Remediation & Pre-Save Impact Preview

### 4.1 Editing Local Layers (L3 Direct Clinic Role, L4 Secondary Custom Role)
* **Explicit Save, never instant-apply** (permissions are compliance-sensitive and DEA-auditable).
* Clicking `Edit` on L3 or L4 opens a scoped drawer with:
  1. Role selector + clinic scope checkboxes (org-wide grants require explicit `"Apply to all 12 clinics"` checkbox + secondary confirmation).
  2. **Mandatory pre-save Impact Preview** (runs `POST /access-preview` on debounced change, 250 ms):
     * **Effective Diff section:** Shows *only* permissions whose effective state actually changes (`+3 Newly allowed`, `-2 Removed`).
     * **No-Effect Warning (CRITICAL — prevents repeat tickets):** If the admin adds a role granting a permission that **remains blocked by Layer 5**, display a bold warning callout above Save:
       > **▲ No change for 1 permission still blocked by policy**  
       > Adding **Clinic Lead** will **not** enable **Approve controlled-substance logs** at **Northside Vet** because Layer 5 policy **Locum Controlled-Substance Restriction** still overrides it. `[Request exception instead]`
     * **Redundancy Notice (on removal):** If removing L3 leaves a permission allowed via L2 SCIM or L4:
       > **ⓘ Still allowed via another layer**  
       > **View controlled-substance log** will remain **Allowed** through **SCIM: Relief-Vet-Float (L2)**.
  3. **Optional expiration date** (for relief coverage) + **required Audit Reason** field when touching roles containing `DEA-regulated` permissions.
  4. **Concurrency guard:** Send `etag` on save; on HTTP `409 Conflict`, block overwrite and offer `Reload latest access`.

### 4.2 Remediation Paths on Read-Only Layers (Never Dead Disabled Controls)
* **Layer 2 (SCIM-managed):**
  * **Zero disabled Save/Edit buttons.** Show `Synced from Okta · Read-only` + `Copy IT request snippet`.
  * Copied plaintext snippet (toast: `"Copied IT access request snippet"`):
    ```
    Bramblecare Access Request (SCIM-managed)
    Member: Sam Rivera (sam.rivera@northside-example.vet)
    Clinic: Northside Vet (cl_04)
    Permission needed: controlled_substances.log.approve (Approve controlled-substance logs)
    Current SCIM group(s): Relief-Vet-Float (idp_grp_891a2)
    Note: Changes must be made in Okta; Bramblecare last synced 2026-12-27 18:15 CST.
    ```
* **Layer 5 (Deny Policy):**
  * Clinic Manager sees `Request exception` (opens lightweight modal pre-filled with member, permission, clinic, blocking policy ID, required expiration date ≤ 90 days, business justification → routes to Org Admin / Compliance Officer queue).
  * Org Admin sees `View policy rule` (deep-links to Compliance Policy detail) and `Grant temporary exception` (if policy permits exceptions).

---

## 5. Deterministic Microcopy Templates

Generated from the `PermissionDecisionTrace` AST — never free-text guessed by frontend heuristics:

| Scenario | Template String |
| :--- | :--- |
| **Blocked (overrides 1+ grants)** | `"{member} is granted this permission by {grantSummary}, but {denyName} (Layer 5, {denyScope}) overrides it because {matchedConditionText}."` |
| **Blocked (multiple denies)** | `"{member} is granted this permission by {grantSummary}, but {denyCount} explicit deny policies override it: {denyNames}. Removing or excepting only one will not grant access."` |
| **Not granted, deny also matches** | `"No assigned role grants this permission at {clinic}. Note: {denyName} (Layer 5) would also block it even if a grant role were added."` |
| **Allowed (single source)** | `"{member} can perform this action at {clinic} through {layerName} (Layer {layerIndex}, {scopeLabel}). No deny policies apply."` |
| **Allowed (multiple sources)** | `"{member} can perform this action at {clinic} through {grantCount} sources ({layerList}). Removing any single source will keep access active."` |
| **Not granted here, allowed elsewhere (visible)** | `"Not granted at {clinic}. Allowed at {otherClinicList} via {otherLayerSummary}."` |
| **Not granted here, allowed elsewhere (redacted)** | `"Not granted at {clinic}. Allowed at {otherCount} other clinic(s) outside your admin scope."` |
| **Not granted anywhere** | `"No assigned role or SCIM group grants this permission at any clinic. {editableSuggestion}"` |
| **Active Layer 5 exception** | `"Blocked by {denyName}, currently bypassed by Exception #{excId} (approved by {approver}, expires {expiryDate})."` |
| **Restricted L5 / HR attribute (partial viewer)** | `"A restricted organization compliance policy blocks this action at {clinic}. Contact your Org Admin for eligibility details (ref: {policyId})."` |
| **Policy service error** | `"Unable to verify whether deny policies apply at {clinic}. Effective access cannot be confirmed right now — try again or contact support."` |

---

## 6. Engineer-Ready Data Contracts & API Spec

### 6.1 TypeScript Types
```ts
export type LayerKind =
  | 'org_default'   // L1
  | 'scim_group'    // L2
  | 'clinic_role'   // L3
  | 'custom_role'   // L4
  | 'deny_policy';  // L5

export type Editability =
  | 'editable'
  | 'external_scim'
  | 'locked_org_policy'
  | 'locked_viewer_role';

export type EffectiveStatus =
  | 'allowed'
  | 'blocked_override'
  | 'blocked_no_grant'
  | 'not_granted_other_scope'
  | 'not_granted'
  | 'account_suspended'
  | 'check_failed';

export type LayerOutcome =
  | 'grants'
  | 'grants_overridden'
  | 'denies_wins'
  | 'denies_bypassed_by_exception'
  | 'denies_no_grant'
  | 'wrong_scope'
  | 'condition_not_met'
  | 'role_lacks_permission'
  | 'not_assigned';

export interface ScopeRef {
  kind: 'org_wide' | 'clinic_list' | 'single_clinic' | 'redacted';
  clinicIds: string[];          // empty when org_wide or redacted
  clinicLabels: string[];       // human names visible to viewer
  totalClinicCount: number;     // e.g. 12 for org_wide, or total including redacted
  redactedCount?: number;
  coversTargetClinic: boolean;
}

export interface ConditionCheck {
  attributeKey: string;         // e.g. 'employment_type'
  attributeLabel: string;       // e.g. 'Employment type'
  operator: 'eq' | 'neq' | 'in' | 'not_in' | 'lt' | 'gt' | 'exists';
  expectedDisplay: string;      // e.g. 'Part-time locum'
  actualDisplay: string;        // 'Part-time locum' or '[Restricted]'
  redacted: boolean;
  matched: boolean;
}

export interface ActiveExceptionRef {
  exceptionId: string;          // e.g. 'EXC-412'
  approvedByName: string;
  expiresAt: string;            // ISO-8601
}

export interface SyncStatus {
  provider: 'okta' | 'entra_id' | 'google_workspace' | 'generic_scim';
  state: 'healthy' | 'stale' | 'error';
  lastSyncedAt: string;
  sourceUpdatedAt?: string;
  slaMinutes: number;           // e.g. 60
  errorMessage?: string;
}

export interface AccessSourceSummary {
  assignmentId: string | null;  // null for unassigned L4 slot
  layerIndex: 1 | 2 | 3 | 4 | 5;
  layerKind: LayerKind;
  name: string;                 // e.g. 'Clinic Lead' or 'SCIM: Relief-Vet-Float'
  externalId?: string;          // IdP group ID or policy code
  scope: ScopeRef;
  editability: Editability;
  editBlockedReason?: string;
  syncStatus?: SyncStatus;      // L2 only
  expiresAt?: string;
  isRedacted: boolean;
  availableActions: Array<
    | 'edit_assignment'
    | 'remove_assignment'
    | 'assign_custom_role'
    | 'copy_it_snippet'
    | 'retry_scim_sync'
    | 'view_scim_mapping'
    | 'request_exception'
    | 'view_policy'
    | 'open_org_default_settings'
  >;
}

export interface LayerEvaluation {
  layerIndex: 1 | 2 | 3 | 4 | 5;
  layerKind: LayerKind;
  source: AccessSourceSummary;
  outcome: LayerOutcome;
  conditions: ConditionCheck[];
  exception?: ActiveExceptionRef;
  reasonCode: string;           // machine-readable audit code
}

export interface OtherClinicGrantRef {
  clinicId?: string;            // omitted if redacted
  clinicLabel?: string;         // omitted if redacted
  layerIndex: 1 | 2 | 3 | 4;
  sourceName: string;
  redacted: boolean;
}

export interface PermissionDecisionTrace {
  permissionKey: string;        // 'controlled_substances.log.approve'
  label: string;                // 'Approve controlled-substance logs'
  domain: string;               // 'controlled_substances'
  domainLabel: string;          // 'Controlled Substances'
  synonyms: string[];           // ['DEA', 'narcotics', 'schedule II']
  riskTier: 'standard' | 'elevated' | 'dea_regulated';
  targetClinicId: string;
  effectiveStatus: EffectiveStatus;
  winningLayerIndices: Array<1 | 2 | 3 | 4 | 5>;
  summarySentenceArgs: Record<string, string | number | string[]>;
  layers: LayerEvaluation[];    // ALWAYS length >= 5 (one entry per layer, or multiple for multi-group L2/multi-policy L5)
  otherClinicGrants: OtherClinicGrantRef[];
  redactedOtherClinicCount: number;
  evaluatedAt: string;
}

export interface MemberAccessResponse {
  etag: string;
  member: {
    id: string;
    fullName: string;
    email: string;
    accountStatus: 'active' | 'invited' | 'suspended';
    attributes: Array<{ key: string; label: string; value: string; redacted: boolean }>;
  };
  targetClinic: { id: string; code: string; name: string };
  accessibleClinics: Array<{ id: string; code: string; name: string; roleCount: number; isAssigned: boolean }>;
  redactedAccessibleClinicCount: number;
  banners: Array<
    | { kind: 'override_summary'; count: number; samplePermissionKey: string }
    | { kind: 'scim_stale'; lastSyncedAt: string; provider: string; errorMessage?: string }
    | { kind: 'account_suspended'; suspendedAt: string }
    | { kind: 'policy_engine_degraded'; failedLayers: LayerKind[] }
  >;
  sources: AccessSourceSummary[];
  permissions: PermissionDecisionTrace[];
  counts: { all: number; blocked: number; allowed: number; otherClinic: number; notGranted: number };
  evaluatedAt: string;
}
```

### 6.2 Endpoints
| Method & Path | Purpose | Notes |
| :--- | :--- | :--- |
| `GET /api/v1/orgs/:orgId/members/:memberId/effective-access?clinicId=:clinicId` | Hydrates page: member metadata, banners, sources, all permissions + traces, counts, `etag`. | Return `503` only on total outage; on Layer 5 timeout return `200` with `check_failed` + `policy_engine_degraded` banner. |
| `GET /api/v1/orgs/:orgId/members/:memberId/access-matrix?scope=assigned\|all&page=1&limit=10` | Hydrates multi-clinic comparison matrix. | Paginate clinics (default 10 columns/page) for large veterinary groups. |
| `POST /api/v1/orgs/:orgId/members/:memberId/access-preview` | Dry-runs proposed L3/L4 add/edit/remove against current L1–L5 state. | Returns `{ diffs[], stillBlockedWarnings[], redundantGrantNotices[] }`. |
| `PUT /api/v1/orgs/:orgId/members/:memberId/assignments` | Saves L3/L4 change with `If-Match: <etag>` and optional `auditReason`. | `409 Conflict` if member access changed concurrently; logs DEA audit event. |
| `POST /api/v1/orgs/:orgId/access-exception-requests` | Submits Layer 5 exception request from Clinic Manager. | Requires `memberId`, `permissionKey`, `clinicId`, `policyId`, `expiresAt`, `justification`. |
| `GET /api/v1/orgs/:orgId/members/:memberId/access-export?clinicId=&format=csv\|json` | Audit-ready snapshot with timestamp, all 5 layers, and policy IDs. | Redacts attributes viewer cannot access. |

---

## 7. States, Edge Cases & Partial-Visibility Rules

| # | State / Edge Case | Expected UX Behavior |
| :--- | :--- | :--- |
| 1 | **Initial loading** | Skeleton rows matching exact desktop column heights (prevent CLS) + skeleton Inspector; clinic selector interactive once header resolves. |
| 2 | **Search returns 0 matches** | Empty state: `"No permissions match 'xyz' at Northside Vet."` + suggestions (`Clear search`, `Search synonym hints: DEA, prescriptions, refunds`). |
| 3 | **Filter `Blocked` has 0 items** | Positive empty state: `"No explicit deny policies are blocking any grants at Northside Vet."` + `Show all 48 permissions`. |
| 4 | **No clinic assignments (L1 only)** | Valid state! Info notice: `"Sam has no clinic-specific roles or SCIM groups yet — only Organization Default Staff (L1) applies."` + `+ Assign clinic role`. |
| 5 | **Multiple Layer 5 denies match** | List **every** matching deny in `layers[]` (never short-circuit). Verdict says `Blocked by 2 deny policies`; plain-language text warns removing one leaves the other active. |
| 6 | **Multiple additive grants (L2 + L3)** | Show `Allowed via 2 sources` in table; removing L3 triggers redundancy notice in Pre-Save Preview. |
| 7 | **Org-wide Allow + Scoped Deny** | At unblocked clinic: `Allowed`; at audit-hold clinic: `Blocked · Deny policy`; Matrix immediately makes scope boundary obvious. |
| 8 | **SCIM sync stale (> SLA) or failed** | Persistent warning banner above fold (`"Last Okta sync failed 14h ago — L2 memberships may be outdated"`), plus `Sync overdue · 14h` badge on L2 card. |
| 9 | **Policy engine timeout / failure** | Fail closed! Permissions show `Check failed` (`▲!`), banner warns decisions cannot be verified, `Retry check` button shown, Edit/Save temporarily warns preview unavailable. |
| 10 | **Partial viewer permissions (Clinic Manager)** | Cannot see names of unmanaged clinics (`"Allowed at 1 other clinic outside your scope"`), cannot see restricted HR attributes (`"[Restricted]"`), still sees blocking policy ID + owner contact + `Request exception`. |
| 11 | **Suspended / deactivated account** | Top banner disables effective access; verdict switches to `Suspended`; underlying layer assignments stay inspectable (dimmed, labeled `Inactive while suspended`) so offboarding/rehire audits work. |
| 12 | **Active temporary Layer 5 exception** | L5 card shows `Bypassed by Exception #EXC-412` + approver + expiration countdown; permission evaluates `Allowed` with subtle sub-label `Via exception until Jan 10`. |
| 13 | **Optional L4 unassigned or deprecated** | L4 always appears in trace (`Not assigned`, or `⚠ Deprecated custom role — review`). |
| 14 | **Large org (120+ clinics)** | Clinic selector is a searchable combobox grouped `Assigned` → `Recently viewed` → `Other clinics`. Matrix defaults to assigned clinics, paginated 10/page. |
| 15 | **Concurrent admin edit (`409`)** | Non-destructive error banner inside Edit Drawer: `"Sam's access changed while you were editing (updated 2m ago by Jordan Lee). Refresh to review before saving."` |

---

## 8. Accessibility & Keyboard Specification

* **Landmarks & semantics:**
  * Main table uses native `<table>` (`<thead>`, `<th scope="col">`, `<tbody>`, `<th scope="row">` for permission names) grouped with separate `<tbody>` + `<tr><th colspan="5" scope="colgroup">Domain</th></tr>` headers — never clickable `<div>` grids without grid roles.
  * Selected row sets `aria-current="true"` (or `aria-selected` in listbox/grid) and its Inspect button uses `aria-expanded="true"` + `aria-controls="decision-trace-panel"`.
  * Inspector panel is an `<aside aria-label="Decision trace for <permission>">`.
  * Filter chips use `aria-pressed="true|false"` inside a `role="group" aria-label="Filter permissions by effective status"`.
  * `aria-live="polite"` offscreen region announces scope changes (`"Showing Northside Vet. 48 permissions: 1 blocked, 29 allowed."`), search counts, and copy-snippet confirmations.
* **Keyboard shortcuts** (suppressed when typing in inputs/modals):
  * `/` — Focus permission search input
  * `↑` / `↓` (or `j` / `k`) — Move row focus & update Inspector trace
  * `Enter` / `Space` — Open Inspector (tablet/mobile) or move focus into Inspector heading (desktop)
  * `Esc` — Close slide-over drawer / modal and return focus to triggering row button
  * `c` — Copy deep link to currently inspected `(clinic, permission)` trace
* **Focus & zoom targets:**
  * Visible `:focus-visible` ring (`2px solid`, `2px` offset, ≥ 3:1 contrast against adjacent background).
  * Minimum touch/click target `44×44 px` on mobile, `≥ 32px` row action hit target on desktop.
  * Zero horizontal overflow at **400% zoom / 320 CSS px** viewport width (WCAG 2.2 Reflow).
  * Color contrast: ≥ 4.5:1 for all text (including muted secondary metadata and permission keys); ≥ 3:1 for icons, borders, and focus rings.

---

## 9. Telemetry & QA Acceptance Criteria

### 9.1 Telemetry Events (No PII / No Raw HR Attribute Values)
* `access_view_opened` `{ clinic_count, has_override, scim_stale, viewer_role }`
* `access_scope_changed` `{ from_assigned: boolean, to_assigned: boolean }`
* `permission_trace_inspected` `{ permission_domain, risk_tier, effective_status, trigger: 'auto'|'click'|'search'|'matrix'|'deeplink' }`
* `access_preview_warning_shown` `{ warning_kind: 'still_blocked_by_l5'|'redundant_grant', layer_kind }`
* `access_remediation_action` `{ action: 'copy_it_snippet'|'request_exception'|'edit_l3'|'edit_l4'|'retry_sync' }`
* `access_export_downloaded` `{ format, view }`

**North-star metrics:** Reduce `"why can't X do Y"` permission support tickets by ≥ 50% within 90 days; median time from `access_view_opened` to `permission_trace_inspected` + remediation action < 30 seconds; < 5% of local role edits followed by a support ticket within 48 hours.

### 9.2 Binary Engineering Acceptance Criteria
1. **3-second diagnosis:** Opening Sam Rivera's page at `Northside Vet` displays the Override Alert banner above the fold, floats `Approve controlled-substance logs` to the pinned `Overridden & Blocked` group, and auto-opens its Decision Trace showing L5 overriding L3 with the matched `employment_type = locum_part_time` condition.
2. **All 5 layers always rendered:** Decision Trace displays an explicit entry for L1, L2, L3, L4, and L5 even when L4 is unassigned or a layer has no matching grant.
3. **Mutability distinction:** L2 (`Synced · Read-only`) and L5 (`Locked · Org policy`) never render an enabled/disabled Edit button; both expose a working alternate action (`Copy IT request snippet` / `Request exception` / `View policy`).
4. **Pre-save warning works:** Adding `Clinic Lead` to a `locum_part_time` account triggers the `No change for 1 permission still blocked by policy` warning *before* Save is committed.
5. **Grayscale & forced-colors proof:** With browser CSS `filter: grayscale(100%)` *and* in Windows High Contrast / Chrome DevTools `forced-colors: active` emulation, all 7 effective statuses, 3 editability badge shapes, and scope match/mismatch indicators remain 100% distinguishable without hovering.
6. **Fail-closed check:** Simulating a Layer 5 API timeout renders `Check failed` (`▲!`) + warning banner — never `Allowed`.
7. **Partial-visibility check:** Logging in as a single-clinic Manager never leaks unmanaged clinic names, sensitive redacted attributes, or hidden L5 rule bodies in either the DOM or JSON export.
8. **Deep-link fidelity:** Opening a copied trace URL in a fresh session restores exact clinic scope, filter chip, search text, and inspected permission trace.
9. **Keyboard & SR pass:** Full diagnosis (change clinic → filter blocked → inspect trace → open Request Exception → Esc back) completes with keyboard only; VoiceOver/NVDA announces status, deciding layer, and scope accurately on every row and filter transition.
