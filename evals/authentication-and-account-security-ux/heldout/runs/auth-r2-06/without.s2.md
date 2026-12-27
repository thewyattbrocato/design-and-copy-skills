## Decision 1: Where to Prompt Passkey Setup

**Pick:** **(c) after forgotten-password recovery** (primary) and **(b) after account creation** (secondary, optional/skippable).  
**Drop:** **(a) before “Pay permit fee”** and **(d) mandatory modal on every sign-in.**

| Option | Decision | Why | Guardrail if shipped |
| :--- | :--- | :--- | :--- |
| **(c) After password recovery** | **Pick (Primary)** | Highest motivation and lowest interruption cost. Users just felt password friction, their identity was already verified, and they finished the sub-flow. | Keep it skippable, one screen, with a plain-language warning for shared devices (*“Only use a passkey on a device you use regularly”*). |
| **(b) After account creation** | **Pick (Secondary, optional)** | Clean slate with no legacy password habit—strong for repeat contractors. Needs to stay optional so one-time homeowners don’t stall during onboarding. | Verify email **first** so a passkey isn’t bound to a typoed address. Offer a clear **Skip / Use password** button so homeowners can start their permit immediately. |
| **(a) Before “Pay permit fee”** | **Drop** | Worst possible moment to interrupt. Users have a card or routing number out under time pressure; an unexpected security prompt looks like a payment hurdle or risks fear of losing the application. | If you want to surface it near checkout at all, restrict it to a quiet, dismissible link on the **post-payment confirmation** screen—after the receipt is issued. |
| **(d) Mandatory modal on every sign-in** | **Drop** | Hostile to shared office PCs, aging job-site laptops, permit expediters, and one-time homeowners. Forces people to bind passkeys to the wrong machine, drives city helpdesk calls, and risks accessibility/device lockouts. | Never hard-block residents/homeowners. If leadership ever mandates phishing-resistant auth for high-privilege roles, use a staged migration with advance notice and fallback authenticators (e.g., security key or TOTP), not a surprise sign-in wall. |

### Two gaps worth covering outside those four options
- **Existing contractors who never reset their password:** They won’t hit (b) or (c). Give passkeys a permanent home under **Account → Security**, plus at most a small, dismissible dashboard banner (*not* a modal) after a few password sign-ins.
- **Recovery and shared-device design:** Never remove password/email fallback completely—a contractor who breaks their phone on a job site still needs access the next day. For contractor firms, support separate team-member accounts rather than expecting one shared office login to use biometrics.
- **Copy rule:** Frame it around convenience (*“Sign in with your face, fingerprint, or device PIN next time”*) with an equally visible **Not now** button—avoid guilt copy like *“No, keep my account less secure.”*

---

## Decision 2: 30-Minute Timeout Without Losing 45+ Minute Applications

### Core Principle
**Decouple the authenticated session from the permit draft.** A 30-minute timeout should close *access* (viewing PII, editing, paying, submitting) on an unattended device—it must never discard the user’s work.

### 1. Define what counts as “activity” (so active work never times out)
Many portals falsely time out people who spend 45 minutes completing a long form because the timer only resets on page navigation or button clicks.
- **Reset the 30-minute server-side timer** on genuine user interaction (`keydown`, `input`, `change`, `pointerdown`, section navigation, active file upload progress, or clicking **Stay signed in**), sent via a throttled keepalive request (e.g., at most once per minute while active).
- **Do not reset the timer** on automated background autosaves, hidden-tab polling, or incidental server fetches.
- **Sync across browser tabs** using a shared `lastActivityAt` / `expiresAt` timestamp via `BroadcastChannel` or a `storage` event (no PII stored). That way, working on Permit A in Tab 2 keeps Tab 1 alive, and dismissing the warning in one tab dismisses it everywhere.
- **Enforce expiry on the server**, not just in JavaScript, so sleeping laptops or tampered clients still obey the 30-minute rule.

### 2. Draft saving (server-side, continuous, forgiving)
- **Autosave silently to the server** tied to the user’s account and draft ID on:
  - Debounced edits (e.g., 2–5 seconds after typing pauses, throttled during rapid typing),
  - Field blur and section changes,
  - Completed file uploads (store large blueprints/PDFs immediately as draft attachments independent of form submits),
  - Manual **Save & exit** clicks, and
  - A forced save when the warning opens (plus a final attempt shortly before expiry, e.g., minute 29:45, while the token is still valid).
