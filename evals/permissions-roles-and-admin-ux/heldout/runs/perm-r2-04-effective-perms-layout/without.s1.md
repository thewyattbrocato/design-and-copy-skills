# UX Specification: Member Access & Effective Permissions

**Product:** Bramblecare (Multi-Site Veterinary Clinic Operations SaaS)
**Surface:** `Org Admin / Clinic Manager → Members → [Member] → Access & Permissions`
**Route:** `/orgs/:orgId/members/:memberId/access`
**Primary problem solved:** Eliminate support tickets of the form *"Why can't Sam approve controlled-substance logs? I gave him the Clinic Lead role!"* by making effective access, 5-layer precedence, edit ownership, and clinic scope boundaries immediately legible, diagnosable, and verifiable without relying on color.

> **Reference scenario used throughout:** `Dr. Sam Patel` (`mem_01J9…`), flagged `employment_type: part_time_locum`, assigned to **Oak Street Clinic (`OAK-01`)** and **Riverbend Clinic (`RVB-02`)** in a 4-clinic org (`EST-03`, `WST-04` unassigned). Manager inspects `Approve controlled-substance logs` (`controlled_substances.log.approve`) at `OAK-01`.

---

## 1. Goals, Non-Goals & Success Metrics

### Goals
1. **Instant summary:** Within 3 seconds of opening the screen, an admin knows what the member *can*, *cannot* (not granted), and is *actively blocked from* (explicit deny) doing **in a specific clinic scope**.
2. **Self-serve diagnosis:** Answer *"why is permission X allowed or blocked for clinic Y?"* in ≤ 2 clicks, naming the exact winning rule, overridden rules, matching attributes, and out-of-scope rules.
3. **Unambiguous ownership:** Clearly separate locally editable layers from externally managed (SCIM/IdP) or compliance-locked rules, and never let admins hit a dead end—always show *how* to request or make a change.
4. **Zero color-only signals:** Every status, ownership state, layer effect, and scope boundary must remain 100% distinguishable in pure grayscale, forced-colors mode, and screen readers.
5. **Prevent the ticket at assignment time:** Warn admins *before* saving a role assignment if explicit denies will mask permissions in that role.

### Non-Goals
- Role template CRUD / editing the definition of `Clinic Lead` (links out to Settings → Roles).
- IdP / SCIM connector setup or group-mapping configuration (links out to Settings → Identity).
- Replacing the org-wide Compliance Audit Log (deep-links with pre-applied filters).
- Client-side permission evaluation as a source of truth (backend is authoritative; frontend renders the deterministic trace verbatim).

### Target Metrics
| Metric | Purpose |
| --- | --- |
| Tickets tagged `access_explanation` / 1,000 active seats | Primary outcome (ticket deflection) |
| Median time from `access_view_opened` → `permission_explain_opened` or `diagnostic_summary_copied` | Diagnosis speed |
| Post-assignment surprise rate (% of L3/L4 saves reverted or ticketed within 24h) | Pre-save preview efficacy |
| Zero-result permission search rate | Tracks gaps in synonym/alias dictionary |
| Grayscale + keyboard + screen-reader QA pass rate | Hard release gate (must be 100%) |

---

## 2. Deterministic Evaluation Model (Frontend–Backend Contract)

All UI copy and visuals map 1:1 to this evaluation model.

### 2.1 The 5 Layers & Precedence
| Layer | Canonical ID | Typical Cardinality | Ownership Default | Scope | Possible Effect |
| --- | --- | --- | --- | --- | --- |
| **L1** | `ORG_DEFAULT` | Exactly `1` per org member | Local (Org Admin only) | `ALL_CLINICS` (Org-wide) | `ALLOW` (baseline) |
| **L2** | `SCIM_GROUP` | `0..N` synced groups | **External · Read-only** (IdP: Okta / Entra / Google) | Mapped clinic(s) or `ALL_CLINICS` | `ALLOW` |
| **L3** | `DIRECT_CLINIC_ROLE` | `0..N` (`0..1` per clinic) | Local (Org Admin or Clinic Manager for that clinic) | Single clinic (`clinic_id`) | `ALLOW` |
| **L4** | `SECONDARY_CUSTOM_ROLE` | `0..1` optional role | Local (Org Admin; Clinic Manager only if delegated) | `ALL_CLINICS` or explicit clinic list | `ALLOW` (v1 allow-only) |
| **L5** | `EXPLICIT_DENY` | `0..N` policies | Compliance-locked or Org Security Admin | `ALL_CLINICS`, clinic tag, or clinic list; optional condition | **`DENY` (always wins)** |

### 2.2 Evaluation Rules for `(member_id, permission_key, target_scope)`
1. **Account status gate (pre-layer):** If `member.status !== "active"` (`suspended`, `deactivated`, `invited`), **every** permission resolves to `BLOCKED_ACCOUNT`. Show a full-width top banner; still render the 5 layers below as *"Inactive while account is suspended"* so admins can inspect prior config.
2. **Collect rules:** Evaluate all rules matching `permission_key` whose scope includes `target_scope` (including `ALL_CLINICS` rules when evaluating a specific clinic), whose `starts_at <= now < expires_at`, and whose `condition` evaluates against the member's current attributes (e.g., `employment_type == "part_time_locum"`).
3. **Rule A — Deny wins:** If **≥ 1** active L5 rule evaluates to `DENY` → effective status = **`BLOCKED_DENY`**. All matching L1–L4 `ALLOW` rules are retained and labeled **`ALLOW_OVERRIDDEN`** (never hidden).
4. **Rule B — Additive allow:** Else if **≥ 1** active rule in L1–L4 evaluates to `ALLOW` → effective status = **`ALLOWED`**. Record *every* granting layer (if > 1, flag redundant grants so removing one shows accurate impact).
5. **Rule C — Default deny:** Else → effective status = **`NOT_GRANTED`** (strictly distinct from `BLOCKED_DENY`).
6. **Stale / unknown states (never silent):**
   - If `SCIM_GROUP` sync age exceeds org SLA (default `60 min`) or last sync failed, still render server-enforced effective state, and if L2 is the **sole** granting layer, elevate effective status to **`ALLOWED_STALE_SYNC`** with last-synced timestamp.
   - If an L5 conditional policy cannot evaluate because a required member attribute is missing (`null` / unknown), **fail safe per backend policy**: show **`UNVERIFIED_POLICY`** (for compliance-critical permissions, backend defaults to blocking) and link directly to the missing profile field/credential.
