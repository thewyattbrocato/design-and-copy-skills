# Bramblecare — Member Access & Effective Permissions UX Specification

**Goal:** Enable clinic managers, org admins, and support engineers to answer *"What can Sam do, where, why is it allowed or blocked, and what can I actually change here?"* in **< 10 seconds**—without guesswork, support tickets, or color-only cues.

**Primary failure mode solved:** *"I gave Sam the Clinic Lead role at Oakridge Clinic, why can't he approve controlled-substance logs?"*

---

## 1. Access Evaluation Model & Precedence Rules

The UI **never** computes permissions on the client. All badges, tables, warnings, and traces render directly from a single server-side policy evaluator so displayed access always matches runtime enforcement.

### 1.1 The Five Layers

Layers have a fixed canonical ID (`L1`–`L5`) used across UI, API, audit logs, and support docs.

| Layer | Canonical Name | Effect Type | Typical Scope | Management Source | Precedence Rank |
|---|---|---|---|---|---|
| **L5** | Explicit Deny Policies | **Deny** (overrides all allows) | Org-wide or scoped clinics | Local compliance rule (*often evaluates IdP/HRIS-synced attributes*) | **1 — Highest (Wins)** |
| **L4** | Secondary Custom Role | **Allow** (additive) | Org-wide or selected clinics | Local (Org Admin) | 2 — Grant contributor |
| **L3** | Direct Per-Clinic Role | **Allow** (additive) | Single clinic | Local (Clinic Manager / Org Admin) | 3 — Grant contributor |
| **L2** | SCIM-Synced Clinic Group | **Allow** (additive) | Mapped clinic(s) | **External IdP** (Okta / Entra ID / Google) | 4 — Grant contributor |
| **L1** | Org-Wide Default Staff Role | **Allow** (additive) | Org-wide (all clinics) | Local baseline (Org Admin) | 5 — Baseline |

> **Display order convention:** Stack the Evaluation Trace **highest precedence first (`L5 → L1`)** with explicit rank labels (`Priority 1 of 5` down to `Priority 5 of 5`) so the winning decision appears immediately above the fold without scrolling past four non-winning layers. Always show the canonical `L#` tag so engineering and admins share one vocabulary.

### 1.2 Deterministic Resolution Algorithm

For a tuple `(memberId, clinicId, permissionKey)`:

```text
1. Collect all active assignments/policies where:
   - entity matches memberId (or condition attributes match member), AND
   - scope includes clinicId (Org-wide, clinicId in clinicIds, or clinicId == assignedClinicId).
   Track excluded entries separately as `outOfScopeSources[]` (never silently dropped).

2. Partition matching entries for `permissionKey`:
   - denies = entries in L5 with effect == "DENY"
   - allows = entries in L1..L4 with effect == "ALLOW"

3. Resolve effective status (4 mutually exclusive display states):
   - IF denies.length > 0 AND allows.length > 0  -> EFFECTIVE = "BLOCKED_OVERRIDDEN"
       (Label: "BLOCKED — Overridden"; critical for the "I gave him Clinic Lead!" aha moment)
   - ELSE IF denies.length > 0 AND allows.length == 0 -> EFFECTIVE = "BLOCKED_NO_GRANT"
       (Label: "BLOCKED"; note secondary fact: "Also not granted by any role at this clinic")
   - ELSE IF denies.length == 0 AND allows.length > 0 -> EFFECTIVE = "ALLOWED"
       (Primary attribution = highest-rank layer in L4 > L3 > L2 > L1; list remaining as "Also granted by")
   - ELSE -> EFFECTIVE = "NOT_GRANTED"
       (Label: "Not granted"; implicit default deny)

4. Surface secondary conditions & drift flags:
   - `alsoMissingGrantAtClinic` (true when BLOCKED_NO_GRANT, so fixing L5 alone won't mislead the admin)
   - `attributeProvenance` for every L5 condition (e.g., employment_type synced from Okta vs set locally)
   - `scimStale` (true if last successful sync > configured SLA, default 24h)
```

### 1.3 Worked Scenario (Reference Example Throughout Spec)

* **Member:** Sam Rivera (`usr_01J8K9M4...`), status: `Active`
* **User Attributes:** `employment_type = part_time_locum` *(synced from Okta/Workday 14m ago)*
* **Clinics:** `Oakridge Clinic`, `Westside Clinic`, `Harborview Clinic`
* **Assignments:**
  * `L1` `Organization Staff` — Org-wide (local) — no controlled-substance approval
  * `L2` `bc-oakridge-clinic-staff` — Oakridge only (**SCIM · Okta**, read-only) — no controlled-substance approval
  * `L3` `Clinic Lead` — Oakridge only (local, editable) — **grants** `controlled_substances.log.approve`
  * `L4` `Inventory Counter` — Oakridge, Westside (local, editable) — no controlled-substance approval
  * `L5` `POL-CS-014` *"Block controlled-substance approvals for part-time locums"* — Org-wide (local compliance policy; condition `employment_type IN [part_time_locum, contractor_temp]`) — **explicitly denies** `controlled_substances.log.approve`
* **Resolved outcome for `controlled_substances.log.approve`:**
  * At **Oakridge Clinic**: `BLOCKED_OVERRIDDEN` (L5 wins over L3 `Clinic Lead`)
  * At **Westside Clinic**: `BLOCKED_NO_GRANT` (L5 matches AND no role grants it at Westside; out-of-scope note shows L3 `Clinic Lead` only covers Oakridge)

---

## 2. Information Architecture, Routes & URL State

### 2.1 Navigation Placement

`Organization Settings` → `Members` → `[Member Name]` → **Access & Permissions** tab (default tab when deep-linked from a permission error, audit log, or support alert).

### 2.2 Canonical URL & Query Contract

```text
/org/{orgId}/members/{memberId}/access
  ?clinic={clinicId | "compare"}       # Sticky active scope; defaults to requester's current clinic, else member's primary clinic
  &q={searchTerm}                      # Permission / alias filter (e.g., "controlled substance")
  &status={all | allowed | blocked | overridden | not_granted}
  &category={all | controlled_substances | clinical | scheduling | billing | admin}
  &source={all | local | external | L1..L5}
  &trace={permissionKey}               # Opens Resolution Trace Drawer on load (deep-linkable from tickets & error toasts!)
  &view={permissions | layers}         # Mobile tab switch; desktop shows both
```

**Engineering requirement:** Every filter, selected clinic scope, and open trace drawer is URL-synced via `replaceState` (drawer open/close uses `pushState` so browser Back closes the drawer before leaving the page). Copying the browser URL lets Support land on the exact diagnostic view Sam's manager saw.

