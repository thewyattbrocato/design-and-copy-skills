**Scope assumption:** Based on ACH payments, lien waivers, service accounts, custom roles, and Microsoft Entra ID SCIM sync, Cinderpost operates at the **Regulated Enterprise B2B** tier rather than a lightweight team app. All numeric thresholds below are starting-point defaults, not rigid rules.

*Note on enforcement:* Every disabled control, lock, warning, and read-only view below is strictly UX guidance. Engineering must independently enforce sole-owner protection, non-escalation, SCIM field ownership, permission checks, and audit-log immutability server-side on every API request.

---

### Ranked Findings (Worst-First)

#### 1. Critical — Silent removal or deletion of the sole remaining Owner
- **Risk:** One click can permanently strand a roofing contractor's Cinderpost workspace with zero active Owners—halting billing, ACH administration, role recovery, and Entra ID management until vendor support intervenes. The same lockout happens if an admin self-demotes or an Entra sync drops the last Owner.
- **Concrete UX fixes:**
  - **Block, never silently succeed:** Intercept demotion, suspension, removal, or account deletion of the last active Owner. Explain clearly that at least one active Owner is required, with no button that bypasses the rule.
  - **Guided recovery path:** Link directly inside the blocked dialog to `Transfer ownership` or `Promote another member to Owner`.
  - **Count only active human (or designated break-glass) Owners:** Never count pending invites or suspended accounts toward the minimum.
  - **Self-demotion & SCIM guards:** If an Owner removes their own access (even when another Owner exists), show a distinct warning that they will immediately lose admin-console access and cannot undo it. If an incoming Entra ID SCIM update would remove or demote the last Owner, quarantine that specific change, keep the existing Owner active, raise a persistent high-priority alert banner, and log the blocked attempt.
  - **Preventive nudge:** When an organization has exactly one active Owner, show a calm, dismissible advisory recommending a second Owner or break-glass account.

#### 2. Critical — `'New Custom Role'` clones the full Owner role (68/68 checked)
- **Risk:** Violates deny-by-default. An admin creating a narrow role (e.g., *Lien Clerk* or *Field Estimator*) can easily leave dangerous capabilities checked—like `pay:ach:snd`, `usr:adm:set`, `doc:lien:exp`, or `job:bid:del`—silently creating accidental super-admins exposed to unauthorized ACH disbursements, admin takeover, or permanent bid/lien deletion.
- **Concrete UX fixes:**
  - **Blank by default:** Start every new custom role with **0 of 68 permissions selected**. Keep built-in system roles (such as Owner) immutable and read-only.
  - **Optional narrow starter presets:** Offer an explicit `Start from a template` picker containing only least-privilege presets (for example, *Read-only Auditor* or *Basic Estimator*), displaying a plain-language summary of pre-selected capabilities before saving. Never default to cloning Owner or Admin.
  - **Dependencies & non-escalation:** When an admin enables a dependent action (e.g., editing bids), auto-enable strictly narrower view prerequisites with an inline note (`Auto-enabled — required by Edit bids`); when removing a prerequisite with active dependents, warn inline and list affected permissions before confirming. Block actors from granting permissions they do not personally hold or expanding their own assigned role—mark ungrantable items `Unavailable — requires higher role` with accessible explanation text.

#### 3. Critical — Auto-saving checkbox toggles immediately on live roles
- **Risk:** A single misclick immediately pushes a partial, unreviewed permission edit live across **26 staff and 5 service accounts**. Removing one permission can cut off mid-day estimating/billing workflows and break production ERP or document integrations with zero warning; adding a high-risk permission grants live access immediately with only a fleeting `'Saved'` toast and no undo.
- **Concrete UX fixes:**
  - **Explicit Save with draft state:** Stage all checkbox edits locally until the admin clicks a specific action button (e.g., `Apply changes` or `Update role`), paired with `Discard draft` and an unsaved-edit counter. Reserve instant auto-save strictly for low-stakes personal preferences.
  - **Pre-save blast-radius preview:** Before committing changes to any assigned role, display:
    1. **Exact permission diff** grouped into plain-language additions and removals (flagging high-impact items and prerequisite removals).
    2. **Separate affected principal counts**—never hide automation: `26 active staff`, `5 service accounts`, and `[N] pending invites`, with an expandable list to inspect who is affected.
    3. **Timing & reversibility note** (e.g., whether changes apply immediately or on next token refresh, and that they can be reverted by editing the role again).
  - **Scale confirmation friction to risk:** Use a compact inline confirm for low-impact/unused roles; an inline review banner or diff dialog for standard edits on live roles; a full blast-radius modal with an optional reason field (plus type-to-confirm the role name for destructive or Owner-level changes); and step-up re-authentication or dual-admin approval for ownership transfers, separation-of-duties overrides, or disabling SCIM enforcement.

