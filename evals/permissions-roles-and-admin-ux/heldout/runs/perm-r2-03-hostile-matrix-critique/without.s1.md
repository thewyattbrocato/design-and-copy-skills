### Ranked Critique (Worst-First by Operational & Security Risk)

> **Summary judgment:** Do **not** ship v1 as specified. Items **1–4** are release blockers (irreversible lockout, fail-open privilege escalation, live outage/integration risk, and destructible audit evidence). Items **5–6** create silent access drift and amplify mistakes across the entire console.

| Rank | Issue | Severity | Primary Failure Mode |
| --- | --- | --- | --- |
| **1** | Silent sole-Owner demotion / deletion | **P0 — Critical** | Irreversible tenant lockout; forced out-of-band vendor recovery |
| **2** | `New Custom Role` clones full Owner (all 68 checked) | **P0 — Critical** | Fail-open privilege escalation (`pay:ach:snd`, `usr:adm:set`, `doc:lien:exp`) |
| **3** | Instant auto-save on live roles (26 staff + 5 service accounts) | **P0/P1 — Critical–High** | Immediate staff/ERP outages, non-atomic states, accidental live exposure |
| **4** | Non-forensic Activity tab + red `Purge history` button | **P1 — High** | Irreversible evidence destruction; SOC 2 / bonding / fraud-investigation failure |
| **5** | Editable role dropdowns on Entra ID (SCIM) users | **P1 — High** | False revocation & silent privilege restoration every 20 minutes |
| **6** | Unsearchable flat grid of 68 raw tokens (`job:bid:del`, etc.) | **P1/P2 — Force Multiplier** | Admins guess permissions blindly, compounding #2 and #3 |

---

### 1. Sole-Owner Demotion or Deletion Succeeds Silently — *P0 (Critical)*
**Why it's worst:** Every other failure is recoverable inside the product by an Owner. Deleting or demoting the last Owner permanently locks the entire organization out of Cinderpost—no one can revoke compromised ACH credentials, manage SCIM, or reassign roles without emergency support intervention (which itself creates a social-engineering target).

**Concrete UX & enforcement fixes:**
- **Hard server-side invariant + disabled UI controls:** Enforce `activeHumanOwnerCount >= 1` at the API layer (not just the UI). Also cover **deactivation, suspension, and SCIM deprovisioning**—never count a **service account** or pending invite toward the minimum Owner count.
- **Explicit block state:** Disable the role-demotion option and Delete action on the sole remaining Owner row with inline helper text (*"Cinderpost requires at least one active human Owner"*) and a direct CTA: **"Promote another user to Owner first"**.
- **Guided "Transfer & Remove" flow:** If an admin needs to offboard the last Owner, route them through an atomic wizard: select a replacement (must be an active human user, ideally MFA-enrolled) → re-authenticate (SSO/password + MFA) → transfer ownership and demote/delete in one transaction.
- **Single-Owner hygiene warning:** Show a non-blocking banner when an org has exactly 1 Owner (*"Single point of failure: add a backup Owner"*).

---

### 2. `New Custom Role` Clones Full Owner (All 68 Checkboxes Checked) — *P0 (Critical)*
**Why it's #2:** Defaulting to full Owner violates least privilege in the most dangerous direction. An admin creating a "Field Foreman" or "Junior Estimator" role under time pressure will uncheck a few obvious items and miss buried high-risk tokens—quietly shipping outbound ACH (`pay:ach:snd`), admin takeover (`usr:adm:set`), bulk lien-waiver export (`doc:lien:exp`), or bid deletion (`job:bid:del`). Combined with raw tokens and auto-save, one hasty role creation becomes a company-wide fraud or breach path.

**Concrete UX fixes:**
- **Start empty (0 of 68 checked):** Default `New Custom Role` to a blank, fail-closed permission set with a required role name and short purpose description.
- **Opt-in starter templates (excluding Owner):** Offer an explicit starting-point selector (*Blank — recommended*, *Estimator*, *Project Manager*, *Field Supervisor*, *AP / Accounting*, *Read-Only*). Do **not** offer one-click cloning of `Owner`. If you allow cloning an existing custom role, strip `Admin`, `Financial / ACH`, and `Destructive` permissions by default unless explicitly re-checked during review.
- **Pre-creation review step:** Before activating a new role, display a plain-English summary highlighting elevated capabilities as warning chips (*"Can send ACH payments"*, *"Can delete bids across all jobs"*, *"Can modify user roles"*) and require an explicit **Create role** click.

---