---

## 3. Page Layout & Wireframes

### 3.1 Desktop Layout (≥ 1200 px) — Single-Clinic View + Trace Drawer Open

```text
+---------------------------------------------------------------------------------------------------+
| <- Members   SAM RIVERA  [Active]  [Badge: Part-time locum · Synced via Okta]    [Copy Summary v] |
|              sam.rivera@oakridgevet.example · Primary: Oakridge Clinic           [Actions v]      |
|              Evaluating at:  [Clinic: Oakridge Clinic v]  [Compare all 3 clinics]  As of 18:27 CT |
+---------------------------------------------------------------------------------------------------+
| /!\ [BLOCKED OVERRIDE] 1 permission granted by a role is blocked by a deny policy at Oakridge:    |
|     • Controlled-substance log approval  (Granted by L3 Clinic Lead -> Blocked by L5 POL-CS-014)  |
|     [Inspect why]   [Show all 1 overridden permission]                                            |
+---------------------------------------------------------------------------------------------------+
| ACCESS SOURCES (5 LAYERS · HIGHEST PRECEDENCE FIRST)      | EFFECTIVE PERMISSIONS  (Oakridge)     |
| Legend: [Pencil]=Editable here  [Cloud-Lock]=External     | [Search: "controlled substance"  x]   |
|         [Solid]=Local           [Dashed]=External/System  | Status:[All v] Cat:[All v] Src:[All v]|
|                                                           | Showing 2 of 64 permissions           |
| +-------------------------------------------------------+ | +-----------------------------------+ |
| | L5 · PRIORITY 1 (WINS)          [Shield] DENY POLICY  | | | PERMISSION          | STATUS      | |
| | POL-CS-014: Locum CS Block      Scope: All 3 clinics  | | | Controlled-substance| /!\ BLOCKED | |
| | Rule: employment_type = part_time_locum (Okta attr)   | | | log: Approve        | Overridden  | |
| | [Lock] Managed by Compliance Admin   [Request review] | | | Key: cs.log.approve | [Why? ->]   | |
| +-------------------------------------------------------+ | +---------------------+-------------+ |
|                                                           | | Controlled-substance| [v] ALLOWED | |
| +-------------------------------------------------------+ | | log: View           | via L3      | |
| | L4 · PRIORITY 2              [Sliders] CUSTOM ROLE    | | | Key: cs.log.view    | [Why? ->]   | |
| | Inventory Counter         Scope: Oakridge + Westside  | | +---------------------+-------------+ |
| | [Pencil] Editable in Bramblecare   [Edit]  [Remove]   | |                                       |
| +-------------------------------------------------------+ |                                       |
|                                                           |                                       |
| +-------------------------------------------------------+ |  === RESOLUTION TRACE DRAWER (440px)= |
| | L3 · PRIORITY 3         [Building] DIRECT CLINIC ROLE | |  Controlled-substance log: Approve    |
| | Clinic Lead                   Scope: Oakridge only    | |  `controlled_substances.log.approve`  |
| | [Pencil] Editable in Bramblecare   [Change] [Remove]  | |  Scope evaluated: [Oakridge Clinic]   |
| +-------------------------------------------------------+ |  -----------------------------------  |
|                                                           |  RESULT: /!\ BLOCKED (OVERRIDDEN)     |
| + . . . . . . . . . . . . . . . . . . . . . . . . . . . + |  Your L3 Clinic Lead role allows      |
| : L2 · PRIORITY 4        [Cloud-Lock] SCIM GROUP (IdP)  : |  this, but L5 policy POL-CS-014       |
| : bc-oakridge-clinic-staff        Scope: Oakridge only  : |  explicitly denies it.                |
| : Synced 14m ago from Okta · [Copy group name]          : |  -----------------------------------  |
| : [Lock] Edit group membership in Okta (not here)       : |  EVALUATION CHAIN (L5 -> L1)          |
| + . . . . . . . . . . . . . . . . . . . . . . . . . . . + |  [1] L5 POL-CS-014     [X] DENY *WINS*|
|                                                           |      Match: employment_type =         |
| +-------------------------------------------------------+ |             part_time_locum (Okta)    |
| | L1 · PRIORITY 5 (BASELINE)      [Globe] ORG DEFAULT   | |      Scope: All clinics (incl. Oak.)  |
| | Organization Staff             Scope: All 3 clinics   | |  [2] L4 Inventory Ctr  [--] NO RULE   |
| | [Lock] Org-wide setting · Org Admin only              | |  [3] L3 Clinic Lead    [~] OVERRIDDEN |
| +-------------------------------------------------------+ |      Would allow · Blocked by L5      |
|                                                           |  [4] L2 SCIM Group     [--] NO RULE   |
|  OUT OF SCOPE FOR OAKRIDGE (0 hidden)                     |  [5] L1 Org Default    [--] NO RULE   |
|  (None — all 5 layers apply at Oakridge)                  |  -----------------------------------  |
|                                                           |  HOW TO RESOLVE                       |
|                                                           |  1. If Sam is now permanent staff:    |
|                                                           |     Update `employment_type` in Okta. |
|                                                           |     (Synced to Bramblecare ~15 min)   |
|                                                           |  2. If exception needed for locum:    |
|                                                           |     [Request Compliance Exception]    |
|                                                           |  [Copy diagnostic]   [Close (Esc)]    |
+---------------------------------------------------------------------------------------------------+
```

### 3.2 Multi-Clinic Scope Comparison Mode (`?clinic=compare`)

Clicking **`Compare all 3 clinics`** replaces the single-clinic permissions table with a sticky-first-column matrix showing scope boundaries explicitly with text + icon + border (zero color dependency):

```text
| PERMISSION (Filter: "cs")              | OAKRIDGE (Primary)     | WESTSIDE               | HARBORVIEW             |
|----------------------------------------+------------------------+------------------------+------------------------|
| Controlled-substance log: Approve      | /!\ BLOCKED (Overrid.) | [X] BLOCKED (+No grant)| [X] BLOCKED (+No grant)|
| `controlled_substances.log.approve`    | L3 Allow x L5 Deny     | L5 Deny · No role grant| L5 Deny · No role grant|
|----------------------------------------+------------------------+------------------------+------------------------|
| Controlled-substance log: View         | [v] ALLOWED            | [--] Not granted       | [--] Not granted       |
| `controlled_substances.log.view`       | via L3 Clinic Lead     | No role at Westside    | No role at Harborview  |
|----------------------------------------+------------------------+------------------------+------------------------|
| Inventory: Count stock                 | [v] ALLOWED            | [v] ALLOWED            | [--] Not granted       |
| `inventory.count.create`               | via L4 Inventory Ctr   | via L4 Inventory Ctr   | L4 excludes Harborview |
```

