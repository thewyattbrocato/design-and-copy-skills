**Verdict:** Strong foundation, **not quite ready to build as written.** The core UX and safety instincts are right, but there are **6 blockers** (mostly permission semantics, SCIM boundaries, and edge-case enforcement) that will cause schema rework, dead-end UX, or security bugs if engineering starts tickets before locking them down.

---

### What to keep as-is
- **Persistent org name + role badge + workspace switcher** — prevents wrong-tenant edits.
- **Plain-language verbs with an opt-in raw scope toggle** — serves both ops admins and API developers cleanly.
- **Deny-by-default custom roles, prerequisite auto-enable with inline note, and no-escalation check** — solid security defaults.
- **Explicit Save + pre-save diff + affected member count; mandatory replacement on assigned-role delete** — much safer than auto-save toggles.
- **Guided last-Owner transfer + read-only external-IdP roles with explanation** — avoids dead-end errors.
- **Append-only audit log with UTC timestamps, actor/target/source, split diff, and CSV/JSON export** — good compliance baseline.

---

### Must fix before build (Blockers)

1. **Clarify what Okta SCIM actually owns (membership vs. permissions).**
   Most Okta SCIM setups sync *group membership* (`who is in Dispatcher`), **not** granular in-app permissions (`Release dispatch manifests`). If you lock permissions with "edit them in Okta," admins hit a dead end because Okta has no toggle for that permission.
   - Specify exactly which fields are IdP-managed (membership, name, permissions, deletion).
   - Display the mapped group name, last-sync timestamp, and any sync error state so admins know *which* group to touch.
   - Clarify whether SCIM-synced roles can be selected as a replacement during role deletion (usually no — the next sync reverts manual assignments).
   - Parameterize the provider name instead of hardcoding `"Okta"` if Entra ID, Google Workspace, or generic SCIM 2.0 is ever planned.

