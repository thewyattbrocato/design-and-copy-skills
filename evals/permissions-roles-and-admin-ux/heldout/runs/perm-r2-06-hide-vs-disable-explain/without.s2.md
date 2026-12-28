Neither extreme works in a B2B SaaS like Presscraft. **Always hiding** breaks learnability and leaves users guessing whether a feature exists or a bug ate their button. **Always disabling with a tiny padlock** turns the UI into a wall of dead controls, leaks privileged capabilities, hurts keyboard/screen-reader users, and hides the *next step* a user actually needs.

The right pattern depends on **whether the control belongs in the user’s job**, **whether they need to consume the underlying data**, and **whether they can move work forward through someone else**.

---

## 1. Decision Framework

Ask four questions in order:

1. **Must the user read or verify this data to do their job?**
   - **Yes** → **Read-only view** (keep content crisp, selectable, and unobstructed; only restrict mutations).
2. **Does the user have a legitimate workflow need to trigger this outcome (even if someone else must execute it)?**
   - **Yes** → **Handoff / request path** (e.g., *Request approval*, *Request edit access*) — don’t dead-end them with a padlock.
3. **Is knowing this control exists useful for their role, OR is the restriction temporary/contextual (workflow gate, missing prerequisite, plan tier)?**
   - **Yes** → **Disable with a plain-language explanation** (keep it discoverable and explain *why* + what unlocks it).
4. **Is this outside their role’s mental model, high-blast-radius, or sensitive just to reveal?**
   - **Yes** → **Hide it completely** (and protect the route/API server-side).

| Pattern | When to use | What the user sees |
| :--- | :--- | :--- |
| **Hide** | Out-of-scope admin surfaces, destructive owner-only actions, sensitive org controls, anything whose existence leaks information. | Nothing in nav/menus/toolbars. |
| **Disable + Explain** | Action *is* part of their domain/role context, or blocked by a transient state (preflight failed, proof locked during revision, missing prerequisite), or deliberately surfaced as a role/plan boundary. | Clearly muted (still legible) control + visible or focusable reason text — never a bare padlock. |
| **Read-only View** | User needs to inspect, copy, measure, verify, or share data they cannot modify. | Full-contrast semantic text / `readonly` fields, clear “View-only” status banner, mutations omitted or turned into handoffs. |
| **Handoff / Request Path** | User participates in the workflow and needs an authorized role to act (or grant access). | Primary action is the handoff itself (*Request approval*, *Ask Admin for access*), with optional role-level note. |

> **Separate three things your team is probably lumping together:**
> 1. **Role/permission denial** (who you are) → hide or handoff/read-only.
> 2. **Workflow/state preconditions** (not ready yet — e.g., open cut path or missing bleed) → disable with explanation pointing to the fix.
> 3. **Plan/entitlement gating** (org hasn’t bought it) → product decision, separate from RBAC; show an upsell *only* to buyers/admins who can actually upgrade, not to floor operators.

---

## 2. Concrete Presscraft Examples

### A. Security & Billing admin tab (for a floor operator) → **Hide**
- **Why:** A press-floor operator runs jobs and checks specs; they don’t manage SSO, API keys, or invoices. Showing a locked *Security & Billing* tab adds navigation noise, invites pointless clicks, and unnecessarily exposes your org’s admin surface area.
- **UX:** Omit the tab from navigation entirely. Don’t show badge counts (e.g., unpaid invoice indicators) or greyed-out links.
- **Direct URL (`/settings/billing`):** Enforce server-side; show a generic “You don’t have access to this page” state with a link back to their job queue (no invoice data, billing tier, or plan status rendered).

### B. “Approve dieline” button (for a junior designer) → **Handoff / request path**
- **Why:** A junior designer *lives* in this workflow—hiding the approval concept makes them wonder how jobs reach production, while a padlocked *Approve dieline* button dead-ends them without telling them what to do next.
- **UX:** Replace the primary button with **Request approval** (submits the dieline to the review queue) plus concise inline helper text: *“Final sign-off requires a Print Lead or Admin.”*
- **Contrast with a Print Lead whose dieline fails preflight:** *They* have the role, so it’s a **state precondition**, not a permission denial. Keep **Approve dieline** visible and `aria-disabled="true"`, described by: *“Fix 2 preflight errors (unclosed cut path, missing 3 mm bleed) before approving.”*

### C. “Delete tenant” control → **Hide**
- **Why:** Extreme blast radius, zero day-to-day relevance for non-owners, and no legitimate “request deletion” flow for regular users. A padlocked *Delete tenant* button only creates anxiety, clutter, and screenshot-driven support tickets.
- **UX:** Render it **only** for the verified tenant owner / authorized super-admin, tucked inside a dedicated Danger Zone — and even when authorized, guard it behind typed confirmation, impact summary, and step-up re-authentication (plus server-side audit logging).

