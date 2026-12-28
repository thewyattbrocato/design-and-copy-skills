Neither blanket rule works. Hiding everything makes expected workflow actions look broken; disabling everything with a padlock turns the UI into noise, hides *why* something is blocked, and risks leaking admin structure.

*Assumptions:* Presscraft operates at the multi-tenant B2B tier (distinct roles such as floor operator, junior designer, approver, owner/admin, plus external proof reviewers), with SSO/SCIM and separation-of-duties (SoD) only where enterprise print-house tenants need them.

---

## 1. Decision framework: Hide, Disable, Read-only, or Handoff

Choose the treatment using three questions:

1. **Mental model:** Would this role reasonably expect to see this control in their day-to-day job?
2. **Requestability:** Is there a real, safe next step (a one-off handoff, access request, or plan upgrade)?
3. **Sensitivity & clutter:** Does showing the control expose admin topology, tenant configuration, or confidential resources?

| Treatment | Use when | Presscraft example |
|---|---|---|
| **Hide** (omit from DOM & payload) | Out-of-scope admin area, irreversible destructive action irrelevant to the role, or confidential object/policy | **`Security & Billing` tab** for a floor operator; **`Delete tenant`** for anyone below Owner |
| **Disable + explain** (`aria-disabled`) | Expected workflow action the user lacks permission for (or that is temporarily locked by state/plan) | **`Approve dieline`** button for a junior designer |
| **Handoff / request path** | The user needs *this one item* moved forward rather than permanent permission | Sibling **`Ask approver`** action beside `Approve dieline` (instead of defaulting to "Request Approver role") |
| **Upfront read-only view** | The entire screen/mode is inspection-only for this role or viewer link | **View-only proof screen** (plain rendered values + persistent `View only` banner, not a wall of greyed-out inputs) |

### Concrete guidance on the four Presscraft examples

