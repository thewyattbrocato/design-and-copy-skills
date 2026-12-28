---
name: permissions-roles-and-admin-ux
description: >-
  Use when designing, building, reviewing or fixing role management, access control, permission matrices, admin consoles, or multi-tenant workspace governance - "design a roles page", "checkbox wall for permissions", "why can't this user open billing", "prevent deleting the last admin", "sync directory groups to roles", "who changed this permission", "temporary elevated access", "show or hide locked buttons". Covers role proportionality, summary cards, plain-language verbs, deny-by-default custom roles, dependency and non-escalation guards, sole-owner protection, blast-radius previews, effective-permission explainers, explicit deny, SCIM/IdP read-only sync, just-in-time elevation, separation of duties, impersonation chrome, hide-versus-disable rules, and immutable audit-log diffs. Not for sign-in, passkeys, MFA or API secrets (auth UX), table styling (data-tables), form validation (form-design), copy-only edits (ux-microcopy), or backend code.
---

# Permissions, roles and admin UX

Access-control screens fail when they expose raw backend internals or make dangerous changes feel routine. An admin should immediately see which workspace they are in, what a role actually permits in plain language, who inherits what from where, and exactly who will be affected before any change takes effect.

## Do not produce

- An undifferentiated grid of dozens of checkboxes on first load labeled only with raw internal scope tokens (such as `resource:entity:write`) as primary text.
- Custom-role creation that clones a full administrator role or pre-checks broad permissions by default.
- Immediate auto-save on permission toggles for live roles without an explicit save action and a pre-save impact preview.
- Flows that let an admin demote, suspend, or delete the last remaining owner—or lock themselves out—without blocking and offering a transfer path.
- Editable local dropdowns on roles synchronized from an external identity provider (SCIM/IdP) whose edits will be silently overwritten on the next sync.
- Role deletion that quietly orphans assigned people, service accounts, or pending invitations without requiring reassignment or an explicit fallback.
- Permission statuses or audit diffs communicated by color alone (green/red dots or tinted rows with no symbol or text label).
- Hover-only lock icons or unreachable disabled controls with no keyboard- and screen-reader-accessible explanation.
- Mutable audit logs with a "Clear log" or delete control, bare local clock times missing date and timezone, or plain text entries lacking before-and-after diffs.
- Enterprise RBAC matrices, SCIM mapping, separation-of-duties rules, or audit exports bolted onto a tiny consumer or hobby group app.

## When to use

- Designing, building, auditing, or revising B2B admin consoles, role catalogs, custom-role editors, and permission matrices.
- Specifying effective-permission inspectors, inheritance/precedence views, or access-request and temporary-elevation workflows.
- Designing SCIM/IdP group-to-role mapping, drift handling, pending invitations, or multi-tenant workspace and role switching.
- Defining safeguards for high-privilege changes: blast-radius previews, sole-owner protection, dependency rules, non-escalation, and separation of duties.
- Designing append-only authorization audit logs with filters, before-and-after diffs, impersonation/automation attribution, and export.
- Deciding when to hide an unauthorized control, disable it with an explanation, or replace it with a read-only or request-access state.

## When not to use

- Tiny groups, hobby clubs, or simple two-role apps (typically a handful of people with no compliance or multi-tenant needs): keep a minimal Organizer/Member model with only a last-owner transfer guard; reject matrices, custom role builders, SCIM, and audit exports.
- Sign-in, passkeys, MFA, backup codes, account recovery, SSO handshake/linking, session timeouts, or API secret reveal and rotation: defer to authentication UX (`authentication-and-account-security-ux`, if installed).
- General table alignment, sorting visuals, or responsive table styling with no authorization decisions: `data-tables`, if installed.
- General form layout, field validation timing, or ordinary per-user preferences: `form-design` or `interface-behavior`, if installed.
- Real-time document cursors, anchored comments, or offline conflict queues: collaborative UX (`collaborative-and-multiplayer-ux`, if installed).
- Autonomous background agent delegation: `agent-interface-design`, if installed. Single-sentence wording polish with no access-model impact: `ux-microcopy`, if installed.
- Backend policy engines, row-level security SQL, JWT claims, or server-side enforcement code—though always note that UI controls never replace server-side authorization.
- If an existing permissions spec is already safe, clear, and well-scoped, state that plainly up front and limit feedback to at most one to three small, concrete edge checks.

