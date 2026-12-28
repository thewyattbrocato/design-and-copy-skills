# Inheritance, SCIM sync and multi-tenant context

Load this file when designing effective-permission explainers, multi-layer precedence views, SCIM/IdP group-to-role mapping and drift recovery, multi-tenant workspace switchers, temporary elevation, separation of duties, pending invitations, or support impersonation.

## Four distinct permission states

Every permission lookup or matrix cell must separate these four states—using **symbol/icon + text label + color**, never color alone:

| State | Suggested cue | Meaning | Editable directly here? |
|---|---|---|---|
| **Direct allow** | Filled check + `Allowed (Direct)` | Granted specifically to this user at this scope | Usually yes (if not blocked by non-escalation) |
| **Inherited allow** | Link/arrow + `Allowed (Inherited)` | Granted via org default, team/group, parent scope, or IdP sync | Edit the source role/group (or IdP), not this row |
| **Implicit deny** | Dash/minus + `Not granted` | No rule grants it (default-deny baseline) | Yes, by assigning an appropriate role |
| **Explicit deny** | Block/slash + `Denied (Policy)` | An explicit restriction policy forbids it; **overrides any allow** | Only by editing the governing policy (often locked to security/org owners) |

State the precedence rule in one plain sentence wherever layers combine: *explicit deny always overrides allow; otherwise any matching allow grants access; with no match, access is denied by default.*

## Effective-permission explainer UX

When access is computed from multiple layers (org default, synced groups, direct scope overrides, secondary custom roles, explicit deny policies), never force admins to inspect five separate screens to answer *"Why can't this person do X?"*

- **Member access header:** Show the person's identity, status (`Active`, `Pending invite`, `Temporary access`, `Suspended`, `SCIM-synced`), and a concise summary of active role/group badges tagged by scope (e.g., `Org-wide`, specific workspace or project) and source (e.g., `Local`, `IdP`).
- **Quick "Check permission" lookup:** Provide a searchable action selector at the top of the effective-permissions tab (plus filters for resource group and `Show denied only` / `Overrides only`).
- **Provenance chain:** Selecting or expanding any permission displays:
  1. **Final verdict** (one of the four states above, prominently labeled with icon + text).
  2. **Winning rule callout** in plain language explaining *which* single rule decided the outcome (for example, why an explicit deny policy overrode a role grant).
  3. **All contributing layers** listed in evaluation or precedence order, each showing layer type, rule/role name, scope, source badge (`Local` vs named IdP), effect (`Allow` / `Deny` / `No grant`), and editability (`Edit` link if local and permitted; `Read-only — managed in [IdP]` or `Contact [policy owner]` when locked).
  4. **Concrete next action:** Either navigate straight to the editable assignment, open an access request, or name the exact external group/policy the admin must update.
- **Keep raw policy JSON optional:** Tuck raw JSON/rule expressions behind an expandable `Inspect technical rule` disclosure for debugging; lead with plain prose.

## SCIM and IdP group-to-role mapping

External identity providers synchronize memberships on a schedule or via webhook. If local UI edits appear to work and then silently revert, admins lose trust and create security gaps.

- **Clear source-of-truth boundary:** On every member row, role card, and mapping table, separate **directory-managed** assignments from **local-only** assignments (such as external guests or approved temporary overrides). Clearly state which fields the IdP owns.
- **Lock synced fields read-only:** Disable or lock role dropdowns for SCIM-managed assignments with a visible lock icon and plain-language explanation naming the connected provider and exact mapped group (for example: `Synced from [Provider] group "finance-team". Update membership in [Provider] to change this role.`).
- **Group-to-role mapping screen:** List incoming IdP group name/ID, mapped application role, target scope, matched member count, sync status, and `Edit mapping` / `Unmap` controls. Include a top health strip showing connection state, last received/successful sync timestamp (with timezone), provisioning endpoint/token health, and a link to recent sync errors. Match controls to the protocol: **standard SCIM 2.0 is push-based** (the IdP sends updates to the app), so do not put a misleading `Sync now` pull button on a push-only SCIM integration—direct admins to trigger a re-push or inspect job logs in the IdP instead (reserve manual `Sync now` strictly for pull-based connectors).
- **Safe edge-case handling:**
  - **Last-owner drop:** If an incoming SCIM update would remove or downgrade the final remaining owner, **block or quarantine that specific deprovisioning/demotion** (never leave a tenant ownerless), keep the existing owner or designated break-glass account intact, display a persistent high-priority alert banner, and log the blocked attempt in the audit log.
  - **Deleted, renamed, or unmapped group:** Flag the group clearly with the count of affected members. Avoid silently stripping access with zero notice; present a clear warning state and explicit resolution choice (remap to another group, convert to local with confirmation, or remove synced role).
  - **Sync error or stale directory:** Show the last-known-good sync time, exact error summary (without leaking raw secrets/tokens), affected group/user count, and a retry or troubleshooting action. Keep displaying the previous synced state labeled `Stale — last synced [timestamp]` instead of wiping roles.
  - **Local guests & temporary overrides alongside SCIM:** Explicitly tag them `Local override` or `External guest — not managed by [Provider]` so admins know SCIM will not overwrite (or automatically deprovision) them, and make it easy to filter and review them separately.