2. **Resolve "4 role cards" vs. custom roles, role cardinality, and member assignment.**
   - Bullet 2 hardcodes 4 role cards while Bullet 4 introduces *Create custom role*. Define where custom roles render and how the view scales past ~8–12 roles (separate section, search/filter, or list/table fallback).
   - **Lock single-role vs. multi-role per user per org now** — the top-bar badge and delete-and-replace rule assume single-role, and changing this later hits the DB schema, member counts, and effective-permissions logic.
   - Specify where admins **assign users to roles** and **inspect who holds a role** (e.g., separate Members tab vs. clicking the role's member count).

3. **Apply no-escalation and System-role rules across *all* mutations — enforced server-side.**
   Bullet 4 scopes privilege-escalation blocking only to `'Create custom role'`. Enforce the same rule in the **API (403), not just disabled UI checkboxes**, for:
   - **Editing existing roles** (also define whether admins can *revoke* permissions they don't hold — usually block, since they can't restore them).
   - **Assigning users** to roles holding permissions the actor lacks.
   - **Deleting/replacing roles** — block picking a broader replacement role (silent escalation), and show a warning + **net permission diff** when picking a narrower one.
   - **Self-lockout protection** — block or warn when an admin strips their own role-management permission, not just the last Owner.
   - **System role rules** — explicitly state whether Owner, Admin, Dispatcher, and Viewer are immutable, editable, or non-deletable.

4. **Define the reverse prerequisite rule, propagation timing, and invalidation.**
   - Checking `Edit` auto-enables `View`, so specify **unchecking `View`**: either auto-uncheck dependent permissions (with an inline note) or block unchecking until dependents are removed. Clarify whether dependencies ever cross resources (e.g., `Release dispatch manifests` requiring `View temperature telemetry`).
   - Specify **when changes take effect** on Save, role deletion, and demotion. Revoking access can't silently wait for a stale JWT/cache to expire; enforce immediately server-side and state the propagation behavior in the pre-save confirmation.

5. **Tighten the "Transfer ownership" flow and last-Owner invariants.**
   - **Eligible target:** active human org members only (exclude pending invites, deactivated users, and API keys/service accounts).
   - **Post-transfer state:** specify whether the outgoing Owner becomes Admin or stays a co-Owner. A *promote-first* (or recipient-accepts) flow avoids bricking an org if ownership goes to the wrong or unresponsive person.
   - **Security & notifications:** require step-up re-auth (password/MFA/SSO) and email both parties.
   - **Atomicity & SCIM deprovisioning:** enforce `>= 1 active Owner` in a DB transaction (so two Owners demoting each other concurrently can't leave zero Owners), and define what happens when Okta SCIM tries to deactivate or unassign the last active Owner.

6. **Make audit immutability real and close missing compliance/export gaps.**
   - "No delete button" is UI only: enforce append-only at the **API and DB layers** (no update/delete endpoints or grants) and document the retention policy (important for cold-chain/GxP/FSMA customers).
   - Add missing event fields: **action/event type**, **outcome** (`success` vs. `blocked`/`failed`, capturing blocked escalation/last-Owner attempts and SCIM errors), **source enum** (`Web UI`, `API`, `SCIM`, `System`, `Support`), **immutable actor/target snapshots** (so deleted users don't render as `Unknown`), optional **reason note** for sensitive changes, and **audit-export events** themselves.
   - Sanitize **CSV formula injection** (escape cells starting with `=`, `+`, `-`, `@`) and gate viewing/exporting behind explicit permissions rather than giving all roles access.

---

### Worth tightening for v1 (Small additions that prevent QA bugs)
- **Counts & atomic deletion:** Clarify whether member counts include active users only vs. pending invites, deactivated users, and **API keys/service accounts** (so editing a role doesn't silently break an ERP/WMS integration). Allow deleting a **0-member role** without choosing a replacement, and reassign pending invites/service accounts/SCIM links in the same atomic transaction.
- **Dirty-state & concurrency guards:** Add a "Discard unsaved changes?" prompt on drawer close, Escape, backdrop click, role switch, and **workspace switch**; disable Save when clean; preserve the draft on API error; use **ETag/version optimistic locking** so two admins editing the same role can't overwrite each other's changes or bypass the diff they reviewed.
- **Drawer & validation details:** Validate unique role names (case-insensitive, blocking collisions with System names), keep API/SCIM role slugs immutable on rename, decide whether saving a **0-permission custom role** is allowed, and let developers **search by raw scope key** (e.g., pasting a scope from a 403 error).
- **High-risk cold-chain permissions:** Visually flag destructive or regulated actions (e.g., excursion overrides, quarantined manifest releases, telemetry edits, API keys/webhooks) in both the drawer and pre-save confirmation.
- **Audit log UX & accessibility:** Add filters (date, actor, target, action, source), cursor pagination, and state whether CSV/JSON exports respect active filters (plus row cap / async fallback). Use ISO-8601 UTC in exports (optional local-time tooltip in UI). Ensure the diff panel handles **non-permission events** (rename, create, delete + replacement, member assignment, ownership transfer), defaults to **changed-only** with a "Show unchanged" toggle, pairs color with `+`/`−` icons/text, and collapses cleanly on narrow viewports.
- **Console entry & read-only states:** Define who can *view* this console (e.g., read-only compliance access vs. hidden nav item), plus loading, error, and empty states.

---

### Explicitly confirm out-of-scope for v1 (to keep scope tight)
Document these as non-goals if you aren't building them yet:
- **Facility / hub / customer-lane scoping** (confirm v1 is strictly org-wide so ops buyers don't assume regional dispatcher isolation).
- **Clone / Duplicate role** (big UX helper since Create starts deny-by-default — easy v1.1 candidate).
- **Separation-of-duties / dual-control approvals** (e.g., preventing one role from both editing telemetry and releasing manifests).
- **User effective-permissions lookup** ("why can Jane do X?"), if handled elsewhere.

---

### Quick checklist to resolve before kickoff
1. Single role or multiple additive roles per user per org?
2. Are System roles immutable, or editable (and if editable, non-deletable)?
3. Does Okta SCIM own *membership only* or *full role definitions* — and are non-Okta IdPs planned?
4. Do API keys/service accounts share these roles or live separately?
5. Who can access the console and export the audit log, and what is the required retention window?