#### 4. High — Editable Microsoft Entra ID SCIM role dropdowns overwritten in 20 minutes
- **Risk:** Creates a silent revocation failure and operational churn. If an admin spots suspicious activity and downgrades a user locally, Cinderpost makes it appear revoked—only for Entra ID to silently restore the higher role ~20 minutes later. Routine promotions likewise vanish mid-task, destroying admin trust.
- **Concrete UX fixes:**
  - **Lock synced roles read-only:** Replace editable dropdowns on Entra-managed assignments with locked read-only values displaying a lock icon plus visible text naming the provider and mapped group (e.g., `Synced from Microsoft Entra ID group "roofing-estimators" — update membership in Microsoft Entra ID to change this role`). Never rely on hover-only tooltips or native `disabled` alone: use `aria-disabled="true"` where focusability is needed, linked via `aria-describedby` to the explanation.
  - **Explicit source-of-truth boundary:** Add a group-to-role mapping view separating **directory-managed** assignments from **local-only** records (external guests or approved temporary overrides labeled `Local override — not managed by Microsoft Entra ID`).
  - **Protocol-accurate health strip:** Show connection status, last received sync timestamp (with timezone), token/endpoint health, and recent sync errors. Because **standard SCIM 2.0 is push-based**, do **not** add a misleading manual `Sync now` pull button; instead link/instruct admins to trigger a re-push or inspect provisioning logs in Microsoft Entra ID.
  - **Drift & outage handling:** Flag deleted, renamed, or unmapped groups with the affected member count and explicit resolution choices (remap, convert to local with confirmation, or remove). During sync failures, retain the last-known-good state labeled `Stale — last synced [timestamp]` instead of wiping access.

#### 5. High — Mutable Activity log with `'Purge history'`, bare timestamps, and no diffs
- **Risk:** The red `'Purge history'` button lets a compromised admin or malicious insider permanently erase forensic proof of who granted `pay:ach:snd`, created an Owner-cloned role, or altered access before a payment/lien dispute. Even unpurged, `'Marco changed sales role'` with `'4:08 PM'` (no date, timezone, actor source, or before/after diff) cannot reconstruct an incident across regions or shifts.
- **Concrete UX fixes:**
  - **Make logs strictly append-only:** Delete the `'Purge history'` button entirely. Add a header badge with icon + text: `Append-only log — records cannot be edited or deleted` (in written specs, note `[configured retention window]`; in live UI, show neutral policy copy such as `Retained per workspace policy`).
  - **Require full forensic fields:**
    - **Timestamp:** Unambiguous full date with explicit timezone in tabular numerals (e.g., `2026-12-27 22:08:14 UTC`, optionally showing `16:08 CST` as secondary text). Never show bare clock times like `4:08 PM`.
    - **Typed actor & source:** Distinguish `Admin UI`, `SCIM` (`SCIM Sync — Microsoft Entra ID`), `API` (masked service account/token), and `System` (e.g., expired temporary access). If support impersonation is added later, record **both** actors (`Support Agent acting as [Admin]`).
    - **Action & target:** Plain-language event summary (e.g., `Updated role permissions`, `Blocked last-owner removal`) with affected role/member and workspace context.
  - **Split-view table + detail inspector:** Keep a filterable, newest-first table (filters for actor, event type, source, target/role, and date range, with active-filter chips and `Reset filters`) plus `Export CSV` / `Export JSON` honoring active filters. Clicking a row opens a side inspector containing metadata (sync/request ID, affected staff/service-account count, optional reason/ticket reference), a **before/after diff in plain-language verbs** marked with **icon + text label** (`+ Added`, `- Removed`, `Before → After`—never red/green color alone), and an expandable raw JSON payload disclosure. Distinguish `"No events recorded yet"` from `"No events match your current filters"`.

