**Assumptions & Tier:** Bramblecare sits in the **regulated enterprise** tier (multi-site veterinary group, controlled-substance compliance, external push-based SCIM 2.0 directory). Numeric windows and thresholds below are starting-point defaults, and unknown customer/provider figures use bracketed placeholders (`[Organization Name]`, `[IdP Provider]`, `[Clinic A]`, `[Retention Window]`). Illustrative names and timestamps for Sam's scenario demonstrate exact UI behavior.

> **Security boundary:** All disabled controls, badges, read-only locks, and client-side permission traces are UX guidance only. Bramblecare's backend authorization engine must independently evaluate all five layers, non-escalation, separation of duties (SoD), and sole-owner guards on every read and write API request.

---

## 1. Information Architecture & Persistent Context

### Route & navigation placement
`Organizations / [Organization Name] / People & Access / Members / Sam ([memberId])`

Tabs on the Member Access page:
1. **`Access & Layers`** — Summary of all 5 layers split into *Locally managed* vs. *Externally managed*, active account attributes used by policies, and clinic scope summary.
2. **`Effective Permissions`** *(default landing tab when linked from a support ticket or "Check access" shortcut)* — Searchable permission checker, scope selector, resource-grouped verb list, multi-clinic comparison toggle, and the `"Check why"` provenance inspector.
3. **`Activity & Audit`** — Member-scoped, append-only authorization audit log with before/after diffs and export.

Directory siblings keep pending invitations visibly separate (`Members` | `Pending invites` | `Role catalog` | `IdP mappings` | `Policies`).

### Persistent multi-tenant chrome
Keep all three elements visible in the top bar across every screen (never buried in a profile menu):
- **Active organization name + switcher trigger:** Dropdown lists each org and accessible clinic alongside the signed-in admin's role badge in that tenant (e.g., `Admin` vs. `Clinic Manager` vs. `Viewer`), marking the current row with a check icon + `Current`.
- **Signed-in user's current role badge** in the active scope (icon + text, e.g., `Org Owner`, `Clinic Manager · [Clinic A]`).
- **Role-transition & stale-tab handling:** Switching orgs or clinics immediately updates the header role badge and announces the change via an `aria-live="polite"` region (*"Switched to [Clinic B]. Your role is Viewer."*). If the current route is unauthorized in the destination tenant, redirect to that tenant's default landing view with an informational notice rather than rendering a raw 403 screen or stale data. If permissions change in another tab, the next mutation re-checks server-side, preserves safe read context, and explains the revocation calmly.

### Support impersonation ("View as") chrome
When Bramblecare support inspects a member's view:
- Pin a full-width high-contrast banner above the app chrome: `Viewing as [Support Agent] acting on behalf of [Admin Name] · Target: [Organization Name] / [Clinic A] · Read-only · Expires in 00:42:10 UTC` + primary `Exit view-as` button.
- Default to **read-only**. Write-capable impersonation requires documented customer consent or ticket ID, mandatory reason capture, and a short auto-expiry (starting point: 30–60 minutes).
- Every event logs **both** actor identities (Section 9).

---

## 2. Page Layout Blueprint (1280×800 Desktop Target)

Design the `Effective Permissions` tab as a split pane so the admin never loses list/filter context while diagnosing a block.

```text
+-----------------------------------------------------------------------------------------+
| [Org Switcher: [Organization Name] v]   [Role badge: Clinic Manager · [Clinic A]]  [?]  |
+-----------------------------------------------------------------------------------------+
| < Members   Sam (sam@[domain])  [● Active]  [⇆ SCIM-synced]  [Attr: Part-time locum]    |
| Active layers:  Ext (2): [🔒 Org Default] [🔒 [IdP] Clinic A Staff]                     |
|                 Local (2): [Clinic Lead · [Clinic A]] [Custom: Evening Intake · [C.A]]  |
|                 Policy (1): [⊘ Locum CS Restriction · All clinics]                      |
|-----------------------------------------------------------------------------------------|
| [Access & Layers]  [*Effective Permissions*]  [Activity & Audit]                        |
+------------------------------------------------------+----------------------------------+
| Search: [Approve controlled-substance logs      ] [x]| PROVENANCE INSPECTOR (420px)     |
| Scope:  [Clinic: [Clinic A] v]  [Compare clinics]    |                                  |
| Filter: [All] [⊘ Denied] [− Not granted] [Overrides] | Approve controlled-substance     |
|         [Sensitive]   [ ] Show technical keys        | logs                             |
|                                                      | Scope: [Clinic A]  [⚠ Sensitive] |
| Precedence: Explicit deny overrides allow; otherwise |----------------------------------|
| any allow grants access; default is not granted.     | [⊘ DENIED (POLICY)]              |
|------------------------------------------------------| Winning rule: Locum Controlled-  |
| v Controlled Substances (1 denied · 2 allowed)       | Substance Restriction overrides  |
|   Action                        Verdict    Source    | Clinic Lead because Sam is       |
| > View logs          [✓ Inher.] [Clinic A] [IdP]     | tagged Part-time locum.          |
| > Create draft entry [✓ Direct] [Clinic A] Local     |----------------------------------|
| * Approve logs       [⊘ Policy] [All cln.] Policy    | ALL 5 EVALUATION LAYERS          |
|   [⚠ Sensitive]                                      | 1. Org default       [No grant]  |
| > Export DEA report  [− None  ] [Clinic A] —         | 2. [IdP] group       [OVERRIDDEN]|
|                                                      | 3. Direct clinic     [OVERRIDDEN]|
| > Inventory (0 denied · 3 allowed)                   | 4. Secondary custom  [No grant]  |
| > Medical Records (0 denied · 5 allowed)             | 5. Explicit deny     [WINNING]   |
|                                                      |----------------------------------|
|                                                      | [Route log to another approver]  |
|                                                      | [v Inspect technical rule]       |
+------------------------------------------------------+----------------------------------+
```