7. **Org-level permissions:** Permissions marked `scope_kind: "ORG"` (e.g., `billing.invoices.view`, `scim.settings.manage`) cannot be granted by clinic-only assignments (L3); they are evaluated under `target_scope = "ORG"`.
8. **Out-of-scope clinic rule:** Effective access for `scope_kind: "CLINIC"` permissions is **never** collapsed into a single `Allowed` badge across clinics. Admins must either pick a specific clinic or use the **Compare Clinics** matrix.

### 2.3 Viewer Permissions (Who Is Looking at Sam?)
| Viewer Role | L1 Org Default | L2 SCIM Group | L3 Direct Clinic Role | L4 Custom Role | L5 Explicit Deny | Other Clinics |
| --- | --- | --- | --- | --- | --- | --- |
| **Org Admin** | Read + Edit | Read-only (IdP guide) | Read + Edit (all clinics) | Read + Edit | Read (Edit org security rules; request exception on compliance-locked) | Visible |
| **Compliance Officer** | Read-only | Read-only | Read-only | Read-only | Read + Edit compliance rules | Visible |
| **Clinic Manager (`OAK-01`)** | Read-only (`Org Admin only`) | Read-only (IdP guide) | Read + Edit (`OAK-01` only) | Read-only (or Edit if delegated) | Read-only (`Request exception`) | **Redacted** (`+1 other clinic — restricted`) |
| **Auditor (Read-only)** | Read-only | Read-only | Read-only | Read-only | Read-only | Visible + Export |

---

## 3. Information Architecture & Screen Anatomy

### 3.1 Route & Tab Placement
```
Members > Dr. Sam Patel
[ Profile ]  [ Access & Permissions (active) ]  [ Credentials & Licenses ]  [ Audit Log ]
```
Deep-link query params (shareable in support tickets):
`/orgs/:orgId/members/:memberId/access?clinic=OAK-01&view=effective&q=controlled&status=blocked_deny&explain=controlled_substances.log.approve`

### 3.2 Desktop Wireframe (`≥ 1280px`) — Primary View with Explain Drawer Open

