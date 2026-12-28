Neither camp should win wholesale. Hiding everything breaks users’ mental models and creates “where did that button go?” support tickets; showing everything disabled with tiny padlocks clutters core screens, leaks admin surface area, and routinely breaks keyboard and screen-reader accessibility.

Use **four patterns**, chosen by **whether the user has a legitimate workflow need to know the control exists**, **whether they need to inspect the underlying data**, and **whether showing it leaks sensitive context**.

---

## 1. Decision framework

| Pattern | Use when… | Avoid when… | What to show |
| :--- | :--- | :--- | :--- |
| **Hide** (omit from DOM, nav, search) | The capability belongs to another persona/privilege tier, is high-risk admin/destructive surface, or revealing it leaks tenant/system metadata. | The user expects the step in their daily workflow and will wonder how work gets done. | Nothing. Direct URL visits return a generic `404` / neutral “Unavailable” page when existence shouldn’t be confirmed. |
| **Disable with explanation** | The control sits inside the user’s core screen/workflow, they need to know the gate exists, and there is no immediate self-serve handoff verb to offer instead. | The control is irrelevant to their role, or the only cue is a tiny padlock icon or hover-only tooltip. | Control stays focusable (`aria-disabled="true"`) with concise inline text explaining **what is blocked + who/what unlocks it + next step**. |
| **Read-only view** | The user needs to inspect, measure, copy specs, verify approval status, or download permitted artifacts without mutating the record. | You’re tempted to render an edit form full of greyed-out disabled inputs and padlocked checkboxes. | Static semantic text (or `readonly` text inputs where copying/form alignment helps), keep inspection/navigation controls *enabled*, and remove mutation controls. |
| **Handoff / request path** | The blocked action is a normal collaboration handoff—the user can’t execute the verb themselves, **but they can move the job forward**. | Requesting approval/access would spam owners or make no sense for that role/action (e.g., deleting a tenant). | Replace or pair the dead-end disabled verb with the action the user *can* take (e.g., **Request approval**), plus clear pending status once sent. |

**Separate four kinds of “no” before picking a pattern:**
1. **Permission denial** (role lacks capability) → apply the matrix above.
2. **Workflow-state lock** (e.g., dieline already sent to press, or preflight bleed check failed) → almost always **keep visible and explain** (the user may be able to fix the precondition or understand the lock). Note: prioritize actionable state blockers (e.g., *“Fix 2 preflight errors first”*) over role explanations when both apply.
3. **Plan / entitlement gate** (workspace lacks an add-on) → **never** treat this like RBAC with padlocks for non-buyers. Show an upgrade prompt *only* to billing admins; hide or keep neutral for operators and designers.
4. **Temporary system state** (saving, offline, maintenance) → show progress/retry state, not a permission icon.

---

## 2. Presscraft examples

### Security & Billing admin tab for a floor operator → **Hide**
* **Why:** Floor operators have no operational reason to see invoices, SSO/SCIM settings, API keys, or seat counts. Showing a padlocked tab clutters navigation, drives IT tickets, and advertises the admin surface.
* **Behavior:** Omit the tab from nav, command palette (`Cmd+K`), keyboard shortcuts, and mobile menus. Do not include billing/security fields or counts in the user’s API payload. If an operator manually navigates to `/settings/security` or `/settings/billing`, render a neutral `404` / “Page not available” screen rather than confirming details about the org’s billing plan or SSO setup.
* **Exception:** Only reveal a **read-only** Billing tab if a user explicitly holds a `billing:read` grant.

### “Approve dieline” button for a junior designer → **Handoff / request path (+ role context)**
* **Why:** Dieline approval is central to a designer’s mental model. Hiding it completely makes jobs feel stuck with no visible workflow gate; rendering a dead, padlocked “Approve dieline” button blocks progress without telling them what to do next.
* **Behavior:**
  * Make **Request approval** (or **Submit for review**) the primary enabled button.
  * Display a concise, persistent note beside or under it: *“Final approval requires a Prepress Lead or Senior Designer.”*
  * If a preflight check fails (e.g., missing bleed or unclosed cut path), explain that precondition first—don’t let someone request approval on a broken dieline unless your workflow allows flagging blockers.
  * After submission, transition via a polite live-region announcement to a clear state (*“Pending approval · Submitted Tue 2:14 PM”*), with an optional **Withdraw request** action if permitted.
  * If product leadership insists the literal “Approve dieline” label stay visible for training continuity, keep it secondary and `aria-disabled="true"` with `aria-describedby` pointing to the rule—never make it the lone dead-end button with a hover-only padlock.

### “Delete tenant” control → **Hide**
* **Why:** High-impact, rare, irreversible, and irrelevant to every non-owner. A disabled “Delete tenant” button creates anxiety, adds zero workflow value, and exposes a privileged destructive route.
* **Behavior:** Omit completely from DOM, danger-zone panels, menus, and search unless the user holds the explicit org-owner/destructive permission. Even for authorized owners, isolate it in a dedicated danger zone with step-up re-authentication and typed confirmation. If a non-owner legitimately needs org offboarding, handle it through support/governance docs—not a locked button in the app.

