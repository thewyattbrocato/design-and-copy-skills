Neither camp is right as a blanket rule. **Hiding everything** breaks users' mental models ("Where did Approve go? Is the app broken?"), while **putting a padlock on everything** clutters screens with irrelevant controls, exposes sensitive org features, and fails keyboard and screen-reader users who can't tell *why* something is locked or what to do next.

Replace the "hide vs. padlock" debate with a **four-pattern decision rule** based on workflow relevance, metadata sensitivity, and whether a useful next step exists.

---

### 1. The Decision Framework

| Pattern | Use when… | Do **not** use when… |
| :--- | :--- | :--- |
| **Hide completely** | The feature is outside the user's job, high-blast-radius/owner-only, rare, **or** revealing its existence leaks sensitive tenant/security info. | The user expects the action in their workflow and will think the app is buggy or search for it. |
| **Disable with explanation** | The control belongs to the user's mental model, knowing it exists is safe, *and* the user needs to learn why it's blocked (role gap, unmet state, missing prereq) — **never** a bare padlock. | It's an unrelated admin/billing screen, or you have no honest, safe explanation to show. |
| **Read-only view** | The user needs to **inspect, verify, measure, or copy** data without editing it. | You'd otherwise render a wall of greyed-out form inputs that look broken or unselectable. |
| **Handoff / request path** | The user can't perform the action directly, **but** someone else in the org can unblock them (approval, edit access, sign-off). Pairs well with disabling or read-only views. | There is no real workflow to grant access or delegate the action. |

**Three fast tie-breakers:**
1. *Does this user reasonably look for this control to do their job?* If no → **hide**.
2. *Does showing it reveal privileged state, security posture, or another role's internal actions?* If yes → **hide**.
3. *If they can't act, can they inspect it or hand it off?* Prefer **read-only** or **request/handoff** over a dead-end disabled button.

*(Note: **plan/tier upsells** are a separate product decision from role permissions. Don't put a padlock-and-upgrade banner on RBAC restrictions for users who can't change billing.)*

---

### 2. Concrete Presscraft Examples

| Scenario | Recommended pattern | Why & exact behavior |
| :--- | :--- | :--- |
| **Security & Billing** admin tab (floor operator) | **Hide completely** | Irrelevant to press-floor work; showing it adds nav noise and advertises sensitive surfaces (SSO, audit logs, billing state). Also block the route server-side and return a safe redirect or generic 404/access-denied page if deep-linked. |
| **'Approve dieline'** button (junior designer) | **Disable with explanation + handoff path** | Junior designers work directly in the dieline approval workflow — hiding the button makes them wonder if approvals are broken or if the proof is stuck. Show the button as `aria-disabled="true"` with clear inline/focusable copy (*"Requires Lead Designer or QA Manager role"*), and pair it with an active primary handoff button: **"Request approval"** (which assigns/notifies an eligible approver group or opens a review queue). Keep the state-based distinction clear too (*"Blocked until bleed and fold checks pass"* vs. role restriction). |
| **'Delete tenant'** control (anyone below org owner) | **Hide completely** | Extreme blast radius, ultra-rare, and irrelevant to 99% of users. A disabled "Delete tenant" button creates anxiety, adds zero workflow value, and exposes destructive org-admin controls to non-owners. |
| **View-only proof screen** (client reviewer, operator, or junior after lock) | **Read-only view (+ optional handoff)** | Do **not** wrap the whole screen in disabled inputs. Render proof metadata (dimensions, dieline tolerances, SKU, bleed, spot colors) as semantic text (`<dl>`) or `readonly` fields where copy/paste helps. Leave safe actions **enabled**: zoom, pan, measure, toggle layers, download PDF proof, and add comments (if allowed). Show a clear status badge (*"View only — approved proof"* or *"View only — ask a Project Owner for edit access"*) and, where supported, a **"Request edit access"** or **"Request new revision"** action. |

---

### 3. Keyboard & Screen-Reader Accessibility

The "tiny padlock icon on a `disabled` control" pattern fails accessibility in several ways:

- **Use `aria-disabled="true"` instead of native `disabled` when the user needs an explanation.**
  - Native `disabled` removes a `<button>` from the Tab order, suppresses click/hover events in most browsers, and prevents keyboard users from focusing the control to trigger a tooltip explaining *why* it's locked.
  - `aria-disabled="true"` keeps the button focusable via Tab so users can discover the state and read the explanation. **Crucial caveat:** `aria-disabled="true"` does *not* block interaction—your click/submit/key handlers must check `if (isLocked) return;` and prevent side effects.
  - Only use native `disabled` when no explanation is needed (e.g., an empty submit during a transient loading state with an accompanying status announcement).
- **Wire explanations with `aria-describedby` (never hover-only tooltips).**
  - Point `aria-describedby` at visible inline helper text (preferred—works on touch, narrow screens, and zoom) or a popover/tooltip that appears on **both** focus and hover and is dismissible, hoverable, and persistent (WCAG 1.4.13).
  - Never hide the only copy of the explanation in `sr-only` text—sighted keyboard users need it too.
- **Padlock icons and contrast:**
  - Make a padlock icon `aria-hidden="true"` when text/ARIA already conveys the locked state, and **never** use a padlock or muted color alone to indicate why a control is blocked.
  - While WCAG exempts *inactive* controls from contrast rules, your **explanatory copy and handoff link/button are active info** and must meet standard contrast (≥ 4.5:1 for normal text).