```
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│ ← Members / Dr. Sam Patel                               [Copy diagnostic summary] [Export ▾]  │
│ Dr. Sam Patel   sam.patel@oakvet.example                                                      │
│ [●] Active   [User] Part-time locum (HRIS)   [Pin] 2 clinics   [Cloud-Lock] Okta SCIM · 4m ago│
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│ ▲ Active override: 1 Layer 5 compliance policy blocks 2 permissions in OAK-01.  [View blocked]│
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│ SCOPE: [ (Pin) Oak Street Clinic · OAK-01 ▾ ]   [Assigned clinic]   View: (• Effective)       │
│        └─ Options: OAK-01, RVB-02, Unassigned clinics…, Org-wide only     (  Compare clinics) │
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│ ACCESS LAYERS  (Precedence: L1–L4 add access  ‖  L5 overrides all)           [Edit history]   │
│ ┌───────────────┐ ┌───────────────┐ ┌───────────────┐ ┌───────────────┐ ║ ┌─────────────────┐ │
│ │ L1 · Org def. │ │ L2 · SCIM grp │ │ L3 · Clinic   │ │ L4 · Custom   │ ║ │ L5 · Deny rule  │ │
│ │ ───────────── │ │ ╌╌╌╌╌╌╌╌╌╌╌╌╌ │ │ ───────────── │ │ ───────────── │ ║ │ ═══════════════ │ │
│ │ [Lock] Org    │ │ [Cloud] Okta  │ │ [Edit] Local  │ │ [Edit] Local  │ ║ │ [Shield] Policy │ │
│ │  Admin only   │ │  Read-only    │ │               │ │               │ ║ │  Compliance lock│ │
│ │ Staff Member  │ │ Oak-Clinic-   │ │ Clinic Lead   │ │ None assigned │ ║ │ Locum CS Hold   │ │
│ │               │ │ Leads (+0)    │ │ (Since Nov12) │ │               │ ║ │ (Blocks 2)      │ │
│ │ [Org] ALL (4) │ │ [Pin] OAK-01  │ │ [Pin] OAK-01  │ │ [–] Not set   │ ║ │ [Org] ALL (4)   │ │
│ │ [View role]   │ │ [How to chg]  │ │ [Edit role]   │ │ [+ Assign]    │ ║ │ [View rule]     │ │
│ └───────────────┘ └───────────────┘ └───────────────┘ └───────────────┘ ║ └─────────────────┘ │
│  Note: L2 border dashed = externally managed. Click any layer card to filter table below.     │
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│ EFFECTIVE PERMISSIONS AT [Pin] OAK-01 — Oak Street Clinic                                     │
│ [ Search actions or keywords: "controlled substance"  ]  Category: All ▾  [ ] Sensitive only  │
│ ( All 48 )  ( ✓ Allowed 29 )  ( [⊘] Blocked by deny 2 )  ( – Not granted 17 )  [Clear]        │
│ ┌────────────────────────────────────┬──────────────────┬─────────┬───────────────┬─────────┐ │
│ │ Permission & Sensitivity           │ Effective Result │ Scope   │ L1 L2 L3 L4‖L5│ Action  │ │
│ ├────────────────────────────────────┼──────────────────┼─────────┼───────────────┼─────────┤ │
│ │ ▎CONTROLLED SUBSTANCES (2 blocked) │                  │         │    [Cloud]    │         │ │
│ │ ║ Approve controlled-substance logs│ [⊘] Blocked      │[Pin]    │ ·  +̶  +̶  · ‖⊘│ [Why?]  │ │
│ │ ║   controlled_substances.log.appr │     (Deny)       │ OAK-01  │ Overridden L5 │ (open)  │ │
│ │ ║   [Shield] DEA-regulated         │   Locum policy   │         │               │         │ │
│ │ ────────────────────────────────── │ ──────────────── │ ─────── │ ───────────── │ ─────── │ │
│ │   Log controlled-substance dispense│ [✓] Allowed      │[Pin]    │ +  +  +  · ‖· │ [Why?]  │ │
│ │     controlled_substances.log.crea │   3 layers       │ OAK-01  │               │         │ │
│ │ ────────────────────────────────── │ ──────────────── │ ─────── │ ───────────── │ ─────── │ │
│ │   Delete finalized CS log          │ [–] Not granted  │[Pin]    │ ·  ·  ·  · ‖· │ [Why?]  │ │
│ │     (Granted in RVB-02? No)        │   No grant       │ OAK-01  │               │         │ │
│ └────────────────────────────────────┴──────────────────┴─────────┴───────────────┴─────────┘ │
└───────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.3 Explain Drawer Wireframe (`460px` wide right slide-over; non-modal at `≥ 1280px`, modal sheet `< 1280px`)

```
┌──────────────────────────────────────────────┐
│ Approve controlled-substance logs        [×] │
│ controlled_substances.log.approve            │
│ [Pin] Oak Street Clinic (OAK-01)             │
│ [Shield] DEA-regulated · Dual-audit logged   │
├──────────────────────────────────────────────┤
│ [⊘] BLOCKED BY EXPLICIT DENY                 │
│ Sam cannot perform this action at OAK-01.    │
│ Two roles grant it (L2 SCIM & L3 Local),     │
│ but a Layer 5 compliance policy overrides    │
│ both because Sam is flagged part-time locum. │
├──────────────────────────────────────────────┤
│ 1. WINNING OVERRIDE (Blocks all below)       │
│ ┌──────────────────────────────────────────┐ │
│ │ L5 · Explicit Deny           [DENY WINS] │ │
│ │ Locum Controlled-Substance Hold          │ │
│ │ ID: pol_locum_cs_hold (copy)             │ │
│ │ [Shield-Lock] Compliance · Org-locked    │ │
│ │ Scope: [Org] All clinics (matches OAK-01)│ │
│ │ Condition: employment_type = part_time_  │ │
│ │            locum  → [✓] Matches Sam      │ │
│ │ Source of attr: HRIS sync (2026-12-20)   │ │
│ │ Updated: 2026-09-01 · Compliance Team    │ │
│ └──────────────────────────────────────────┘ │
│                                              │
│ 2. OVERRIDDEN ALLOW LAYERS (Would allow)     │
│ ┌──────────────────────────────────────────┐ │
│ │ L2 · SCIM Group             [OVERRIDDEN] │ │
│ │ Okta group: Oak-Clinic-Leads             │ │
│ │ [Cloud-Lock] Read-only · Synced 4m ago   │ │
│ │ Scope: [Pin] OAK-01                      │ │
│ │ ⚠ Note: Removing L3 alone will NOT       │ │
│ │   remove this grant.                     │ │
│ └──────────────────────────────────────────┘ │
│ ┌──────────────────────────────────────────┐ │
│ │ L3 · Direct Clinic Role     [OVERRIDDEN] │ │
│ │ Role: Clinic Lead                        │ │
│ │ [Edit] Locally managed                   │ │
│ │ Scope: [Pin] OAK-01 · Assigned 2026-11-12│ │
│ │ By: Jordan Lee · Expires: None           │ │
│ └──────────────────────────────────────────┘ │
│                                              │
│ 3. NO GRANT IN THIS SCOPE (L1, L4)           │
│ ▸ Expand inactive layers (2)                 │
│                                              │
│ 4. OTHER CLINICS (Out of scope for OAK-01)   │
│ ▸ Riverbend Clinic (RVB-02): [⊘] Blocked(L5) │
├──────────────────────────────────────────────┤
│ HOW TO CHANGE THIS                           │
│ • If Sam is no longer a locum:               │
│   [View employment status in Profile →]      │
│ • If Sam needs a temporary approval waiver:  │
│   [Request compliance exception]             │
│                                              │
│ ──────────────────────────────────────────── │
│ [Copy ticket summary]   [View audit log →]   │
└──────────────────────────────────────────────┘
```

### 3.4 Compare Clinics Matrix (`view=matrix`)
```
┌───────────────────────────┬──────────┬─────────────────┬─────────────────┬────────────────┐
│ Permission                │ Differs? │ [Pin] OAK-01    │ [Pin] RVB-02    │ [+ Check other │
│                           │          │ Assigned        │ Assigned        │  clinic…]      │
├───────────────────────────┼──────────┼─────────────────┼─────────────────┼────────────────┤
│ [ ] Show differences only (7)                                                             │
├───────────────────────────┼──────────┼─────────────────┼─────────────────┼────────────────┤
│ Approve controlled-sub    │ Same     │ [⊘] Deny · L5   │ [⊘] Deny · L5   │ (click to add) │
│ logs [Shield]             │          │ (2 overridden)  │ (1 overridden)  │                │
│ ───────────────────────── │ ──────── │ ─────────────── │ ─────────────── │ ────────────── │
│ Edit clinic schedule      │ [⇄] Yes  │ [✓] Allow       │ [–] Not granted │                │
│                           │          │ L2 + L3         │ —               │                │
│ ───────────────────────── │ ──────── │ ─────────────── │ ─────────────── │ ────────────── │
│ Export billing ledger     │ [⇄] Yes  │ [–] Not granted │ [✓] Allow · L3  │                │
└───────────────────────────┴──────────┴─────────────────┴─────────────────┴────────────────┘
```
*Clicking any `(permission, clinic)` cell opens the Explain Drawer pinned to that exact clinic.*
*Org-wide permissions (`scope_kind: "ORG"`) live in a separate collapsible section below labeled `[Org] Organization-wide permissions (not clinic-scoped)` so they never falsely appear to vary per site.*

### 3.5 Responsive Breakpoints
| Breakpoint | Layout Behavior |
| --- | --- |
| `≥ 1280px` (Desktop) | Full 5-layer horizontal strip; non-modal right Explain Drawer (`460px`) pushes/reflows table width cleanly or overlays only if table `< 780px`; matrix displays up to 5 clinics before horizontal scroll. |
| `1024px–1279px` (Small laptop) | 5-layer strip becomes `3 + 2` compact grid with explicit `‖ Override` divider; Explain Drawer is a right modal overlay with backdrop and `Esc` close. |
| `768px–1023px` (Tablet) | Layer strip becomes 2-column grid (L5 full-width at bottom labeled `OVERRIDES ALL ABOVE`); table collapses `L1–L5` micro-track into the expanded row summary line (`2 allows overridden by L5`); drawer is `85vw` sheet. |
| `< 768px` (Mobile) | Header chips wrap; sticky Scope Switcher pinned at top; layers collapse to a summary accordion (`5 layers · 1 active deny · 1 read-only SCIM`); permissions render as stacked diagnostic cards (Permission, Effective Result, Scope, Reason, `Why?`); Explain Drawer becomes full-screen sheet with back arrow. Matrix scrolls horizontally with sticky Permission column. |

---

## 4. Non-Color Visual Encoding System (Accessibility Contract)

Color **reinforces** meaning but **never** carries it alone. Every visual state uses **≥ 3 redundant channels** (icon silhouette + visible text label + border/structure/pattern).

### 4.1 Effective Permission Status
| State | Icon Glyph | Visible Text Label | Border / Structural Cue | Surface / Text Contrast Target |
| --- | --- | --- | --- | --- |
| `ALLOWED` | Filled circle-check (`✓`) | **`Allowed`** | Solid `1px` pill border; standard left edge | Green ink on soft green tint (`#065F46` / `#ECFDF5`, target `≥ 4.5:1`) |
| `BLOCKED_DENY` | Solid octagon-slash (`⊘`) | **`Blocked (Deny)`** | **Double / `4px` heavy left row bar** + notched/square tag + `1.5px` solid border | Deep red ink on soft red tint (`#991B1B` / `#FEF2F2`, target `≥ 4.5:1`) |
| `NOT_GRANTED` | Hollow dashed circle / en-dash (`–`) | **`Not granted`** | Dashed `1px` border, transparent fill | Slate ink (`#4B5563` / `#FFFFFF`, target `≥ 4.5:1`) |
| `ALLOWED_STALE_SYNC` | Triangle warning (`▲`) | **`Allowed · Stale sync`** | `1.5px` dotted-or-thickened top/left rule + timestamp sub-line | Deep amber ink on soft amber tint (`#92400E` / `#FFFBEB`, target `≥ 4.5:1`) |
| `UNVERIFIED_POLICY` | Hollow triangle question (`?`) | **`Needs verification`** | `1.5px` dashed border + hatched badge | Deep amber/slate high-contrast pair |
| `BLOCKED_ACCOUNT` | Solid pause/lock square (`■`) | **`Account suspended`** | Full-width hatched banner + disabled action controls | Neutral ink `#111827` on `#F3F4F6` with `2px` border |

