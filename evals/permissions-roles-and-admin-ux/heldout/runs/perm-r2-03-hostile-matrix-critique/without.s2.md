Do not ship this v1 as specified. The six issues below interact to create irreversible lockouts, silent privilege escalation, live integration outages, and zero forensic recoverability—especially serious for a platform authorizing ACH disbursements (`pay:ach:snd`), commercial bids (`job:bid:del`), and lien documents (`doc:lien:exp`).

---

### Risk Ranking Summary (Worst First)

| Rank | Issue | Primary Risk | Severity / Gate |
| :--- | :--- | :--- | :--- |
| **1** | Silent removal/deletion of sole remaining Owner | Irreversible total org lockout & insider sabotage | **P0 — Ship blocker** |
| **2** | Bare Activity log + red `Purge history` button | Evidence destruction, compliance failure, incident blindness | **P0 — Ship blocker** |
| **3** | Instant auto-save on live roles (26 staff, 5 service accounts) | Immediate production outage or mass over-privilege from one misclick | **P0 — Ship blocker** |
| **4** | `New Custom Role` clones full Owner (68/68 checked) | Systemic violation of least privilege; accidental superusers | **P1 — Pre-ship fix** |
| **5** | Editable role dropdowns on Entra ID / SCIM users | Split-brain authority; revoked access silently returns in ~20 min | **P1 — Pre-ship fix** |
| **6** | Flat 68 × 5 grid (340 checkboxes) of raw internal tokens | High-probability root-cause amplifier for misclicks and misreads | **P1 — Pre-ship fix** |

---

### Ranked Critique & Concrete UX Fixes

#### 1. Silent removal or deletion of the sole remaining Owner *(P0 — Ship blocker)*
- **Why it fails:** Demoting or deleting the last Owner permanently orphans the tenant. Nobody in the company can manage `usr:adm:set`, lock down `pay:ach:snd`, repair broken service accounts, or contain an active breach—forcing manual vendor/database intervention during live bid or payroll deadlines. It enables both accidental self-lockout and deliberate sabotage.
- **Concrete UX fixes:**
  - **Hard-block in UI and API:** Disable both *Remove Owner* and *Delete / Deactivate user* whenever `active_owner_count === 1` and the target is that Owner. Do not rely on a confirm dialog. Enforce atomically on the backend (`409 Conflict`, transactional lock) so two Owners cannot simultaneously demote each other.
  - **Inline explanation + recovery action:** Keep the disabled reason visible (not hover-only): *"Organization requires at least 1 active Owner. Promote another verified member before removing or deleting [Name]."* Pair it with a direct **`Assign another Owner`** button opening a filtered picker of active, MFA-enrolled admins.
  - **Guided transfer & step-up auth:** Provide an atomic **Transfer Ownership** flow (promote replacement → confirm active/MFA → demote/delete outgoing Owner). Require re-authentication (SSO step-up / MFA) whenever removing an Owner or deleting your own account. Show a soft warning when dropping from 2 Owners to 1 (*"Recommended minimum: 2 Owners to avoid lockout"*).
  - **SCIM deprovisioning edge case:** Do *not* keep a terminated employee logged in just to preserve `active_owner_count >= 1`. Instead, revoke their interactive sessions immediately, hold the org in an explicit **`Owner recovery required`** state, alert org billing/security contacts and the Entra sync banner, and gate restoration behind verified break-glass transfer.

#### 2. Bare Activity log + red `Purge history` button *(P0 — Ship blocker)*
- **Why it fails:** Two compounding security failures:
  1. **`Purge history`** enables a compromised admin or malicious insider to erase the audit trail immediately after executing `pay:ach:snd`, exporting `doc:lien:exp`, or deleting `job:bid:del`—breaking SOC 2 expectations, cyber-insurance claims, surety/bonding audits, and lien-litigation evidence.
  2. **`Marco changed sales role` · `4:08 PM`** provides zero forensic value: no date, no timezone, ambiguous first name (human vs. service account? which Marco?), no origin (UI vs. API vs. Entra SCIM), no before/after permission diff, and no affected headcount. Admins cannot diagnose outages, verify revocation, or know what to roll back.
- **Concrete UX fixes:**
  - **Delete `Purge history` entirely.** Make RBAC/security audit logs strictly append-only in the console (even for Owners). Replace it with **`Export CSV / JSON`** and a read-only retention indicator (e.g., `Append-only · Retained 365 days`).
  - **Structured event rows:**
    - **Actor:** Full name, email, and type badge (`Human`, `Service account`, or `Entra SCIM`), linking to the profile.
    - **Action & target:** Linked role/user name with immutable ID (and snapshot the historical name if later renamed or deleted, e.g., `Sales Estimator (deleted)`).
    - **Timestamp:** Full date, seconds, and explicit timezone (`Dec 27, 2026 · 4:08:12 PM CST (UTC-6)`), with UTC shown in the detail drawer.
    - **Inline summary & origin:** e.g., `+1 high-risk · −2 standard · 26 staff, 5 service accts · Console UI`.
  - **Before/after diff drawer:** Clicking any row opens a side panel showing **Added (`+`)** and **Removed (`−`)** permissions (human label + monospace token), change reason (captured at publish), IP/session metadata, raw JSON toggle, and a **`Revert this change`** button that loads the inverse diff into *draft mode* (never auto-saving).
  - **Filters & risk tags:** Filter by date range, actor, origin (`Manual` vs. `SCIM`), role, specific token, and risk tier (`Critical / Financial`).

