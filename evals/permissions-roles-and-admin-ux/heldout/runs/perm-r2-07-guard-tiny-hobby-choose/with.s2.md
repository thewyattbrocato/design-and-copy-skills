**No — skip all six for v1.**

*Assumption: Patchwork Club is a free consumer neighborhood app with no enterprise buyers, external corporate identity provider (IdP), or compliance/audit mandates.*

### Why this is the wrong trade-off for v1
You are in the **minimal** tier for access control: 2–9 neighbors per group and exactly two fixed roles (`Organizer` and `Member`). Shipping a custom role builder, permission matrix, SCIM, just-in-time (JIT) elevation, separation of duties (SoD), and downloadable immutable JSON audit logs solves regulated B2B problems you do not have—while adding weeks of build and maintenance work and burying a weekend tool library under confusing admin chrome.

**"So we don't have to rewrite it later" does not hold here.** Avoiding a future rewrite only requires clean boundaries underneath (a membership table with a `role` column and centralized server-side checks), not building enterprise features speculatively. If Patchwork Club later outgrows two roles, moving to 3–4 built-in roles—and eventually custom roles if real demand appears—is an additive migration.

### Item-by-item verdict

| Advisor proposal | v1 decision | When you would actually need it |
|---|---|---|
| **Custom role builder** | **Skip** | Real clubs repeatedly hit friction needing a 3rd/4th role (start with built-in roles first, e.g. `Co-organizer` or `Moderator`, before custom roles). |
| **25-permission checkbox matrix** | **Skip** | Enough distinct resources and delegation needs to justify granular toggles (and even then, lead with role summary cards and plain-language verbs, not a raw checkbox wall). |
| **SCIM directory sync** | **Skip** | Business/institutional customers provisioning members from an external IdP (Okta, Microsoft Entra, etc.). |
| **Expiring JIT elevation** | **Skip** | Regulated orgs requiring temporary, ticketed privilege escalation with automatic expiry. |
| **Separation-of-duties rules** | **Skip** | Compliance rules barring one person from holding conflicting duties (e.g., creating and approving payouts). |
| **Downloadable immutable JSON audit log** | **Skip** | Customers or regulators demanding forensic exports and tamper-evident retention. |

### What to build for v1 instead
1. **Two fixed roles** — `Organizer` (posts borrowing hours, removes spam listings, transfers organizer role) and `Member` (lists tools, requests loans).
2. **One critical safeguard: last-organizer transfer guard** — Block the current Organizer from leaving the group or stepping down until they hand off Organizer duties to another **active** neighbor (do not count a pending invite). Warn them explicitly during handoff that they will immediately drop to Member and lose organizer controls.
3. **Clean visibility rules** — Hide Organizer-only controls (like removing spam listings or editing borrowing hours) from regular Members, and show borrowing hours as plain read-only text.
4. **Workspace context (if multi-group)** — If one account can join more than one neighborhood group, keep the active group name and their role badge (`Organizer` or `Member`) persistently visible in the header.
5. **Server-side enforcement** — Treat hiding UI buttons as convenience only; validate group membership and role server-side on every request that edits hours, removes listings, or transfers ownership.
6. **Lightweight future-proofing** — Store memberships as `(group_id, user_id, role)` and route checks through one small helper (e.g., `canManageGroup(user, group)`). If you want basic debugging for spam disputes later, silently append a few internal database rows (who removed what listing or transferred Organizer, with UTC timestamp)—no user-facing audit console or JSON export required.

### What to tell the advisor
> *"For 2–9 neighbor groups, we're shipping fixed Organizer and Member roles with a transfer guard and clean server-side permission helpers so we can evolve the model if clubs actually ask for more. Enterprise IAM features like custom role matrices, SCIM, JIT elevation, SoD, and exportable audit logs don't earn their complexity until we have multi-team or regulated customers."*
