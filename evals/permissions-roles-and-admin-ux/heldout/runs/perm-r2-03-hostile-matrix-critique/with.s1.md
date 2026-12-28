**Scope assumption:** Cinderpost is a multi-tenant B2B commercial roofing platform handling high-risk financial and legal actions (ACH disbursements, lien records, bids), external directory provisioning (Microsoft Entra ID via SCIM), and machine integrations (service accounts). That places it in the **regulated enterprise** tier where custom roles, SCIM boundaries, pre-save safeguards, and an immutable audit log are all warranted.

**Engineering prerequisite:** Every safeguard below is UX guidance only—Cinderpost's backend APIs must independently enforce sole-owner protection, non-escalation, SCIM ownership, role-deletion reassignment, and append-only audit writes on every request.

---

### Risk-Ranked Triage Summary

| Rank | Severity | Spec Flaw | Primary Risk |
|---|---|---|---|
| **1** | **Critical** | Silent sole-owner demotion or deletion | Irreversible org lockout; governance outage |
| **2** | **Critical** | `New Custom Role` clones full Owner (68/68 checked) | Systematic privilege escalation (ACH, admin, liens, bids) |
| **3** | **High** | Auto-save with instant effect on live roles (26 staff + 5 service accounts) | Unstaged production outage or unintended access grant |
| **4** | **High** | Editable dropdowns on Entra ID SCIM-synced users (silent 20-min overwrite) | False revocation during offboarding/incidents; access churn |
| **5** | **High** *(co-critical for financial audits)* | Red `Purge history` button + bare, diff-less Activity entries (`4:08 PM`) | Audit tampering, compliance failure, blind incident response |
| **6** | **Medium-High** | Flat 68-checkbox grid with raw tokens (`job:bid:del`, `doc:lien:exp`, etc.) | Human-error amplifier that multiplies risks #2 and #3 |

---

### 1. Sole-owner removal and deletion succeeds silently *(Critical — Launch Blocker)*

**Why #1:** It is the only flaw that causes an immediate, unrecoverable tenant lockout from inside the product. Losing the final Owner halts billing, security, integration, and role recovery—forcing manual vendor support intervention and creating a high-value social-engineering/recovery target.

**Concrete UX fixes:**
- **Block removing, demoting, suspending, or deleting the final active Owner.** Count only **active human owners** (or a designated break-glass owner account)—never pending invites or suspended users.
- **Offer a guided exit, never a dead end.** Replace silent success with a clear blocked message (*"At least one active Owner is required for this organization"*) and direct actions (`Transfer ownership` or `Promote another member to Owner`). Do not render a confirmation button that proceeds anyway.
- **Separate self-demotion guard.** If an Owner or Admin removes their own admin privilege (even when other Owners exist), show a distinct warning stating they will immediately lose access to this console and cannot restore it themselves.
- **Handle SCIM-triggered lockout.** If an incoming Microsoft Entra ID sync would remove or downgrade the final Owner, quarantine/block that specific change, keep the current Owner (or break-glass account) intact, display a persistent high-priority alert banner, and log the blocked attempt.
- **Preventive nudge & friction:** Show a calm, non-blocking advisory whenever an org has exactly **1** active Owner recommending a backup Owner. Gate full ownership transfer behind critical-tier friction (step-up re-authentication and/or dual-admin approval).

---

### 2. `New Custom Role` clones full Owner by default *(Critical — Launch Blocker)*

**Why #2:** Default-allow violates least privilege at the entry point. One missed checkbox out of 68 hands a new role ACH disbursement (`pay:ach:snd`), admin settings (`usr:adm:set`), bid deletion (`job:bid:del`), or lien exports (`doc:lien:exp`)—and paired with raw tokens (#6), missed unchecks are nearly guaranteed.