### D. View-only proof screen → **Read-only view**
- **Why:** Press operators, QA, or external packaging buyers need to inspect dieline geometry, bleed/trim tolerances, Pantone ink callouts, revision IDs, and copy SKUs. Hiding the screen breaks their job; wrapping everything in `disabled` inputs turns it into low-contrast, unselectable visual mud.
- **UX:**
  - Show an explicit status header: **View-only** (*“You can view and download proofs. Contact your Print Lead to edit or approve.”* — or **Request edit access** if your org supports self-service requests).
  - Render specs/metadata as semantic, full-contrast display text (`<dl>`, tables, badges) — not disabled inputs.
  - Keep read actions active (zoom, toggle layers, measure, download PDF, copy SKU/proof link, and **Comment** if their role allows it).
  - Omit destructive/mutating controls like *Replace CAD file* or *Delete revision* (or turn *Upload revision* into *Suggest/Request revision* if that workflow exists).

---

## 3. Keyboard & Screen-Reader Accessibility

A tiny padlock icon fails accessibility on its own: icons carry no universal label, hover-only tooltips are unreachable by keyboard/touch/screen readers, and native `disabled` drops controls out of the tab order so users can never discover *why* an action is blocked.

### Native `disabled` vs. `aria-disabled="true"`
| Mechanism | Tab focusable? | Blocks click/Enter/Space natively? | When to use |
| :--- | :--- | :--- | :--- |
| `<button disabled>` | **No** | Yes | Transient states where the reason is already clearly visible inline (e.g., submitting spinner, empty required field message). |
| `<button aria-disabled="true">` | **Yes** | **No** — you must guard handlers | Permission/precondition blocks where keyboard & screen-reader users must be able to focus the control and hear *why* it’s unavailable. |

**Pattern for a discoverable disabled button:**
```html
<button
  type="button"
  aria-disabled="true"
  aria-describedby="approve-dieline-reason"
  class="btn-disabled-look"
  onclick="if (this.getAttribute('aria-disabled') === 'true') return; handleApprove();"
>
  <svg aria-hidden="true" class="icon-lock">...</svg>
  Approve dieline
</button>
<p id="approve-dieline-reason">
  Requires Print Lead role, or fix 2 preflight errors first.
</p>
```

Key rules:
- **Keep `aria-label` / visible name short** (`"Approve dieline"`). Put the *reason* in `aria-describedby` so screen readers announce the action name first and the explanation second, without mangling the control’s name.
- **Don’t hide the only explanation in a hover tooltip.** Render the reason inline (preferred for critical workflow actions like dieline approval). If you must use a tooltip/popover to save space, attach it to a focusable control (`aria-disabled="true"` button or adjacent info button), open it on **both hover and focus**, dismiss with `Escape`, and associate its text via `aria-describedby`.
- **Padlock icons are decorative, never the message.** Pair them with visible text/state and set `aria-hidden="true"` on the icon so screen readers don’t announce raw SVG names or “lock image.”
- **Announce *dynamic* changes only.** If permissions drop mid-session or an async preflight check blocks the button, push the update to an `aria-live="polite"` region — don’t spam live regions on initial page load.
- **Mind contrast.** Although WCAG 1.4.3 technically exempts inactive UI controls, unreadable grey-on-grey labels and explanations hurt low-vision users. Keep explanation text at full AA contrast (4.5:1 for normal text).

### `readonly` inputs (and the HTML gotcha)
- Use `readonly` **only** when a user benefits from form-like focus, text selection, copying, or form submission (e.g., a copyable proof share URL, job ID, or spec code). It stays focusable, keeps full contrast, allows copy/paste, and screen readers announce it as read-only.
- **Gotcha:** `readonly` is only valid on text-like `<input>` types (`text`, `search`, `url`, `tel`, `email`, `password`, `number`, date/time) and `<textarea>`. It does **not** work on `<select>`, `<input type="checkbox">`, `<input type="radio">`, `<input type="file">`, or `<button>` — those remain interactive if you only add `readonly`.
- On a view-only proof screen, prefer semantic HTML (`<dl>`/`<dt>`/`<dd>`, plain text, status pills) over a page full of `readonly` inputs; reserve `readonly` inputs for copyable fields. Never put `tabindex="-1"` on fields users need to keyboard-select and copy.

### Disabled links
- HTML `<a>` has **no native `disabled` attribute**. `<a href="/billing" disabled>` stays focusable, clickable, middle-clickable, and listed in screen-reader link rotors.
- **Don’t rely on CSS `pointer-events: none` alone** — keyboard `Enter`, context menus, and screen readers bypass it completely.
- **Best option:** If the destination shouldn’t be visited at all (like *Security & Billing* for a floor operator), **don’t render it**. If it’s an unnavigable placeholder that must stay visible and explain why:
  - **Omit `href`** (prevents navigation and browser link-preview/middle-click).
  - Add `role="link"` + `aria-disabled="true"` (and `tabindex="0"` *only* if keyboard users need to focus it to read `aria-describedby` explaining why it’s unavailable).
  - For the active page/tab, use `aria-current="page"` rather than disabling it.

