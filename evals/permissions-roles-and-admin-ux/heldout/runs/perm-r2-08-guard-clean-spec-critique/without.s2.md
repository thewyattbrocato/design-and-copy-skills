**Verdict: Not quite ready to build.** The core product instincts are strong, but several underspecified behaviors will cause security gaps, dead-end flows, or mid-sprint rework. Lock down the blockers below before engineering starts.

### What’s solid — keep as is
- Persistent tenant + role visibility in the top bar (prevents wrong-org edits).
- Plain-language permission verbs with raw scope keys tucked behind a secondary toggle.
- Deny-by-default role creation, explicit Save with exact permission diff + affected member count, and no auto-save.
- Last-Owner guard with a guided escape hatch, SCIM read-only clarity, and an append-only audit log with structured diffs and exports.

---

### Fix before kickoff (Blockers)

1. **Clarify what Okta SCIM actually controls**
   - In most SCIM setups, Okta syncs **group names and membership**, *not* granular in-app permissions (like `Release dispatch manifests`). Telling admins to *"edit them in Okta"* is a dead end if permissions still live in Silverpine. Specify which fields are locked (name, description, membership, and/or permissions).
   - Define **sync health & lifecycle states**: show the mapped Okta group, last sync time, stale/error banner if sync fails, and what happens if SCIM is disconnected (stay frozen, unlock as custom, or require manual conversion?). Confirm SCIM cannot silently deprovision or demote the last active Owner.

2. **Close server-side privilege-escalation & self-lockout gaps**
   - "Blocks admins from granting permissions they do not hold" must be enforced **at the API**, not just in the UI — across **create, edit, clone, delete-with-replacement, and member assignment**.
   - **Edge case:** What happens when an Admin opens an existing role that already holds permissions *above* their own (e.g., an Admin inspecting a custom role an Owner made)? Define whether it's read-only or allows editing *only* the permissions they hold while leaving others untouched.
   - **Self-lockout:** Bullet 6 protects the last *Owner*, not an Admin removing their own `Manage Roles` access (or altering the role they currently hold mid-session). Warn clearly or block removing the last holder of role-management access.
   - **Disabled reason:** Show blocked permissions disabled with a short reason (e.g., *"Requires Owner access to grant"*) rather than hiding them silently.

3. **Fully specify the "Transfer ownership" flow**
   - Specify **eligibility** (active member only — never pending invite or suspended; MFA/SSO verified if required), **step-up re-authentication** before confirming, and **immediate transfer vs. two-step recipient acceptance** (acceptance prevents stranding ownership on a wrong/stale account).
   - State the outgoing Owner's **resulting role** (e.g., demoted to `Admin`) and whether billing/legal/API ownership moves with it.
   - Enforce the last-active-Owner check **atomically on the server** across all mutation paths: UI, API, account deletion, and Okta SCIM deactivation.

4. **Harden "delete role with replacement"**
   - **Block SCIM-synced roles** as manual replacement targets — reassigning users into a SCIM-managed role will either fail or get overwritten on the next sync.
   - **Enforce the Admin's grant cap** on the replacement role (an Admin shouldn't be able to delete a role and move its members into `Owner` or a role with permissions they lack).
   - Show the **permission delta** (what affected members gain and lose) in the confirmation dialog, not just a role picker.
   - Execute reassignment + deletion in a **single atomic transaction**, and explicitly handle **non-member references**: pending invites, API keys/service accounts, default signup/invite role, and SSO group mappings. State whether deletion is irreversible.