**Concrete UX fixes:**
- **Start blank (deny-by-default).** Opening `New Custom Role` selects **0 of 68** permissions so every capability is an intentional grant.
- **Offer only narrow optional templates.** If cloning speeds up setup, provide an explicit `Start from a template` picker seeded with least-privilege presets (e.g., *Read-only auditor*, *Basic estimator*, *Field coordinator*) and show a summary of pre-selected permissions before saving. Never default to or pre-select Owner/Admin.
- **Keep built-in system roles immutable.** Lock system roles (Owner, Admin, etc.) to read-only inspection so upgrades and docs remain predictable.
- **Enforce permission dependencies visibly:**
  - Checking a child/write/export/delete action auto-enables strictly narrower read/view prerequisites with an inline note (`Auto-enabled — required by Delete bids`). Never auto-escalate to broader write/admin permissions.
  - Unchecking a prerequisite while dependents remain active warns inline and lists the dependents that will also turn off (or locks the toggle until dependents are cleared).
- **Enforce non-escalation:** A delegating admin cannot create or assign a role containing permissions they do not personally hold—mark those rows `Unavailable — requires higher role` (using `aria-disabled="true"` + `aria-describedby`, not silent server rejection) and block expanding one's own assigned role without separate higher-authority approval.
- **Add role-retirement safeguards (since custom roles exist):** Deleting an assigned role must block instant deletion, display exact counts for **active staff, service accounts, and pending invites**, require picking a replacement role (never defaulting higher-privilege), clarify whether pending invites move or cancel, and soft-delete so historical audit logs keep valid references.
- **Check separation of duties (SoD) inline:** If policy forbids combining conflicting capabilities (e.g., approving bids/vendors and releasing ACH payments), flag the conflict inline *before* saving across permanent, temporary, and group-inherited grants.

---

### 3. Auto-save with instant effect on live roles *(High — Launch Blocker)*

**Why #3:** Immediate auto-save removes the review boundary on a shared production surface. A single misclick instantly hits **26 staff and 5 service accounts**—capable of breaking ERP/accounting/estimating integrations mid-day or momentarily granting sensitive payout/deletion rights—with only a fleeting `Saved` toast and no undo context.

**Concrete UX fixes:**
- **Use explicit Save with staged drafts.** Keep checkbox changes in an unsaved draft state with an unsaved-edit counter plus `Discard draft` and an action-specific primary button (e.g., `Update role` / `Apply changes`, never generic `OK`). Instant-apply is never safe for shared authorization.
- **Add a pre-save blast-radius preview** showing:
  1. **Exact permission diff** grouped by resource—plain-language names of permissions **Added** and **Removed**, flagging high-impact grants and prerequisite removals.
  2. **Separate affected principal counts:** active human members (`26 staff`), **service accounts / machine integrations (`5 service accounts`)**, and pending invitations—with an expandable list or link so admins immediately spot integrations before breaking automated workflows.
  3. **Timing & reversibility:** state plainly whether the change applies immediately (or on next token refresh) and whether it can be reversed by editing the role again.
  4. **Optional reason / ticket reference** field for auditability.
