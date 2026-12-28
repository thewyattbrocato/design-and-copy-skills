**Verdict: Close, but not quite ready to build.** The core instincts—plain-language verbs, deny-by-default custom roles, explicit Save with diff, last-Owner protection, append-only audit log—are strong. Before engineering starts, though, there are **6 blockers / ambiguities** that will cause security holes or rework if left vague, plus a short list of edge cases to tighten in the spec.

---

### What's already solid (keep as-is)
- Plain-language action verbs with raw scope keys tucked behind a secondary toggle.
- Deny-by-default custom role creation and prerequisite `View` auto-enablement with inline notes.
- Explicit Save button with pre-save permission diff and affected member count.
- Blocked last-Owner removal/demotion with a guided transfer flow.
- Append-only audit log with UTC timestamps, actor/target/source, diff view, and CSV/JSON export.

---

### Must-fix before engineering starts (v1 blockers)

1. **Clarify what Okta SCIM actually syncs (Bullet 6)**
   Standard SCIM 2.0 `Groups` sync **who is in a role** (membership), not granular app **permission definitions**. If Silverpine locks permissions and tells admins *"edit them in Okta"*, customers will go looking for permission checkboxes that don't exist in Okta.
   - Explicitly separate **membership lock** (SCIM-managed) vs. **permission lock** (System-managed).
   - Display the **mapped Okta group name/ID**, **`Last synced` timestamp**, and **sync error state**.
   - Define what happens if Okta tries to **deprovision the last active Owner** (reject via SCIM vs. suspend + alert/recovery path).

2. **Close the privilege-escalation & self-lockout gaps (Bullets 4–5)**
   Blocking admins from granting permissions they don't hold only covers *creating/editing* checkboxes—not these common loopholes:
   - **Member assignment / delete-replacement escalation:** Block admins from *assigning* members (or choosing a replacement role during delete) to a role containing permissions they don't hold.
   - **Editing a role with higher permissions:** If an Admin opens a custom role containing a permission they lack (e.g., created by an Owner), keep those checkboxes **visible, locked, and preserve-only** so editing a description or unrelated toggle doesn't strip them or break the form.
   - **Admin self-lockout:** Warn or block when an edit removes role-management access from the current user's own role (or the last role holding that permission).
   - **Enforce server-side:** Explicitly require API-level checks for no-escalation, last-Owner, SCIM locks, and append-only audit logs—UI locks aren't security.

3. **Define System role mutability & who can use this console (Bullets 2 & 7)**
   - Can the 4 System roles (`Owner`, `Admin`, `Dispatcher`, `Viewer`) be edited, or are they **locked (clone to customize)**? Can they be deleted? The spec only covers SCIM locks and last-Owner removal.
   - Add an explicit access matrix for the console itself: who can **view roles**, **edit roles**, **view the audit log**, and **export the audit log** (e.g., cold-chain QA/Compliance auditors often need read-only audit access without role-edit rights).

4. **Add member visibility & assignment path (Bullet 2)**
   The console shows member *counts*, not *who* is in each role or where to reassign them.
   - Link member counts to a filtered member list (or add a **Members** tab in the drawer) so admins can answer *"Who can release dispatch manifests right now?"*
   - Specify whether member counts include **pending invites, deactivated/suspended users, and API keys/service accounts** (and check all of those—not just active humans—before deleting a role).

5. **Nail down state invariants, reverse dependencies & timing (Bullets 4–6)**
   - **Unchecking `View` while `Edit` (or `Release`) is checked:** Spec only covers checking `Edit`. Pick one rule—either disable `View` until dependents are unchecked (safest) or auto-uncheck dependents with an inline note and surface them in the pre-save diff. Also state whether dependencies can be multi-hop (e.g., `Release -> Edit -> View`).
   - **Concurrency / stale writes:** Two admins editing the same role (or a background SCIM sync) need version/ETag checks so the second save doesn't silently overwrite the first based on a stale diff.
   - **Atomic DB transactions:** Enforce both *delete + reassign members* and *`active_owners >= 1`* inside server transactions (prevents two Owners demoting each other simultaneously).
   - **Permission-removal timing:** State whether removing a permission takes effect immediately (token/session revocation) or on next token refresh, and surface that timing in the pre-save confirmation (critical for revoking `Release dispatch manifests`).