**Layout mechanics & clipping guardrails:**
- Grid container uses `box-sizing: border-box`, `min-width: 0`, `min-height: 0` on both panes so text wraps cleanly instead of overflowing horizontally.
- Inspector header and action footer use `flex-shrink: 0`; middle 5-layer chain scrolls independently inside `800px` height with zero mid-line row clipping.
- Every inline `<svg>` icon carries explicit `width`, `height`, and `flex-shrink: 0` (16px inline badges, 14px table chips, 20px verdict headers).
- Use `font-variant-numeric: tabular-nums` for all counts, timestamps, expiries, and version/sync numbers.
- **Responsive breakpoint (<1024px):** Collapse the right-hand provenance inspector into a full-height slide-over drawer triggered by clicking a row's `Check why` button, keeping the main table full-width.

---

## 3. Visual Grammar: Four States, Scope & Editability (No Color Alone)

### 3.1 Four effective permission states
Every table cell, comparison column, and verdict header pairs **distinct icon geometry + text label + border/surface treatment**. Color is reinforcement only.

| State | Enum | Icon Shape | Label | Border / Surface | Meaning | Directly editable here? |
|---|---|---|---|---|---|---|
| **Direct allow** | `ALLOWED_DIRECT` | Solid filled circle with check | `Allowed (Direct)` | Solid 1px border | Granted directly to this user at this scope via Layer 3 or direct Layer 4 | Yes, if permitted by non-escalation |
| **Inherited allow** | `ALLOWED_INHERITED` | Outlined circle with link/arrow | `Allowed (Inherited)` | Dashed 1px border | Granted via Layer 1 org default, Layer 2 SCIM group, or group-bound Layer 4 | No — edit source role or `[IdP Provider]` |
| **Implicit deny** | `IMPLICIT_DENY` | Empty square/circle with dash `−` | `Not granted` | Dotted 1px muted border | No matching allow or explicit deny rule (default-deny baseline) | Assign an allowed role to grant |
| **Explicit deny** | `DENIED_POLICY` | Octagon / circle-slash `⊘` | `Denied (Policy)` | Solid 2px border + subtle diagonal hatch on verdict header | Layer 5 restriction policy forbids it; **overrides every allow** | Only via governing policy (usually locked) |

**Mandatory precedence statement** (rendered verbatim above the permissions list and inside the inspector info line):
> *"Explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default."*

### 3.2 Scope-boundary indicators (multi-site verification)
Never differentiate clinics or scopes using color-coded pills alone:

| Scope type | Icon | Label format | Matching rule |
|---|---|---|---|
| Organization-wide | Globe / grid building | `Org-wide (all clinics)` | Applies to every clinic in `[Organization Name]` |
| Single clinic | Clinic / map-pin | `Site: [Clinic A]` | Applies only when target clinic ID matches `[Clinic A]` |
| Explicit clinic subset | Stacked pins | `2 of [N] clinics` *(expandable list)* | Applies only to listed clinic IDs |
| Out-of-scope assignment | Hollow pin + slash | `Other site: [Clinic B]` | Displayed dimmed with explicit text `Does not apply at [Clinic A]` |
| Attribute-scoped policy | Shield + tag | `All clinics · when [attr]` | Applies across listed sites only if account attribute predicate evaluates true |

**Two ways to verify multi-site scope boundaries:**
1. **Single-clinic focus (default):** `Scope: [Clinic A]` dropdown evaluates every row against one site. If the member holds `Clinic Lead` at `[Clinic A]` while the admin inspects `[Clinic B]`, the winning verdict is `Not granted` and an explicit **scope-mismatch callout** explains: *"Sam holds Clinic Lead at `[Clinic A]`, not `[Clinic B]`."*
2. **`Compare clinics` matrix mode:** Switches the permissions list to a compact cross-site comparison grid (sticky left `Resource / Action` column + one column per assigned clinic, plus `Org Default`). Each cell renders the icon + short label (`Direct`, `Inher.`, `—`, `Policy`) with full accessible name `Approve controlled-substance logs at [Clinic B]: Not granted`. Shows at most 5 clinics before horizontal scroll with sticky labels and pagination/filter by clinic.

