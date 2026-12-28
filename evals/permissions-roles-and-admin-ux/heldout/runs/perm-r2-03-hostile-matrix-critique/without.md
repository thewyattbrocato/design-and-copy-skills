**Verdict: Do not ship v1 as specified.** The first three issues are **P0 release blockers** capable of locking out an entire tenant, creating systemic privilege escalation, or breaking live customer workflows on a single click. The remaining three are **P1 failures** — with one immediate P0 sub-fix (removing the **Purge history** button before any customer sees it).

---

### Risk Ranking Summary (Worst First)

| Rank | Issue | Severity | Primary Failure Mode | Core Fix | Ship Gate |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Silent sole-Owner removal/deletion | **Critical (P0)** | Permanent org lockout; loss of recovery & incident-response plane | Atomic DB guard + disabled control w/ guided ownership transfer | Block v1 |
| **2** | *New Custom Role* clones full Owner (68/68) | **Critical (P0)** | Systemic least-privilege failure; residual `pay:ach:snd` / `usr:adm:set` grants | Default to 0 permissions + safe job templates + opt-in clone (never Owner) | Block v1 |
| **3** | Instant auto-save on live roles (26 staff + 5 service accounts) | **Critical (P0)** | Unreviewed live outage, broken integrations, instant privilege spike | Draft → Review & Diff → Apply w/ blast-radius summary & rollback | Block v1 |
| **4** | Bare Activity log + red **Purge history** button | **High (P1)** *(Purge = P0)* | Fraud cover-up, zero IR forensics, broken lien/bid dispute evidence | Delete **Purge history**; immutable events w/ UTC + local TZ, actor, diff | Cut Purge pre-v1; log pre-GA |
| **5** | SCIM-synced users remain editable; overwritten in 20 min | **High (P1)** | Phantom access revocation (security regression) & split-brain state | Read-only locked role w/ Entra source badge, mapping info, & kill switch | Before enterprise/SSO GA |
| **6** | Flat grid of 68 raw internal tokens (no search/grouping) | **High (P1)** | 340 ambiguous cells; force-multiplies #2 and #3 into misconfig | Plain-English labels, grouped sections, search, risk badges, role-first view | Before GA |