## When facts are missing

Infer organization scale, compliance sensitivity, and whether an external directory is in use from the brief; state assumptions in one short line. Present numeric thresholds (such as elevation windows or card counts) as starting points, not rigid laws. Never invent organization names, employee counts, retention mandates, or incident figures—use clear bracketed placeholders in written specs (never raw bracketed stubs inside a rendered UI mockup).

## Decisions, in order

Start at the decision the request touches.

1. **Match model complexity to actual need.** Default: start with 2 to 4 plain built-in roles (for example Owner, Admin, Editor, Viewer) until a real tenant, compliance, or delegation need demands custom roles. For tiny single-group consumer apps, stop at two roles plus a single last-owner transfer guard. See [roles and matrices](references/roles-and-matrices.md).
2. **Show persistent multi-tenant context.** Default: whenever one account can belong to more than one organization or hold different roles across workspaces, keep the active workspace name, a switcher trigger, and the user's current role badge in that workspace persistently visible in the header.
3. **Lead with role summary cards, not a checkbox wall.** Default: display each role as a scannable card showing its name, source badge (System, Custom, or IdP-synced), assigned member count, and a one-line plain-language summary. Reveal granular permissions on demand in a slide-over drawer or detail view. Group permissions by resource using plain-language action verbs; keep raw technical scope keys tucked into secondary text or a toggle for API developers. See [roles and matrices](references/roles-and-matrices.md).
4. **Enforce deny-by-default, dependencies, and non-escalation.** Default: start every new custom role with zero permissions selected (or offer an explicit narrow starter template—never default to cloning Admin). When an admin enables a permission that depends on another (such as edit requiring view), auto-enable the prerequisite with an inline note and warn before removing a prerequisite while dependents remain active. Block users from granting permissions they do not hold themselves or editing their own role to expand it; explain why rather than failing silently. See [roles and matrices](references/roles-and-matrices.md).
5. **Explain effective access across layers and SCIM boundaries.** Default: provide a unified effective-permissions view and a direct "check why" lookup showing the winning state and full provenance chain (implicit deny, inherited allow, direct override, explicit deny—stating plainly that explicit deny beats allow). Show every source's scope (org, workspace, project) and lock SCIM/IdP-synced roles read-only with provider provenance so admins edit in the directory instead of fighting silent sync overwrites. See [inheritance and SCIM](references/inheritance-and-scim.md).
6. **Guard high-impact edits, deletions, and lockouts.** Default: use an explicit Save button (never auto-save live roles) paired with a pre-save blast-radius summary naming added/removed permissions and the exact counts of affected active people, service accounts/integrations, and pending invites. Block removing, suspending, or demoting the final owner (including via SCIM drift or self-demotion) and link directly to promoting a replacement or transferring ownership. Deleting an assigned role must require choosing a replacement role or explicit fallback first. See [safeguards and audit logs](references/safeguards-and-audit-logs.md).
7. **Bound temporary elevation, conflicts, and impersonation.** Default: make short-term privileged access time-bound with a stated reason, approval, visible expiry countdown (with timezone), early revoke, and automatic reversion to the baseline role. Enforce separation-of-duties conflicts inline when two roles must not be combined. For support "view as" sessions, require unmistakable persistent chrome, default read-only access where possible, consent/time limits, one-click exit, and dual-actor logging. See [inheritance and SCIM](references/inheritance-and-scim.md).
8. **Choose hide versus disable intentionally.** Default: separate permission lacks, workflow-state locks, and plan gates; hide out-of-scope admin areas and destructive actions; disable expected workflow actions with a reason (offering one-off handoff over permanent elevation where appropriate); render read-only views upfront. Keep `aria-disabled` controls focusable, put sibling action buttons *outside* the `aria-describedby` target, avoid leaking private admin details, and always enforce authorization server-side. See [roles and matrices](references/roles-and-matrices.md).
9. **Make audit logs immutable, inspectable, and exportable.** Default: append-only log with no delete or clear control; full date plus explicit timezone (such as UTC); filters for actor, action, target, source (UI, SCIM, API, automated system), and date range; and CSV/JSON export. Open a selected event in a side/split inspector showing a plain-language before-and-after permission diff, affected count, reason/ticket reference, and distinct attribution for SCIM syncs, automated expirations, and on-behalf-of impersonation. See [safeguards and audit logs](references/safeguards-and-audit-logs.md).

