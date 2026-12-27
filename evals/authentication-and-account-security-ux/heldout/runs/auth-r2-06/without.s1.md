## Decision 1: Where to prompt passkey setup

**Pick `(c)` and `(b)`. Drop `(a)` and `(d)`.**

| Option | Verdict | Why |
| :--- | :--- | :--- |
| **(c) After forgotten-password recovery** | **Pick — #1 priority** | Highest intent and clearest value proposition. The user just felt the exact pain passkeys eliminate ("never reset a password again"), and they aren't mid-task on a permit or payment. |
| **(b) After creating a new portal account** | **Pick — #2 priority** | Prevents password debt from day one, especially for infrequent homeowners who will forget their password before their next inspection or project. |
| **(a) Right before "Pay permit fee"** | **Drop** | Worst possible moment: interrupts a high-stakes, high-anxiety task. Triggers fear ("Will I lose my application or get charged twice?"), risks breaking payment redirects/3DS, and drives support calls and abandoned payments. |
| **(d) Mandatory modal on every password sign-in** | **Drop** | Coercive friction that creates worse security on shared contractor workstations, blocks job-site/managed devices that prohibit passkeys, alienates repeat contractors checking statuses, and creates accessibility/lockout barriers. |

### Implementation guardrails for `(b)` and `(c)`
- **For `(b)` (new accounts):** Don't force a user to invent a password and then immediately ask them to create a passkey five seconds later—that confuses homeowners. Offer passkey creation **after email verification** as an optional, clearly recommended path alongside "Use a password instead / Skip for now," and always preserve their return destination (e.g., straight back into starting their permit).
- **For `(c)` (password recovery):** Require strong verification during recovery before attaching a new passkey (so a compromised email inbox alone can't silently add a passkey and hijack the account), send a confirmation email whenever a passkey is enrolled, keep it skippable, and allow users to keep their password fallback until they're comfortable.
- **Account for Brookside's two audiences:**
  - **Contractors on shared office PCs** shouldn't be pushed to bind a personal passkey to a shared desk computer. Make enrollment clearly optional and ensure the portal supports proper multi-user/delegate accounts instead of shared logins.
  - **Infrequent homeowners** benefit from plain wording noting that passkeys sync via their phone/password manager (where supported) so they aren't afraid of losing access when switching devices.
- **If leadership asks how to reach existing password users who never hit recovery:** Don't fall back to `(d)`. Use a **dismissible, non-blocking dashboard banner or frequency-capped post-login prompt** (e.g., at most once every 30–60 days, with "Don't ask again on this device") plus a permanent entry point in **Account → Sign-in & Security**.
- **If someone wants payment-adjacent visibility:** At most, place a quiet, optional link on the **payment receipt page *after*** the fee succeeds—never before clicking Pay.

---

## Decision 2: 30-minute timeout compliance without wiping 45+ minute applications

**Core architectural rule:** Separate **authentication session lifetime** from **draft data persistence**. At 30 minutes of real inactivity, the session must expire—unsubmitted work must not.

### 1. Draft saving (server-side, continuous, resilient)
- **Persist drafts to the database as authenticated draft records**, never only in ephemeral session state or in-memory React state.
- **Save partial/incomplete work freely.** Draft saves must accept unfinished or temporarily invalid fields; enforce strict required-field validation on section-complete indicators and final **Submit**, never on **Save Draft**.
- **Save triggers:**
  - Debounced autosave (e.g., 2–5 seconds after typing pauses, or max every 30–60 seconds while editing).
  - Explicit saves on **section navigation (`Next` / `Back`)**, **file upload completion** (upload blueprints immediately to draft storage—never hold large PDFs in browser memory until Submit), **`visibilitychange` / `pagehide`**, and a manual **`Save Draft`** button (contractors don't trust invisible autosave alone).
- **Show an honest save-state indicator** in the header or sticky bar:
  - `Saving…`
  - `Saved to your drafts at 2:14 PM` (include timestamp)
  - `Not saved — connection lost. Keep this tab open to retry` (never fail silently on network errors or 5xx responses).
- **Avoid sensitive PII in `localStorage`.** Because contractors and homeowners may use shared office PCs or library computers, don't persist full drafts, owner contact details, IDs, or payment info in `localStorage`. Use server-side drafts as the source of truth, and keep at most a **tab-scoped `sessionStorage` / in-memory delta** for unsaved edits when offline or between autosaves (cleared on explicit Sign Out).
- **Handle multi-tab & concurrency:** Use a draft version token (`ETag` / revision number) so two open tabs don't silently overwrite each other. Sync only a numeric `last_user_activity` timestamp across tabs (e.g., via `BroadcastChannel`) so actively working in Tab B keeps the shared session accurate in Tab A without storing form data.

### 2. Activity tracking & compliance boundary
- **Never let autosave or polling reset the 30-minute timer.** Background requests must use a non-extending endpoint/header so they don't silently turn a 30-minute session into an infinite one (a common security audit failure).
- **Track genuine user interaction for long single-section work.** Contractors routinely spend 15–25 minutes typing descriptions or checking parcel maps before clicking `Next`. Send lightweight heartbeat pings (e.g., every 1–2 minutes) **only when real user input occurred** (keydown, click, touch, scroll, focus change). Confirm with City IT that active client interaction counts as non-idle under the policy—if no user input occurs for 30 minutes, expire strictly.
- **Keep the server authoritative.** Never trust a browser `setTimeout` alone; background tab throttling and laptop sleep freeze JS timers. When a sleeping laptop wakes up, check session status with the server first before letting the user type into a dead session.
- Set `Cache-Control: no-store` on authenticated draft responses so shared browsers don't cache sensitive permit data.

### 3. Timeout warning behavior (warn at 25:00, expire at 30:00)
Give users a **5-minute warning** inside the 30-minute window (comfortably clearing WCAG 2.2.1 Timing Adjustable and realistic for someone grabbing a site folder or taking a brief call—60 seconds is too short):
- **Flush dirty draft edits immediately** when the warning opens (via the non-extending save endpoint) so everything is safely stored before the clock runs out. Do one final best-effort flush around `29:45` if anything changed while idle.
- **Open a focused `role="alertdialog"` modal** (keep the draft intact behind it, don't clear fields prematurely) showing:
  - Countdown with tabular numerals (`4:59 remaining`).
  - Save confirmation (`"Your draft was saved at 2:24 PM"`—or an explicit alert if something failed to save).
  - Primary button: **`Stay signed in`** (one click/key press; calls a server extend endpoint, closes the modal, and **restores focus to the exact field or control** they were using).
  - Secondary button: **`Save & sign out`** (for users done on a shared computer).
- **Add a passive tab-title cue:** update `document.title` to `(4:30) Session expiring — Brookside Permits` so contractors cross-referencing zoning maps or PDFs in another tab notice it.
- **Keep screen-reader announcements calm:** announce when the warning opens, once at `1:00` remaining, and on expiry—never announce every ticking second via `aria-live`.
- **Don't silently swallow `Escape`:** require an explicit action (`Stay signed in` or `Save & sign out`) rather than ambiguous backdrop clicks.

### 4. Expired session & recovery behavior (WCAG 2.2.5 Re-authenticating)
When the clock hits **30:00** without a response:
1. **Terminate the server session and obscure sensitive PII immediately.** Do *not* leave applicant info, license numbers, or owner details visible behind a translucent modal on a shared screen, and do *not* silently redirect to the homepage or a blank `/login` that looks like the permit is gone.
2. **Choose the right lock screen based on save state:**
   - **Normal case (all edits saved to server):** Navigate to a dedicated `/session-expired` view referencing the saved draft (e.g., `Permit draft #BP-2026-0412 — saved at 2:29 PM`), with **`Sign back in to continue`** and **`Sign in as a different user`**.
   - **Rare unsaved/offline case (edits made after last successful server save):** Stay on an opaque lock screen that hides all form content, warn clearly (`"Edits made after 2:18 PM couldn't be saved yet — keep this tab open and sign back in to recover them"`), and include a **`Discard unsaved edits & clear screen`** escape hatch for shared devices.
3. **Bind any unsaved client delta to `user_id`.** Only replay/save a held `sessionStorage` delta if the **exact same user** re-authenticates. If a different user signs in on that computer, immediately purge the delta and never merge or display it.
4. **Resume at the exact spot.** Pass only the draft ID and section/step (never raw form data in URL params) through sign-in. Return the user directly to the **exact draft and section** they left—with a brief confirmation banner (`"Welcome back — your draft from 2:29 PM is ready"`), or a simple conflict prompt if a newer revision was saved from another device.
5. **Intercept `401` responses on `Next` / `Submit` / `Pay`:**
   - Never drop the user onto a raw error page or wipe form state.
   - Hold unsaved edits, route through re-auth, restore the draft on return—and **never auto-submit a permit application or auto-charge a fee after re-authentication**. Always land back on **Review & Submit / Pay** with `"Your session timed out before submission completed. Nothing was charged—please review and submit."` Back submit/payment endpoints with **idempotency keys** to prevent duplicate filings or charges.

### How Decisions 1 and 2 fit together
Passkeys make the 30-minute timeout far less disruptive—re-authenticating back into a saved draft takes one biometric tap instead of digging up a password—while server-side drafts guarantee nobody loses a 45-minute application even if they don't use a passkey.

### Quick IT/policy checks to confirm before build
1. Does active client input (typing/editing in one section without page loads) qualify to keep the 30-minute idle timer alive, or does City policy measure HTTP navigation only?
2. Is there a separate absolute max session cap (e.g., 8 or 12 hours) in addition to the 30-minute idle limit? (If so, reuse the same warning + flush + exact-place recovery flow.)
3. How long should unsubmitted permit drafts remain in the database (e.g., 60–90 days with an email reminder before purge)?
4. Are strong recovery verification checks in place before allowing passkey enrollment after forgotten-password recovery?