### 3.3 Source & editability badges
| Badge | Icon | Label | Interactive behavior |
|---|---|---|---|
| Local editable | Pencil | `Local · Editable` | Clicking opens inline role/assignment edit drawer (subject to non-escalation & blast-radius preview) |
| External directory | Padlock + directory arrows | `SCIM · Read-only ([IdP Provider])` | Controls are `aria-disabled="true"` (focusable) naming the mapped group and provider; never renders an editable dropdown |
| Built-in system role | Lock | `System · Immutable` | Assignment may be changed locally, but the role's permission bundle cannot be edited (`View permissions` only) |
| Compliance / policy lock | Shield + lock | `Policy · Locked ([Owner Role])` | Read-only unless the viewing admin holds policy-management authority |
| Temporary (JIT) | Clock | `Temporary · Expires [YYYY-MM-DD HH:MM UTC]` | Shows baseline revert role, reason, approver, `Revoke now`, and bounded `Extend` |
| Local override on SCIM user | Pin / tag | `Local override · Not managed by [IdP Provider]` | Explicitly tells admins SCIM will not overwrite or auto-deprovision this grant |

---

## 4. Resource Grouping, Ordering & Search

Do **not** render an undifferentiated checkbox matrix or raw scope tokens (`controlled_substances:logs:approve`) as primary labels.

- **Group by veterinary domain resource:** `Controlled Substances`, `Medical Records`, `Patient Orders`, `Inventory & Pharmacy`, `Scheduling`, `Billing & Payments`, `Reports & Exports`, `Clinic Administration`, `Organization Security`.
- **Order actions lowest → highest risk inside each group:** `View` → `Create` → `Edit` → `Approve` → `Export` → `Delete` / `Administer`.
- **Plain-language verb labels primary:** e.g., `Approve controlled-substance logs`, `Export DEA reconciliation report`.
- **High-impact badges:** Tag regulated/irreversible actions with triangle/shield icon + text (`Sensitive` or `Controlled`).
- **Technical keys toggle (default OFF):** `Show technical keys` reveals muted monospace keys (`controlled_substances:logs:approve`) beneath each action label for API engineers and support escalation.
- **Quick-search combobox ("Check permission"):** Fuzzy matches plain-language verbs, synonyms (e.g., `"DEA"`, `"narcotic"`, `"sign off"`), and raw technical keys even when the toggle is off. Selecting a result auto-expands its resource group, scrolls/focuses the row, and opens its provenance inspector.
- **Filter chips:** `All`, `Denied (Policy)`, `Not granted`, `Overrides only` (shows rows where Layer 5 overrides an allow or Layer 3/4 expands beyond Layer 1/2), `Externally managed`, `Sensitive`. Announce updated result count via `aria-live="polite"`.
- **Collapse defaults:** When browsing without a search query, expand only the first group containing a `Denied (Policy)` item (or `Controlled Substances` if deep-linked from a ticket); show summary counts (`1 denied · 2 allowed · 1 not granted`) on collapsed group headers so admins scan exceptions in one glance.

---

## 5. Worked Scenario: Diagnosing Sam's Ticket

> Ticket: *"Why can't Sam approve controlled-substance logs? I gave him the Clinic Lead role!"*

### Primary view: `Approve controlled-substance logs` at `[Clinic A]`

**Header verdict banner:**
- **State:** `⊘ Denied (Policy)` (`DENIED_POLICY`) — `Evaluated 2026-12-27 18:29:32 UTC`
- **Winning rule callout:** *"Blocked at `[Clinic A]`: Explicit deny policy **Locum Controlled-Substance Restriction** overrides **Clinic Lead** (direct role) and **`[Clinic A — Staff]`** (`[IdP Provider]` group). This policy matches because Sam's account attribute `Employment type` is **`Part-time locum`** (synced from `[IdP Provider]`)."*

**All 5 evaluation layers (always render all 5 slots—never hide empty layers):**

| Layer | Layer Type | Assigned Rule / Group | Scope | Source & Editability | Match Condition | Effect | Trace Status | Next Action |
|---|---|---|---|---|---|---|---|---|
| **1** | Org-wide default staff role | `Standard Clinic Staff` | `Org-wide` | `Local · System` | Always applies | `No grant` (does not include approve) | `NO MATCH` | `View role` |
| **2** | SCIM-synced clinic group | `[Clinic A — Staff]` | `Site: [Clinic A]` | `SCIM · Read-only ([IdP Provider])` | Group member | `Allow` (read/create only? → see note below)* | `OVERRIDDEN` *(by Layer 5)* — or `NO MATCH` | `Manage in [IdP Provider]` (copies group ID) |
| **3** | Direct per-clinic role | `Clinic Lead` | `Site: [Clinic A]` | `Local · Editable` | Direct assignment (2026-12-27 18:10 UTC) | `Allow` *(includes Approve)* | `OVERRIDDEN` *(by Layer 5)* | `Edit assignment` · `View role` |
| **4** | Secondary custom role | `Evening Intake Coordinator` | `Site: [Clinic A]` | `Local · Editable` | Direct assignment | `No grant` | `NO MATCH` | `View custom role` |
| **5** | Explicit deny policy | **`Locum Controlled-Substance Restriction`** | `All clinics` | `Policy · Locked (Compliance)` | `account_type = locum_part_time` *(SCIM-synced)* | **`Deny`** | **`WINNING RULE`** | `Contact Compliance Owner` / `Request exception` |