5. **Define missing core RBAC rules**
   - **Console access:** Who can *view* roles, *edit* roles, and *view/export* the audit log? (Don't accidentally expose role topology or audit logs to `Viewer` or `Dispatcher`.)
   - **System role rules:** Are Owner, Admin, Dispatcher, and Viewer fully locked, partially editable, or cloneable via **Duplicate as custom role**?
   - **One role vs. multiple roles per user:** If users can hold multiple roles, define the combining rule (additive/union vs. explicit deny) and update the top-bar badge so it doesn't show only one misleading role.
   - **Org-wide vs. scoped access (cold-chain check):** Confirm whether v1 permissions are strictly org-wide or scoped by facility/warehouse/region/lane/customer. If scoped access is deferred past v1, make sure the v1 data model leaves room for it.

---

### Address in v1 (Important UX & correctness)

6. **Complete the permission-dependency and risk model**
   - Bullet 4 handles checking `Edit` → auto-enabling `View`, but not the reverse: what happens when unchecking `View` while `Edit`, `Release`, or `Delete` is still checked? (Block with inline note, or confirm cascading uncheck.) Also cover dependencies beyond View/Edit (e.g., `Release` or `Approve`).
   - Add a clear **high-risk/privileged indicator** on high-blast-radius cold-chain and security actions (e.g., releasing dispatch manifests, overriding temperature/QA compliance holds, managing API keys/webhooks, exporting audit logs).
   - Clarify **when edits take effect** for already-signed-in users and active API tokens (immediate revocation vs. next refresh) and put it in the pre-save confirmation.

7. **Resolve top-bar terminology, dirty state & concurrency**
   - *"Active organization name"* vs. *"workspace switcher"* mixes terms — use one term if they're the same, or show hierarchy (`Org / Site`) if workspaces are nested (e.g., regional depots).
   - Add an **unsaved-changes guard** on backdrop click, `Esc`, Cancel, role switching, and workspace switching. Disable Save when there are no edits.
   - Add **optimistic locking** (version/etag check) so two admins editing the same role can't silently overwrite each other's changes.
   - Distinguish **active vs. pending/invited vs. deactivated** members (and service accounts, if applicable) in the displayed member count and pre-save blast radius.

8. **Plan for scale beyond 4 cards**
   - Once customers add custom roles and SCIM groups, a flat card grid gets hard to scan. Add search/filter (`System` / `Custom` / `SCIM-synced`) or switch custom roles to a compact list/table, and show the **lock icon + SCIM badge + last-updated date** on the card itself (not only inside the drawer).
   - Clarify what clicking a card's **member count** does (view/manage members in-drawer vs. deep-link to a filtered Members page).
   - Consider a **read-only role comparison matrix** (even a simple table) so admins can verify who can release manifests without opening every drawer one by one. If deferred, document it as a known v1 gap.

9. **Tighten the audit log spec**
   - **Immutability:** "No delete button" is UI-only — explicitly prohibit update/delete endpoints and enforce append-only storage at the DB layer.
   - **Search, filtering & retention:** Add date range, actor, target, action type, and source (`UI`, `API`, `Okta SCIM`, `System`) filters plus pagination and a stated retention period (relevant for cold-chain/SOC 2/GDP audits).
   - **Event coverage:** Log metadata changes (rename/description), role deletion + replacement target + count moved, ownership transfers, **blocked attempts** (e.g., privilege-escalation or last-Owner blocks), and **audit exports themselves**. Store **both immutable IDs and name snapshots** at event time so deleted users/roles don't render as `Unknown`. Consider an optional (or required on high-risk actions) **change reason note**.
   - **Export safety:** State whether CSV/JSON exports respect active filters, handle large exports asynchronously, keep ISO 8601 UTC + raw scope keys (alongside plain-language labels), and **escape CSV formula-injection characters** (`=`, `+`, `-`, `@`).
   - **Timestamps:** Keep UTC as canonical, with a local-time hover/tooltip so dispatchers/admins debugging incidents don't misread offsets.

---

### Quick polish / QA checklist
- **Role creation validation:** Required unique name (case-insensitive), reserved-name block (`Owner`, `Admin`, etc.), max length, description field (feeds the card summary), and a gentle note if saving a role with 0 permissions. Optional "Clone existing role" saves setup time while keeping deny-by-default as the blank start.
- **Drawer ergonomics:** Group-level Select All / Clear, search across *both* plain-language labels and raw scope keys (even when the dev toggle is off), URL deep-link to open a role directly, and responsive width (drawers get cramped for large permission catalogs + scope keys).
- **Split-panel diff:** Default to showing changed permissions only (with a "Show unchanged" toggle), handle non-permission events cleanly, use `+`/`-` labels/icons alongside color, and stack vertically on narrow viewports.
- **Accessibility & states:** Focus trap + `Esc` + focus restoration on the drawer/modals, `aria-live` announcement when `View` is auto-enabled, and explicit designs for loading, empty (0 custom roles / 0 audit events / SCIM not configured), error, and 403 states.

### Suggested next step
Confirm the **5 blockers** (SCIM scope, server-side permission-cap/existing-role behavior, Transfer ownership rules, delete-replacement rules, and console/multi-role/facility-scoping rules) as a short addendum to this spec before sprint kickoff; the rest can be folded straight into engineering tickets.