### 3. Immediate Auto-Save on Checkbox Toggles (Short `'Saved'` Toast) — *P0/P1 (Critical–High)*
**Why it's #3:** One stray click immediately disrupts **26 active staff** mid-bid/mid-day *and* breaks **5 service accounts** (accounting/ERP syncs, estimating pipelines, automated invoicing)—with no preview, no undo, and no confirmation. Worse, individual toggles create broken **intermediate permission states** during multi-checkbox edits, and even a brief accidental toggle *on* exposes `pay:ach:snd` or `doc:lien:exp` immediately.

**Concrete UX fixes:**
- **Replace auto-save with staged editing (Draft → Review → Publish):** Accumulate checkbox changes locally and anchor a sticky bottom bar showing pending deltas: e.g., *"3 unsaved changes · Discard · Review & apply"*. Save the batch as one **atomic versioned policy update**.
- **Surface blast radius distinctly for humans vs. machines:**
  - Show separate counts on every role header: `26 staff · 5 service accounts`.
  - In the **Review & apply** modal, expand to list impacted users and named service accounts (e.g., *QuickBooks Sync*, *Estimating API*).
  - When **removing** permissions from a role held by service accounts, display an explicit integration-breakage warning (*"5 service accounts may immediately fail with 403 errors"*).
- **Risk-tiered friction + audit reason:**
  - Adding `Financial`, `Admin`, `Bulk Export`, or `Delete` permissions requires explicit confirmation (check/acknowledge or step-up MFA re-auth for `pay:ach:snd` and `usr:adm:set`).
  - Provide an optional—or required for high-risk changes—**reason note** saved straight to the audit entry.
- **Actionable revert instead of a fleeting toast:** Keep a persistent confirmation banner after publishing with **Revert change** (which publishes a *new* compensating revision—never rewriting history).

---

### 4. Unusable Activity Log + Red `'Purge history'` Button — *P1 (High)*
**Why it's #4:** In a commercial roofing platform moving ACH funds and competitive bids, the audit log is the only forensic trail after fraud, lost bids, or bad changes. A red **`Purge history`** button allows a rogue insider or compromised Owner to destroy evidence in one click—making every other failure uninvestigable and failing basic B2B security/SOC 2 expectations. Bare lines like `Marco changed sales role · 4:08 PM` (no date, no timezone across multi-branch crews, no diff, no actor ID/source) are useless even if nobody purges them.

**Concrete UX fixes:**
- **Remove `Purge history` entirely.** Audit logs must be **append-only and immutable** inside the admin UI. Handle retention strictly via org/vendor-managed policy (e.g., 1–7 years cold archive, non-deletable by console admins). If compliance/legal deletion is ever needed, route it to a dual-controlled backend/support process with a logged tombstone.
- **Structured, forensic event entries:** Every row must include:
  - **Full timestamp + timezone:** ISO/explicit format (`Dec 27, 2026 · 16:08:14 CST` with `UTC` on hover/export), sortable and filterable by date range.
  - **Actor + source + origin:** Full name, email/user ID, source (`Console UI`, `Microsoft Entra SCIM`, `API / Service Account`, `Break-glass`), and IP/session metadata.
  - **Target + scope:** Exact role/user/service account affected (with stable IDs, e.g., `Role: Sales (26 staff, 5 service accounts)`).
  - **Structured before/after diff:** Expandable drawer (and inline summary) showing exact changes—not *"changed sales role"*, e.g.:
    - `+ Send ACH payments (pay:ach:snd)` *(High Risk)*
    - `− Delete bids (job:bid:del)`
    - Reason note (if provided) + ticket/change ID.
- **Search, filter, and read-only export:** Filter by actor, target role/user, permission token, source (`SCIM` vs `Manual`), and risk tier; support CSV/JSON export (and SIEM webhook forwarding as a fast-follow). Log export events themselves.

---

### 5. Editable Role Dropdowns on Microsoft Entra ID (SCIM) Users — *P1 (High)*
**Why it's #5:** This creates a recurring **security and trust failure**: an admin demotes a reassigned or risky employee locally, assumes the access is revoked, and 20 minutes later Entra ID silently **restores the higher privilege**. In the opposite direction, temporary emergency grants vanish mid-bid. Admins lose trust in the console and start creating duplicate local accounts or sharing logins.