* Cell click opens the **Resolution Trace Drawer** pre-scoped to `(permissionKey, clickedClinicId)`.
* If an org has **> 6 clinics**, show a horizontal scroll container with sticky left column, pinned primary clinic, and a **Clinic multi-select filter** (defaulting to member's assigned clinics + any clinic where L5 applies).

### 3.3 Responsive Breakpoints

| Viewport | Layout Behavior |
|---|---|
| `≥ 1200px` | Two-column split: Left Layer Stack (`380px` fixed or `34%`, collapsible) + Right Effective Permissions Table (`minmax(0, 1fr)`). Trace opens as a `440px` right slide-over sheet **pushing** table width or overlaying on `1200–1360px` (prefer overlay with focus trap `< 1400px` to preserve table readability). |
| `768px – 1199px` | Single-column with segmented tab bar: **`Permissions (64)`** \| **`Access Sources (5)`** (plus persistent Override Alert Banner above tabs). Trace opens as a right drawer (`min(440px, 90vw)`). |
| `< 768px` | Same segmented tabs. Effective Permissions renders as stacked summary cards (Permission name + 4-channel Status Badge + Primary Source + `Why?` button). Trace opens as a full-screen bottom/side sheet with sticky `Close` button. |

---

## 4. Component-by-Component Specification

### 4.1 Member Identity & Scope Header
* **Identity line:** Full name, email, account lifecycle badge (`Active`, `Invited`, `Suspended`, `Deactivated`), key policy-relevant attributes rendered as **provenance chips** (e.g., `Part-time locum · Source: Okta`)—only attributes actually referenced by active L5 policies are surfaced here so admins don't hunt for hidden triggers.
* **Scope switcher (mandatory, sticky on scroll):** Combobox displaying `Evaluating at: [Clinic Name]`. Primary clinic marked with `(Primary)`. Includes pinned option `Compare all [N] clinics`. Switching scope updates the Layer Stack *in-scope vs. out-of-scope* grouping, the Effective Permissions table, and the top Alert Banner.
* **Freshness stamp:** `Evaluated at 18:27 CT · Policy v42 · SCIM synced 14m ago` with manual **`Refresh`** button (invalidates server cache and re-fetches evaluator output).
* **Primary utility action:** **`Copy Summary`** split button:
  * *Plain-text diagnostic* (for Zendesk/Jira/Slack tickets)
  * *Diagnostic JSON* (includes `evaluationId`, `policyVersion`, layer IDs)
  * *Copy deep link* (exact URL with `clinic`, `q`, `trace`)

### 4.2 Active Override Alert Banner
* Renders **above** both columns whenever `overriddenCount > 0` for the active clinic (or across clinics in `compare` mode).
* **Do not** show when `overriddenCount == 0` (avoids alert fatigue).
* Shows up to 3 overridden high-risk permissions (prioritizing `controlled_substances.*`, `billing.refund.*`, `admin.*`), with the exact causal shorthand: `Granted by [Layer Name] → Blocked by [Policy ID]`.
* Clicking **`Inspect why`** sets `?trace={permissionKey}` and opens the Resolution Trace Drawer.

### 4.3 Access Sources Panel (The 5-Layer Stack)
* Ordered **L5 → L1**, grouped into:
  1. **Applies to [Active Clinic]** (in-scope layers)
  2. **Out of scope for [Active Clinic]** (collapsed by default with explicit count, e.g., `1 role applies only to Westside Clinic`—clicking expands cards marked `OUT OF SCOPE` with dotted border so managers catch *"wrong clinic!"* immediately).
* Each layer card **must** display:
  1. Canonical layer tag + precedence rank (`L3 · Priority 3`)
  2. Role/Group/Policy display name + internal ID (monospace, copyable)
  3. **Explicit scope pill:** `All 3 clinics`, `Oakridge only`, or `Oakridge + Westside (2 of 3)` (clicking opens scope tooltip/popover listing included & excluded clinics by name)
  4. **Provenance & editability footer** (solid vs. dashed container + lock/pencil icon + exact system name—see Section 5.2 & 6)
  5. **Contribution count badge:** e.g., `Grants 18 permissions · 1 overridden` or `Blocks 2 permissions` (clicking filters the right-hand table by `source=L#`)
* **When a layer is empty** (e.g., no L4 custom role assigned): render a compact placeholder slot—do **not** omit the layer! Seeing `L4 · Secondary Custom Role — None assigned   [+ Assign custom role]` reinforces the 5-layer mental model and shows admins what exists.
* **L2 SCIM Group card** must include: IdP provider name (`Okta`), external group name & ID, `Last synced` relative + exact hover timestamp, **stale indicator** if `> 24h`, and `Copy group name` button.
* **L5 Deny Policy card** must include: Policy ID (`POL-CS-014`), plain-language rule summary, **evaluated condition attributes WITH provenance** (e.g., `employment_type = "part_time_locum" [from Okta]`), owning team (`Compliance`), and either `Edit policy` (if Compliance Admin) or `Request exception` / `Contact Compliance` (if Clinic Manager).

### 4.4 Diagnostic Search, Filter & Quick-Triage Bar
* **Search input** supports:
  * Permission display label (`Controlled-substance log: Approve`)
  * Technical key (`controlled_substances.log.approve`)
  * **Curated synonym/alias matching** (server-side index or shipped map): e.g., `"DEA"`, `"narcotics"`, `"schedule II"`, `"CS log"`, `"controlled"`, `"witness"`, `"rx"` → returns relevant controlled-substance permissions and highlights matched alias hint (`Matched alias: "CS log"`).
* **Filter chips / selects:**
  * **Status:** `All`, `Allowed`, `Blocked (All)`, `Blocked — Overridden` *(default jump from banner)*, `Not granted`
  * **Category:** `Controlled Substances`, `Clinical & Records`, `Scheduling`, `Inventory & Pharmacy`, `Billing`, `Admin & Users`
  * **Source / Editability:** `All`, `Editable in Bramblecare`, `Externally managed (IdP/SCIM)`, or specific `L1`–`L5`
* **Summary counts ribbon** directly above rows (always numeric + text, clickable to toggle status filter):
  `Allowed: 41` · `Blocked (Overridden): 1` · `Blocked: 2` · `Not granted: 20`

### 4.5 Effective Permissions Table
* **Columns:**
  1. **Permission** (Display name bold, technical key `monospace` subtle below, optional `High-risk` / `DEA-regulated` text tag with shield icon)
  2. **Effective Status** (4-channel badge: icon + uppercase label + sub-status text like `Overridden`, never just a dot)
  3. **Source / Blocker** (Primary attribution: e.g., `Blocked by L5 POL-CS-014` with second line `Overrides L3 Clinic Lead`; or `via L3 Clinic Lead` with `+1 other grant`; or `Not granted at Oakridge`)
  4. **Scope Verified** (Explicit text badge naming scope boundary of the winning rule: `All clinics`, `Oakridge only`, or `—`)
  5. **Action** (`Why?` button — always enabled, opens Resolution Trace Drawer; keyboard `Enter` on focused row also opens it)
* **Grouping & sorting:** Default sort puts **`BLOCKED_OVERRIDDEN` first**, then `BLOCKED_NO_GRANT`, then `ALLOWED`, then `NOT_GRANTED`, grouped optionally by category. Admins can switch to alphabetical or group-by-category.
* **Redundant-grant indicator:** On `ALLOWED` rows granted by ≥ 2 layers, display `+1 other source` (e.g., `L3 Clinic Lead (+ L2 SCIM)`), preventing admins from expecting access to vanish after editing only one layer.

### 4.6 Resolution Trace Drawer (`440px` right panel)
Always answers four questions in fixed top-to-bottom order:

1. **What & Where:** Permission label, exact key (copy button), risk tag (`DEA / Regulated`), and **evaluated clinic pill** (`Scope evaluated: Oakridge Clinic` + link `Check other clinics →` which jumps to `compare` filtered to this permission).
2. **Verdict Card (Plain-Language Diagnosis):**
   * One-sentence human answer crafted from a structured template:
     * `BLOCKED_OVERRIDDEN`: *"Sam's **Clinic Lead (L3)** role allows this at Oakridge Clinic, **but policy POL-CS-014 (L5)** explicitly blocks it."*
     * `BLOCKED_NO_GRANT`: *"Policy **POL-CS-014 (L5)** blocks this, **and** no assigned role grants it at Westside Clinic."*
     * `ALLOWED` (single): *"Allowed at Oakridge Clinic by **Clinic Lead (L3)**."*
     * `ALLOWED` (multi): *"Allowed at Oakridge Clinic by **Clinic Lead (L3)** and also granted by **SCIM group `bc-oakridge-leads` (L2)**. Removing one will not revoke access."*
     * `NOT_GRANTED`: *"No assigned role grants this at Westside Clinic. Note: Clinic Lead (L3) only covers Oakridge Clinic."*
3. **5-Layer Evaluation Trace (`L5 → L1`):** Every layer is rendered—even non-matching ones (`NO RULE`)—so the admin has complete proof nothing was missed:
   * Row contents: Precedence `#`, Layer ID & Name, Layer Verdict badge (`DENY · WINS`, `ALLOW · OVERRIDDEN`, `ALLOW · PRIMARY`, `ALLOW · ALSO GRANTS`, `NO RULE`, `OUT OF SCOPE`), Matched condition/expression (e.g., `employment_type = "part_time_locum" [Source: Okta]`), Scope check (`Includes Oakridge ✓` or `Excludes Oakridge ✕ — covers Westside only`), Editability indicator (`Local` vs `External`).
   * If multiple L5 deny policies match, show **all** of them (tagged `DENY · WINS (1 of 2)` / `DENY · ALSO BLOCKS`) so removing one doesn't leave a surprise second blocker.
4. **How to Resolve (Actionable Next Steps):** Ordered concrete paths tailored to the requester's RBAC permissions:
   * If blocked by an IdP-synced attribute: name exact system (`Okta`), attribute (`employment_type`), expected value (`!= part_time_locum`), and sync SLA (`~15 min`).
   * If blocked by L5 compliance policy: button `Request time-bound exception` (or `Edit POL-CS-014` for Compliance Admin).
   * If blocked by missing role at current clinic (out-of-scope L3): button `Assign role at Westside Clinic` (or `Edit L3 scope`).
   * Footer: `Copy diagnostic snippet` + `Close (Esc)`.

### 4.7 Inline Edit & Pre-Save Conflict Preview ("What-If")
Prevents creating new support tickets during role assignment:
* Whenever an admin edits **L3 (Direct Clinic Role)** or **L4 (Secondary Custom Role)**, before clicking `Save`:
  * Call `POST /api/v1/members/{id}/access/preview` with the proposed change.
  * Display an inline **Impact Summary** inside the modal/popover:
    * `+N permissions newly granted at [Clinic]`
    * `−N permissions removed` (explicitly excluding permissions still granted by another layer: *"3 permissions removed from L3, but 2 remain allowed via L2 SCIM group"*)
    * **Conflict Warning (if any L5 blocks a newly granted permission):**
      > `⚠ 1 permission in Clinic Lead will stay BLOCKED for Sam:`
      > `Controlled-substance log: Approve` — blocked by `POL-CS-014` (`employment_type = part_time_locum`, Okta).
  * Checkbox acknowledgement required **only** when assigning a role containing DEA/controlled-substance permissions that are partially blocked or newly elevated.

---

## 5. Non-Color Visual Encoding & Accessibility Spec

**Hard invariant:** Removing all color (grayscale print, achromatopsia, or Windows `forced-colors: active`) must preserve **100%** of meaning for status, layer type, editability, and scope boundaries.

### 5.1 Effective Status Encoding (4-Channel System)

| State | Text Label (Never Omitted) | Icon Shape (16px) | Badge Border & Fill Pattern | High-Contrast / Forced-Colors Behavior |
|---|---|---|---|---|
| `ALLOWED` | `ALLOWED` | Solid circle with checkmark (`check-circle-filled`) | `1.5px solid`, subtle filled neutral/semantic tint | `CanvasText` border & icon; unambiguous label + check glyph |
| `BLOCKED_OVERRIDDEN` | `BLOCKED · Overridden` | Triangle alert (`alert-triangle-filled`) + strikethrough pill sub-line | `2px solid` + **diagonal left accent bar (`4px` hatched stripe)** | Double visual distinction: triangle + `Overridden` text + left stripe |
| `BLOCKED_NO_GRANT` | `BLOCKED` | Octagon with diagonal slash / X (`shield-x`) | `2px solid` outer border | Distinct octagon-slash shape + `BLOCKED` text |
| `NOT_GRANTED` | `Not granted` | Hollow circle with horizontal dash (`minus-circle`) | `1px dashed` border, transparent/hollow fill | Dashed outline + dash glyph + text |

**Trace-row secondary verdicts:**
* `DENY · WINS`: Bold uppercase tag, solid `2px` border, `shield-x` icon, asterisk/key text `WINS`.
* `ALLOW · OVERRIDDEN`: Dashed `1px` border, `line-through` on the word `ALLOW`, explicit sub-label `Overridden by L5`.
* `ALLOW · PRIMARY`: Solid `1.5px` border, filled check icon, text `PRIMARY GRANT`.
* `ALLOW · ALSO GRANTS`: Solid `1px` border, outline check icon, text `ALSO GRANTS`.
* `NO RULE`: No badge border, muted dash icon `—`, text `No rule for this permission`.
* `OUT OF SCOPE`: Dotted `1px` border, `map-pin-off` icon, text `Out of scope ([Clinics covered])`.

### 5.2 Local vs. Externally Managed Layer Encoding

| Layer Characteristic | Container Border | Background Treatment | Leading Icon | Explicit Provenance Text | Action Control |
|---|---|---|---|---|---|
| **Locally editable** (user has permission to edit) | `1px solid` | Clean surface (`bg-surface`) | `pencil` or `sliders` | `Editable in Bramblecare` | Active button (`Edit`, `Change`, `Remove`) |
| **Locally managed, locked for viewer** (e.g., L5 seen by Clinic Manager) | `1px solid` (left `3px double` bar) | Subtle flat tint (`bg-subtle`) | `shield-lock` | `Managed by [Compliance Admin / Org Admin]` | `Request exception` / `Request change` (never a silent dead button) |
| **Externally managed (IdP / SCIM)** (L2 + synced attributes) | **`1.5px dashed`** | Subtle `45°` diagonal stripe CSS pattern (`≤ 4%` opacity) | `cloud-lock` | `Synced from [Okta] · [14m ago]` | `Copy group name` + `How to update in [Okta]` popover |
| **External sync stale / error** | **`2px dashed`** | Diagonal stripe + top notice bar | `cloud-off` / `alert-triangle` | `SYNC STALE · Last ok 26h ago` | `Retry sync` (Org Admin) or `Contact IT Admin` |

* CSS `@media (forced-colors: active)` fallback: preserve `border-style: dashed` / `solid` / `double` and `border-width: 2px` on winning/blocked/external cards; ensure SVGs use `currentColor` (`ForcedColorAdjust: auto`).
* Minimum contrast: `≥ 4.5:1` for all body/label text and `≥ 3:1` for icon strokes, borders, and focus rings (`WCAG 2.2 AA`).

### 5.3 Scope Boundary Encoding
Never rely on colored dots or colored column headers to show clinic scope:
* Always write the explicit clinic count or name: `Oakridge only (1 of 3)`, `Oakridge, Westside (2 of 3)`, `All clinics (3 of 3)`.
* In `Compare all clinics` mode, mark the member's **primary clinic** column header with literal text `(Primary)` and a `2px solid` top bar; mark **unassigned/excluded** clinics with `—` + `Not assigned` or `Out of scope`.
* When viewing a single clinic where an L3/L4 exists elsewhere, always group it under **`Out of scope for [Clinic]`** with the clinic it *does* apply to named directly on the card.

### 5.4 Keyboard Navigation, ARIA & Screen Reader Spec

| Interaction | Key / ARIA Behavior |
|---|---|
| Skip to permissions search | `/` (when focus is outside inputs) moves focus to search bar |
| Navigate permissions rows | Standard `Tab` or `↑` / `↓` inside table (`role="grid"` or clean semantic `<table>` with row-level `Why?` button — **prefer semantic `<table>`** so screen-reader table navigation `Ctrl+Opt+Arrows` works natively) |
| Open Resolution Trace | `Enter` or `Space` on row's `Why?` button; sets `aria-expanded="true"` |
| Trace Drawer semantics | `role="dialog"`, `aria-modal="false"` on wide desktop (or `aria-modal="true"` with focus trap when overlaying `< 1400px`), `aria-labelledby` pointing to permission name |
| Focus on drawer open | Moves immediately to Drawer heading (`tabindex="-1"`) so screen reader announces: *"Controlled-substance log: Approve, dialog. Result: Blocked, overridden by policy POL-CS-014."* |
| Close drawer | `Esc` closes drawer and **restores focus** to the exact `Why?` button that opened it |
| Filter / Search updates | Polite live region (`aria-live="polite"`) announces: *"Showing 2 of 64 permissions. 1 blocked override."* (debounced `300ms`) |
| Disabled / Restricted actions | Do **not** use bare `disabled` where tooltip is unreachable by keyboard; prefer either omitting edit buttons in favor of `Request exception` / `How to edit in Okta`, or `aria-disabled="true"` with `aria-describedby` explaining why |
| Copy buttons | Announce `"Copied group name bc-oakridge-clinic-staff"` via polite live region |

---

## 6. Editability, Governance & Role-Based Visibility Matrix

What each admin persona sees and can do on Sam's page:

| Layer / Element | Org Admin | Compliance Admin | Clinic Manager (at Oakridge) | Clinic Manager (at Westside only) | Support Read-Only |
|---|---|---|---|---|---|
| **View page & traces** | All clinics | All clinics | Oakridge (plus read-only out-of-scope labels) | Westside (no access to other clinic staff if restricted) | All clinics (PII-masked option) |
| **L1 Org Default Role** | Edit org default (links to Org Settings) | View only | View only | View only | View only |
| **L2 SCIM-Synced Group** | View + `Retry sync` + `View sync logs` | View only | View + `Copy group name` + IdP instructions | View only | View + sync metadata |
| **L3 Direct Clinic Role** | Edit / Assign / Remove (any clinic) | View only | **Edit / Assign / Remove at Oakridge only** | Cannot edit Oakridge | View only |
| **L4 Secondary Custom Role** | Assign / Remove / Edit scope | View only | View + `Request role` | View only | View only |
| **L5 Explicit Deny Policy** | View + `Request exception` *(or edit if dual-role)* | **Edit policy / Grant time-bound exception** | View rule summary + `Request exception` *(see redaction rule below)* | View rule summary | View policy ID & status |
| **L5 Condition Attribute Provenance** | Shows system + value | Shows system + value | Shows attribute name + value + system *(if not sensitive)* | Shows attribute name + value | Shows attribute key + source |

**Compliance redaction rule (critical):**
If a clinic policy is flagged `visibility: "restricted"` (e.g., an active HR investigation hold), **never silently hide the deny**—otherwise the manager thinks Bramblecare is broken and files a ticket. Instead render:
* Status: `BLOCKED · Overridden`
* Layer: `L5 · Restricted Compliance Policy (Ref: POL-RES-009)`
* Copy: *"Blocked by a restricted organization policy. Contact Compliance or an Org Admin with reference `POL-RES-009`."*
* Omit internal condition values/HR notes.

---

## 7. State Inventory & Exact UX Microcopy

| State | Trigger | UI Treatment & Exact Copy |
|---|---|---|
| **Initial Loading** | Page fetch pending | Header skeleton + 5 card skeletons (matching L5→L1 heights) + 6 table row skeletons. Preserve layout to keep CLS = 0. |
| **Healthy (No Overrides)** | `overriddenCount == 0` | Hide Override Alert Banner. Summary counts ribbon shows `Allowed: X · Blocked: Y · Not granted: Z`. |
| **Override Detected (Sam)** | `overriddenCount >= 1` | Top banner: *"1 permission granted by a role is blocked by a deny policy at Oakridge Clinic."* Sub-line: *"Controlled-substance log: Approve — Granted by Clinic Lead (L3), blocked by POL-CS-014 (L5)."* CTA: `Inspect why`. |
| **SCIM Sync Stale** | `now - lastSyncAt > 24h` | Inline dashed warning on L2 card: *"SCIM sync delayed — last successful sync was 26 hours ago (Oct 26, 16:04 CT). Changes made in Okta may not appear here yet."* CTA: `Retry sync` (Org Admin) / `Share sync status with IT`. |
| **SCIM Sync Error / Drift** | Last sync failed or group unmapped | L2 card flags `SYNC ERROR · Unmapped IdP group` with error code, last known good membership preserved, and copyable troubleshooting payload. |
| **Zero Search Results** | Filter/query matches 0 rows | Empty panel inside table: *"No permissions match 'payroll export' with current filters."* Show active filter chips with inline `×`, plus `Reset all filters` button. If query matches a permission **in a different clinic**, hint: *"2 matches exist under Compare all clinics."* |
| **No Custom Role (L4 empty)** | Member has no L4 | Show compact L4 slot: *"No secondary custom role assigned."* CTA: `Assign custom role` (if Org Admin) else `Managed by Org Admin`. |
| **Member Suspended / Deactivated** | `accountStatus != "active"` | Top full-width banner: *"Account suspended — all effective access is revoked regardless of the assignments below."* Retain layer stack for audit/re-hire diagnosis; prefix table statuses with `Suspended (Would be: ...)` so admins can inspect prior role configuration safely. |
| **Evaluator Timeout / Partial Failure** | Policy API 5xx or timeout | Do **not** render stale or guessed permissions as `ALLOWED` or `NOT_GRANTED`. Render full-panel error: *"Could not evaluate effective permissions right now. Last verified evaluation is unavailable. No access has been changed."* CTA: `Retry evaluation` + copyable `requestId`. |
| **High-Risk Edit Confirmation** | Assigning/removing DEA-regulated permission locally | Confirm modal stating exact delta, clinic scope, any remaining L5 override warnings, optional reason field (required for `controlled_substances.*` changes — recorded in immutable audit log). |

---

## 8. API & Data Contract

All access evaluation happens server-side. Frontend consumes two endpoints plus one mutation-preview endpoint.

### 8.1 Endpoints

* `GET /api/v1/orgs/{orgId}/members/{memberId}/effective-access?clinicId={id|compare}&includeAliases=true`
* `GET /api/v1/orgs/{orgId}/members/{memberId}/permissions/{permissionKey}/trace?clinicId={id}` *(optional lazy load; recommended to pre-bundle `overridden` traces on initial load for instant drawer open)*
* `POST /api/v1/orgs/{orgId}/members/{memberId}/access/preview` *(returns diff + L5 conflict warnings before saving L3/L4 changes)*

### 8.2 TypeScript Contract & Reference Payload (Sam)

```ts
export type LayerId = "L1" | "L2" | "L3" | "L4" | "L5";
export type EffectiveStatus =
  | "ALLOWED"
  | "BLOCKED_OVERRIDDEN"
  | "BLOCKED_NO_GRANT"
  | "NOT_GRANTED";

export type ManagementMode =
  | "LOCAL_EDITABLE"
  | "LOCAL_RESTRICTED"     // Managed locally, current viewer lacks edit role
  | "EXTERNAL_MANAGED";    // SCIM / IdP / HRIS

export interface ScopeDescriptor {
  kind: "ORG_ALL" | "CLINIC_SINGLE" | "CLINIC_SUBSET";
  clinicIds: string[];
  clinicNames: string[];
  totalClinicCount: number;
  appliesToEvaluatedClinic: boolean;
}

export interface AttributeProvenance {
  attributeKey: string;         // e.g. "employment_type"
  value: string | null;         // redacted if restricted
  sourceSystem: "BRAMBLECARE" | "OKTA" | "ENTRA_ID" | "GOOGLE_WORKSPACE" | "HRIS";
  lastSyncedAt: string | null;  // ISO-8601
}

export interface LayerSource {
  sourceId: string;
  layerId: LayerId;             // "L1".."L5"
  precedenceRank: 1 | 2 | 3 | 4 | 5; // 1 = highest (L5), 5 = lowest (L1)
  effectType: "ALLOW" | "DENY";
  displayName: string;
  externalOrPolicyId?: string;  // e.g. "POL-CS-014" or "00g4x..."
  scope: ScopeDescriptor;
  managementMode: ManagementMode;
  managedByLabel: string;       // e.g. "Compliance Admin" | "Okta"
  syncStatus?: "HEALTHY" | "STALE" | "ERROR";
  lastSyncedAt?: string;
  matchedConditions?: AttributeProvenance[];
  visibility: "STANDARD" | "REDACTED";
  counts: {
    allows: number;
    denies: number;
    overriddenAllows: number;
  };
  remediationHint?: {
    kind: "EDIT_LOCAL" | "UPDATE_EXTERNAL_IDP" | "UPDATE_EXTERNAL_ATTR" | "REQUEST_EXCEPTION" | "CONTACT_ADMIN";
    instruction: string;
    actionLabel?: string;
    deepLinkUrl?: string;
    copyValue?: string;
  };
}

export interface TraceStep {
  layerId: LayerId;
  precedenceRank: 1 | 2 | 3 | 4 | 5;
  sourceId: string | null;      // null when layer has no assignment
  sourceName: string;
  verdict:
    | "DENY_WINS"
    | "DENY_ALSO_BLOCKS"
    | "ALLOW_PRIMARY"
    | "ALLOW_ALSO_GRANTS"
    | "ALLOW_OVERRIDDEN"
    | "NO_RULE"
    | "OUT_OF_SCOPE";
  scopeSummary: string;
  conditionSummary?: string;    // e.g. 'employment_type = "part_time_locum"'
  conditionProvenance?: AttributeProvenance[];
  managementMode: ManagementMode;
}

export interface EffectivePermissionRow {
  permissionKey: string;        // e.g. "controlled_substances.log.approve"
  displayName: string;          // "Controlled-substance log: Approve"
  category: string;
  aliases: string[];            // ["DEA", "narcotics", "CS log", "schedule II"]
  riskLevel: "STANDARD" | "HIGH" | "REGULATED_DEA";
  status: EffectiveStatus;
  alsoMissingGrantAtClinic: boolean; // true when BLOCKED_NO_GRANT
  primarySourceId: string | null;    // winning deny or primary allow
  overriddenSourceIds: string[];     // L1..L4 sources shadowed by L5
  additionalGrantSourceIds: string[]; // other allow layers granting same perm
  plainLanguageSummary: string;
  trace?: TraceStep[];               // populated inline for overrides or via /trace
}

export interface EffectiveAccessResponse {
  evaluationId: string;
  evaluatedAt: string;
  policyVersion: number;
  member: {
    id: string;
    fullName: string;
    email: string;
    accountStatus: "ACTIVE" | "INVITED" | "SUSPENDED" | "DEACTIVATED";
    primaryClinicId: string;
    policyAttributes: AttributeProvenance[];
  };
  evaluatedClinic: {
    id: string;
    name: string;
  };
  sources: LayerSource[];            // includes out-of-scope, flagged via scope.appliesToEvaluatedClinic
  summary: {
    allowed: number;
    blockedOverridden: number;
    blockedNoGrant: number;
    notGranted: number;
  };
  permissions: EffectivePermissionRow[];
}
```

### 8.3 Sample Trace Object (Sam at Oakridge Clinic)

```json
{
  "permissionKey": "controlled_substances.log.approve",
  "displayName": "Controlled-substance log: Approve",
  "riskLevel": "REGULATED_DEA",
  "status": "BLOCKED_OVERRIDDEN",
  "alsoMissingGrantAtClinic": false,
  "primarySourceId": "pol_cs_014",
  "overriddenSourceIds": ["assign_l3_sam_oak"],
  "additionalGrantSourceIds": [],
  "plainLanguageSummary": "Clinic Lead (L3) allows this at Oakridge Clinic, but compliance policy POL-CS-014 (L5) explicitly blocks it because employment_type is part_time_locum (synced from Okta).",
  "trace": [
    {
      "layerId": "L5",
      "precedenceRank": 1,
      "sourceId": "pol_cs_014",
      "sourceName": "POL-CS-014: Locum CS Block",
      "verdict": "DENY_WINS",
      "scopeSummary": "All 3 clinics (includes Oakridge)",
      "conditionSummary": "employment_type IN [\"part_time_locum\", \"contractor_temp\"]",
      "conditionProvenance": [
        {
          "attributeKey": "employment_type",
          "value": "part_time_locum",
          "sourceSystem": "OKTA",
          "lastSyncedAt": "2026-12-27T18:13:02-06:00"
        }
      ],
      "managementMode": "LOCAL_RESTRICTED"
    },
    {
      "layerId": "L4",
      "precedenceRank": 2,
      "sourceId": "role_inv_ctr",
      "sourceName": "Inventory Counter",
      "verdict": "NO_RULE",
      "scopeSummary": "Oakridge, Westside (includes Oakridge)",
      "managementMode": "LOCAL_RESTRICTED"
    },
    {
      "layerId": "L3",
      "precedenceRank": 3,
      "sourceId": "assign_l3_sam_oak",
      "sourceName": "Clinic Lead",
      "verdict": "ALLOW_OVERRIDDEN",
      "scopeSummary": "Oakridge only (includes Oakridge)",
      "managementMode": "LOCAL_EDITABLE"
    },
    {
      "layerId": "L2",
      "precedenceRank": 4,
      "sourceId": "scim_oak_staff",
      "sourceName": "bc-oakridge-clinic-staff",
      "verdict": "NO_RULE",
      "scopeSummary": "Oakridge only (includes Oakridge)",
      "managementMode": "EXTERNAL_MANAGED"
    },
    {
      "layerId": "L1",
      "precedenceRank": 5,
      "sourceId": "role_org_default",
      "sourceName": "Organization Staff",
      "verdict": "NO_RULE",
      "scopeSummary": "All 3 clinics (includes Oakridge)",
      "managementMode": "LOCAL_RESTRICTED"
    }
  ]
}
```

---

## 9. Performance, Audit Logging, Telemetry & Veterinary Edge Cases

### 9.1 Performance Budgets
* Initial page render (`GET effective-access`): **p95 ≤ 400 ms** for orgs with up to 50 clinics and 200 permissions; pre-populate `trace[]` inline only for `BLOCKED_OVERRIDDEN` rows (fast drawer open for the #1 ticket path) and fetch other traces on demand (`p95 ≤ 150 ms`).
* Client-side search/filter over already-returned permissions for the active clinic: **≤ 16 ms** (instant filtering, `300 ms` debounce only for live-region announcements and URL `replaceState`).
* Manual `Refresh` bypasses short-lived cache (`max-age=60s`, invalidated immediately on any local mutation or SCIM webhook receipt).

### 9.2 Audit & Product Telemetry
* **Immutable Audit Log events** (append-only, exportable for DEA/regulatory audits):
  * `access.l3_assigned`, `access.l3_removed`, `access.l4_scope_changed`, `access.l5_exception_requested`, `access.l5_exception_approved` — capturing `actorId`, `targetMemberId`, `clinicId`, `before`, `after`, `reason`, `evaluationId`, `policyVersion`.
* **Product Telemetry** (measures ticket deflection):
  * `access_view.opened` (`entry_point`: sidebar | error_toast | support_link)
  * `access_view.override_banner_clicked`
  * `access_view.trace_opened` (`permission_key`, `status`, `time_since_open_ms`)
  * `access_view.compare_clinics_toggled`
  * `access_view.copy_summary_clicked` (`format`: text | json | url)
  * `access_view.preview_conflict_seen` (`saved_anyway`: boolean)
  * **North-star metric:** Reduction in *"Why can't X do Y?"* support tickets per 1,000 active clinics and median time from `opened` → `trace_opened` (< 8s target).

### 9.3 Real-World Multi-Site Veterinary Edge Cases
1. **Relief / float vets assigned to 8+ clinics:** `Compare all clinics` defaults to showing assigned clinics + clinics with active L5 policies; collapsed pill reveals remaining unassigned clinics.
2. **Multiple L5 deny policies matching simultaneously:** Never stop evaluating after the first deny in the trace builder (short-circuit enforcement in runtime is fine, **UI evaluation must enumerate all matching denies** so admins don't resolve `POL-CS-014` only to hit `POL-DEA-002` for an expired DEA license).
3. **Time-bound exception on an L5 policy:** Display an explicit expiry stamp directly on the L5 card and trace row (`Exception active until Jan 3, 2027 23:59 CT · Approved by Dr. Patel`), switching the winning verdict to `ALLOWED (Exception active)` with automatic revert.
4. **Archived / closed clinic:** Keep historical clinic selectable under an `Archived` optgroup in the Scope Switcher for retrospective DEA log audits, with banner `"Archived clinic — read-only historical view"`.
5. **Dual-sourced SCIM + local grant:** If Sam gains `Clinic Lead` via L2 SCIM *and* L3 local, removing L3 shows a preview warning: `"Access remains ALLOWED via SCIM group bc-oakridge-leads (L2). To revoke, update Okta."`
6. **External `employment_type` updated in Workday → Okta → Bramblecare delay:** When the admin clicks `How to update in Okta`, display expected propagation window AND a `Check for sync update now` trigger (if IdP supports pull/refresh) so managers aren't left refreshing blindly.
7. **Support Summary Copy Format (exact template):**
   ```text
   Bramblecare Access Diagnostic
   Generated: 2026-12-27T18:27:56-06:00 | Eval ID: ev_01J8... | Policy v42
   Member: Sam Rivera (usr_01J8K9M4...) | Status: Active
   Clinic Evaluated: Oakridge Clinic (cln_oakridge)
   Permission: controlled_substances.log.approve (Controlled-substance log: Approve)
   Result: BLOCKED_OVERRIDDEN
   Winning Layer: L5 POL-CS-014 (employment_type="part_time_locum", source: Okta, synced 14m ago)
   Overridden Allow: L3 Clinic Lead (Oakridge only, local)
   Other Layers: L4 Inventory Counter (no rule), L2 bc-oakridge-clinic-staff (no rule), L1 Organization Staff (no rule)
   Deep Link: https://app.bramblecare.com/org/.../members/usr_01J8K9M4.../access?clinic=cln_oakridge&trace=controlled_substances.log.approve
   ```

---

## 10. QA Acceptance Criteria

| ID | Given / When | Then |
|---|---|---|
| **AC-1** | Sam matches Reference Scenario (L3 `Clinic Lead` at Oakridge + L5 `POL-CS-014` via Okta `part_time_locum`); Clinic Manager opens Sam's Access page at Oakridge | Top Override Banner immediately names `Controlled-substance log: Approve` (`L3 Clinic Lead → L5 POL-CS-014`). Clicking `Inspect why` opens Trace Drawer with L5 as `DENY · WINS` (rank 1) and L3 as `ALLOW · OVERRIDDEN` (rank 3). Total clicks from page load to root cause = **1**. |
| **AC-2** | Same Sam, manager switches Scope Switcher to `Westside Clinic` | Status renders `BLOCKED` (not `BLOCKED · Overridden`), explicitly notes **`Also not granted by any role at Westside Clinic`**, and L3 `Clinic Lead` moves to the collapsed **`Out of scope for Westside (1)`** section labeled `Oakridge only`. |
| **AC-3** | Manager searches `"DEA"` or `"CS log"` in Permissions Search | `controlled_substances.log.approve` appears with `Matched alias` hint and polite live-region count update. |
| **AC-4** | Page viewed in **100% grayscale screenshot** AND **Windows High Contrast (`forced-colors: active`)** | QA tester with zero prior coaching accurately distinguishes: (a) `ALLOWED` vs `BLOCKED · Overridden` vs `BLOCKED` vs `Not granted`, (b) `L2 SCIM (dashed, external)` vs `L3 Direct (solid, local)`, and (c) which clinics are in/out of scope. |
| **AC-5** | Keyboard-only navigation (no mouse) | Tester tabs to `Why?` on `controlled_substances.log.approve`, presses `Enter`, hears verdict + winning layer in screen reader, presses `Esc`, and focus returns to that exact `Why?` button. |
| **AC-6** | L2 SCIM last sync timestamp is `26 hours ago` | L2 card renders `SYNC STALE` badge + dashed warning + exact timestamp; effective evaluation remains visible with a caution notice rather than silently dropping L2. |
| **AC-7** | Org Admin edits L3 to assign `Clinic Lead` to another `part_time_locum` member | Pre-save Impact Preview warns that `controlled_substances.log.approve` **will remain BLOCKED by `POL-CS-014`** before saving. |
| **AC-8** | Clinic Manager opens L5 `POL-CS-014` marked `visibility: "REDACTED"` | Page still shows `BLOCKED · Overridden` and policy reference ID (`POL-RES-009`), never hides the deny, and conceals sensitive condition values. |
| **AC-9** | Policy evaluator endpoint returns `503` | Error state blocks access table display; zero fallback/cached rows masquerade as live `ALLOWED` states; `Retry evaluation` and `requestId` are shown. |
| **AC-10** | Removing L3 `Clinic Lead` when L2 SCIM group also grants `controlled_substances.log.view` | Pre-save preview explicitly warns: *"Removing L3 will NOT revoke Controlled-substance log: View because L2 SCIM group `bc-oakridge-leads` also grants it."* |

---

## 11. Open Decisions Before Sprint Kickoff

Confirm these 4 items with Product/Security (defaults are already baked into this spec so engineering can start unblocked):

1. **Can L4 Secondary Custom Roles contain deny rules?**
   * *Default assumed:* **No** (L1–L4 are allow-only; all explicit denies live exclusively in L5). If Product later enables denies in L4, add `DENY_WINS` support to L4 and warn that L4 denies override L3/L2/L1.
2. **Are Clinic Managers allowed to see the exact attribute value triggering an L5 deny (e.g., `part_time_locum`)?**
   * *Default assumed:* **Yes for operational staffing attributes** (`employment_type`, `credential_expired`), **No for HR/investigation policies** (`visibility: "REDACTED"`).
3. **Does Bramblecare support self-service, time-bound L5 exception requests in v1?**
   * *Default assumed:* Button routes to a lightweight request form (reason, clinic, expiry date ≤ 30 days) notifying Compliance Admins; if deferred, fallback label is `Contact Compliance` with copyable policy ID and pre-filled email/ticket link.
4. **How should `Compare all clinics` cap wide multi-site enterprises (e.g., 80 clinics)?**
   * *Default assumed:* Default-select primary + assigned clinics (up to 6 visible columns), with a searchable clinic picker and CSV export for org-wide audits.