### 4.2 Layer Micro-Track Cell Symbols (`L1 L2 L3 L4 ‖ L5`)
Fixed-width `tabular` cells separated by a **heavy vertical bar (`‖`)** between `L4` and `L5`. Each cell renders an explicit glyph + `aria-label` (e.g., `"Layer 3 Direct clinic role: allow, overridden by Layer 5 deny"`).
| Symbol | Meaning | Tooltip / `aria-label` |
| --- | --- | --- |
| `+` (solid rounded square) | Allow — contributing | `Allow (active grant)` |
| `×` or struck-through `(+̶)` (diagonal hatch box) | Allow — **overridden by L5** | `Allow (overridden by Layer 5 explicit deny)` |
| `○` (hollow circle) | Granted **in another clinic only** | `Out of scope here (active in RVB-02)` |
| `·` (centered dot) | No grant / no rule matching | `No grant in this layer` |
| `⊘` (solid octagon, L5 only) | Explicit deny — **winning** | `Explicit deny (blocks all allow layers)` |
| `◇` (hollow diamond, L5 only) | Deny rule exists; condition **not matched** | `Deny rule inactive (condition not met)` |

### 4.3 Layer Ownership & Editability Badges
| Ownership Type | Icon | Text Label | Card Border Pattern | Editable Controls |
| --- | --- | --- | --- | --- |
| Locally editable | Pencil | **`Editable`** | Solid `1px` border | `Edit role` / `+ Assign` / `Remove` |
| Externally managed (SCIM) | Cloud + Lock | **`Read-only · SCIM (Okta)`** | **Dashed `1.5px` border** + subtle `45°` corner stripe | Replaced by `How to change` (never a disabled mystery button with no reason!) |
| Compliance-locked policy | Shield + Lock | **`Locked · Compliance`** | **Double `1px` border** (distinct from dashed SCIM) | `View rule` / `Request exception` |
| Org Admin only (viewer cap) | Padlock | **`Org Admin only`** | Solid `1px` border, neutral surface | `View role` + helper text naming who can edit |

### 4.4 Scope Boundary Tokens
| Scope Type | Icon | Prefix / Shape | Text Example |
| --- | --- | --- | --- |
| Organization-wide | Grid / Building cluster | Square tag (`radius: 2px`), prefix `ORG` | `ORG · All clinics (4)` |
| Single clinic | Map pin | Pill tag (`radius: 999px`), site code first | `OAK-01 · Oak Street` |
| Clinic subset | Layers / Multi-pin | Bracketed tag, explicit count | `2 clinics · OAK-01, RVB-02` |
| Unassigned clinic | Map pin with slash | Dashed pill | `EST-03 · No direct assignment` |
| Redacted clinic (viewer lacks access) | Eye-off + Lock | Solid neutral tag | `1 other clinic (restricted)` |

### 4.5 Contrast, Grayscale, Forced-Colors & Keyboard Standards
- **Contrast:** Body and secondary informative text `≥ 4.5:1`; borders, icons, and focus rings `≥ 3:1` against adjacent backgrounds. Out-of-scope / muted labels **never** drop below `4.5:1`.
- **Grayscale gate:** Converting a full screenshot (with Explain Drawer open and Compare Clinics matrix) to pure luminance grayscale must leave all 6 statuses, 4 ownership types, and 5 scope types immediately distinguishable.
- **Forced-colors (`@media (forced-colors: active)`):** Preserve `border-style` (`dashed`, `double`, `solid`), `4px` left deny bar (`Highlight` / `CanvasText`), SVG strokes using `currentColor`, and visible text labels.
- **Focus management:** `2px solid` focus ring + `2px` offset. Opening the Explain Drawer moves focus to the drawer heading (`tabindex="-1"`); pressing `Esc` or clicking `[×]` closes it and returns focus to the triggering `Why?` button.
- **Keyboard shortcuts:** `/` focuses permission search; `ArrowDown`/`ArrowUp` moves between table rows; `Enter` opens Explain Drawer for focused row; `Esc` closes drawer or clears active search if drawer closed. (Disable single-key `/` when focus is inside an input/textarea.)
- **Screen readers:** Semantic `<table>` with `scope="col"` / `scope="row"`, `aria-sort` on sortable headers, `aria-live="polite"` region announcing filter result counts (`"Showing 2 blocked permissions at Oak Street Clinic"`), and `aria-expanded` on collapsible sections and layer filter cards.
- **Reduced motion:** Under `prefers-reduced-motion: reduce`, swap slide/width transitions for instant opacity changes (`≤ 100ms` or `0ms`).

---

## 5. Key Interaction Flows & Ticket Prevention