## Multi-tenant workspace and role switching

Users such as consultants, agency staff, and enterprise operators frequently hold high privilege in one workspace and read-only access in another.

- **Persistent dual cue:** Display **both** the active organization/workspace name and the signed-in user's current role badge inside that workspace in the persistent top chrome (never just the workspace name, and never buried inside a collapsed profile menu).
- **Switcher clarity:** Inside the workspace switcher dropdown, list each workspace alongside the user's role in it (e.g., `Admin` vs `Viewer`) and mark the currently active row clearly.
- **Visible role transition & stale tabs:** When switching from a privileged workspace to a restricted one (or vice versa), update the header role badge immediately (optionally paired with a subtle distinct accent bar or crisp announcement via a polite live region) and redirect cleanly if the current admin-only route does not exist in the destination workspace—never display a raw 403 crash screen or stale data from the previous tenant. Re-check permissions server-side when another tab tries to submit after a role change or revocation, preserving unsaved view context where safe and explaining the change calmly.

## Temporary elevation, separation of duties and pending invites

### Just-in-time (JIT) temporary access
- Default to standing least privilege; grant elevated access temporarily when someone needs short-term coverage or incident response.
- **Request & grant fields:** Target role/scope, explicit duration or expiry timestamp (starting point: 1 to 24 hours, with a bounded cap), required plain-language reason (or ticket link), and approver (when self-approval is disallowed).
- **Visibility in directory:** Display a distinct `Temporary` badge (icon + text) on the member row and detail panel, showing exact expiry timestamp with timezone, remaining time, baseline role to revert to, reason, and approver.
- **Controls & expiry:** Provide one-click early `Revoke now` and bounded `Extend` / `Re-request` controls. When the timer expires, revert automatically to the baseline role without manual cleanup and record an automated expiry event in the audit log.

### Separation of duties (SoD)
- When a policy forbids one person from holding two conflicting capabilities (such as creating and approving payments, or deploying and approving audits), detect the conflict **before** saving—whether the second role is permanent, temporary, or inherited from a group.
- **Inline conflict handling:** Explain which two capabilities conflict and why, citing the rule name. Block the combined grant by default; if an emergency/exception path exists, require either temporarily suspending the conflicting role, reassigning the task, or obtaining explicit secondary approval with a logged reason and expiry.

### Pending invitations
- Keep pending invites visibly distinct (a dedicated `Pending invites` tab/filter plus an unmistakable `Pending` badge when shown in the main directory) so invited people are never mistaken for active members.
- Show email/identifier, invited role and scope, who sent the invite, sent date, and expiry timestamp (with timezone).
- Provide `Resend` and `Revoke` actions (honoring non-escalation: you may not invite someone to a role higher than you can grant).
- **Expired invites:** Mark them `Expired` and clearly inactive; require an explicit re-invite (creating a fresh token) rather than silently keeping stale invitations live.

## Support impersonation ("view as")

- **Unmistakable persistent chrome:** Show a high-contrast, pinned banner across the entire viewport naming *who* you are viewing as, the target workspace, whether actions are read-only or write-enabled, the remaining session time, and a prominent one-click `Exit view-as` button.
- **Least privilege & consent:** Default to read-only inspection where sufficient. Gate write-capable impersonation behind explicit user consent (or documented emergency ticket), a short automatic timeout (starting point: roughly half an hour to one hour), and mandatory reason capture.
- **Dual-actor accountability:** Every action taken during impersonation must record **both** the acting support/admin identity and the impersonated target user (plus the session/ticket ID), never appearing as if the customer clicked the button alone.