- **`readonly` inputs vs. `disabled` inputs (and plain text):**
  - On a proof view, `readonly` keeps text fields focusable, selectable, and copyable (vital for job IDs, die specs, and tolerances) and announces them as read-only—whereas `disabled` prevents selection/copying in many browsers and skips Tab focus.
  - **Two HTML gotchas:** (1) `readonly` inputs **are still submitted** in native `<form>` posts (unlike `disabled`), and (2) `readonly` only works on text-like `<input>`s and `<textarea>`, **not** on `<select>`, checkboxes, or radios. For non-text fields or pure inspection screens, render semantic plain text (`<dl>` / `<dd>`) with a copy button if helpful.
- **Disabled links (`<a>`):**
  - HTML has **no native `disabled` attribute on `<a>`**—browsers ignore it.
  - Best option: **hide the link**, or render plain non-interactive text with a short reason if the item must remain in a list/table.
  - If the link must stay focusable in a navigation menu or toolbar to explain why it's blocked: remove `href` (so it cannot navigate or be opened in a new tab), and add `role="link"`, `aria-disabled="true"`, `tabindex="0"`, and `aria-describedby` pointing to the reason.

```html
<!-- Accessible locked action + real handoff -->
<div class="action-group">
  <button
    type="button"
    aria-disabled="true"
    aria-describedby="approve-dieline-reason"
    class="btn-disabled"
    onclick="if (this.getAttribute('aria-disabled') === 'true') return; approveDieline();"
  >
    <svg aria-hidden="true" class="icon-lock">...</svg>
    Approve dieline
  </button>

  <button type="button" onclick="openRequestApproval()">
    Request approval
  </button>

  <p id="approve-dieline-reason" class="helper-text">
    Lead Designer or QA Manager role required to approve.
  </p>
</div>

<!-- Read-only copyable proof spec (text input only) -->
<label for="die-tolerance">Die-cut tolerance (mm)</label>
<input id="die-tolerance" type="text" value="±0.25" readonly />

<!-- Disabled link pattern (when you can't simply hide or render plain text) -->
<a
  role="link"
  aria-disabled="true"
  tabindex="0"
  aria-describedby="audit-export-reason"
>
  Export press log
</a>
<span id="audit-export-reason">Available after the proof is approved.</span>
```

---

### 4. Avoiding Metadata Leaks

Showing a control—or explaining why it's hidden—can accidentally leak sensitive information:

- **Don't expose privileged state or counts** in disabled UI or banners: e.g., *"Billing overdue (3 failed invoices)"*, *"SSO enforced via Okta"*, or *"12 security alerts"* on screens a floor operator shouldn't see.
- **Don't leak people's names, emails, or internal org charts** unless the user already has directory access. Prefer role-based wording (*"Ask an Organization Owner"*) over named individuals (*"Contact Sarah Chen, Owner"*).
- **Avoid leaking internal policy names, raw permission keys, or feature flags** in UI strings, client error messages, or DOM attributes (keep `"Requires Lead Designer role"` rather than `"Missing perm: tenant:dieline:approve_override_v2"`).
- **Watch network payloads, not just the DOM.** Don't fetch restricted admin data and merely hide the tab in React, and don't return full RBAC policy dumps or other users' roles to the browser. Return **scoped capability flags** for the current user and resource.
- **404 vs. 403 for cross-tenant or private URLs:** If a user guesses a proof or tenant URL they shouldn't know exists, return **`404 Not Found`** so the response doesn't confirm the resource exists. Reserve **`403 Forbidden`** for known, in-scope actions (e.g., an approval button clicked after a permission change).

---

### 5. Client-vs-Server Security Boundary

**UI visibility (hidden, disabled, or read-only) is purely UX — never security.** Anyone can inspect the bundle, remove `disabled`/`aria-disabled`, alter React state, or send a direct `curl`/`fetch` request.

- **Server owns enforcement:** Every read, write, and export endpoint must enforce authentication, tenant scoping (IDOR protection), RBAC/ABAC checks, and workflow state rules (e.g., blocking self-approval or approving an incomplete proof) regardless of what the client rendered.
- **Single source of truth for capabilities:** Have the server return action-level capabilities *and* a safe, display-ready reason code alongside the resource, so frontend rules don't drift from backend policy:
  ```json
  {
    "id": "proof_8491",
    "status": "in_review",
    "capabilities": {
      "approve": { "allowed": false, "reason": "role_required" },
      "requestApproval": { "allowed": true },
      "edit": { "allowed": false, "reason": "role_required" },
      "delete": { "allowed": false, "hidden": true }
    }
  }
  ```
- **Handle mid-session revocation gracefully:** Treat client capabilities as a snapshot. If an admin revokes a designer's approval role while the proof tab is open, the backend rejects the call with `403`, and the UI refreshes capabilities, disables the button with an explanation, and surfaces a clear message without crashing or losing comments/work.

---

### Suggested PR Checklist for Presscraft

Before locking or hiding a control, answer four questions:
1. **Visibility:** Is this part of the user's job *and* safe to reveal without leaking org/security/tenant metadata? If no → **hide** (and block the route).
2. **Alternative:** Can they inspect data (**read-only view**) or trigger someone else (**handoff/request path**) instead of hitting a dead end?
3. **A11y:** If locked and visible, does it use `aria-disabled="true"` (with guarded handlers), visible `aria-describedby` copy (not hover-only, ≥ 4.5:1 contrast), and avoid native `disabled` on `<a>` or copyable specs?
4. **Security:** Does the API enforce the exact same rule (returning `404` where existence is sensitive, `403` otherwise) with no unauthorized data in the response?
