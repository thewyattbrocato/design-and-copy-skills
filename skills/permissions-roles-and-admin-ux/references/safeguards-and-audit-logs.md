# Safeguards, audit logs and desktop console layout

Load this file when designing pre-save blast-radius previews, confirmation friction levels, sole-owner/self-demotion lockout prevention, append-only audit logs with before/after diffs, or compact desktop admin console layouts.

## Explicit save and blast-radius previews

- **Never auto-save live roles:** Toggling a checkbox on an active role must stay in a staged/draft state until the admin clicks an explicit `Save changes` button (paired with `Cancel` / `Discard draft` and a count of unsaved edits). Instant-apply is safe only for low-stakes personal preferences, never for shared authorization.
- **Pre-save impact summary:** Before finalizing edits to a role with assignees, show a concise, scannable preview containing:
  1. **Exact permission diff:** Grouped counts and plain-language names of permissions being **added** and **removed** (highlighting any high-impact additions or prerequisite removals).
  2. **Exact affected principals:** Separate counts for **active human members**, **service accounts / machine integrations**, and **pending invitations** (with a link or expandable list to inspect who is affected when the count is small or on demand). Never hide service accounts—removing a permission from a role used by an integration can break production jobs immediately.
  3. **Timing and reversibility:** State plainly whether the change applies immediately (or on next token refresh) and whether permissions can be restored by editing the role again.
  4. **Specific action button:** Replace generic `OK` or `Save` labels with the exact action (`Update role`, `Apply changes`, `Remove permissions`, `Delete role and reassign`).

## Confirmation friction ladder

Scale friction to impact and reversibility so admins still read warnings when they matter:

| Impact level | Example | Recommended confirmation |
|---|---|---|
| **Low / unused** | Renaming or deleting an unused custom role | Compact inline confirmation naming the role and specific action |
| **Moderate / live** | Adding or removing non-admin permissions on a role with assignees | Confirmation dialog or inline review banner showing exact diff and blast-radius counts + specific action verb |
| **High / broad** | Elevating someone to Owner/Admin, granting sensitive exports, editing a role held by many users/services | Full blast-radius modal listing high-risk changes, optional reason field, and (for the most destructive/irreversible changes) **type-to-confirm** typing the exact role or workspace name |
| **Critical / regulated** | Transferring org ownership, overriding SoD, disabling SCIM enforcement | Step-up re-authentication and/or dual-admin approval (delegate auth mechanism to authentication UX) |

Avoid sprinkling type-to-confirm or scary modals on trivial edits—overuse trains admins to click past real hazards.

## Sole-owner and self-lockout prevention

- **Last remaining owner:** Never allow demoting, suspending, removing, or deleting the final active Owner of an organization.
  - Disable or intercept the action with a clear blocked state explaining that at least one active Owner is required.
  - Provide a direct guided path (`Transfer ownership` or `Promote another member to Owner`) right inside the message or dialog—no dead-end error, and no `OK` button that performs the removal anyway.
  - Count only **active, human (or designated break-glass)** owners—do not let a *pending invite* or *suspended* account satisfy the "at least one owner" rule.
- **Self-demotion guard:** When an admin removes their own admin/owner privilege (even when other owners exist), insert a distinct warning explaining they will immediately lose access to this admin console and cannot undo it themselves.
- **SCIM-triggered lockout:** See [inheritance and SCIM](inheritance-and-scim.md) — block/quarantine any external directory sync that would strip the last owner and raise a persistent alert.
- **Preventive nudge:** In enterprise orgs with exactly one Owner, show a calm, dismissible/non-blocking advisory recommending a second Owner or break-glass owner before an emergency occurs.

## Immutable authorization audit logs

An audit log is forensic and compliance evidence, not a casual notification feed.

### Immutability and framing
- Display an unmistakable **append-only / immutable** indicator in the header (for example a shield/lock icon + `Append-only log — records cannot be edited or deleted`).
- **Never** include `Delete`, `Edit`, or `Clear log` buttons. If a plan enforces a retention window, state it factually in written specs (using a placeholder only when writing prose specs, never inside a rendered UI mockup—in UI mockups use neutral finished copy such as `Retained per workspace policy`).