- **Accept incomplete/invalid data in drafts.** Do not let validation rules block autosaving a half-typed parcel number or a missing required attachment—surface validation on section review and final submit.
- **Exclude regulated fields from drafts** (payment card/ACH numbers, SSNs, or final legal attestations) per city security policy; make it clear those are only collected at submission.
- **Show an honest, calm save indicator** in a persistent header/footer:
  - `Saving…`
  - `Saved to your account · 2:14 PM` (only after a `200 OK` from the server)
  - `Offline — changes not yet saved` / `Couldn’t save — retrying…` (with a `beforeunload` warning only when unsaved edits exist)
  - Expose status changes subtly via `aria-live="polite"` without announcing every keystroke.
- **Provide a manual “Save & exit” button** alongside autosave so contractors stepping away for lunch or a call feel confident closing the tab.
- **Clear browser storage on logout/timeout**—don’t leave form PII lingering in `localStorage` on shared library, office, or counter computers.

### 3. Timeout warning (minute 25 — 5 minutes remaining)
WCAG 2.2.1 (*Timing Adjustable*) sets a 20-second floor, which is far too short for a contractor returning from a call or pulling a PDF from email. **Warn at 5 minutes remaining.**
- **Trigger a forced autosave** the moment the warning appears so the timestamp shown inside it is current.
- **Use an accessible modal** (`role="alertdialog"`, `aria-modal="true"`) with:
  - Live countdown (`4:59` remaining — announce to screen readers only at key thresholds like 5 min, 2 min, 1 min, 30 sec).
  - Exact draft reassurance: *“Your draft is saved (last saved at 2:14 PM). You won’t lose your progress if you’re signed out.”*
  - If a file upload is mid-flight, call it out explicitly: *“1 blueprint upload is still in progress—stay signed in to finish uploading.”*
  - Primary button: **Stay signed in** (calls keepalive, closes modal, restores keyboard focus to the exact field they were editing).
  - Secondary button: **Save and sign out** (flushes any final edit, signs out cleanly, clears client memory).
- **Update the browser tab `<title>`** while backgrounded (e.g., `(4:12) Session expiring — Brookside Permits`) so users working in email or a PDF viewer notice it.
- Opening the modal must **not** reset the inactivity timer.

### 4. Expired session behavior (minute 30+)
- **Replace the screen—don’t overlay a transparent modal.** Remove permit details, addresses, and applicant PII from view immediately so nobody walking past a shared terminal can read behind the dialog.
- **Keep messaging calm and exact:**
  - *“You were signed out after 30 minutes of inactivity.”*
  - *“Your draft (Permit #DRF-10482) was last saved at 2:14 PM.”*
  - Only promise *“nothing was lost”* when the server confirmed the latest edit. If a request failed after the laptop slept or lost Wi-Fi, state the exact last saved time honestly.
- **Deep-link back on sign-in:** Provide a single **Sign back in to continue** CTA that carries a server-validated relative return path to the **exact draft and section**—not the portal homepage. If a *different* user signs in on that same shared machine, verify `draft.owner_id === current_user.id`; if it doesn’t match, drop the return target and route them to their own dashboard.
- **Handle stale-tab `401` errors gracefully:** If a contractor wakes a sleeping laptop and clicks **Save & Next** on an expired token, intercept the `401` and show the Session Expired screen with the last confirmed save timestamp—never crash, dump them to `/`, or lose the section context.
- **Make Submit / Pay idempotent:** If a session expires mid-submission or mid-payment, signing back in should show the true server state (*Submitted — #…* vs. *Ready to pay*) rather than allowing a duplicate permit or double charge.

---

### How both decisions fit together
Passkeys make Decision 2 far less painful: when a contractor inevitably steps away for 35 minutes on a homeowner call and hits the 30-minute timeout, signing back into their exact saved draft takes one fingerprint/Face ID tap instead of hunting down a password.

### Three policy items to confirm with City IT/Security
1. **Inactivity timeout vs. absolute session cap:** Confirm 30 minutes resets on active use (standard) and that any hard cap is much longer (e.g., 8–12 hours).
2. **Post-expiry client buffer:** Do **not** stash unsaved post-expiry edits in `sessionStorage` or `localStorage` unless Security explicitly approves an encrypted, same-tab approach; strict server-side autosave is usually cleaner for compliance.
3. **Draft retention & sensitive fields:** Confirm which fields cannot be autosaved (payment details, SSNs, sworn attestations) and how long untouched permit drafts stay stored before cleanup (with notice before deletion).