*\*Note on display precision:* Never use strikethrough alone to mark overridden layers. Pair muted strikethrough text with the explicit status chip **`OVERRIDDEN BY LAYER 5`** (icon + uppercase text) and explain: *"Removing `Clinic Lead` is not needed and will not unblock this action while Layer 5 matches."* If Layer 2 in a customer's config *also* grants approval (e.g., group `[Clinic A — Leads]`), Layer 2 renders `Allow` + `OVERRIDDEN BY LAYER 5` too, so the admin sees **every** blocked grant.

**Inspector footer actions (fixed, `flex-shrink: 0`):**
- **Primary immediate workflow alternative (one-off handoff):** `Route this log to another approver` — prevents admins from requesting permanent elevation or relaxing compliance rules just to close today's shift.
- **Root-cause path (conditional on what caused Layer 5):**
  - If `account_type = locum_part_time` is **wrong**: *"Update Employment type in `[IdP Provider]` (last received `2026-12-27 14:02:39 UTC`). Local editing is disabled so SCIM won't revert it."*
  - If Sam truly **is** a part-time locum: *"Blocked by compliance rule. Request a documented policy exception from `[Compliance Owner Team]` (requires reason + expiry)."*
- **Secondary disclosure:** `▸ Inspect technical rule` (collapsed by default) reveals rule ID, SCIM group external ID, raw attribute snapshot, backend scope key `controlled_substances:logs:approve`, and JSON evaluation trace.

### Additional edge cases the same UI must diagnose cleanly
1. **Clinic scope mismatch:** Admin checks `[Clinic B]` instead of `[Clinic A]`. Verdict = `− Not granted` (if locum policy is `All clinics`, verdict stays `⊘ Denied (Policy)` with Layer 3 tagged **`OUT OF SCOPE — applies only to [Clinic A]`**!). Specify that Layer 5 outranks Layer 3 even when Layer 3 is out of scope, while still flagging the scope mismatch so fixing only Layer 5 wouldn't silently surprise the admin at `[Clinic B]`.
2. **Stacked allows ("Would remain allowed"):** When two layers both allow and no deny matches (e.g., Layer 2 SCIM `[Clinic A — Leads]` + Layer 3 direct `Clinic Lead`), mark the highest-precedence grant as `WINNING RULE` and the secondary grant as `ALSO ALLOWS`. If the admin starts removing Layer 3, the blast-radius banner warns: *"Sam will still have this permission via Layer 2 SCIM group `[Clinic A — Leads]`."*
3. **Suspended account:** Override header verdict with a banner **`Account suspended — all access inactive`**. Show stored layers for diagnostic context, but never display green/solid `Allowed` badges as active capability.

---

## 6. Engineer-Ready Data Contract & Evaluation Logic

### TypeScript contract
```ts
export type PermissionState =
  | 'ALLOWED_DIRECT'
  | 'ALLOWED_INHERITED'
  | 'IMPLICIT_DENY'
  | 'DENIED_POLICY';

export type LayerNumber = 1 | 2 | 3 | 4 | 5;

export type SourceKind = 'LOCAL' | 'SCIM_IDP' | 'SYSTEM' | 'COMPLIANCE_POLICY';

export interface ScopeRef {
  kind: 'ORG' | 'CLINIC' | 'CLINIC_SET';
  clinicIds: string[];          // empty when kind === 'ORG'
  displayLabel: string;         // e.g., "Org-wide" | "Site: [Clinic A]" | "2 of 4 clinics"
}

export interface EvaluatedLayer {
  layer: LayerNumber;
  layerType:
    | 'ORG_DEFAULT_ROLE'
    | 'SCIM_CLINIC_GROUP'
    | 'DIRECT_CLINIC_ROLE'
    | 'SECONDARY_CUSTOM_ROLE'
    | 'EXPLICIT_DENY_POLICY';
  ruleId: string | null;        // null when layer has no assignment
  ruleName: string | null;
  effect: 'ALLOW' | 'DENY' | 'NO_GRANT';
  scope: ScopeRef | null;
  inTargetScope: boolean;       // false if scope excludes queried clinicId
  source: {
    kind: SourceKind;
    providerName?: string;      // e.g., "[IdP Provider]"
    externalGroupId?: string;
    lastSyncedAt?: string;      // ISO-8601 UTC
    isStale?: boolean;
  };
  editability: {
    canEditHere: boolean;
    reasonCode:
      | 'EDITABLE'
      | 'SCIM_MANAGED'
      | 'SYSTEM_IMMUTABLE'
      | 'POLICY_LOCKED'
      | 'NON_ESCALATION'
      | 'MISSING_PERMISSION'
      | 'CONFIDENTIAL_REDACTED';
    explanation: string;        // Plain-language message (no leaked secrets/admin PII)
    ownerContactLabel?: string; // Role/team label, e.g., "Compliance Team"
  };
  matchConditions?: Array<{
    attribute: string;          // e.g., "account_type"
    expected: string;           // e.g., "locum_part_time"
    actual: string | null;      // null if missing/unknown
    actualSource: 'LOCAL' | 'SCIM_IDP';
    matched: boolean;
  }>;
  traceStatus:
    | 'WINNING_RULE'
    | 'ALSO_DENIES'
    | 'ALSO_ALLOWS'
    | 'OVERRIDDEN'
    | 'OUT_OF_SCOPE'
    | 'NO_MATCH'
    | 'NONE_ASSIGNED';
  isTemporary?: boolean;
  expiresAt?: string;           // ISO-8601 UTC
  revertsToRoleName?: string;
  redacted?: boolean;           // true if viewer lacks permission to see rule name
}

export interface EffectivePermissionTrace {
  memberId: string;
  memberStatus: 'ACTIVE' | 'PENDING_INVITE' | 'SUSPENDED';
  clinicId: string;
  permissionKey: string;        // e.g., "controlled_substances:logs:approve"
  permissionLabel: string;      // e.g., "Approve controlled-substance logs"
  resourceGroup: string;
  riskTags: Array<'SENSITIVE' | 'CONTROLLED'>;
  requiresPermissions: string[]; // Prerequisite read/view keys
  evaluationStatus: 'COMPLETE' | 'INCOMPLETE_ERROR';
  evaluatedAt: string;          // ISO-8601 UTC
  finalState: PermissionState | 'UNKNOWN_FAIL_CLOSED';
  winningSummary: string;       // Plain-language 1-2 sentence explanation
  winningLayer: LayerNumber | null;
  fallbackAllowLayers: LayerNumber[]; // Allows that remain if winning allow is removed
  layers: [
    EvaluatedLayer, // 1: Org default
    EvaluatedLayer, // 2: SCIM clinic group
    EvaluatedLayer, // 3: Direct per-clinic role
    EvaluatedLayer, // 4: Secondary custom role
    EvaluatedLayer, // 5: Explicit deny policy
  ];
  suggestedNextActions: Array<{
    kind: 'HANDOFF' | 'EDIT_LOCAL' | 'UPDATE_IDP' | 'REQUEST_EXCEPTION' | 'VIEW_POLICY';
    label: string;
    href?: string;
  }>;
}
```

