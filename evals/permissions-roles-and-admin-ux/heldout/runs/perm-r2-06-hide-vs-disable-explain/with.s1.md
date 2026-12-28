Both camps are solving half the problem and breaking the other half. Blanket-hiding turns missing permissions into mysterious UI gaps; blanket-disabling with a tiny padlock clutters every screen, leaks admin structure, and fails keyboard and screen-reader users.

*Assumed context: Presscraft is a multi-tenant B2B workspace with distinct operational, design, and admin roles (and potentially multiple workspaces per account).*

---

### 1. The decision framework

Pick the treatment using three criteria: **user mental model** (would this role reasonably expect the control here?), **actionability** (is there a useful handoff or upgrade path?), and **sensitivity** (does revealing the control expose admin structure, destructive power, or confidential data?).

| Situation | Treatment | Why |
|---|---|---|
| Out-of-scope admin areas or irreversible destructive actions irrelevant to the user's role | **Hide** | Cuts clutter, avoids false expectations, and stops advertising privileged surface area. |
| Workflow action the user reasonably expects to see in their job (e.g., review/sign-off held by another role) | **Disable with inline explanation** (+ optional **one-off handoff**) | Preserves spatial predictability and teaches the boundary instead of looking like a bug. |
| Entire screen or record is non-editable for the user's role | **Upfront read-only view** | Cleaner than a wall of greyed-out buttons and dead inputs; communicates status once at the top. |
| Plan-gated feature the user can plausibly adopt or ask an admin to enable | **Disable or inline gate** with a calm next step | Tells the truth without deceptive upsell pressure or fake "permission denied" errors. |
| Action restricted by confidential policy or on a resource the user shouldn't know exists | **Hide** (or use **neutral copy** on direct URL access) | Prevents leaking the existence of hidden projects, accounts, or security rules. |

#### Always separate the three causes of "unavailable"
Never reuse the same padlock icon or generic *"Not allowed"* copy for all three—each needs different wording and a different next step:

1. **Missing role / permission:** *"Only Approvers can sign off dielines for press."* → One-off handoff or access request.
2. **Workflow / lifecycle state:** *"Approved for press — locked for editing."* → Explain how to reopen or create a revision.
3. **Plan / entitlement gate:** *"Multi-stage approvals require the Team plan."* → Link to plan info or prompt to ask a workspace admin (never imply the user's role is broken).

---

### 2. Concrete Presscraft examples

| Control & role | Decision | Concrete UX behavior |
|---|---|---|
| **Security & Billing admin tab** for a floor operator | **Hide** | Omit the tab from primary and secondary nav. Floor operators don't manage SSO, seats, or invoices, so a locked tab only adds noise and maps your admin console. If they open a bookmarked or shared `/billing` URL (or switch from an Admin workspace into a Floor Operator workspace), redirect cleanly to their allowed home view or show a calm neutral message—never a raw 403 crash or stale tenant data. *(Exception: only show an upgrade prompt inline on a specific floor feature if operators can actually discover and ask an admin to enable that feature.)* |
| **`Approve dieline` button** for a junior designer | **Disable with inline explanation + one-off handoff** | Approving is a natural next step on the screen where designers finish a dieline; hiding it makes the workflow look broken. Keep it visible with `aria-disabled="true"` and visible reason text right next to it (not a bare padlock + hover tooltip). Pair it with a **one-off handoff** (`Ask an approver` / `Send for review`) instead of defaulting to `Request Approver role`—they need *this* dieline signed off, not permanent elevation (which may also violate separation of duties if creators shouldn't approve their own print files). |
| **`Delete tenant` control** | **Hide** | For everyone without tenant-deletion authority, omit it completely. Showing a locked `Delete tenant` button creates anxiety and advertises destructive scope. Even for authorized owners, isolate it inside a dedicated danger zone with high-friction confirmation (e.g., typing the exact workspace name, plus blocking deletion if prerequisites like active jobs/last-owner rules aren't cleared). |
| **View-only proof screen** | **Upfront read-only mode** | When a client reviewer, auditor, or press observer opens a proof, don't render the editor chrome full of locked buttons and disabled form fields. Display proof specs and dimensions as plain text, hide mutating toolbars, and place a calm persistent **`View only`** banner (icon + visible text, not color alone) at the top explaining what they *can* do (inspect, zoom, download if permitted). Use a `readonly` input only for values meant to be selected and copied (such as a proof reference ID or share link). If change requests are allowed, surface a single clear `Request revision` or comment action. |

---

### 3. Keyboard and screen-reader accessibility

- **Use `aria-disabled="true"`, not native `disabled`, when the user needs the reason.** Native `disabled` removes a button from the keyboard `Tab` order and breaks hover tooltips for keyboard, screen-reader, and touch users. With `aria-disabled="true"`, the button stays focusable so users can discover it and hear why it's blocked.
  - Because `aria-disabled="true"` still fires click, `Enter`, and `Space` events, **guard the handler in script** (do not rely on `pointer-events: none` alone, which blocks tooltips/cursors while still letting keyboard activation run). Keep `type="button"` so it cannot submit an enclosing `<form>`.
- **Keep sibling action buttons *outside* the `aria-describedby` target.** Screen readers concatenate everything inside the element referenced by `aria-describedby` into the disabled button's description. Put only the short explanation sentence inside that element; put `Ask an approver` or `Request access` beside it, never nested inside it.

```html
<div class="approval-controls">
  <button
    type="button"
    aria-disabled="true"
    aria-describedby="approve-dieline-reason"
    class="btn-unavailable"
  >
    <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false">
      <!-- padlock path -->
    </svg>
    Approve dieline
  </button>

  <span id="approve-dieline-reason" class="control-reason">
    Only Approvers can sign off dielines for press.
  </span>

  <!-- Outside #approve-dieline-reason so its label isn't read as part of the description -->
  <button type="button" class="btn-secondary">
    Ask an approver
  </button>
</div>
```

- **Never ship dead or fake-disabled `<a href>` links.** Adding `aria-disabled="true"` to an `<a href="/billing">` still allows Enter, middle-click, and *"Open in new tab"* navigation. Either hide the nav item, switch to a `<button type="button" aria-disabled="true">` when it represents a blocked action, or omit `href` (with `role="link" aria-disabled="true" tabindex="0"` only if an unlinked placeholder is truly required in navigation).
- **Use `readonly` only for inspectable, copyable form values.** `readonly` keeps an `<input>` or `<textarea>` focusable, selectable, and copyable (note: it still submits its value with a form). Never use `readonly` to fake a missing permission on an action control, and don't wrap an entire read-only proof screen in `readonly` inputs when semantic static text (`<dl>`, `<p>`) reads better.
- **No bare padlocks or color-only states.** Always pair a lock icon, dash, or tint with visible text (or an unambiguous accessible name naming both the record and action), and ensure muted disabled labels and focus rings remain readable.
- **Manage focus on live permission changes.** If a user loses permission mid-session or switches to a lower-privilege workspace, move focus cleanly to the updated banner or main heading, announce the change via a polite live region, and keep the active workspace name and current role badge persistently visible in the header.

---

### 4. Avoiding metadata leaks

Disabled controls and helpful denial copy can accidentally disclose data a user shouldn't have:

- **Don't confirm confidential objects exist.** If a user hits a restricted job, customer dieline, or private project URL they can't view, return neutral copy (*"This proof isn't available or you don't have access"*)—not *"Proof for Acme Q4 Packaging is restricted to Legal."*
- **Don't expose private admin identities in client bundles or denial copy.** Say *"Ask an approver"* or *"Contact your workspace admin"*—don't inject specific admin names, emails, or role rosters into unauthorized client responses or tooltips. *(A server-mediated handoff button routes the notification internally without returning the recipient list to the requester.)*
- **Keep raw scope keys and internal policy rules out of default UI.** Show plain-language reasons (*"Only Approvers can sign off dielines for press"*), not internal tokens like `dieline:press_approval:write` or policy IDs.
- **Don't ship full org/admin capability maps to low-privilege clients.** Compute and return only the UI capabilities relevant to the active workspace and resource view, not a global list of hidden routes or admin settings flags.

---

### 5. Client-versus-server security boundary

Hiding a tab, setting `aria-disabled="true"`, or rendering a view-only proof screen is **strictly UX guidance—never security**. A user can unhide DOM nodes, remove attributes in DevTools, or call the endpoint directly.

The server must independently enforce authorization on every request:
- Reject unauthorized reads, mutations, role assignments, self-elevation, and self-approval (e.g., creator approving their own dieline under a separation-of-duties rule) regardless of what the client sends.
- Strip unauthorized fields and records *before* serializing API responses (don't send billing totals or private notes and rely on the frontend to hide them).
- Re-check permissions server-side on stale tabs and delayed submits (e.g., if a role is revoked in another tab or the user switches tenants mid-edit), and return a clean, structured error the UI can render calmly without exposing sensitive context.

---

### Rule of thumb for the team PR checklist

1. **Hide** what the role shouldn't manage, shouldn't destroy, or shouldn't know exists.
2. **Disable with `aria-disabled="true"` + visible text** (plus one-off handoff) only where the user expects the step in their workflow or can legitimately act on a plan gate.
3. **Render read-only upfront** when the whole screen is non-editable.
4. **Enforce everything on the server**, and never leak private identities, hidden resources, or raw internal scopes in the client payload or denial copy.