**Concrete UX fixes:**
- **Make SCIM-managed roles read-only in Cinderpost:** Lock the dropdown and label the source directly inline: `Managed by Entra ID` (lock icon) + mapped Entra group/attribute (`Entra Group: Cinderpost-Estimators`) + last sync time (`Last synced 4 min ago · 18:22 CST`).
- **Clear remediation path in place:** Show a concise tooltip/popover explaining *"To change this user's role, update their group membership in Microsoft Entra ID"* with a deep link (if tenant URL is configured) and a copyable group name/user UPN.
- **Two deliberate escape hatches (never silent overwrites):**
  1. **Emergency local suspension (kill switch):** Allow admins to immediately revoke login/sessions locally regardless of SCIM—persisted as `Suspended (local override)` until explicitly cleared or Entra deprovisions them.
  2. **Optional time-boxed override (only if business requires it):** If admins genuinely need temporary elevated access before Entra propagates, store it as an explicit, expiring overlay (`Temp Estimator · expires in 4h · overrides SCIM`), never an edit to the synced base role.
- **Log and surface sync events/drift:** Record every SCIM role change in Activity with `Source: Entra ID SCIM` and surface a warning banner if SCIM sync fails or goes stale (e.g., > 60 min without heartbeat).

---

### 6. Flat 68-Checkbox Matrix of Raw Internal Tokens — *P1/P2 (Force Multiplier)*
**Why it's #6:** On its own, ugly UI doesn't delete an Owner or erase an audit log—but in practice it **guarantees human error** and directly amplifies #2 and #3. Commercial roofing ops managers and controllers cannot tell whether `doc:lien:exp` exports one project's waiver or bulk-exports every lien waiver org-wide, whether `job:bid:del` soft-deletes drafts or hard-deletes submitted bids, or whether `usr:adm:set` enables self-promotion to Owner.

**Concrete UX fixes:**
- **Human-readable names + plain-English descriptions (demote tokens):** Show the action and blast radius first; keep raw tokens as secondary monospace metadata for search, docs, and API engineers.
  - `pay:ach:snd` → **Send ACH payments** — *Initiate outbound bank transfers to vendors/subcontractors across all projects.* `pay:ach:snd`
  - `doc:lien:exp` → **Export lien documents** — *Download signed lien waivers and notices (PDF/CSV).* `doc:lien:exp`
  - `job:bid:del` → **Delete bids** — *Move bids and line-item pricing to trash [or permanently delete — state exact behavior].* `job:bid:del`
  - `usr:adm:set` → **Manage user & org settings** — *Invite/deactivate users, edit org security settings, and [clarify if it can modify roles/Owners].* `usr:adm:set`
- **Group into collapsible domain sections:** Organize the 68 permissions into roofing workflows: *Jobs & Bids*, *Documents & Lien Waivers*, *Payments & Billing*, *Field Operations*, *Users, Roles & Security*, *Integrations & API*.
- **Search & quick filters:** Search by label, description, or raw token. Add toggle chips: `Granted only`, `High-risk`, `Modified in draft`, `Role differences`.
- **Risk badges & dependency indicators:** Visually tag sensitive rows (`Financial`, `Destructive`, `Admin / Escalation`, `Bulk Export`). Show prerequisites and indirect privilege-escalation risks (e.g., warning when enabling a permission implicitly grants read access or admin reach).
- **Readable matrix layout + single-role focus mode:** Freeze the header row (role names + separate `staff` / `service acct` counts) and left label column; add row/column hover focus and a **"Edit role"** single-column drawer/view so admins aren't squinting across 5+ wide columns while editing. Clearly state scope (*"All projects in org"* vs. *"Assigned projects only"*).

---

### Cross-Cutting Gaps Worth Checking Before Launch
- **Human roles vs. service accounts:** The 5 service accounts currently share mutable roles with 26 humans. Long-term (v1.1+), split machine identities into dedicated scoped API tokens; for v1, at minimum tag them separately and block silent permission drops without warning.
- **Self-escalation & separation of duties (SoD):** Verify whether non-Owners holding `usr:adm:set` can edit their own role or grant `Owner`/`pay:ach:snd`, and consider warning when a single role can both edit vendor bank info and execute `pay:ach:snd`.
- **API-level enforcement:** Every guard above (minimum human Owner, immutable audit log, SCIM lock, atomic batch save, step-up auth for critical scopes) must be enforced server-side, not solely in the console UI.

### Recommended Ship Gate
- **Must-fix before v1 launch:** #1 (sole-Owner block + transfer flow), #2 (blank default + Owner-clone removal), #3 (Draft/Review/Publish + blast-radius modal), #4 (remove `Purge history` + full timestamp/diff/source audit entries), #5 (lock SCIM role dropdowns + Entra link), and minimum readability pass on #6 (human labels, descriptions, high-risk badges, domain grouping, search).
- **Safe v1.1 fast-follow:** Dedicated machine/service-account scoping, time-boxed SCIM break-glass overrides, SIEM webhook export, "simulate user effective access" preview, and dual-control approval workflows for `pay:ach:snd`.