> **Why these chain badly:** An admin creating a custom role starts with all 68 permissions checked (#2), tries to uncheck the ones they don't understand (`doc:lien:exp`, `usr:adm:set`) across an unsearchable wall of tokens (#6), silently breaks 5 service accounts or leaves ACH enabled on the very click (#3), and can't diagnose or undo it because the Activity log has no dates, timezones, or diffs (#4).

---

### Detailed Critique & Concrete UX Fixes

#### 1. Silent sole-Owner removal or deletion — **Critical (P0)**
* **Why it's #1:** Unlike a bad permission toggle (fixable if an admin can still log in), deleting or demoting the last Owner destroys the **recovery plane itself**. No one left in the customer org can rotate credentials, disable a compromised account, revoke `pay:ach:snd`, manage billing, or fix any of the other issues below. Recovery becomes a Sev-1 vendor support escalation with identity verification and operational downtime.
* **Concrete UX & System Fixes:**
  * **Enforce atomically server-side, not just in UI:** Run `active_human_owners >= 1` inside the same database transaction across UI edits, API calls, bulk actions, and SCIM syncs so two Owners demoting each other concurrently can't race down to zero.
  * **Count only usable Owners:** Exclude pending/unverified invites, suspended users, and API/service accounts from the Owner count.
  * **Keep the control visible but disabled with an explanation:** Instead of letting the click fail silently (or hiding the button mysteriously), disable *Remove Owner* / *Delete user* on the sole Owner with inline helper text: *"Dana Rivera is the only active Owner. Assign another active Owner before removing or deleting this account."*
  * **Provide a guided handoff:** Pair the disabled state with a **`Transfer ownership…`** action that promotes a chosen active user first (with step-up MFA for the current Owner) before demoting/deleting the departing one.
  * **Guard self-demotion & add bus-factor visibility:** Even when ≥ 2 Owners exist, require step-up auth + typed confirmation when removing *your own* Owner access, naming the remaining Owner(s). Show a non-blocking amber banner whenever `active_owners === 1` (*"Single point of failure: add a backup Owner"*).
  * **Handle SCIM / termination edge case carefully:** If Microsoft Entra ID deprovisions the sole Owner, **immediately suspend their active sessions/login** (don't leave a terminated person signed in) while **preserving the Owner seat record** and sending an alert to the org's pre-configured emergency/security contact to complete recovery transfer.

---

#### 2. *New Custom Role* clones full Owner (all 68 permissions checked) — **Critical (P0)**
* **Why it's #2:** Violates secure-by-default. Every admin building a routine role ("Read-Only Estimator," "Subcontractor Coordinator," "Outside CPA") starts from super-admin and must manually opt out of 68 opaque flags. Missing one checkbox leaves toxic residual access in a commercial roofing platform — deleting six-figure bids (`job:bid:del`), exporting lien waivers (`doc:lien:exp`), pushing ACH payouts (`pay:ach:snd`), or escalating themselves (`usr:adm:set`).
* **Concrete UX Fixes:**
  * **Default to zero permissions (`0 / 68` checked).** Never clone the Owner role automatically.
  * **Offer three explicit starting paths** in the *New Custom Role* modal:
    1. **Start blank** *(default — 0 permissions selected)*
    2. **Start from a job-function template** (e.g., *Viewer*, *Field Estimator*, *Project Manager*, *AP / Finance*) — pre-curated minimal sets with `usr:adm:set` and `pay:ach:snd` excluded by default from non-admin templates.
    3. **Duplicate an existing role…** *(opt-in)* — disallow cloning the built-in `Owner` role (or strip all `Critical` permissions on clone with a banner listing what was withheld so the admin must explicitly re-enable each one).
  * **Add a live risk-tier counter** while editing: e.g., sticky sidebar/header showing `12 of 68 enabled · 0 Critical · 1 Destructive · 11 Standard` so an accidental high-risk permission jumps out immediately.
  * **Require name + description and save as Draft (`0 assigned`)** before allowing users or service accounts to be assigned.
  * **Lock the built-in `Owner` role** as immutable (`System` badge) so it can't drift through stray clicks.

---

#### 3. Instant auto-save on live roles with only a `'Saved'` toast — **Critical (P0)**
* **Why it's #3:** Immediate auto-save works for personal preferences (theme, column width), not shared authorization policies. A single misclick hits **26 live staff and 5 service accounts** instantly with no review step, no diff, no undo, and no indication of what broke:
  * **Operational:** Unchecking one permission can silently halt 5 automated integrations (e.g., ERP/accounting sync, webhook pipelines, lien-waiver jobs) and block 26 staff mid-bid.
  * **Security:** Checking `pay:ach:snd` or `usr:adm:set` exposes live payment/admin powers immediately — even toggling it back 15 seconds later leaves an active exposure window.
* **Concrete UX Fixes:**
  * **Switch to Draft → Review & Diff → Apply:** Edits stay local in draft mode until explicitly published. Show a persistent sticky footer bar: `3 unsaved changes on "Sales" (not yet live)` with **`Discard`** and **`Review & Apply…`**.
  * **Show a pre-commit Blast-Radius & Diff modal** when clicking **`Review & Apply…`**:
    * Itemized **added (`+`) / removed (`−`)** permissions with human labels and risk badges.
    * **Exact affected principals**, separated by type: `"26 active staff · 0 pending invites · 5 service accounts"` — with an expandable list showing each named service account and its **last-used timestamp** (e.g., *"Accounting Sync used `job:bid:read` 4 min ago"*).
    * **Step-up auth (MFA) / typed confirmation** whenever adding a `Critical` permission or modifying a role held by service accounts (and optional two-person approval for `pay:ach:snd` / `usr:adm:set`).
  * **Detect concurrent edits:** Include a role version token so Admin A can't silently overwrite Admin B's changes made in parallel.
  * **Replace the ephemeral toast with a persistent confirmation + rollback link:** State **propagation timing** (*"Immediate for API keys; up to ~60s for active browser sessions"*, or force session invalidation on critical revokes) and link directly to the new immutable version with **`Restore previous version`** (which creates a *new* logged change).
  * **Long-term architecture note:** Recommend separating **service-account roles / scoped API tokens** from human staff roles so changing a sales rep's permissions doesn't risk killing integrations.

---

#### 4. Bare Activity log + red `'Purge history'` button — **High (P1)** *(remove Purge at P0)*
* **Why it's #4:** In a platform that moves money (`pay:ach:snd`), stores binding bids, and handles lien waivers, the audit log is both your **incident-response lifeline** and **legal/compliance evidence** (bid disputes, lien litigation, SOC 2 audits). Right now:
  * The red **`Purge history`** button is a built-in **anti-forensics tool** — a rogue insider or compromised account can grant itself `pay:ach:snd`, send funds or delete a bid, and wipe the trail in one click.
  * `'4:08 PM'` with no date or timezone is unusable past 24 hours or across regions.
  * `'Marco changed sales role'` with no diff makes recovering from misclicks in #3 guesswork.
* **Concrete UX Fixes:**
  * **Remove the `Purge history` button completely** *(do this at P0 before v1 ships)*. Audit logs must be **append-only and immutable even to Owners** (no UI or API delete). Handle storage limits via a server-enforced retention policy (confirm exact duration with legal/compliance — e.g., searchable in-app history + long-term cold archive aligned with commercial construction dispute windows and SOC 2).
  * **Replace bare lines with structured forensic records:**
    * **Timestamp:** Local date + time **with timezone** (`Dec 27, 2026 · 4:08:12 PM CST (UTC−6)`) plus exact **ISO-8601 UTC** (`2026-12-27T22:08:12Z`) on hover, detail view, and export.
    * **Actor & Source:** Full name, email, and mechanism (`Marco Rivera <marco@acme.com> · Web UI` / `Microsoft Entra ID (SCIM)` / `API Key: …`), plus IP/session ID in the detail drawer.
    * **Target & Impact:** `Updated role "Sales" (26 users, 5 service accounts) — +1, −1 permission` with a unique Event ID.
    * **Expandable Before / After Diff:** Exact permission change showing **both** human label and internal key (`− Export lien waivers (doc:lien:exp)`, `+ Send ACH payments (pay:ach:snd)`), plus optional/required change reason note for `Critical` edits.
  * **Add search, filters, and role deep-links:** Filter by date range, actor, target role/user, source (`UI` / `API` / `SCIM`), risk tier, and permission key. Link `"View history"` directly from each role header.
  * **Audit high-signal non-edit events too:** Log audit-log exports (CSV/JSON/SIEM stream), failed sole-Owner removal attempts, failed step-up auth, and SCIM sync conflicts/overwrites.

---

#### 5. Editable role dropdowns for Entra ID SCIM-synced users — **High (P1)**
* **Why it's #5:** Beyond frustrating admins who lose edits every 20 minutes, this causes **phantom access revocation** — a severe silent security failure. An admin changes a departing or reassigned employee's role inside Cinderpost, sees success, walks away thinking privileged access is stripped, and Entra silently re-grants it 20 minutes later with zero alert.
* **Concrete UX Fixes:**
  * **Lock SCIM-owned fields to read-only (single source of truth):** Replace the editable dropdown with a locked control showing a source badge: lock icon + `Managed by Microsoft Entra ID`.
  * **Make the locked state informative and actionable:** Clicking/hovering reveals:
    * The exact **group-to-role mapping** driving the role (e.g., `Entra group "Cinderpost - Estimators" → Estimator`).
    * **Last synced** timestamp (date + timezone) and sync status (`Synced`, `Delayed`, `Error`), plus a `"Sync status / View mapping"` link.
    * Clear next step: **`Edit in Microsoft Entra ID`** (with deep link or IT-admin guidance) — never a silent dead end.
  * **Separate directory-owned vs local attributes:** Keep only Entra-managed fields locked; add a `Source: Entra ID (SCIM)` vs `Local` filter on the Users list so mixed orgs stay scannable.
  * **Add a separate emergency kill switch:** If an employee must be cut off *before* the 20-minute Entra cycle, provide an explicit **`Suspend access immediately`** action (kills sessions/logins independent of role mapping and **does not** get silently undone by the next routine SCIM poll).
  * **Guard mapped roles against drift:** Warn admins before deleting or renaming any Cinderpost role actively referenced by a SCIM mapping, and surface sync errors rather than failing silently.
  * **If product truly requires local exceptions (explicit alternative):** Do *not* reuse the synced dropdown. Build a separate, **time-boxed local override** stored outside SCIM state (e.g., `Temporary override · Expires Dec 29 · Reason: …`), exempt from overwrites, badged clearly, and logged in Activity. Otherwise, stay strictly read-only for v1.

---

#### 6. Flat grid of 68 raw internal tokens with no search, grouping, or descriptions — **High (P1)** *(Force Multiplier)*
* **Why it's #6:** On its own, raw labeling doesn't execute a destructive action — **it guarantees human error** when combined with #2 and #3. Across `68 × 5 = 340` undifferentiated checkboxes, abbreviations are actively ambiguous: does `doc:lien:exp` mean **export** or **expire**? Does `job:bid:del` mean **archive/withdraw** or **permanently purge**? Does `usr:adm:set` mean **toggle org settings** or **assign full admins**? Admins end up guessing on high-stakes financial and legal permissions.
* **Concrete UX Fixes:**
  * **Lead with plain-English Action Name + 1-line description:** Put the raw token as muted monospace **secondary metadata** (copyable and searchable for engineering/API/support reference, never the primary label).
  * **Group into collapsible domain sections** matching commercial roofing workflows — e.g., **Jobs & Bids**, **Documents & Lien Waivers**, **Payments & ACH**, **Users & Organization**, **Integrations & API**, **Audit & Reporting**. (Where a resource follows clean CRUD, use compact action rows like `View / Create / Edit / Delete / Export` while keeping bespoke actions individually described.)
  * **Add live search + filter chips:** Match plain-English names, descriptions, *and* raw tokens (`lien`, `pay:ach:snd`, `delete`). Include quick chips: **`All`**, **`Enabled only`**, **`Critical / High-risk`**, **`Unsaved changes`**, and **`Differences only`** (when comparing roles).
  * **Tag risk tiers without relying on color alone** (icon + text badge): e.g., `Critical · Financial` (*Send ACH payments*), `Critical · Security` (*Manage admin access*), `Destructive` (*Permanently delete bids*), `Legal` (*Export lien waivers*).
  * **Encode permission dependencies:** Auto-enforce or explain prerequisites (e.g., checking *Delete bids* requires *View bids*) so admins can't create broken half-states.
  * **Fix grid scale & accessibility:** Default to a **single-role detail view** (with a sticky role header showing user + service-account counts) and offer an optional **`Compare roles`** mode for 2–3 roles side-by-side instead of forcing all 5 columns (340 cells) at once. Disable blanket `"Select all"` on groups containing `Critical` permissions. Give every checkbox a descriptive `aria-label` combining role + human permission (e.g., *"Sales — Send ACH payments"*).

---

### Recommended Fix Order

1. **Before v1 ships (Hard P0 Gate):**
   * Atomic sole-Owner guard + guided ownership transfer (#1).
   * Default *New Custom Role* to 0 permissions + lock built-in `Owner` (#2).
   * Replace auto-save with **Draft → Review & Diff → Apply** including user/service-account counts + rollback (#3).
   * Delete the red **`Purge history`** button immediately (#4 partial).
2. **Before Enterprise / SSO GA (P1 Gate):**
   * Immutable forensic Activity log with date/timezone, UTC hover, actor/source, and before/after diff (#4 full).
   * Read-only lock + Entra mapping badge + emergency session kill switch for SCIM-synced users (#5).
   * Human-readable grouped permission editor with search, risk badges, raw tokens as secondary metadata, and single-role editing (#6).
3. **Fast-Follow Hardening:**
   * Separate **service-account roles / scoped API tokens** from human staff roles.
   * Two-person approval for `Critical` permissions (`pay:ach:snd`, `usr:adm:set`), SIEM streaming export for audit logs, and role-level `"View history"` links.