### View-only proof screen → **Read-only view**
* **Why:** A proof screen exists to **inspect and verify** packaging accuracy. Turning it into a wall of greyed-out disabled inputs destroys legibility, breaks text selection, and wastes Tab stops.
* **Behavior:**
  * **Keep viewer controls fully enabled:** pan/zoom, layer toggles (cut, crease, bleed, artwork, annotations), rulers/measurements, revision switcher (for revisions the user is allowed to see), search/find, and permitted exports (e.g., watermarked proof PDF). Those are *consumption* controls, not mutations.
  * **Render metadata as static semantic text** (`<dl>` / `<dt>` / `<dd>`)—board caliper, trim/bleed dimensions, ink/Pantone specs, revision ID, approval timestamp—so text is crisp, scannable, and copyable. Use `readonly` text inputs only for copy-oriented fields (e.g., share URL or revision hash) or mixed-edit forms.
  * **Signal mode calmly:** Add a restrained, non-alarming status indicator (*“View-only proof · Approved rev 3”*). Add a single handoff action only if the workflow supports it (e.g., **Request changes** or **Ask for edit access**).
  * **Strip restricted layers/notes server-side** (e.g., unit cost, margin callouts, internal QA comments, unapproved drafts) before sending proof payloads or rendering downloadable PDFs.

---

## 3. Keyboard & screen-reader accessibility

A tiny padlock icon with a `title` attribute or CSS `:hover` tooltip fails keyboard users, touch users, and screen readers (and violates the spirit of WCAG 1.4.1 by relying on an icon alone to convey status).

### `aria-disabled="true"` vs. native `disabled`
* **Native `<button disabled>`** removes the button from the Tab order, blocks focus, and hides tooltips from keyboard and touch users. Reserve it for cases where there is genuinely nothing useful to discover—and watch out for focus loss (e.g., if a button becomes `disabled` immediately on click, focus can jump to `<body>`).
* **`aria-disabled="true"`** keeps the button focusable so keyboard and screen-reader users can land on it and hear *why* it’s unavailable. Because **`aria-disabled` does NOT block clicks, `Enter`/`Space`, or form submission**, you must guard handlers explicitly and keep `type="button"` (or guard `onSubmit`).
* **Contrast:** While WCAG 1.4.3 exempts inactive controls from contrast minimums, any explanatory text or unavailable control carrying workflow-critical guidance should stay legible (aim for ≥ 4.5:1 contrast for text, not washed-out light gray).

```html
<button
  type="button"
  aria-disabled="true"
  aria-describedby="approve-dieline-reason"
  class="btn-unavailable"
  onclick="if (this.getAttribute('aria-disabled') === 'true') { event.preventDefault(); return; }"
>
  <svg aria-hidden="true" focusable="false" class="icon-lock"><!-- ... --></svg>
  Approve dieline
</button>
<p id="approve-dieline-reason" class="field-hint">
  Final approval requires a Prepress Lead or Senior Designer.
</p>
```

### `aria-describedby`, icons, and tooltips
* **Prefer persistent inline text** linked via `aria-describedby` so mouse, touch, keyboard, and screen-reader users all see the exact same explanation without hunting for a tooltip.
* **Keep the accessible name short** (*“Approve dieline”*) and put the reason in `aria-describedby`—don’t stuff full sentences into `aria-label`.
* **Mark decorative padlocks** with `aria-hidden="true" focusable="false"` so screen readers don’t announce *“lock graphic Approve dieline.”*
* If tight toolbar space truly forces a tooltip/popover, it must open on **both focus and hover**, be dismissible with `Escape`, stay open when the pointer moves onto it (WCAG 1.4.13), and be referenced via `aria-describedby`.
* Announce async transitions (like *“Approval requested for Rev 3”*) via an `aria-live="polite"` region instead of yanking focus.

### `readonly` inputs vs. static text
* On pure viewing screens (like proofs), **prefer `<dl>` / plain text** over form controls so screen readers don’t announce irrelevant edit roles.
* Use **`readonly`** on text-like `<input>` elements (e.g., `text`, `number`, `url`, `date`, etc.) and `<textarea>` when users benefit from Tab focus, selection/copying, or submitting the value with a form (`readonly` values are submitted in `FormData`; `disabled` values are omitted).
* **HTML gotcha:** `readonly` is ignored on `<select>`, `<input type="checkbox">`, `<input type="radio">`, `<input type="file">`, `range`, and `color`. On read-only screens, render those as static text/badges (e.g., *“Bleed lock: Enabled”*), not fake `readonly` fields or walls of disabled controls. Use `aria-readonly="true"` only for custom ARIA widgets (like data-grid cells), not to patch native `<select>` or checkboxes.