#### 3. Instant auto-save on live roles held by 26 staff and 5 service accounts *(P0 — Ship blocker)*
- **Why it fails:** With no draft state, confirmation, or undo, one accidental click on the wrong checkbox in a 340-cell grid immediately executes in production—sending 26 staff `pay:ach:snd` / `usr:adm:set` or breaking 5 live ERP, estimating, or lien-filing service accounts mid-cycle. Multi-checkbox edits also push broken intermediate states live between clicks. The short `'Saved'` toast obscures both what changed and who was affected.
- **Concrete UX fixes:**
  - **Switch to Draft → Review → Publish:** Mutate a local draft only; remove auto-save from role permissions. Add an `Unsaved` chip to touched rows/columns and a leave-page guard (*"3 unsaved changes—keep editing or discard?"*).
  - **Sticky bottom change bar:** Show as soon as ≥ 1 toggle differs from live: `3 unsaved changes in Sales Estimator` with **`Discard`** and **`Review & publish`**.
  - **Blast-radius confirmation modal:** Before committing an atomic backend revision, display:
    - Exact **Added (`+`)** and **Removed (`−`)** permission diff with plain-language names, tokens, and risk badges.
    - **Affected principals split by type:** e.g., `26 active staff` and **`5 service accounts`**—expandable so admins see *which* integrations (e.g., `Sage ERP Sync`, `Lien Waiver Webhook`) are impacted.
    - **Usage-aware warning (when telemetry exists):** Flag removals of recently used permissions (e.g., *"Used 142× in the last 30 days by Sage ERP Sync"*).
    - **Proportional friction:** Low-risk edits on unassigned roles publish in one click. Adding critical permissions (`pay:ach:snd`, `usr:adm:set`, `doc:lien:exp`) or removing permissions used by service accounts requires a **change reason** (saved to the Activity log) plus type-to-confirm (role name) and/or MFA step-up for financial/admin privileges.
  - **Actionable post-publish toast:** Replace `'Saved'` with: *"Published to Sales Estimator (26 staff, 5 service accounts). Sessions update within 60 s. [View diff] · [Revert]"*.

#### 4. `New Custom Role` clones the full Owner role (all 68 permissions) *(P1 — Pre-ship fix)*
- **Why it fails:** Every custom role starts as a full superuser. An admin building a narrow role (e.g., *Junior Estimator* or *Subcontractor Coordinator*) must manually hunt down and uncheck ~60 cryptic tokens. Missing even one (`pay:ach:snd`, `doc:lien:exp`, `usr:adm:set`, `job:bid:del`) silently creates an over-privileged role that violates least privilege—and turns into a live breach the moment it is assigned.
- **Concrete UX fixes:**
  - **Default to 0 of 68 checked (blank slate):** Pre-select **`Start blank (0 permissions)`** when creating a custom role.
  - **Offer safe, scoped starting points:** In the creation modal, optionally let admins pick curated commercial-roofing templates (*Read-only Viewer*, *Field Superintendent*, *Estimator / Sales*, *AP Drafts Only*—explicitly excluding `usr:adm:set` and irreversible execution permissions like `pay:ach:snd`) or duplicate an existing *non-Owner* role.
  - **Gate Owner cloning:** Omit `Owner` from the default clone list, or isolate it behind an explicit warning (*"Grants full admin and ACH access—68/68 permissions"*) with confirmation and step-up auth.
  - **Create as unassigned Draft + live counter:** Show a persistent selection meter (`4 permissions selected · 1 high-risk`) and warn on toxic **separation-of-duties combinations** (e.g., combining invoice approval/creation with `pay:ach:snd` in a non-Owner role).

#### 5. Editable role dropdowns on Entra ID / SCIM-synced users *(P1 — Pre-ship fix)*
- **Why it fails:** Creates a split-brain source of truth with serious security risk: an admin downgrading a suspicious or departing user believes access was revoked, and **20 minutes later Entra ID silently restores it**. Conversely, temporary legitimate grants vanish mid-workflow, incentivizing admins to create local shadow accounts or leave everyone over-privileged.
- **Concrete UX fixes:**
  - **Lock SCIM-managed attributes in UI and API:** Render the role control as read-only with a lock icon and **`Managed by Microsoft Entra ID`** badge. Return `409 Conflict` (`IDP_MANAGED_ATTRIBUTE`) on direct API writes so scripts cannot create silent drift either.
  - **Actionable provenance inline:** Directly beside the locked field, display: *"Synced from Entra group `Cinderpost-Estimators` · Last sync 12 min ago. Edit group membership in Entra ID to change this role."* Add a **`Copy group name`** button, a link to the **SCIM group-mapping view**, and stale/failed sync health banners (> 1 hr without sync, unmapped groups).
  - **Separate local additive roles from IdP roles (if supported):** Clearly partition *IdP-managed roles (Read-only)* from *Local additive roles (Editable)* and explicitly note that local edits cannot revoke Entra-granted permissions.
  - **Provide a real emergency kill switch:** Give admins a **`Suspend access in Cinderpost`** button separate from role editing. It immediately kills sessions, persists *through* SCIM syncs, shows an amber **`Suspended locally · Overrides Entra sync`** status, and logs actor + reason—handling incident response safely without pretending to change Entra.