### Deterministic evaluation & tie-breaking rules
1. **Fail-closed on incomplete data:** If the policy service (Layer 5) or SCIM attribute lookup fails or times out, set `evaluationStatus = 'INCOMPLETE_ERROR'` and `finalState = 'UNKNOWN_FAIL_CLOSED'`. **Never** compute and render `Allowed` from Layers 1–4 alone. Display: *"Evaluation incomplete — explicit deny policies could not be verified. Access cannot be confirmed."*
2. **Member status gate:**
   - `SUSPENDED` → force runtime effective access to inactive; render stored layers strictly for diagnostics.
   - `PENDING_INVITE` → label banner `Projected access once invite is accepted` (never active access).
3. **Scope filter:** Evaluate `inTargetScope` for each layer (`ORG` matches all clinics; `CLINIC`/`CLINIC_SET` matches iff `clinicId ∈ scope.clinicIds`).
4. **Layer 5 (Explicit Deny):** Filter Layer 5 rules where `inTargetScope === true` and every `matchCondition.matched === true`.
   - If ≥1 matches → `finalState = 'DENIED_POLICY'`. Mark first rule (ordered by policy priority, then `ruleId`) `WINNING_RULE`, any additional matching deny rules `ALSO_DENIES`, and all matching Allow rules across Layers 1–4 `OVERRIDDEN`.
   - *Attribute missing/unknown:* If a required policy attribute is `null`/unavailable during evaluation, emit an explicit evaluation warning (`Attribute missing — treated as policy review required`) and apply the organization's fail-closed compliance default for controlled actions.
5. **Layers 1–4 (Allows):** If no Layer 5 rule matches, collect all `effect === 'ALLOW' && inTargetScope === true`.
   - Determine **state**: If any matching allow comes from Layer 3 (`DIRECT_CLINIC_ROLE`) or a directly-assigned Layer 4 (`SECONDARY_CUSTOM_ROLE`), `finalState = 'ALLOWED_DIRECT'`; otherwise `finalState = 'ALLOWED_INHERITED'`.
   - Determine **winning-rule display tie-break** (so the summary names one deterministic source): `Layer 3 (Direct)` → `Layer 4 (Custom role)` → `Layer 2 (SCIM group)` → `Layer 1 (Org default)`. Mark the winner `WINNING_RULE` and every other matching allow `ALSO_ALLOWS` (populated into `fallbackAllowLayers` for the removal warning).
6. **Default deny:** If no rule matches → `finalState = 'IMPLICIT_DENY'`.
7. **Confidential redaction:** If the viewer lacks permission to read a restricted Layer 5 rule's name or policy logic, return `redacted: true`, `ruleName: "Restricted organization policy"`, and neutral `explanation: "Blocked by a policy managed by [Organization Security/Compliance]."` — never leak secret policy details or private admin emails in client JSON.

---

## 7. Layer Editability & SCIM 2.0 Boundaries