- **Scale confirmation friction to risk** (don't put scary modals on trivial edits):
  - *Low (unused custom role):* compact inline confirmation naming the role.
  - *Moderate (non-admin live role):* inline review banner or confirmation dialog with diff + blast-radius counts.
  - *High / broad (Owner/Admin grants, sensitive exports/ACH, high assignee counts):* full blast-radius modal listing high-risk changes + optional reason; reserve **type-to-confirm** (typing exact role or org name) strictly for the most destructive/broad changes.

---

### 4. Editable dropdowns on Entra ID SCIM-synced users *(High — Security Illusion & Drift)*

**Why #4:** Beyond frustrating admins when changes revert 20 minutes later, this creates a dangerous **false revocation** scenario: during an offboarding or suspected compromise, an admin downgrades a user's Cinderpost role, sees it "save," and assumes access is revoked—while Microsoft Entra ID silently restores full privileges on the next push cycle.

**Concrete UX fixes:**
- **Separate source-of-truth boundaries.** Clearly distinguish **directory-managed** assignments (`IdP-synced · Microsoft Entra ID`) from **local-only** assignments (external guests, local overrides) on member rows, role cards, and mapping tables.
- **Lock synced dropdowns read-only with visible provenance.** Render a lock icon **plus visible text** (never a hover-only padlock) naming the provider and mapped group—for example: `Synced from Microsoft Entra ID group "cinderpost-estimators". Update membership in Microsoft Entra ID to change this role.` Keep locked controls keyboard-focusable via `aria-disabled="true"` + `aria-describedby` (placing any sibling link like `View mapping` *outside* the `aria-describedby` target).
- **Add a group-to-role mapping view + sync health strip:**
  - Table columns: Entra group name/ID → mapped Cinderpost role → scope → matched member count → sync status → `Edit mapping` / `Unmap`.
  - Health strip: connection state, last successful sync timestamp **with timezone**, provisioning endpoint/token health, and link to recent sync errors.
  - **Protocol accuracy:** Standard SCIM 2.0 is **push-based** (Entra pushes to Cinderpost). Do **not** add a misleading `Sync now` pull button; direct admins to trigger re-provisioning or inspect job logs inside Microsoft Entra ID (reserve `Sync now` only for pull-based connectors).
- **Handle sync edge cases explicitly:**
  - *Deleted/renamed/unmapped group:* flag affected member count and require an explicit choice (remap, convert to local with confirmation, or remove synced role)—never silently strip access.
  - *Stale/errored sync:* keep last-known-good roles tagged `Stale — last synced [timestamp]` with a sanitized error summary (no leaked tokens/secrets).
  - *Short-term exceptions:* tag external guests and overrides explicitly (`Local override — not managed by Microsoft Entra ID`). For temporary coverage, offer **just-in-time (JIT) temporary access** (starting point: 1–24 hr bounded window, required reason, approver, visible expiry countdown with timezone, early `Revoke now`, automatic reversion + audit log) instead of fighting Entra ID.

---

### 5. Mutable `Purge history` button and forensic-blind Activity log *(High — Co-Critical for Financial/Compliance Audits)*

**Why #5:** For a platform handling ACH payments and mechanic's liens, an editable/purgeable log destroys forensic integrity and non-repudiation: a compromised admin or insider can escalate a role, execute a payout, and erase the trail. Even without purging, `'Marco changed sales role'` at `'4:08 PM'` cannot answer *what* changed, *on which date/timezone*, *how many accounts were impacted*, or *whether a human, Entra ID, or API initiated it*—leaving every incident investigation blind.

**Concrete UX fixes:**
- **Remove `Purge history` entirely** (no delete, edit, or clear controls anywhere). Add an unmistakable header banner: shield/lock icon + `Append-only log — records cannot be edited or deleted` (note retention policy factually in written specs; in UI copy, use neutral text like *Retained per workspace policy*).
- **Use full date + explicit timezone on every row:** e.g., `2026-12-27 16:08:14 UTC` using `tabular-nums` (optionally showing local time on hover/secondary line)—never bare clock times like `4:08 PM`.
- **Add typed actor & source attribution:** distinguish human admin (name + email/ID), `SCIM Sync — Microsoft Entra ID`, `API` / service account (masked name/ID), `System` (e.g., temporary access expired), and **impersonation / on-behalf-of** dual-actor format (`Support Agent acting as Marco …`) with icon + text. Show a `Source` badge (`Admin UI`, `SCIM`, `API`, `System`).
- **Move to a split-view table + detail inspector:**
  - *Toolbar:* search, filters (actor, action/event type, source, target/role, date range) with active-filter chips + `Reset filters`, and **`Export CSV` / `Export JSON`** (clearly noting when exports match current filters).
  - *Table (left/primary):* compact newest-first rows, keyboard arrow/Enter traversal, and visible selected-row highlight (border/indicator + subtle tint, not color alone).
  - *Inspector (right):* metadata (exact timestamp + TZ, actor/dual-actor, source, target + scope, affected human/service counts, request/sync ID, reason/ticket note) + **plain-language before-and-after diff** using **symbols + text labels** (`+ Added`, `- Removed`, `Before` → `After`, never red/green color alone), with raw JSON tucked behind an expandable toggle.
  - *Empty states:* separate `No events recorded yet` from `No events match your current filters` (with one-click clear filters).

---

### 6. Flat 68-checkbox grid with raw internal tokens *(Medium-High — Error Amplifier)*

**Why #6:** On its own, poor labeling doesn't bypass authorization—but across 68 raw scopes and 5 columns, admins cannot verify what they're granting or removing, directly multiplying the harm of #2 and #3. For example, **`doc:lien:exp` is genuinely ambiguous** (*export* lien waivers vs. *expire* a lien?).

**Concrete UX fixes:**
- **Lead with role summary cards, not a checkbox wall** (switch to a compact table once an org reaches ~10+ custom roles). Each card displays: role name, source badge (`System`, `Custom`, `IdP-synced · Microsoft Entra ID`), separate assigned counts (**staff** + **service accounts**), a one-line plain-language summary, and a clear action (`View` for locked system roles, `Edit` for editable custom roles).
- **Reveal permissions on demand in a slide-over drawer or detail page** so admins keep list context. Because 68 permissions far exceed ~15, include **search** and **quick filters** (`Granted only`, `Changed`, `High impact`).
- **Group by domain resource and order actions lowest → highest risk** (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete` / `Send`). Put plain-language verbs first and tuck raw tokens into muted secondary text or a `Show technical keys` toggle for API developers. *(Confirm exact token meanings with engineering before shipping—especially `doc:lien:exp`:)*

  | Resource Group | Raw Token | Suggested Plain-Language Label | Badge (Icon + Text) |
  |---|---|---|---|
  | Jobs & Bids | `job:bid:del` | Delete bids | `High impact` |
  | Documents & Liens | `doc:lien:exp` | Export lien documents *(verify: export vs. expire)* | `High impact` |
  | Payments & Billing | `pay:ach:snd` | Send ACH payments | `High impact` |
  | Users & Access | `usr:adm:set` | Manage organization admins & settings | `High impact` |

- **Add an effective-permission explainer ("Check why")** once roles, Entra groups, overrides, or explicit denies layer together. Show 4 distinct states using **icon + text + color** (never color alone): `Allowed (Direct)`, `Allowed (Inherited)`, `Not granted`, and `Denied (Policy)`—with one plain precedence sentence: *explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default.*
- **Accessibility:** keep standard keyboard-focusable checkboxes/toggles with visible focus rings, no hover-only row actions, and unambiguous accessible names combining resource row and action verb.

---

### What to Keep Unchanged

- **5-role baseline scale:** Appropriate for a B2B commercial roofing platform; just lock system roles and move the permission grid behind role cards.
- **Microsoft Entra ID SCIM integration:** The right directory foundation—only the UI write boundary, health visibility, and lockout guardrails need fixing.
- **Dedicated Activity tab:** Keep audit history inside the Access Control console where admins already expect it.

### Quick Pre-Ship Edge Checks

1. **Multi-tenant header context:** If contractors, consultants, or branch managers belong to multiple orgs, keep the active org name, switcher, and current role badge persistently visible in top chrome, and handle role switches/stale tabs cleanly without raw 403 crashes.
2. **Hide vs. disable discipline:** Hide irrelevant admin areas and destructive controls from non-admins; distinguish *missing permission*, *workflow state*, and *plan gate* in denial copy; never leak confidential resource existence or private admin info in denial text.
3. **Pending invitations:** Separate pending invites from active staff in counts and tabs, show sent date + expiry with timezone, enforce non-escalation on invites, and require fresh re-invite after expiry.