#### 6. Flat 68 × 5 grid of raw internal tokens with no search, grouping, or descriptions *(P1 — Pre-ship fix)*
- **Why it fails:** Business admins cannot reliably decode raw identifiers—for instance, does `doc:lien:exp` mean *export* lien waivers or *expire* liens? Does `pay:ach:snd` draft a payment or immediately send bank funds? Does `usr:adm:set` change profile fields or grant full org takeover? Scanning 340 identical unlabeled checkboxes guarantees cross-row/cross-column misclicks and blind sign-offs.
- **Concrete UX fixes:**
  - **Plain-language title + consequence description + muted token:** Keep raw tokens secondary in monospace for engineers and support lookup:
    - **Delete bids** (`job:bid:del`) — *Permanently deletes draft and submitted bids, pricing breakdowns, and bid history.*
    - **Export lien documents** (`doc:lien:exp`) — *Downloads preliminary notices, waivers, and filings containing tax IDs and contract amounts.*
    - **Manage admin & security settings** (`usr:adm:set`) — *Modifies SSO/SCIM, security policies, and admin privileges.*
    - **Initiate ACH payments** (`pay:ach:snd`) — *Submits irreversible bank transfers to subcontractors and suppliers.*
  - **Domain grouping (collapsible sections):** Group the 68 permissions into commercial-roofing domains with enabled counts (e.g., `4 / 12 enabled`): *Jobs & Bids*, *Documents & Liens*, *Payments & Billing*, *Users, Roles & Security*, *Field Ops*, *Integrations & API*, *Reports & Exports*.
  - **Search, filter chips, and single-role default:** Search across labels, descriptions, categories, *and* raw tokens. Add filter chips: `All (68)` · `Enabled` · `High risk` · `Changed in draft` · `Differences across roles`. Default to viewing **one role at a time** as a readable list; keep the multi-role matrix as an optional **Compare view** (pinned left label column, sticky role headers, hover crosshairs).
  - **Risk badges & rich column headers:** Tag high-impact rows (`Financial · High risk`, `Privilege · Critical`, `Sensitive export`, `Destructive`). Show role headers as `Name` + `System/Custom badge` + `26 staff · 5 service accts` (clickable to list members) + `X / 68`.
  - **Accessibility:** Bind explicit `aria-label` values combining permission and role (*"Initiate ACH payments for Sales Estimator"*), never unlabeled grid checkboxes.

---

### How These Flaws Compound in Practice

- **Silent ACH fraud / sabotage:** Admin creates a custom role starting from Owner (#4), misses `pay:ach:snd` or `job:bid:del` in raw-token noise (#6), publishes accidentally via auto-save (#3), and the attacker covers their tracks with `Purge history` (#2).
- **Failed incident containment:** Admin spots a compromised Entra-synced user, lowers their role locally (#5), gets no warning that Entra restores it 20 minutes later, and the Activity tab logs only `'Marco changed sales role'` with no diff or sync-source attribution (#2).
- **Accidental billing/ERP outage:** Admin misreads `doc:lien:exp` as "expire" and toggles the neighboring column in a 340-checkbox grid (#6), auto-save immediately cuts off 5 service accounts (#3), and the Activity log cannot show which box flipped to revert it (#2).

---

### Recommended Release Gate

- **Must fix before v1 ships (Blockers):**
  1. Hard-block sole-Owner removal/deletion in UI + transactional backend check (plus Entra deprovisioning recovery alert).
  2. Remove `Purge history`; add immutable rows with full actor, date/TZ, origin, and before/after diff drawer.
  3. Replace auto-save with Draft → Review & Publish modal showing diff and split `staff` vs. `service account` impact.
  4. Default `New Custom Role` to 0 permissions (blank slate); keep Owner out of default cloning.
  5. Lock Entra/SCIM-synced role dropdowns in UI + API with group provenance and a separate `Suspend access` action.
  6. Add plain-English labels/descriptions, risk tags, domain grouping, search, and proper headers/labels across all 68 permissions.
- **Good v1.1 follow-ups (Non-blocking):**
  - Separate **Service Account / API roles** from human staff roles so integrations are never bundled onto employee roles.
  - Add 30-day permission usage telemetry inside the Publish modal to highlight breaking removals before committing.
  - Add automated separation-of-duties policy checks (e.g., dual-control approval required for `pay:ach:snd`).