| Layer | Managed Where | Editable on Member Screen? | Exact Lock / Action Copy |
|---|---|---|---|
| **1. Org-wide default staff role** | Org Settings → Role catalog | No (change org default globally or view role) | `Org-wide baseline · Edit in Role catalog` (shows blast-radius count across all members) |
| **2. SCIM-synced clinic group** | Customer's `[IdP Provider]` + Bramblecare IdP mappings | **Locked read-only** | `Synced from [IdP Provider] group "[group-name]". Update membership in [IdP Provider] to change this role.` |
| **3. Direct per-clinic role** | Bramblecare (local assignment) | **Yes** (if admin holds scope + passes non-escalation) | `Edit clinic role` / `Revoke` (explicit Save + blast-radius preview; tagged `Local override` if member is SCIM-synced) |
| **4. Secondary custom role** | Bramblecare custom role catalog (assigned locally or mapped) | Assignment editable if local; role definition opens in Role catalog drawer | `Deny-by-default` custom roles only; shows `Unavailable — requires higher role` for grants above actor's privilege |
| **5. Explicit deny policy** | Org Policies (Compliance / Security Owners) | **Locked** for clinic managers; editable only by policy owners in Policies console | `Managed by [Compliance Team]. Request a time-bound exception or route this item to another approver.` |

### Push-based SCIM 2.0 requirements
Standard SCIM 2.0 is **push-based** (the IdP pushes updates to Bramblecare):
- **Do not** render a misleading `Sync now` pull button on a push-only SCIM integration. Instead display connection health, `Last received sync: YYYY-MM-DD HH:MM:SS UTC`, provisioning endpoint/token health, copyable external group ID, and `"To update immediately, re-push from [IdP Provider] or inspect job logs there."` *(Reserve `Sync now` strictly for pull-based connectors.)*
- **Last-owner drop via SCIM:** Quarantine/block any incoming SCIM update that would remove or downgrade the final active human (or designated break-glass) Org Owner. Keep the owner intact, raise a persistent high-priority alert banner, and log the blocked attempt in the audit log.
- **Deleted, renamed, or unmapped group:** Never silently strip member access. Flag the mapping row with the exact affected member count and require explicit resolution: *Remap to another group*, *Convert to local assignment (confirmed)*, or *Remove synced role*.
- **Sync error / stale directory:** Keep showing the last-known-good synced state labeled `Stale — last synced [YYYY-MM-DD HH:MM:SS UTC]`, summarize the failure without exposing tokens/secrets, and show affected group/user counts.
- **Local overrides & external guests:** Badge explicitly (`Local override — not managed by [IdP Provider]` / `External guest`) with a dedicated directory filter so admins know SCIM will not overwrite or auto-deprovision them.

---

## 8. Safeguards, Hide/Disable Rules & Lifecycle Flows

### Explicit save, blast-radius preview & friction ladder
- **Never auto-save** changes to live shared roles, org defaults, or policies. Stage edits with `Save changes`, `Discard draft`, and an unsaved-change badge (`2 unsaved edits`).
- **Pre-save blast-radius preview** shows:
  1. Exact grouped permission diff (`+ Added`, `− Removed`, highlighting `Sensitive`/`Controlled` items and any auto-enabled prerequisites).
  2. Separate counts of affected **active human members**, **service accounts / integrations** (e.g., DEA/inventory sync bots), and **pending invitations** — with an expandable list when reviewing impacted principals.
  3. Timing & reversibility (`Applies immediately; existing tokens revalidate on next request`).
  4. Specific action verb (`Assign Clinic Lead at [Clinic A]`, `Update custom role`, `Delete role and reassign`) — never generic `OK`.
- **Confirmation friction ladder:**
  - *Low / unused* (renaming/deleting an unused custom role): compact inline confirmation.
  - *Moderate / live* (direct clinic role change or non-sensitive custom role edit): dialog with exact diff + counts + specific verb.
  - *High / broad* (granting controlled-substance approval, editing a role held by many users/services, bulk changes): full blast-radius modal + required reason/ticket field + type-to-confirm role/site name for destructive changes.
  - *Critical / regulated* (overriding a Layer 5 explicit deny, transferring org ownership, disabling SCIM enforcement, overriding SoD): step-up re-authentication and/or dual-admin approval.

### Core authorization guards
- **Deny-by-default custom roles (Layer 4):** New custom roles start with **zero** permissions checked. Optional narrow least-privilege starter templates may be offered (never default to cloning Admin). Built-in system roles stay immutable.
- **Permission dependencies:** Enabling `Approve controlled-substance logs` auto-enables strictly narrower prerequisite `View controlled-substance logs` with an inline note (`Auto-enabled — required by Approve`). Unchecking a prerequisite warns which dependents remain active and blocks/prompts to clear them together. Never silently pull in broader write/admin rights.
- **Non-escalation & self-lockout:** Admins cannot grant permissions they do not hold (`aria-disabled="true"` with `Unavailable — requires higher role`), cannot expand their own role, and cannot demote/remove/suspend the last active human/break-glass Org Owner (pending invites and suspended accounts do **not** satisfy the minimum). Self-demotion triggers a distinct warning stating the admin will immediately lose console access. If an org has exactly 1 Owner, show a calm non-blocking advisory recommending a second or break-glass Owner.
- **Role deletion safeguard:** Deleting an assigned role is blocked until active members, service accounts, and pending invites are reassigned (defaulting the picker to a lower-privilege fallback, clarifying whether pending invites migrate or are cancelled). Soft-delete retired roles so historical audit records remain valid.
- **Separation of duties (SoD):** Detect conflicting capabilities before saving across **all** layers (permanent, temporary, and SCIM-inherited)—for example, combining *Record controlled-substance dispensing* and *Self-approve own log entries*. Block by default and explain both capabilities + rule name; any emergency exception requires secondary approval, reason, and expiry.
- **Temporary (JIT) elevation interaction:** Time-bound grants (starting point: 1–24 hours) require target role/scope, expiry timestamp + timezone, reason/ticket link, and approver, and show a `Temporary` badge with `Revoke now`, bounded `Extend`, and automatic reversion. **Critical rule:** JIT elevation adds an allow layer only—it **never** silently bypasses an active Layer 5 Explicit Deny unless a separate compliance policy-exception approval is granted.
- **Pending invitations:** Separate tab + unmistakable `Pending` badge showing invited role, clinic scope, inviter, sent date, and expiry with timezone. Expired invites show `Expired` (inactive) and require issuing a fresh invite/token.