#### 6. High (Error Multiplier) — Flat 68-checkbox grid of raw internal tokens
- **Risk:** Directly amplifies findings #2 and #3. Commercial roofing admins cannot reliably parse `job:bid:del`, `doc:lien:exp`, `usr:adm:set`, and `pay:ach:snd` across 340 undifferentiated checkboxes (68 × 5). Cognitive overload guarantees misread grants, missed high-impact toggles, and poor audit review.
- **Concrete UX fixes:**
  - **Lead with role summary cards:** On first load, render one card per role showing role name, source badge (`System`, `Custom`, or `Entra-synced`), member count split by humans and service accounts, a one-line plain-language summary, and `View` (immutable system roles) or `Edit` (editable custom roles). Switch to a compact table only once orgs grow past ~10 roles.
  - **Reveal permissions on demand in a drawer/detail view:** Group the 68 permissions by domain resource (e.g., `Jobs & Bids`, `Documents & Lien Waivers`, `Payments & ACH`, `Users & Admin`) and order actions lowest-to-highest risk (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`). Add search and quick filters (`Granted only`, `Changed`, `High impact`) since the set exceeds ~15 permissions.
  - **Plain-language verbs first, tokens secondary:** Label checkboxes with clear action phrases and `High impact` / `Sensitive` badges (icon + text):
    - `job:bid:del` → `Delete bids` *(High impact)*
    - `doc:lien:exp` → `Export lien waivers` *(Sensitive)*
    - `usr:adm:set` → `Manage admin settings` *(High impact)*
    - `pay:ach:snd` → `Send ACH payments` *(High impact)*
    Tuck raw tokens into muted secondary text or an optional `Show technical keys` toggle for API developers.

---

### What Should Stay Unchanged
- **Baseline footprint of 5 roles:** Starting with 5 roles is proportionate for multi-tenant B2B commercial roofing delegation—keep it rather than bloating the catalog with dozens of presets.
- **Microsoft Entra ID SCIM support & service-account tracking:** Treating external directory sync and the 5 service accounts as first-class concepts fits enterprise needs; the issue is the missing read-only boundary and blast-radius surfacing.
- **Dedicated Activity tab & granular backend scope keys:** Keep the separate Activity tab and keep the `resource:entity:action` keys in the API/audit payload—just stop making raw tokens the primary human label.

### Pre-Ship Edge Checks Not Mentioned in the v1 Spec
- **Role deletion / retirement:** Block deleting any role held by active staff, service accounts, or pending invites until a **lower-or-equal-privilege** replacement role is chosen (clarify whether pending invites move or cancel); archive retired roles so old audit logs keep valid references.
- **Effective-permission explainer ("Check why"):** Add a per-user lookup displaying all four states with **icon + text** (`Allowed (Direct)`, `Allowed (Inherited)`, `Not granted`, `Denied (Policy)`) and stating explicitly that *explicit deny overrides any allow*.
- **Separation of duties (SoD):** For commercial roofing payouts and liens, detect and block conflicting combinations before saving (e.g., preventing one user from both creating and sending/approving ACH payments).
- **Persistent multi-tenant chrome:** If one login can access multiple roofing entities or subsidiaries, keep both the active organization name and the user's current role badge visible in the persistent top header—and redirect cleanly if switching tenants removes access to the current admin route.
- **Hide vs. disable discipline:** Hide irrelevant admin/destructive controls from non-admins; disable expected workflow actions with `aria-disabled="true"` plus a reason outside any sibling `Request access` button inside `aria-describedby`. Separate missing permission, workflow lock, and plan gate wording, and never leak private admin details in denial copy.