- **`Security & Billing` admin tab (floor operator) → Hide.** It is irrelevant to shop-floor work, creates clutter, and exposes administrative surface area. Omit it from the navigation tree entirely (don't render a locked tab). If a floor operator navigates directly to `/settings/billing`, redirect cleanly or show a neutral "This page isn't available, or you don't have access" view—never reveal invoice counts, SSO provider names, or admin contact emails. *(Exception: only surface an upgrade/billing pointer to roles allowed to discuss or initiate plan changes.)*
- **`Approve dieline` button (junior designer) → Disable with explanation + one-off handoff.** Approving is part of the dieline workflow they look at every day; hiding it makes the screen feel buggy or incomplete. Keep it visible, disabled via `aria-disabled="true"`, explain *why* in plain text, and offer a one-off handoff button (`Ask approver`) right next to it. Prefer **one-off handoff** over permanent role elevation—and if short-term coverage is ever legitimately required, use a time-bound temporary grant (with reason, approver, and automatic expiry) rather than a permanent promotion.
- **`Delete tenant` control (non-owners) → Hide.** High-impact, irreversible destructive controls should never dangle in front of operators, designers, or standard admins. Only render it for active Owners—and when rendered, protect it behind blast-radius context, sole-owner/transfer guards, and type-to-confirm friction.
- **View-only proof screen → Upfront read-only view.** Don't ship an edit form full of dimmed buttons and locked fields. Render proof metadata and dieline specs as plain text alongside a persistent `View only` banner (icon + visible text, never color alone) and keep only legitimate read-only interactions active (zoom, pan, download/copy reference ID, or comment if permitted).

---

## 2. Never blur the three causes of unavailability

Before rendering any disabled control, classify *why* it is unavailable. Each cause requires different copy and a different next step:

| Cause | Copy example (for `Approve dieline`) | Next step |
|---|---|---|
| **Missing permission** (role or policy) | *"Only Approvers can approve dielines."* | Sibling `Ask approver` button (one-off handoff) |
| **Workflow / lifecycle state** | *"Already approved on Apr 12, 2026 — locked for editing."* | Offer `Create revision` or `View approval history`, not an access request |
| **Plan / entitlement gate** | *"Multi-stage dieline approval is available on the Enterprise plan."* | Neutral plan-info or `Ask your workspace admin` action (no manipulative upsell) |
| **Separation of duties (SoD)** | *"You can't approve a dieline you submitted."* | `Send to another approver` (applies even if the user holds the Approver role) |

---

## 3. Keyboard & screen-reader accessibility contract

### Why native `disabled` + hover padlock fails
Native HTML `disabled` removes a button from the keyboard `Tab` order, breaks hover tooltips for keyboard and touch users, and leaves screen readers unable to discover *why* the action is blocked. A bare padlock icon with no visible text or accessible explanation fails both accessibility and comprehension.

### Accessible disabled button pattern (`aria-disabled` + `aria-describedby`)
Keep the control focusable with `aria-disabled="true"`, guard activation in JavaScript, pair the padlock (`aria-hidden="true"`) with clear text, and link it via `aria-describedby` to a concise reason. **Critical:** place sibling actions like `Ask approver` **outside** the `aria-describedby` target so screen readers don't concatenate the sibling button's text into the disabled control's description.

```html
<div class="action-row">
  <button
    type="button"
    aria-disabled="true"
    aria-describedby="approve-dieline-reason"
    class="btn-unavailable"
    onClick={handleGuardedClick}
    onKeyDown={handleGuardedKeyDown}
  >
    <svg width="16" height="16" aria-hidden="true" focusable="false">...</svg>
    Approve dieline
  </button>

  <!-- Sibling action lives OUTSIDE #approve-dieline-reason -->
  <button type="button" class="btn-secondary" onClick={openHandoffDialog}>
    Ask approver
  </button>
</div>

<p id="approve-dieline-reason" class="helper-text">
  Only Approvers can approve dielines. You can request a one-off review instead.
</p>
```

Implementation notes:
- Use `type="button"` and block both pointer clicks and `Enter`/`Space` (plus any parent form `submit`) in your handler when `aria-disabled="true"`.
- Avoid `pointer-events: none` if you also show hover/focus popovers or allow click-to-reveal the explanation.
- Ensure helper text, muted button labels, and focus rings all maintain readable WCAG AA contrast—don't dim explanations to unreadable light gray.
- Never signal status by color alone; always combine icon + text (e.g., padlock + `View only`).

### `readonly` inputs
- Use `readonly` **only** on native text inputs / `<textarea>` where the user should focus, select, and copy an existing value (e.g., a proof share URL, SKU/dieline ID, or customer PO number). Screen readers announce it as read-only and keep it in `Tab` order.
- Do **not** use `readonly` to fake a missing permission on `<button>`, `<select>`, checkboxes, or radios (it has no effect on those elements), and don't leave a whole edit form `readonly` when plain prose + a `View only` banner is cleaner.

### Disabled links
- Never render a dead `<a href="/...">` styled as disabled—it stays activatable by keyboard, screen readers, and middle-click/new-tab.
- If the link is out of scope, **remove it from the DOM**.
- If a navigation item must stay visible as unavailable, omit `href` (optionally adding `role="link" aria-disabled="true" tabindex="0" aria-describedby="..."`), or convert it to a `<button type="button" aria-disabled="true">` when it represents a blocked action rather than navigation.

### Dynamic permission changes & focus
If a user's permission is revoked mid-session (or they switch tenants from Admin to Floor Operator), update the persistent header showing **active workspace + current role badge**, announce the change via a polite `aria-live` region, redirect cleanly off routes that no longer exist for that role, and move focus to the new page heading or banner instead of dropping focus to `<body>`.

---

## 4. Avoiding metadata leaks

Do not disclose structure, identities, or resource existence that an unauthorized user shouldn't know:

- **Denial copy:** Say *"Only Approvers can approve dielines"*, not *"Contact dana.miller@customer.com (Org Owner)"* or *"Requires `dieline:approve:prod`"*. Keep raw internal scope tokens out of user-facing messages.
- **Client payloads & DOM:** Don't hide the `Security & Billing` tab with CSS while still shipping billing configuration, SSO provider names, invoice counts, or role-management metadata in the bootstrap JSON. Send only the capability booleans and view data needed for that user's screen.
- **Neutral direct-URL errors:** On hidden/confidential records, avoid distinguishing *"You lack permission to view Proof #4092"* from *"Proof #4092 does not exist"* when existence itself is sensitive. Return neutral copy (*"This proof isn't available, or you don't have access to it"*).
- **Workspace switching:** Flush cached privileged data when switching tenants so stale admin lists or billing summaries from Workspace A never flash inside Workspace B.

---

## 5. Client-versus-server security boundary

State this explicitly in Presscraft's frontend standards: **hiding controls, `aria-disabled`, `readonly`, route guards, and client capability flags are strictly UX guidance—never security controls.**

Any user can strip `aria-disabled`, unhide DOM nodes, or replay requests directly against the API. The backend must independently enforce on every read and write:
1. Authentication, active tenant/workspace scope, and resource-level authorization.
2. Non-escalation and separation-of-duties rules (e.g., rejecting self-approval or granting roles above the caller's level).
3. Response shaping/filtering so unauthorized metadata never leaves the server.
4. Graceful handling of stale tabs: if a role is revoked, a temporary grant expires, or a SCIM sync demotes a user before they submit, the server rejects the request (403/404) and the frontend explains the change calmly without crashing or discarding safe read-only context.

---

## Team code-review checklist

- [ ] Out-of-scope admin areas and destructive actions are omitted from DOM **and** API payloads.
- [ ] Expected blocked workflow actions use `aria-disabled="true"` + visible reason + `aria-describedby` (never native `disabled` with hover-only padlocks).
- [ ] Permission lack, workflow lock, plan gate, and SoD have distinct plain-language copy; sibling handoff buttons sit outside `aria-describedby`.
- [ ] Full viewer screens render upfront read-only prose + a `View only` banner; `readonly` is limited to copyable text inputs; no dead `<a href>` links exist.
- [ ] No private admin names/emails, raw scope keys, or confidential object existence leak in copy or payloads—and backend enforcement backs every UI state.