### Hide vs. disable vs. read-only treatment
Separate the three unavailability causes—**missing permission**, **workflow/lifecycle state**, and **plan/entitlement gate**—and never blend them:

| Scenario | Treatment | Example Copy |
|---|---|---|
| Out-of-scope admin area or irrelevant destructive action (e.g., org billing for Clinic Tech) | **Hide** | — |
| Expected clinical workflow action blocked by access (e.g., Sam clicks `Approve log` inside Controlled Substances) | **Disable (`aria-disabled="true"`, focusable)** + `aria-describedby` reason + **separate sibling button** | Button: `Approve log` · Reason: *"Blocked by Locum Controlled-Substance Restriction policy."* · Sibling action (outside `aria-describedby`): `Ask an approver` |
| Workflow/lifecycle lock | **Disable (`aria-disabled="true"`)** | *"Already signed and locked — no further approvals allowed."* |
| Plan / entitlement gate | **Disable or inline gate** | *"Custom roles require [Higher Plan]."* (neutral, no pushy upsell) |
| Entire view is read-only (e.g., Auditor or View-Only Clinic Manager) | **Upfront read-only** | Subtle banner: `View only — you can inspect effective access but cannot edit assignments.` |
| Confidential policy / invisible object | **Hide or neutral wording** | *"Restricted by organization policy."* (no secret names or private emails) |

---

## 9. Member-Scoped Immutable Audit Log (`Activity & Audit` Tab)

- **Immutability chrome:** Header displays shield/lock icon + `Append-only log — records cannot be edited or deleted`. Zero `Edit`, `Delete`, or `Clear log` controls. Retention references in prose use `[Retention Window]`.
- **Required fields per row:**
  - Full ISO date + explicit timezone (`UTC` default, local time secondary on hover/detail; never bare `6:10 PM`).
  - Typed Actor: Human admin (`name + email`), `SCIM Sync — [IdP Provider]`, `System — temporary access expired`, `API / service account` (masked ID), or **dual-actor impersonation** (`[Support Agent] acting as [Admin Name]` + distinct badge).
  - Plain-language action + optional secondary event key.
  - Target scope (`[Clinic A]` / `Org-wide`).
  - Source badge (`Admin UI`, `SCIM`, `API`, `System`).
- **Toolbar:** Search, filters (actor, event type, source, scope/clinic, date range), active-filter chips with `Reset filters`, and **`Export CSV` / `Export JSON`** (clearly noting export honors active filters).
- **Split-view table + detail inspector (illustrative timeline for Sam, strictly newest-first):**

| Timestamp (`tabular-nums`) | Actor | Event | Source | Target / Scope |
|---|---|---|---|---|
| `2026-12-27 18:10:14 UTC` | `[Clinic Manager]` | Assigned direct role `Clinic Lead` | `Admin UI` | Sam · `[Clinic A]` |
| `2026-12-27 14:02:39 UTC` | `SCIM Sync — [IdP Provider]` | Updated attribute `Employment type` | `SCIM` | Sam · `Org-wide` |
| `2026-12-20 09:45:00 UTC` | `[Compliance Owner]` | Updated policy `Locum Controlled-Substance Restriction` | `Admin UI` | `All clinics` |

- **Inspector before/after diff** (selected row uses border/accent bar + highlight, not tint alone):
  - Plain-language verbs with explicit **symbol + text labels**:
    - `+ Added`: `Clinic Lead (Direct) · Site: [Clinic A]`
    - `Before`: `Employment type: Full-time staff` → `After`: `Employment type: Part-time locum`
    - *Effective-access delta summary:* `Approve controlled-substance logs` at `[Clinic A]` remained `⊘ Denied (Policy)` (policy matched `locum_part_time`).
  - Collapsed `▸ View raw JSON event` toggle for compliance engineers.
  - **Empty vs. no-match states:** Distinguish *"No access events recorded for Sam yet"* from *"No events match your current filters"* (+ one-click `Clear filters`).

---

## 10. Accessibility, Keyboard & Contrast Specification