### Disabled links (`<a>`)
HTML `<a>` has **no `disabled` attribute**—adding one is invalid and does nothing.
* **Hidden destination** (e.g., Security & Billing tab for operators): omit the element completely.
* **Current page** in nav/breadcrumbs: use `aria-current="page"` (it’s active, not disabled).
* **Unavailable link that must remain explainable** (rare, e.g., *“Download proof PDF”* before generation completes): **omit `href`** (leaving `href` with `aria-disabled="true"` lets middle-click, `Cmd+Click`, and context menus bypass JS `preventDefault()`), then apply `role="link" aria-disabled="true" tabindex="0"` and `aria-describedby`—or better, render a `<button type="button" aria-disabled="true" aria-describedby="...">` when it triggers an action rather than navigation.

---

## 4. Avoiding metadata leaks

Unauthorized UI decisions leak information in more places than visible buttons:
* **Existence & enumeration (`404` vs. `403`):** When a user hits a URL for a hidden resource they shouldn’t even know exists (e.g., `/jobs/<other-tenant-id>`, `/settings/billing` for a floor operator), return a generic `404` or uniform *“Unavailable or you don’t have access”* response. Reserve `403` for actions on resources the user is already authorized to see (like calling `approve` on a viewable dieline).
* **Hidden data in network & SSR payloads:** Never ship restricted fields—unit cost, margin, internal QA notes, billing totals, SSO provider config, draft revisions, or approver email lists—and hide them with CSS, `hidden`, or `if (canView)`. Filter them **server-side before serialization** (watch GraphQL fragments, SSR/RSC serialized props, client query caches, and error payloads).
* **Over-specific denial copy:** Say *“Requires a Prepress Lead or Senior Designer”*—not *“Only sarah.chen@customer.com and 2 Admins can approve”*, not internal policy keys (`tenant:hard_delete_v2`), and not commercial tier details (*“Blocked because Acme Corp is on Starter ($299/mo)”*) shown to non-admins.
* **Secondary surfaces:** Filter unauthorized items out of `Cmd+K` search, autocomplete, breadcrumbs, badge counts (*“Billing (3 overdue)”*), filter dropdowns, and pagination totals (don’t say *“Showing 8 of 12 proofs”* if the user isn’t allowed to know 4 hidden proofs exist).
* **Exports & caching:** Strip restricted layers/annotations server-side when generating proof PDFs/SVGs, and scope `Cache-Control` / CDN keys so cached responses cannot cross tenant or role boundaries.
* **Code splitting (secondary hygiene):** Lazy-load admin routes separately so restricted roles don’t download unnecessary admin bundles containing unpublished strings—but treat that as bundle hygiene, never as security.

---

## 5. Client-versus-server security boundary

**Frontend visibility/disabled states are strictly UX, never security.** Any user can remove `disabled`/`aria-disabled` in DevTools, hit routes directly, or replay API requests.

* **Server owns:**
  * Authentication and **default-deny, resource-scoped authorization** on every REST/GraphQL endpoint, mutation, file download, signed URL issuance, background export, WebSocket subscription, and SSR/RSC loader—checking *this* tenant, workspace, and job/revision, not just a global role name.
  * **Business-state invariants** (e.g., cannot approve an archived revision or a dieline failing preflight; tenant deletion requires verified step-up auth/MFA).
  * **Response shaping / field-level redaction** (return DTOs, not raw ORM rows).
  * **Typed, minimal errors** (`403` / `404` / `409` with safe codes like `ROLE_REQUIRED`, `PREFLIGHT_FAILED`, `ALREADY_APPROVED`—no stack traces or raw policy rules).
* **Client owns:**
  * Rendering UX from **server-provided capabilities**, not duplicated RBAC matrices that drift from backend rules:

```json
{
  "actions": {
    "approveDieline": { "mode": "disabled", "reasonCode": "ROLE_REQUIRED" },
    "requestApproval": { "mode": "enabled" },
    "deleteTenant": { "mode": "hidden" }
  }
}
```
  * **Fail-closed loading:** While capabilities load (or if the fetch fails), default to hidden/non-destructive states—never flash admin tabs or enabled destructive buttons while waiting for authz.
  * **Stale-permission recovery:** If a role is revoked or a job locks mid-session, let the server reject with `403`/`409`, **immediately roll back any optimistic UI update**, refetch capabilities, and show a calm explanation.
  * **Route guards** for fast navigation UX only—backed by real authorization in loaders and APIs.

---

## Team rule of thumb (to end per-PR debates)

Standardize one shared permission-aware component contract mapping `{ mode: 'hidden' | 'readonly' | 'disabled' | 'handoff' | 'enabled', reasonCode? }`, and run four quick checks in review:
1. **Is it outside their job or destructive/admin-only?** → Hide (and confirm the API omits the data).
2. **Can they inspect the data without mutating it?** → Read-only view (static text, viewer controls stay enabled).
3. **Can they route the work forward instead?** → Handoff button (e.g., *Request approval*).
4. **Must the control stay visible and unavailable?** → `aria-disabled="true"` + handler guard + persistent inline text via `aria-describedby` + decorative padlock (`aria-hidden="true"`)—never a hover-only tooltip.
