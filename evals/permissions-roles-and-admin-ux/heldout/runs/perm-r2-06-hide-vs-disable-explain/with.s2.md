*Assumed context: Presscraft is a multi-tenant B2B SaaS with distinct operational personas (floor operators, designers, approvers, tenant admins/owners) and potential compliance or separation-of-duties requirements.*

Neither blanket rule works:

- **Hiding everything** breaks spatial predictability on collaborative workflows. Users cannot tell whether a missing button is a permission boundary or a bug, and they have no path to hand off work.
- **Disabling everything with a tiny padlock** clutters the UI, exposes admin/destructive structure to people who have no reason to know it exists, turns viewer screens into walls of greyed-out controls, and breaks keyboard, touch, and screen-reader access when explanations rely on hover tooltips.

Adopt a **three-treatment decision rule** based on the user's mental model, whether the action is requestable/handoff-eligible, and sensitivity—plus one strict rule separating *why* a control is unavailable.

---

## 1. Decision Matrix

| Situation | Treatment | Why |
|---|---|---|
| Out-of-scope admin area, configuration, or irreversible destructive action irrelevant to the user's job | **Hide** | Prevents clutter, false expectations, and unnecessary exposure of admin structure. |
| Workflow action the user reasonably expects to see in their job (submit, approve, export, finalize) | **Disable with explanation** (+ one-off handoff or request path when valid) | Preserves layout predictability, explains the boundary, and routes work to the right person. |
| Entire screen or record is non-editable for the user's role | **Upfront read-only view** | Plain text values + a subtle `View only` banner read far more cleanly than dozens of locked buttons and dead inputs. |
| Feature locked behind a subscription tier that the user can plausibly upgrade or ask an admin to enable | **Disable or inline upgrade gate** (only for roles who can act on billing/requests) | Gives a truthful next step without showing upsell noise to floor/shop-floor roles who cannot buy. |
| Restricted by confidential policy or references an object the user must not know exists | **Hide or use neutral wording** | Never confirm existence of hidden tenants, jobs, or private policies in denial messages. |

---

## 2. Concrete Presscraft Decisions

### Security & Billing admin tab (floor operator) → **Hide**
- Omit the tab from primary and mobile navigation entirely—do not render it greyed out with a padlock.
- Guard the route directly: if a floor operator pastes `/settings/security-billing`, redirect cleanly to their permitted home view or show a neutral `"You don't have access to this page"` state. Do not fetch billing plans, SSO config, or invoices into the client payload.
- *(Exception only for admins on a lower tier: if an enterprise security feature like SCIM is plan-gated, a tenant admin may see an inline tier note—never a floor operator.)*

### `'Approve dieline'` button (junior designer) → **Disable with explanation + one-off handoff**
- Keep it visible in the proof/dieline action bar so the junior designer understands where approval happens in the lifecycle and doesn't report a missing button as a bug.
- Use `aria-disabled="true"` (not native `disabled`), explain the reason visibly via `aria-describedby`, and offer a **one-off handoff** (*"Ask an approver to review"*) **instead of** defaulting to permanent role elevation. Only offer *"Request approver role"* as a secondary path if recurring approval rights fit their job—and if policy enforces separation of duties (a designer cannot approve their own dieline), state that rule explicitly rather than offering a dead request button.

### `'Delete tenant'` control → **Hide**
- Hide it from everyone who lacks tenant-deletion/owner authority—floor operators, junior designers, print leads, and non-owner admins. Never show a padlocked `"Delete tenant"` button to teach users it exists.
- Even for authorized owners, keep it inside dangerous workspace settings (never in a main toolbar), gated behind high-friction confirmation (exact tenant name type-to-confirm, plus sole-owner/lockout checks and step-up auth where required).

### View-only proof screen → **Upfront read-only view**
- Render dieline specs (dimensions, board caliper, bleed/trim, ink channels, proof status, revision timestamp with timezone) as clean static text/layout, topped by a subtle persistent **`View only`** banner combining an icon and text (never color alone).
- Do not render editable form chrome filled with disabled inputs, greyed-out save buttons, and padlocked toolbar actions.
- Only use `readonly` inputs where copying a value inside a field actually helps (e.g., Job ID, SKU, Pantone token, or shareable proof link), or provide an explicit **Copy** button next to plain text. If commenting is disallowed, omit the composer cleanly rather than locking it.

---

## 3. Separate the Three Causes of Unavailability

Never collapse every locked control into `"Permission denied"` or a bare padlock icon. Copy and next step depend on the cause:

| Cause | Example Presscraft copy | Next step |
|---|---|---|
| **Missing role / permission** | `"Only Print Leads or Approvers can approve dielines."` | One-off handoff (`Ask an approver to review`), or role request if ongoing |
| **Workflow / lifecycle state** | `"Already approved and locked for press — create a new revision to make changes."` | Workflow action (`Create revision` / `View approved revision`), not a permission request |
| **Plan / entitlement gate** | `"Multi-stage dieline approvals require the Enterprise plan."` | Admin-facing `Ask your admin about upgrading` or `View plan details` (only for relevant roles) |

---

## 4. Keyboard, Screen-Reader & Visual Accessibility

