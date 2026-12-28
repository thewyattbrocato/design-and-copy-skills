# Roles, matrices and control visibility

Load this file when choosing how rich an authorization model should be, designing role catalogs and custom-role editors, handling dependencies and privilege escalation, deleting roles, or deciding when to hide versus disable unauthorized controls.

## Proportionality tiers

Match the UI to the smallest model that solves today's delegation risk:

| Tier | Typical setting | Role UI to ship | Safeguard floor |
|---|---|---|---|
| **Minimal** | Small hobby group or consumer club (roughly 2–10 people) | 2 roles (Organizer, Member) as a simple picker | Block leaving zero organizers; require transferring ownership first |
| **Standard team** | Single-org team workspace | 3–4 built-in roles (Owner, Admin, Editor, Viewer) with role cards | Explicit save, last-owner guard, basic activity history |
| **Multi-tenant B2B** | Growing company product with delegation needs | Built-in + custom roles, resource-grouped verb drawer, scoped assignments | Deny-by-default, blast-radius preview, non-escalation, reassign on delete, persistent tenant+role bar |
| **Regulated enterprise** | Multiple orgs, external IdP, compliance audits | Adds SCIM group mapping, effective-permission explainer, explicit deny, JIT elevation, SoD | Append-only audit log with diffs & export, dual-actor impersonation logs, SCIM last-owner guard |

Move up a tier only when real operational pain or a concrete customer requirement justifies the added surface.

## Role cards versus checkbox matrices

- **Landing view:** Show role summary cards (or a compact role table when an org has many custom roles, starting around 10+) with role name, source badge (`System`, `Custom`, `IdP-synced` naming the provider), assigned count (members, plus service accounts when present), a one-line plain-language summary of capability, and a clear action (`View` for locked system roles, `Edit` for editable custom roles).
- **Detail view / drawer:** Open granular permissions on demand in a slide-over drawer or detail page so admins keep list context while editing. Include a search box and quick filters (such as `Changed` or `Granted only`) once a role spans roughly 15 or more permissions.
- **Plain-language verbs first:** Group permissions by domain resource (for example `Projects`, `Documents`, `Billing`, `Members`, `Reports`) and order actions from lowest to highest risk (`View` → `Create` → `Edit` → `Approve` → `Export` → `Delete`). Write labels as clear verb phrases (`Approve expense reports`, `Export monthly statements`). If API developers need raw backend tokens, display them as muted secondary metadata or behind an optional technical-keys toggle—never as the only label.
- **High-risk badges:** Tag high-impact permissions (such as exporting sensitive records, changing roles, or deleting workspaces) with a subtle `High impact` or `Sensitive` badge combining icon and text.

## Deny-by-default and templates

- **Blank by default:** Opening "Create custom role" starts with zero permissions checked so every capability is an intentional grant.
- **Optional narrow starters:** If admins frequently duplicate standard bundles, offer an explicit "Start from a template" dropdown seeded with narrow, least-privilege presets (such as a read-only auditor or basic contributor) and display a summary of the selected permissions before saving. Never pre-select an administrator role as the default clone.
- **Built-in roles stay immutable:** Keep system roles (like Owner or Viewer) non-editable so upgrades and documentation stay predictable; let admins inspect their permissions read-only or clone a *narrow* non-admin role into a new custom role.

## Permission dependencies

Permissions rarely exist in isolation (editing or approving usually requires viewing).

- **Enabling a dependent:** When an admin checks a child permission whose prerequisite is off, automatically check the prerequisite and display a brief inline indicator next to it (for example: `Auto-enabled — required by Edit documents`).
- **Disabling a prerequisite:** When an admin tries to uncheck a prerequisite that active dependents still need, do not silently break the UI. Either warn inline and show which dependents will also be turned off upon confirmation, or keep the toggle locked with a note naming the dependent permissions to clear first.
- **Never auto-escalate silently:** Auto-enabling may only pull in strictly *narrower* prerequisite read/view rights—never a broader write, admin, or cross-resource permission.

## Preventing privilege escalation

The interface must mirror strict server-side non-escalation rules:

- **No granting above your own level:** A delegating admin must not assign a role containing permissions they do not personally hold, nor check those permissions inside a custom role. Mark ungrantable permissions `Unavailable — requires higher role` (or disable them with accessible explanation text) rather than letting the admin submit and hit a cryptic server error.
- **No silent self-elevation:** Do not allow an actor to expand their own assigned role or assign themselves a higher-privilege role without a separate higher-authority approval workflow.
- **Server-side enforcement:** Always note in specs that disabling or omitting controls is strictly UX guidance; the backend must independently reject unauthorized role creation, assignment, and self-elevation on every API request.

## Deleting or retiring a role

- **Unused role:** Require a concise confirmation naming the role and noting that no active members or invites are affected.
- **Assigned role:** Block instant deletion. State the exact counts assigned—**active members, service accounts/integrations, and pending invitations**—and require choosing a valid replacement role (or confirming a safe fallback such as downgrading to a lower read-only role) before enabling the final danger action. Soft-delete or archive retired roles behind the scenes so historical audit logs keep valid references.
- **Prefer lower-privilege fallback defaults:** Never default the reassignment picker to a higher-privilege role than the one being deleted.
- **Pending invites:** Clarify explicitly whether pending invitations for the deleted role move to the chosen replacement role or are cancelled and must be re-sent.

## Hide versus disable versus read-only

Avoid blanket "hide everything" or "disable everything" rules. Pick the treatment by combining **user mental model**, **requestability**, and **sensitivity**:

| Situation | Recommended treatment | Why |
|---|---|---|
| Admin-only area or irreversible destructive control irrelevant to the user's job (e.g., delete tenant, security settings for a viewer) | **Hide** | Prevents clutter, false expectations, and unnecessary discovery of admin structure |
| Workflow action the user reasonably expects to see in their job (e.g., submit/approve step held by a lead) | **Disable with explanation** (plus optional `Request access` when a real workflow exists) | Preserves spatial predictability and teaches the boundary instead of looking like a missing bug |
| Entire view is read-only for the user's role (e.g., auditor inspecting a completed record) | **Upfront read-only mode** (plain text/values + subtle `View only` banner) | Cleaner than a screen full of locked, greyed-out buttons and dead inputs |
| Plan-gated feature the user can plausibly upgrade or ask an admin to enable | **Disable or inline gate** with clear action (avoid deceptive upsell pressure) | Gives a calm, truthful next step |
| Action restricted by confidential policy or invisible object | **Hide or use neutral wording** | Never reveal that a secret project exists or expose private admin details in a denial message |

### Accessible disabled controls and matrices

- **Separate the three causes of unavailability:** Never blur **missing role/permission** (*"Only Approvers can approve"*), **workflow/lifecycle state** (*"Already submitted — locked for editing"*), and **plan/entitlement gate** (*"Available on Team plan"*). Each needs different wording and a different next step.
- **One-off handoff vs permanent role elevation:** When someone only needs one record approved or reviewed, offer a one-off handoff (*"Ask an approver to review this item"*) instead of defaulting to requesting a broader permanent role.
- **Do not rely on native `disabled` + hover tooltip alone:** Native `disabled` removes a button from keyboard Tab order and breaks hover tooltips for touch and keyboard users. Where the user needs to read *why* a control is unavailable, use `aria-disabled="true"` (preventing activation in script), keep the control focusable, and link it via `aria-describedby` to a concise explanation.
- **Keep interactive actions outside `aria-describedby`:** Place sibling action buttons or links (such as `Request access` or `Ask approver`) *next to*, not *inside*, the element referenced by `aria-describedby` so screen readers do not read nested button text as part of the disabled control's description.
- **Disabled links and `readonly` inputs:** Do not leave dead `<a href>` links styled as disabled (omit `href` or use a button with `aria-disabled`). Use `readonly` only when a user should read, select, and copy an existing value inside a form field—not to fake a missing permission on an action button.
- **No bare padlocks, color-only dots, or leaked metadata:** Pair every lock icon, check, dash, or dot with visible text (or an unambiguous header + accessible name naming both the resource row and action column). Ensure focus rings and helper text meet contrast norms, manage focus cleanly if an action revokes permission mid-view, and never expose private admin names or emails in client-side capability metadata or denial copy.
- **Keyboard grid/checkbox traversal:** Keep standard checkboxes or explicit labelled toggles reachable by keyboard with a visible focus ring; avoid hover-only row actions in member or role lists.