### Required event fields
- **Timestamp:** Full ISO or unambiguous date (`2026-05-14 14:22:08 UTC`) with an **explicit timezone** (UTC default for cross-region audits, optionally showing local equivalent on hover/secondary line). Never show bare clock times like `2:22 PM`.
- **Actor:** Who or what initiated the change, clearly typed:
  - Human admin (name + email/ID)
  - Automated directory sync (e.g., `SCIM Sync — [Provider]`)
  - Automated system action (e.g., `System — temporary access expired`)
  - API token / service account (masked name/ID)
  - **Impersonation / on-behalf-of:** Explicitly display **both** identities (for example `Support Agent (acting as Admin Name)`) with a distinct badge (icon + text).
- **Action:** Plain-language event summary (e.g., `Updated role permissions`, `Granted temporary role`, `Blocked last-owner removal`) with optional machine event key secondary.
- **Target:** Affected role, member, group mapping, or policy (with workspace/scope context).
- **Source:** `Admin UI`, `SCIM`, `API`, or `System` badge.

### Layout: split-view table + detail inspector
- **Toolbar:** Search input, filter controls (actor, event type, source, target/role, date range), active-filter chips with a `Reset filters` option, and explicit **Export CSV** and **Export JSON** buttons (noting when export matches current filters).
- **Left/primary table:** Compact, scannable rows sorted newest-first with crisp tabular numerals for timestamps (`font-variant-numeric: tabular-nums`), visible selected-row highlight (border/indicator + subtle tint, not color alone), and keyboard arrow/Enter support.
- **Right/split inspector:** Clicking a row opens its full forensic record without losing table position or filters:
  - Metadata block: exact timestamp (with timezone), actor (plus on-behalf-of details if impersonated), source, target, affected member/service count, request/sync ID, and reason or ticket note (if recorded).
  - **Before-and-after diff:** Show exactly what changed using **plain-language permission verbs** (with optional secondary scope keys). Mark additions, removals, and unchanged context with explicit **symbols + labels** (`+ Added`, `- Removed`, `Before` → `After`) alongside subtle accessible tinting—never red/green color alone.
  - **Optional raw payload:** Tuck the full JSON event behind an expandable toggle or secondary tab so compliance engineers can copy it without burying the readable diff.
  - **Empty / no-match states:** Distinguish cleanly between "No events recorded yet" and "No events match your current filters" (with a one-click clear-filters button).

## Compact desktop console layout (fixed viewports)

When building a static HTML admin console preview for a desktop viewport such as `1280×800`:

- **Budget vertical space so nothing clips:** Size headers, toolbars, cards, table rows, permission rows, metadata tiles, and diff items concisely so **every visible row and footer control fits comfortably inside `800px` height with zero mid-line clipping or bottom cutoff**. Prefer showing fewer crisp, complete rows over cramming extra rows behind a tight scroll edge that slices text in half.
- **Avoid rigid clipping traps:** Let grids and split panes align with balanced widths (`box-sizing: border-box`, `min-width: 0`, `min-height: 0`). Put `flex-shrink: 0` on drawer headers and action footers, and keep permission titles and short descriptions readable on 1–2 lines without ellipses hiding key verbs or edited states.
- **Size every inline SVG explicitly:** Always give inline `<svg>` icons explicit `width`, `height`, and `flex-shrink: 0` attributes (plus matching CSS rules) so no icon can expand to fill a card or break layout flow.
- **No empty banners or raw stubs in UI mockups:** Never leave an unpopulated callout container, orphaned icon, or literal `[bracketed placeholder]` inside a finished screen mockup.
- **Verify chronological order in mock logs:** Sort newest-first audit rows strictly by exact date and timestamp down to the minute/second, and match every visible count (affected members, added/removed permissions, service accounts) across header, table, and inspector.
- **Restrained enterprise visual craft:** Prefer calm neutral surfaces, 1px subtle borders, clear typographic hierarchy (system sans-serif stack + monospace with `tabular-nums` for timestamps and optional scope keys), accessible WCAG AA contrast on badges and secondary text, and generous alignment without heavy drop shadows or noisy decoration.