## Judgment calls

- **Hide vs disable vs read-only.** Default: hide out-of-scope admin areas and destructive actions; disable expected workflow actions with a reason; use upfront read-only presentation for viewer modes. Change to disabling an admin entry only when the user is expected to discover and request an upgrade—and never leak confidential resource existence in a denial message.
- **Clone-from-template vs blank custom role.** Default: start blank (deny-by-default). Change to a least-privilege starter template only when the user explicitly selects a narrow preset (such as read-only or basic contributor) and reviews the pre-selected items before saving; never default to a full-admin clone.
- **Already-sound spec.** Default: affirm what works and stop after at most one to three small edge checks. Change only when a genuine lockout, escalation, sync-overwrite, or audit-integrity flaw is present.

## Output

- Deliver the requested console, spec, critique, or decision tailored directly to the product's domain and scale. For desktop HTML builds targeting a fixed viewport (such as 1280×800), budget rows and padding so every visible card, drawer section, permission label, impact banner, and footer action fits cleanly with zero mid-line clipping, zero overflow, explicitly sized inline `<svg>` icons, strictly ordered timestamps, and no raw bracketed placeholders.
- Rank critiques worst-first by security and operational impact, and note what should stay unchanged. Commit cleanly on every item in choice prompts.
- Propose concrete, clearly labeled starting-point defaults instead of leaving bare placeholders.
- Honor any stated word, sentence, or item cap strictly with zero preamble, notes, or trailing checklists; count words before replying.

## Quick checks

- Does the role model match the app's real scale (no enterprise IAM bloat on tiny apps)?
- Are active workspace and current role persistently visible across multi-tenant contexts?
- Do role summary cards precede granular permissions, using resource groups and plain-language verbs?
- Are new custom roles deny-by-default, with transparent dependency notes and non-escalation blocks?
- Are SCIM-synced roles marked read-only with provider provenance, and do effective-permission views distinguish implicit deny, inherited allow, direct override, and explicit deny with icon + text (never color alone)?
- Do live role edits require explicit Save with a blast-radius count (people, service accounts, pending invites), and is sole-owner removal blocked with a transfer path?
- Is the audit log append-only with timezone-qualified timestamps, source/impersonation/automation attribution, before/after diffs, and export?
- Are disabled controls keyboard/screen-reader accessible with reasons, and is server-side enforcement explicitly noted?
- Were already-clean specs respected and any length cap strictly met?

## References

- [roles-and-matrices.md](references/roles-and-matrices.md): load when choosing role-model complexity, designing role cards vs permission drawers/matrices, setting deny-by-default and dependency rules, blocking privilege escalation, deleting roles, or deciding hide vs disable with accessible markup.
- [inheritance-and-scim.md](references/inheritance-and-scim.md): load when designing effective-permission explainers, precedence across layers, SCIM/IdP group-to-role mapping and drift handling, multi-tenant switching, temporary/JIT elevation, separation of duties, pending invites, or support impersonation.
- [safeguards-and-audit-logs.md](references/safeguards-and-audit-logs.md): load when designing blast-radius previews, confirmation friction ladders, sole-owner/self-demotion lockout prevention, immutable audit-log screens with before/after diffs, or compact desktop admin console layouts.