- **Non-color-alone invariant:** Every status (4 permission states, scopes, SCIM locks, override tags, SoD warnings, audit diffs, sync health, selected table rows) encodes meaning via **icon/shape + visible text label** before color.
- **Disabled controls markup:** Never rely on native `disabled` + hover-only tooltip. Use `aria-disabled="true"` (intercept activation in JS), retain Tab focusability, and link via `aria-describedby` to concise plain-text explanation. Place sibling buttons (`Ask an approver`, `Manage in [IdP Provider]`) **outside** the referenced `aria-describedby` node so screen readers don't merge button labels into the description. No dead `<a href>` links styled disabled.
- **Keyboard map:**
  - `Tab` / `Shift+Tab` moves cleanly between search combobox, scope selector, filter chips, group toggles, permission rows, inspector controls, and footer actions with ≥3:1 contrast focus rings.
  - `↑` / `↓` moves focus across permission rows or audit table rows; `Enter` / `Space` selects and opens the provenance inspector without losing scroll position.
  - `Esc` closes the slide-over drawer (on `<1024px` or edit drawers) and **restores focus** to the invoking row trigger.
  - Use `aria-expanded` on collapsible resource groups and technical-rule disclosures; use `aria-live="polite"` for tenant/clinic switches, filter count updates, and permission-revocation notices.
- **Focus recovery on mid-view revocation:** If an admin's own role changes or a member's active panel becomes inaccessible while open, move focus to the status alert banner explaining what changed—never drop focus to `<body>`.
- **Contrast:** ≥4.5:1 for body, secondary metadata, and badge text; ≥3:1 for borders, icons, and focus indicators.

---

## 11. States & Edge-Case Matrix

| Edge Case | Required UI Behavior |
|---|---|
| **Policy/attribute service failure** | Fail closed: replace verdict with `⚠ Evaluation incomplete — cannot confirm effective access`; **never** show `Allowed` from Layers 1–4 alone. Provide `Retry check` + diagnostic correlation ID. |
| **No search/filter matches** | Distinct from empty assignments: show *"No permissions match '[query]' under active filters"* with `Reset filters` and a suggestion to check `Compare clinics`. |
| **Zero roles across all clinics** | Show `No roles assigned` summary card with all 5 layers visible (`None assigned`) and verdict `− Not granted` across actions; offer `Assign clinic role` if admin is authorized. |
| **Multiple matching explicit denies** | Display all matching Layer 5 policies (`WINNING RULE` + `ALSO DENIES`) so resolving one doesn't surprise the admin with a second block. |
| **Stale SCIM attribute / sync error** | Badge `Employment type` and Layer 2 with `Stale — last synced [timestamp UTC]`, concise error summary (no tokens/secrets), and direct troubleshooting reference. |
| **Member holds conflicting roles (SoD)** | Inline warning banner naming both conflicting capabilities and the rule; blocks new conflicting assignment before save. |
| **Client/server decision drift** | If a live backend check rejects an action the cached UI trace predicted allowed, refresh the trace immediately, display the updated winning rule, and log the discrepancy. |
| **Long names / multi-clinic overflow** | Wrap permission titles up to 2 lines (never ellipsis-hide verbs like `Approve` vs `View`); truncate long external group IDs only with full copyable text inside the inspector. |

---

## 12. Engineering Acceptance Criteria (QA Checklist)

1. Opening Sam's `Effective Permissions` tab and searching `"controlled substance"` or `"DEA"` immediately surfaces `Approve controlled-substance logs` at `[Clinic A]` as `⊘ Denied (Policy)` with icon + text (passes grayscale visual review).
2. Clicking the row renders **all 5 layer slots** in the inspector, flags Layer 3 (`Clinic Lead`) as `OVERRIDDEN BY LAYER 5` (text + icon, not strikethrough alone), names `Locum Controlled-Substance Restriction` and the synced `Part-time locum` attribute, and offers `Route log to another approver` without forcing permanent elevation.
3. Changing the clinic scope selector from `[Clinic A]` to `[Clinic B]` (or switching to `Compare clinics`) updates verdicts immediately, labels Layer 3 `OUT OF SCOPE` where applicable, and avoids color-only clinic markers.
4. Layer 2 SCIM controls and synced user attributes are `aria-disabled="true"`, focusable via keyboard, linked to `[IdP Provider]` group provenance via `aria-describedby`, contain **zero** misleading `Sync now` pull buttons for push-only SCIM 2.0, and place sibling actions outside `aria-describedby`.
5. Simulated Layer 5 timeout renders `Evaluation incomplete` (fail-closed)—never `Allowed`.
6. Editing any local role or assignment stages changes behind explicit `Save changes` with a pre-save blast-radius preview listing active human members, service accounts/integrations, and pending invites; removing a duplicate allow flags the remaining fallback layer.
7. Last-owner removal (local or SCIM push), self-escalation, and SoD conflicts are blocked with clear recovery paths both in UI and by server API tests.
8. Audit tab renders append-only chrome (no edit/delete/clear), UTC-qualified timestamps, strictly newest-first order, dual-actor impersonation support, symbol+text before/after diffs, and filter-aware CSV/JSON export.
9. Technical scope keys stay hidden behind `Show technical keys` by default, raw JSON stays collapsed behind `Inspect technical rule`, and restricted policies redact secret details/admin PII.
10. At `1280×800`, header, tabs, search/scope toolbar, visible group rows, inspector verdict, 5-layer chain, and footer actions fit with zero horizontal overflow, zero mid-line clipping, and explicitly sized inline `<svg>` icons.