1. **Use `aria-disabled="true"` (not native `disabled`) when users need the explanation.**
   Native `disabled` removes the control from Tab order and suppresses hover tooltips on keyboards and touch devices. With `aria-disabled="true"`, the button stays focusable, exposes its state to assistive tech, and lets the user read why it is unavailable. Guard the handler in JavaScript so click, `Enter`, and `Space` do nothing (and use `type="button"` so it never submits a parent `<form>`).
2. **Place sibling actions *outside* the `aria-describedby` target.**
   Screen readers read the referenced element's full text as the disabled control's description. If `"Ask an approver to review"` sits inside that referenced container, screen readers awkwardly read nested button text as part of the `'Approve dieline'` description.

```html
<!-- Good: focusable, plain-language reason, sibling handoff outside aria-describedby -->
<div class="action-group">
  <button
    type="button"
    aria-disabled="true"
    aria-describedby="approve-dieline-reason"
    onClick={blockWhenDisabled}
  >
    <svg aria-hidden="true" width="16" height="16">...</svg>
    Approve dieline
  </button>

  <p id="approve-dieline-reason" class="helper-text">
    Only Print Leads or Approvers can approve dielines.
  </p>

  <button type="button" onClick={openApproverHandoff}>
    Ask an approver to review
  </button>
</div>
```

3. **No dead `<a href>` "disabled links."**
   An `<a href="/billing">` styled grey still announces as an active link and navigates on Enter or middle-click. If a link is truly unavailable, either hide it, omit `href` (using `role="link" aria-disabled="true" tabindex="0"` with navigation suppressed), or—when it represents an action—use a `<button type="button" aria-disabled="true">`.
4. **Use `readonly` only for selectable, copyable values.**
   Put `readonly` on an `<input>` when the user legitimately needs to read, highlight, and copy an existing value (such as a die number or proof URL). Do not use `readonly` to fake a missing permission on a button or turn an entire view-only screen into locked form fields.
5. **Never rely on bare padlock icons or color alone.**
   Pair every lock, check, or dash icon with visible text (or an unambiguous accessible name combining resource + action, e.g., `"Approve dieline — unavailable"`). Ensure disabled helper text and focus rings maintain readable WCAG AA contrast; don't fade explanations to near-invisible grey.
6. **Handle dynamic permission loss and workspace switches cleanly.**
   If a user's role drops mid-session (e.g., temporary elevation expires, SCIM sync runs, or they switch from an Admin workspace to a Viewer workspace in the tenant switcher), keep the active workspace name and current role badge persistently visible, move focus safely to the page heading or status banner (never let it fall to `<body>`), and announce the change calmly via a polite `aria-live="polite"` region.

---

## 5. Avoiding Metadata Leaks

Denial UX and frontend capability flags easily leak information users should not see:

- **Do not leak private admin identities.** Avoid putting individual admin names or email addresses in tooltips or client JSON payloads (e.g., say *"Ask an approver to review"* and let the **server** route the notification to eligible approvers rather than sending every junior designer a list of admin emails).
- **Do not confirm confidential resource existence.** If someone hits a URL for another tenant's dieline, a deleted workspace, or a restricted customer job, return a neutral `"Not found or you don't have access"` state—never `"Job 'Acme Secret Launch' belongs to Tenant B; ask Jane Doe for access."`
- **Do not dump raw scope keys or full role graphs.** Never show `tenant:billing:delete` or unused admin capabilities in primary UI copy or initial client payloads; expose only the minimal plain-language capability flags the current user actually needs to render their permitted screen.

---

## 6. Client-vs-Server Security Boundary

**Hiding a tab, setting `aria-disabled="true"`, hiding routes, and filtering client state are strictly UX—never security.** Any user can unhide DOM nodes, remove attributes in DevTools, or call Presscraft APIs directly.

- **Enforce authorization on every server entry point:** REST/GraphQL/RPC mutations, proof file downloads, signed URLs, export jobs, and handoff endpoints must independently verify authentication, tenant scope, role/policy permissions, separation-of-duties rules, and current resource lifecycle state.
- **Re-check on stale tabs:** If a junior designer's or admin's role changes in another tab (or via SCIM/expiry), the next submit must fail cleanly on the server without applying the mutation. Handle the rejection calmly in the UI—refresh effective permissions, keep safe read context intact where possible, and explain why the action was blocked rather than crashing to a raw 403 dump.
- **Mirror non-escalation:** If Presscraft delegates role administration, never let a user grant permissions they do not hold or elevate themselves—disable/mark ungrantable controls in the UI *and* enforce the rule unconditionally on the server.

---

## Team Guideline Summary

- **Hide** out-of-scope admin areas (`Security & Billing` for floor operators), destructive controls (`Delete tenant`), and anything that would leak restricted structure or resource existence.
- **Disable with `aria-disabled="true"` + visible `aria-describedby` reason** for expected workflow actions (`Approve dieline` for junior designers), with one-off handoff buttons placed **outside** the `aria-describedby` element and clear separation between permission, lifecycle, and plan gates.
- **Render upfront read-only views** for viewer screens (proof screens), saving `readonly` strictly for selectable/copyable field values—and always enforce every rule independently on the server.