6. **Clarify org vs. workspace & cold-chain scope boundaries (Bullets 1 & 3)**
   - Bullet 1 mixes **"active organization name"** and **"workspace switcher."** Pick one term or define the hierarchy (e.g., org = tenant, workspace = facility/region).
   - Explicitly document whether v1 permissions are **org-wide only** (no per-facility/warehouse/lane scoping and no external Carrier/Customer portal roles) and whether users hold **strictly one role per org** (otherwise the single role badge in the top bar needs a multi-role display like `Dispatcher +1`).

---

### High-ROI polish to tighten in the spec

- **Audit log completeness & safety (Bullet 7)**
  - Specify the **event catalog**: include member role changes, invites, ownership transfers, SCIM sync changes, **audit-log exports**, and denied/failed attempts—not just role permission edits.
  - Store **stable IDs** alongside display names (so renames/deletions don't rewrite history), and log **effective actor + source** (UI, API, Okta SCIM, support impersonation) plus an **optional change reason** (useful for regulated cold-chain investigations).
  - Add **filtering** (date range, actor, target, action, source) and **cursor pagination**.
  - Clarify **retention policy** and backend immutability (no `UPDATE`/`DELETE` endpoints), not just hiding the delete button.
  - **CSV formula-injection escaping:** Prefix-escape cells starting with `=`, `+`, `-`, `@`, tab, or CR before export.
  - **Diff ergonomics:** Include metadata/assignment events (not just permissions), match the drawer's plain-language + raw-scope toggle, add non-color markers (`+` / `−` or `Added` / `Removed`), and fall back from split panel to stacked diff on narrow screens.
  - **Timestamps:** Keep UTC canonical and explicitly labeled (`UTC`), with local timezone on hover so multi-region ops teams don't misread incident times.
- **Role cards, drawer & create flow (Bullets 2–5)**
  - **Scaling past 4 roles:** Once customers add 6–12 custom roles, cards become hard to scan—add search/filter (System/Custom/SCIM) and define when/whether a compact list or table view kicks in.
  - **Drawer UX:** Add **search** and a **"Selected only" filter** inside the drawer; make the drawer **URL-addressable**; add a **Clone/Duplicate role** action (keeps blank create deny-by-default while avoiding clicking 30 checkboxes for `Night-Shift Dispatcher`).
  - **Unsaved-changes guard:** Confirm before closing the drawer, pressing `Esc`, clicking another role, or switching orgs/workspaces with dirty edits; include explicit `Discard` and disable `Save` when clean.
  - **Role validation:** Require unique trimmed names (case-insensitive) and max length; show a lighter confirmation when only name/description changed.
  - **High-impact permission tags:** Flag regulated/irreversible cold-chain permissions (e.g., releasing manifests, clearing temperature excursions, billing/export) visually in both the drawer and pre-save diff.
- **Ownership transfer details (Bullet 6)**
  - Define: target must be active/verified (not pending or suspended), whether transfer is instant vs. acceptance-based, what role the outgoing Owner drops to (e.g., `Admin`), and **step-up MFA / re-auth**.
  - For delete-replacement dropdown: exclude the role being deleted, SCIM-locked roles, and any role exceeding the admin's permissions.

---

### Suggested v1 vs. v2 cutline

| Ship in v1 (add to spec now) | Safe to defer to v2 |
|---|---|
| SCIM membership-vs-permission split + group name + sync status | Facility / warehouse / lane-scoped roles |
| Full escalation checks (edit, assign, delete-replace) + backend enforcement | Side-by-side multi-role comparison matrix |
| System role lock rules + console/audit access matrix | Custom role templates library |
| Reverse `View`/`Edit` rule, optimistic locking, atomic last-Owner & delete | Segregation-of-duties approval workflows (e.g., dual sign-off on excursions) |
| Member lookup/count definition, unsaved-changes guard, clone role | Async scheduled compliance report exports |
| Audit event catalog, filters, IDs, CSV escaping, retention policy | Automated SCIM drift alerts / rollback-from-audit-diff |

If you resolve the **6 blockers** in the spec doc, engineering has a clean, buildable v1 with no nasty RBAC or Okta surprises mid-sprint.