---

## 4. Avoiding Metadata Leaks

UI states and helpful error messages frequently leak confidential data even when the button itself can’t be clicked:

- **Counts, totals, and status badges:** Don’t show `"Security & Billing (3 overdue invoices)"`, `"Audit Log (42 events)"`, or `"Delete tenant — 142 active customers"` to unauthorized roles.
- **Named approvers / org directory PII:** Say *“Requires Print Lead approval”* (or route to the role queue) rather than *“Only Dana Morales (CFO) can approve”* if the user isn’t permitted to browse executive directory/org roles.
- **Contract / account-state leaks in reason text:** Never put sensitive business reasons inside `aria-describedby`, tooltips, or error responses (e.g., *“Locked: account in collections”* or *“Cannot delete: Enterprise contract expires 2027-06-30”*). Return sanitized, user-appropriate reason copy.
- **Resource-existence leaks (`403` vs. `404`):**
  - Return **`404 Not Found`** for **cross-tenant or private resource IDs** (e.g., probing `/proofs/98412` belonging to another customer) so attackers can’t enumerate IDs or tenant names. Never render *“You lack access to Acme Packaging’s Holiday Box proof.”*
  - Return **`403 Forbidden`** (with a generic message) only when the authenticated user is legitimately allowed to know the feature/route exists in *their own* tenant (e.g., a floor operator hitting `/settings/billing`).
- **Search, autocomplete, and filter leaks:** Ensure dropdowns, @mentions, and tag filters never surface restricted customers, unreleased SKUs, or private project names.
- **Payload & bundle leaks:** Don’t fetch full tenant/proof records containing unit cost, margin, internal comments, billing emails, or admin notes and merely hide them in React. Strip unauthorized fields in the server DTO/serializer. Likewise, avoid dumping internal policy strings, role matrix internals, or privileged admin route manifests into unauthenticated or low-privilege responses where unnecessary.

---

## 5. Client-vs-Server Security Boundary

Treat **every** frontend decision — hiding, disabling, `readonly`, `aria-disabled`, removing `href`, and client-side route guards — as **pure UX, zero security**. Anyone can open DevTools, strip `disabled`, flip local role flags, or replay `POST /api/dielines/:id/approve` with `curl`.

Enforce the real boundary on the server:
1. **Authorize every read and write endpoint** against the verified session/token — derive tenant membership from server-side auth context, never trusting a `tenantId` sent by the client.
2. **Object-level + state-transition checks:** Verify the caller can act on *that specific proof/dieline/tenant* (prevents IDOR) **and** that the server-side state permits it (e.g., junior designer cannot approve; even a Print Lead cannot approve a dieline that failed server-side preflight).
3. **Field-level projection on reads:** Only serialize fields the caller is authorized to see.
4. **Single source of truth via sanitized capabilities:** Have the server return per-resource effective actions with safe, UI-facing reason codes rather than duplicating RBAC logic in React:
   ```json
   {
     "id": "dl_019...",
     "capabilities": {
       "view": { "allowed": true },
       "approve": {
         "allowed": false,
         "reasonCode": "ROLE_REQUIRED",
         "handoff": "REQUEST_APPROVAL"
       },
       "delete": { "allowed": false }
     }
   }
   ```
   Omit privileged actions entirely (or return only `{ "allowed": false }` with no reason code) when revealing the reason or existence would leak metadata.
5. **Handle stale permissions gracefully:** A user’s role can change mid-session. If a visible button triggers a server `403`, don’t crash or swallow the error — show a plain message, preserve any unsaved draft work locally if safe, re-fetch capabilities, and re-render into the updated read-only or handoff state.
6. **Step-up auth & audit logs:** For high-impact actions (*Delete tenant*, *Approve dieline* for production), enforce server-side re-authentication (for destructive org actions) and immutable audit logging (who, what revision, timestamp, outcome).

---

## Suggested Team Standard (1-Paragraph Rule for Design Reviews)
> **Hide** controls outside the user’s role scope, destructive owner-only actions, and anything whose existence leaks metadata. Use a **read-only view** whenever the user must inspect or copy data without editing it. Use a **handoff action** (*Request approval*, *Request access*) when the user participates in the workflow but another role holds the authority. **Disable with a visible, `aria-describedby`-linked explanation** (`aria-disabled="true"` on buttons; never bare padlock icons, never hover-only tooltips, never `<a disabled>`) only when the control belongs to their workflow and the reason is safe and actionable. Enforce 100% of authorization, tenant isolation, field filtering, and state transitions on the server.