### 5.1 Flow A: Diagnosing Sam's Ticket (≤ 2 Clicks)
1. Clinic Manager opens `Sam → Access & Permissions` from Oak Street Clinic roster (`?clinic=OAK-01` auto-selected).
2. Immediately sees top alert: *"Active override: 1 Layer 5 compliance policy blocks 2 permissions in OAK-01."*
3. Clicks **`View blocked`** (or searches `"DEA"` / `"narcotics"` / `"controlled"` via alias dictionary) → table filters to 2 rows, pinned at top: `Approve controlled-substance logs` with `[⊘] Blocked (Deny)`, `L1 ·  L2 +̶  L3 +̶  L4 · ‖ L5 ⊘`.
4. Clicks **`Why?`** → Explain Drawer opens showing `L5: Locum Controlled-Substance Hold` (`employment_type = part_time_locum` matched Sam's HRIS-synced profile), overridden `L2` (`Oak-Clinic-Leads`, Okta SCIM) and `L3` (`Clinic Lead`, local), warning that removing `L3` alone won't remove the SCIM grant, and offering **`View employment status`**, **`Request compliance exception`**, or **`Copy ticket summary`**.

### 5.2 Flow B: Pre-Save Impact Preview (Stops the Ticket Before Assignment)
When an admin edits **L1 (Org default)**, **L3 (Direct clinic role)**, or **L4 (Secondary custom role)**, clicking `Review changes` calls `POST .../access-preview` before committing and opens a **Confirmation Impact Modal**:

```
┌────────────────────────────────────────────────────────────────┐
│ Review role change for Dr. Sam Patel · [Pin] OAK-01        [×] │
│ Direct clinic role (L3):  None  →  Clinic Lead                 │
├────────────────────────────────────────────────────────────────┤
│ EFFECTIVE ACCESS IMPACT                                        │
│  [✓] +4 permissions newly allowed                              │
│      Approve schedules, Override appointment locks, …          │
│                                                                │
│  [⊘] 2 permissions in Clinic Lead will stay BLOCKED BY DENY    │
│      • Approve controlled-substance logs (L5: Locum Hold)      │
│      • Witness controlled-substance waste (L5: Locum Hold)     │
│      (Changing this role will NOT override Layer 5 policies.)  │
│                                                                │
│  [=] 8 permissions already allowed by L2 SCIM (Oak-Clinic-     │
│      Leads) — no change to effective access.                   │
│                                                                │
│ Optional time bound (recommended for relief / locum staff):    │
│  Starts: [ 2026-12-27 ]   Expires: [ YYYY-MM-DD (optional) ]   │
│                                                                │
│ [ Cancel ]                     [ Assign Clinic Lead at OAK-01 ]│
└────────────────────────────────────────────────────────────────┘
```
On save, if `maskedByDeny.length > 0`, show a persistent dismissible toast/banner with an **`Inspect 2 blocked permissions`** link.

**Removing L3 when L2 also grants:** Preview explicitly flips the framing:
*"Removing `Clinic Lead` at `OAK-01` will remove **0** controlled-substance permissions and leave **8** permissions **still allowed** via SCIM group `Oak-Clinic-Leads`. To revoke those, update the group in Okta or apply a Layer 5 deny policy."*

### 5.3 Flow C: Externally Managed (SCIM) Guardrail
- **No silent local shadowing:** Bramblecare MUST NOT offer a "remove permission locally" button on a SCIM-granted access right (it would drift silently and re-appear on next sync).
- Clicking **`How to change`** on Layer 2 opens an instruction popover/sheet showing:
  - IdP Provider (`Okta`), Group Name (`Oak-Clinic-Leads`), External ID (`00g9x4k2…`), Mapped Clinics (`OAK-01`), Last Sync (`4m ago`), Sync Status (`Healthy`).
  - `[Copy IT change request]` (pre-formatted snippet with Sam's email, exact group name, external ID, and clinic).
  - For urgent safety revocations (Org Admin only): `[Create temporary Layer 5 deny policy]` explaining that explicit deny cleanly overrides SCIM without fighting sync.
  - Link to `Settings → Identity & SCIM` (Org Admin only).

### 5.4 Flow D: Search Alias Dictionary (Domain Vocabulary)
Match queries against both display names, `permission_key`, and a curated veterinary synonym map (never fail on clinic slang):
- `controlled_substances.log.approve` matches: `"controlled"`, `"narcotics"`, `"DEA"`, `"CS"`, `"CS log"`, `"schedule II"`, `"sch 2"`, `"ketamine"`, `"buprenorphine"`, `"approve log"`, `"sign off"`
- Highlight matched term in permission subtitle when matched via alias: `Matched "DEA" → Approve controlled-substance logs`.

### 5.5 Flow E: Verifying Scope Boundaries (Multi-Site Check)
- Switch to `Compare clinics` OR select an unassigned clinic (`EST-03`) in the Scope Switcher.
- When viewing an unassigned clinic, render an inline informational banner:
  *"Dr. Sam Patel has no direct role or SCIM mapping at Eastside Clinic (`EST-03`). Permissions shown reflect organization-wide layers (L1, org-wide L4/L5) only."*
- In `Compare clinics`, toggling **`Show differences only`** instantly surfaces asymmetric grants across sites (e.g., Sam can export billing at `RVB-02` but not `OAK-01`).

### 5.6 Ticket-Ready Diagnostic Summary (Copy Action)
Clicking **`Copy diagnostic summary`** copies a PHI-free, deterministic plain-text snippet:
```text
Bramblecare Access Diagnosis
Member: Dr. Sam Patel (mem_01J9… | active | employment_type: part_time_locum)
Clinic scope: Oak Street Clinic (OAK-01)
Permission: Approve controlled-substance logs (controlled_substances.log.approve)
Effective result: BLOCKED (Explicit deny)
Winning rule: L5 · Locum Controlled-Substance Hold (pol_locum_cs_hold, Compliance-locked, All clinics)
  Matched condition: employment_type == "part_time_locum" (HRIS sync: 2026-12-20)
Overridden allow layers:
  - L2 · SCIM group: Oak-Clinic-Leads (Okta, synced 2026-12-27T18:24Z) [Read-only]
  - L3 · Direct clinic role: Clinic Lead (Local, assigned 2026-11-12)
Policy version: pv_8421 | Checked: 2026-12-27T18:28Z
Link: https://app.bramblecare.com/orgs/org_1/members/mem_01J9/access?clinic=OAK-01&explain=controlled_substances.log.approve
```
*(When clicked from the header without an open Explain Drawer, copies the 5-layer summary + active overrides list for the selected clinic.)*

---

## 6. Complete State Matrix & Error Handling

| State | Visual & Behavioral Contract |
| --- | --- |
| **Loading (initial)** | Skeleton matching exact height of 5-layer strip + 8 table rows (zero CLS). Scope switcher disabled until member's clinic list resolves. |
| **No clinic assignments** | L3 card shows `None assigned`. Scope switcher defaults to `Organization-wide only` with helper: *"Sam is not assigned to any clinic. Org-wide layers (L1, L4, L5) still apply."* |
| **No SCIM linked** | L2 card shows `Not connected · No SCIM groups` with solid neutral border and `Set up SCIM` (Org Admin only) or plain text (Clinic Manager). |
| **Multiple SCIM groups in clinic** | L2 card displays primary label `3 SCIM groups` + `Synced 4m ago`. Clicking expands a compact popover listing each group, its external ID, and mapped clinics; Explain Drawer lists every matching group individually. |
| **SCIM sync stale / failed** | Amber warning banner above table: *"Okta sync is delayed (last synced 2h 14m ago). Permissions granted solely by Layer 2 may be out of date."* Rows whose **only** allow is L2 display `[▲] Allowed · Stale sync`. Denies stay enforced. |
| **Scheduled / expiring assignments** | Layer card and trace row display explicit timestamp tag in **clinic local time** with TZ abbreviation (e.g., `Expires Dec 31, 2026 · CST`). Expired rows drop out of active evaluation and appear under collapsed `Inactive / expired` in Explain Drawer. |
| **Search returns 0 results** | Show query-aware empty state: *"No permissions match 'x-ray machine'. Try searching 'radiology', 'imaging', or clear active filters."* Button: `Clear search & filters`. If a status filter (`Blocked by deny`) is hiding matches, explicitly say: *"2 matches exist under 'Allowed' — [Show all statuses]."* |
| **Partial API / L5 evaluation failure** | **Critical fail-closed rule:** If Layer 5 (deny policies) or the `/effective-permissions` engine fails to respond, **do NOT render L1–L4 as `Allowed` or hide the failure as `Not granted`**. Replace the table status column with `[!] Evaluation unavailable` + retry banner (`"Couldn't load explicit deny policies. Effective access cannot be safely confirmed right now. [Retry]"`). |
| **Concurrent edit conflict (`409` / ETag mismatch)** | When saving L1/L3/L4 with stale `policyVersion`: abort commit, preserve drawer inputs, show inline alert: *"Sam's access or a compliance policy changed since you loaded this page. [Reload latest access & re-check preview]."* |
| **Suspended / deactivated member** | Top full-width banner: *"Account suspended on [date]. Sam cannot sign in or perform any action in any clinic regardless of the assignments below."* Effective column shows `Account suspended` across all rows; underlying layers stay inspectable. |
| **Cross-site restricted viewer** | Clinic Manager viewing `OAK-01` sees `+1 other clinic (restricted)` in header and redacted entry inside Explain Drawer's `Other clinics` section—never leak clinic name, role name, or permission state from unauthorized sites. |
| **Missing attribute for conditional L5** | Backend marks rule `UNVERIFIED_POLICY`. Row shows `[?] Needs verification`; Explain Drawer names the missing attribute (e.g., `DEA license status missing`) and links to `Credentials & Licenses` tab. |
| **Large org (`> 20` clinics / `> 150` permissions)** | Table virtualizes rows above `100` items; Scope Switcher uses searchable combobox grouped by `Assigned` / `Other`; Compare Clinics defaults to assigned clinics (`max 5` visible columns initially) with `Export full CSV`. |

---

## 7. Microcopy & Terminology Glossary

Use these exact strings consistently across UI, tooltips, exports, and docs. Never interchange `"Denied"`, `"Disabled"`, `"Forbidden"`, and `"Revoked"`.

| Concept | Canonical Label | Never Use |
| --- | --- | --- |
| Active L5 block | **`Blocked (Deny)`** | "Forbidden", "Disabled", "Denied by system" |
| No layer granted access | **`Not granted`** | "Denied", "Blocked", "Off" |
| L1–L4 allow overridden by L5 | **`Overridden by deny`** | "Inactive", "Error", "Conflict" (without saying deny won) |
| L1–L4 allow alongside another allow | **`Redundant grant`** / **`Also granted by L2`** | "Duplicate" (implies bug) |
| External IdP layer | **`Read-only · SCIM (<Provider>)`** | "Locked" alone (conflates with compliance policy) |
| L5 compliance rule | **`Locked · Compliance`** | "System error", "Admin disabled" |
| Viewer can't edit due to own role | **`Org Admin only`** | "Permission denied" |
| Scope-specific absence | **`No grant in OAK-01 (granted in RVB-02)`** | "Not granted" alone when active elsewhere |

---

## 8. Data Contract & API Specification

Backend owns evaluation, ETag versioning, and viewer redaction. All timestamps are ISO-8601 UTC (`displayTimezone` returned per clinic for UI formatting).

### 8.1 TypeScript Interfaces (Core DTOs)
```ts
export type LayerId =
  | "ORG_DEFAULT"
  | "SCIM_GROUP"
  | "DIRECT_CLINIC_ROLE"
  | "SECONDARY_CUSTOM_ROLE"
  | "EXPLICIT_DENY";

export type EffectiveStatus =
  | "ALLOWED"
  | "ALLOWED_STALE_SYNC"
  | "BLOCKED_DENY"
  | "BLOCKED_ACCOUNT"
  | "NOT_GRANTED"
  | "UNVERIFIED_POLICY";

export type OwnershipKind =
  | "LOCAL_EDITABLE"
  | "EXTERNAL_SCIM"
  | "COMPLIANCE_LOCKED"
  | "ORG_ADMIN_ONLY";

export type SlotState =
  | "ALLOW_ACTIVE"
  | "ALLOW_OVERRIDDEN"
  | "OUT_OF_SCOPE"
  | "DENY_ACTIVE"
  | "DENY_INACTIVE_CONDITION"
  | "NONE";

export interface ScopeRef {
  kind: "ORG" | "CLINIC" | "CLINIC_SET" | "UNASSIGNED_CLINIC";
  clinicIds: string[];         // empty when kind === "ORG"
  label: string;               // e.g., "OAK-01 · Oak Street Clinic"
  totalOrgClinics?: number;    // e.g., 4
}

export interface RemediationAction {
  kind:
    | "VIEW_PROFILE_ATTRIBUTE"
    | "REQUEST_COMPLIANCE_EXCEPTION"
    | "EDIT_LAYER"
    | "COPY_IT_SCIM_REQUEST"
    | "CREATE_TEMP_DENY"
    | "ASSIGN_CLINIC_ROLE";
  label: string;
  href?: string;
  enabled: boolean;
  disabledReason?: string;
  payloadPreview?: string;
}
```

### 8.2 Endpoints
| Method & Path | Purpose | Concurrency / Notes |
| --- | --- | --- |
| `GET /v1/orgs/:orgId/members/:memberId/access-summary?clinicId=OAK-01` | Header, member attributes, sync health, 5 layer cards, status counts, `policyVersion`, viewer capabilities, redacted clinic count. | Returns `ETag: "pv_8421"`. |
| `GET /v1/orgs/:orgId/members/:memberId/effective-permissions?clinicId=OAK-01&q=&status=&layer=&category=&sensitiveOnly=&cursor=` | Paginated effective permissions with `layerSlots` (`L1..L5`), `decidingSummary`, `grantedElsewhereClinicCodes`, `sensitivity`. | Server matches `q` via alias dictionary; never omit L5. |
| `GET /v1/orgs/:orgId/members/:memberId/permissions/:permissionKey/explain?clinicId=OAK-01` | Full deterministic trace: verdict, winning rule(s), overridden allow layers, inactive/out-of-scope rules, attribute evaluation inputs, `otherClinics`, `remediationActions`. | Returns `403` redacted fields when viewer lacks cross-site scope. |
| `POST /v1/orgs/:orgId/members/:memberId/access-preview` | Dry-run diff for proposed L1/L3/L4 change. Returns `newlyAllowed`, `maskedByDeny`, `alreadyGrantedElsewhere`, `newlyLost`, `stillGrantedElsewhere`. | Mandatory before commit in UI. |
| `GET /v1/orgs/:orgId/members/:memberId/clinic-matrix?clinicIds=OAK-01,RVB-02&diffOnly=true` | Multi-site comparison matrix cells + `ORG`-scoped section. | Max 10 clinic columns per request. |
| `PUT /v1/orgs/:orgId/members/:memberId/clinic-roles/:clinicId` | Assign/update L3 direct clinic role (optional `startsAt`, `expiresAt`). | Requires `If-Match: <policyVersion>`; emits audit event; returns `409` on mismatch. |
| `DELETE /v1/orgs/:orgId/members/:memberId/clinic-roles/:clinicId` | Remove L3 role. | Same `If-Match` & audit contract. |
| `PUT / DELETE /v1/orgs/:orgId/members/:memberId/custom-role` | Assign/replace/remove L4 optional secondary custom role (`0..1`). | Same `If-Match` & audit contract. |
| `PATCH /v1/orgs/:orgId/members/:memberId/org-default-role` | Update L1 baseline role (Org Admin only). | Same `If-Match` & audit contract. |
| `POST /v1/orgs/:orgId/members/:memberId/exception-requests` | Submit time-bound compliance waiver request for L5 deny. | Requires `justification`, `expiresAt`, `clinicId`, `policyId`. |

### 8.3 Sample `/explain` Payload (Sam's Ticket)
```json
{
  "policyVersion": "pv_8421",
  "evaluatedAt": "2026-12-27T18:28:38Z",
  "member": {
    "id": "mem_01J9SAM",
    "displayName": "Dr. Sam Patel",
    "status": "active",
    "attributes": {
      "employment_type": {
        "value": "part_time_locum",
        "source": "HRIS_SYNC",
        "updatedAt": "2026-12-20T14:00:00Z",
        "editHref": "/orgs/org_1/members/mem_01J9SAM/profile#employment"
      }
    }
  },
  "scope": {
    "kind": "CLINIC",
    "clinicIds": ["OAK-01"],
    "label": "OAK-01 · Oak Street Clinic",
    "timezone": "America/Chicago"
  },
  "permission": {
    "key": "controlled_substances.log.approve",
    "label": "Approve controlled-substance logs",
    "domain": "Controlled Substances",
    "scopeKind": "CLINIC",
    "sensitivity": "DEA_REGULATED"
  },
  "effectiveStatus": "BLOCKED_DENY",
  "verdictHeadline": "Blocked by explicit deny",
  "verdictSummary": "Sam cannot perform this action at OAK-01. Two roles grant it (L2 SCIM and L3 Local), but a Layer 5 compliance policy overrides both because Sam is flagged part-time locum.",
  "winningRules": [
    {
      "layer": "EXPLICIT_DENY",
      "layerNumber": 5,
      "ruleId": "pol_locum_cs_hold",
      "name": "Locum Controlled-Substance Hold",
      "ownership": "COMPLIANCE_LOCKED",
      "scope": { "kind": "ORG", "clinicIds": [], "label": "ORG · All clinics (4)", "totalOrgClinics": 4 },
      "condition": {
        "expression": "employment_type == \"part_time_locum\"",
        "memberValue": "part_time_locum",
        "matched": true,
        "attributeSource": "HRIS_SYNC",
        "attributeUpdatedAt": "2026-12-20T14:00:00Z"
      },
      "updatedAt": "2026-09-01T09:15:00Z",
      "updatedBy": "Compliance Team"
    }
  ],
  "overriddenAllowRules": [
    {
      "layer": "SCIM_GROUP",
      "layerNumber": 2,
      "ruleId": "grp_okta_oak_leads",
      "name": "Oak-Clinic-Leads",
      "ownership": "EXTERNAL_SCIM",
      "provider": "Okta",
      "externalId": "00g9x4k2L8mPQ",
      "lastSyncedAt": "2026-12-27T18:24:11Z",
      "syncHealth": "HEALTHY",
      "scope": { "kind": "CLINIC", "clinicIds": ["OAK-01"], "label": "OAK-01 · Oak Street Clinic" },
      "redundancyNote": "Removing L3 alone will NOT remove this grant."
    },
    {
      "layer": "DIRECT_CLINIC_ROLE",
      "layerNumber": 3,
      "ruleId": "role_clinic_lead",
      "name": "Clinic Lead",
      "ownership": "LOCAL_EDITABLE",
      "scope": { "kind": "CLINIC", "clinicIds": ["OAK-01"], "label": "OAK-01 · Oak Street Clinic" },
      "assignedAt": "2026-11-12T16:40:00Z",
      "assignedBy": "Jordan Lee",
      "expiresAt": null
    }
  ],
  "inactiveLayers": [
    { "layer": "ORG_DEFAULT", "layerNumber": 1, "name": "Staff Member", "reason": "Does not include this permission" },
    { "layer": "SECONDARY_CUSTOM_ROLE", "layerNumber": 4, "name": null, "reason": "None assigned" }
  ],
  "otherClinics": [
    { "clinicId": "RVB-02", "label": "RVB-02 · Riverbend Clinic", "effectiveStatus": "BLOCKED_DENY", "redacted": false }
  ],
  "remediationActions": [
    {
      "kind": "VIEW_PROFILE_ATTRIBUTE",
      "label": "View employment status in Profile",
      "href": "/orgs/org_1/members/mem_01J9SAM/profile#employment",
      "enabled": true
    },
    {
      "kind": "REQUEST_COMPLIANCE_EXCEPTION",
      "label": "Request compliance exception",
      "enabled": true
    }
  ]
}
```

---

## 9. Analytics Instrumentation

| Event | Key Properties |
| --- | --- |
| `access_view_opened` | `viewer_role`, `initial_scope_kind`, `has_active_deny`, `has_stale_scim`, `entry_point` (`clinic_roster`, `member_tab`, `deep_link`) |
| `access_scope_switched` | `from_kind`, `to_kind`, `is_assigned_clinic` |
| `access_layer_filter_clicked` | `layer_id`, `ownership_kind` |
| `access_permission_searched` | `query_hash`, `matched_via_alias`, `result_count` |
| `access_explain_opened` | `permission_key`, `effective_status`, `winning_layer`, `overridden_layer_count`, `ms_since_view_open` |
| `access_diagnostic_summary_copied` | `scope_kind`, `effective_status`, `from_explain_drawer` |
| `access_role_preview_shown` | `layer_id`, `newly_allowed_count`, `masked_by_deny_count`, `redundant_grant_count` |
| `access_role_preview_decision` | `layer_id`, `action` (`committed`, `cancelled`), `masked_by_deny_count` |
| `access_scim_help_opened` | `provider`, `sync_health`, `copied_it_request` |
| `access_exception_requested` | `policy_id`, `permission_key`, `duration_days` |

*(No member emails, names, or PHI in telemetry payloads.)*

---

## 10. Key UX & Architecture Trade-offs

| Decision | Chosen Approach | Alternative Rejected & Why |
| --- | --- | --- |
| Order inside Explain Drawer | Verdict + **L5 winning deny first**, then overridden L1–L4 | Strict L1→L5 order forces admins to read 4 "Allowed" cards before discovering the block. Strip stays `L1→L4 ‖ L5` to teach additive-then-deny model. |
| Local edit on SCIM-granted access | **Forbidden**; point to IdP or explicit L5 deny | Local shadow-remove creates silent drift, breaks audits, and resurrects on next SCIM sync. |
| Distinction between deny vs missing grant | Separate **`Blocked (Deny)`** and **`Not granted`** statuses | Collapsing both to "Denied" hides whether granting a role would actually fix the problem. |
| Table sort default | Deterministic domain order + **pinned top override banner** | Auto-sorting blocked rows to top breaks spatial muscle memory when comparing members. |
| API error on L5 fetch | **Fail closed** (`Evaluation unavailable`) | Silently displaying L1–L4 results as `Allowed` would falsely report DEA-regulated access during an outage. |
| Role assignment save flow | **Mandatory pre-save impact preview** flagging `maskedByDeny` | Immediate save creates the exact post-hoc ticket *"I gave him Clinic Lead—why can't he approve logs?"* |

---

## 11. Engineer & QA Acceptance Criteria

1. **Ticket walkthrough (Sam):** Given Sam has `Clinic Lead` (`L3`, `OAK-01`), `Oak-Clinic-Leads` (`L2`, Okta, `OAK-01`), and active `Locum Controlled-Substance Hold` (`L5`, Org, `employment_type == part_time_locum`), when an admin opens Sam's Access view for `OAK-01`, the top alert banner reports `2` blocked permissions, searching `"DEA"` returns `Approve controlled-substance logs`, its effective status is `Blocked (Deny)`, its micro-track marks `L2` and `L3` as overridden and `L5` as active deny, and opening `Why?` names the exact policy, matched attribute, HRIS source timestamp, and redundant-grant warning.
2. **Blocked vs. Not granted:** Given a permission with zero grants in L1–L4 and zero denies in L5, its status renders `Not granted` with hollow dashed icon/border — visually, textually, and programmatically distinct from `Blocked (Deny)`.
3. **Redundant grant preview:** Given Sam receives `controlled_substances.log.create` from both `L2` SCIM and `L3` Local, when an admin previews removing `L3`, the modal states that access remains allowed via `L2` SCIM and will not be revoked.
4. **Pre-save deny warning:** When assigning `Clinic Lead` at `OAK-01` to a member matched by `Locum Controlled-Substance Hold`, the preview modal explicitly lists the masked permissions before commit, and the post-save banner links directly to them.
5. **SCIM read-only enforcement:** `L2` renders with dashed border, `Cloud-Lock` icon, `Read-only · SCIM (Okta)` text, and no remove/edit-permission button. `How to change` displays group name, external ID, last sync time, and IT request copy action.
6. **Multi-site scope & wrong-clinic clue:** Given Sam has `Export billing ledger` at `RVB-02` only, viewing `OAK-01` shows `Not granted` with clue `"Granted in RVB-02"` and micro-track marker `○`; switching to `Compare clinics` flags the row with `[⇄] Yes` (`Differs across sites`).
7. **Clinic Manager redaction:** A Clinic Manager scoped only to `OAK-01` sees `L1` as `Org Admin only`, cannot edit `L1`/`L2`/`L5`, and sees `1 other clinic (restricted)` without leaking `RVB-02`'s name or permissions.
8. **Fail-closed partial failure:** Mocking HTTP `500` on the L5/effective evaluation endpoint shows `Evaluation unavailable — Retry` and renders **zero** rows as `Allowed` or `Not granted`.
9. **Optimistic concurrency:** Submitting a role change with an outdated `If-Match` `policyVersion` returns `409`, preserves user input, and prompts a reload without silently overwriting newer access rules.
10. **Grayscale, forced-colors & keyboard QA:** In a grayscale screenshot and in OS forced-colors mode, all 6 effective statuses, 4 ownership types, and 5 scope types remain unambiguously distinguishable. Full keyboard traversal (`/` → arrows → `Enter` → `Esc`) moves focus into the Explain Drawer and restores focus to the exact `Why?` button on close; `aria-live` announces filter count changes.
11. **Diagnostic summary safety:** Copied diagnostic text matches the template in Section 5.6, contains exact `policyVersion`, winning rule ID, overridden layers, and deep-link URL, and excludes sensitive secrets/PHI.

---

## 12. Engineering Rollout Sequence (Suggested Milestones)
1. **M1 — Backend evaluation & preview API:** Implement `access-summary`, `effective-permissions`, `explain`, `access-preview`, alias dictionary, `policyVersion` ETag, and viewer-role redaction.
2. **M2 — Core read-only diagnostic UI:** Header, sticky Scope Switcher, 5-layer strip, Effective Permissions table, Explain Drawer, grayscale/a11y encoding, and `Copy diagnostic summary`.
3. **M3 — Multi-site Matrix & Stale/Error Resilience:** `Compare clinics` tab (`Differs only` filter), fail-closed L5 handling, SCIM stale banner, and responsive mobile cards.
4. **M4 — Safe Mutations & Ticket Prevention:** Pre-save impact preview modal for L1/L3/L4, SCIM IT-request sheet, compliance exception request flow, and analytics instrumentation.
