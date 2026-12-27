## Decision 1: Where to Prompt Passkey Setup

**Pick (b) and (c)** as optional, dismissible prompts. **Drop (a) and (d).**

| Option | Verdict | Why |
|---|---|---|
| **(b) Immediately after creating a new portal account** | **Pick (Primary — new users)** | Matches user intent and mental model ("setting up how I sign in"). Zero task interruption; highest clean adoption rate. |
| **(c) Right after forgotten-password recovery** | **Pick (Primary — existing users)** | Peak motivation—the user just felt the pain of resetting a password and is freshly identity-verified inside an auth flow, not mid-permit or mid-payment. |
| **(a) Right before clicking "Pay permit fee"** | **Drop** | Highest-stakes, highest-anxiety moment. Triggering OS biometric/QR prompts right before payment feels like a hijack or phishing screen, drives abandonment and support calls, and traps contractors paying on deadlines or borrowed machines. |
| **(d) Mandatory modal on every password sign-in** | **Drop** | Blocks legitimate civic access for shared office PCs, library/kiosk computers (homeowners), permit expeditors, locked-down contractor laptops, and users without biometrics/screen locks. For a government portal with no competitor, forced enrollment creates lockouts, duplicate accounts, credential sharing, and paper-counter spillover. |

### Key Implementation Rules for (b) and (c)
- **Always skippable and device-aware:** Label it *"Create a passkey on **this device**"* with a clear `Not now` / `Skip for now` secondary button so users on shared or library PCs don't bind a credential to someone else's machine.
- **Preserve the destination in (c):** Show the prompt right after recovery completes and the session is authenticated (*"You're back in—skip passwords next time?"*). If the user arrived via a deep link (e.g., an inspection notice), send them there after either enrolling or skipping.
- **Gate (c) on recovery strength:** Only offer passkey binding after recovery meets your required assurance level, and send an email/SMS security alert whenever a new passkey is added so an attacker with weak inbox access can't silently persist.
- **Keep fallbacks & multi-device management:** Keep password sign-in enabled, let contractors register multiple passkeys (office desktop + field phone) with device labels and revoke controls in Account Settings, and support WebAuthn autofill (`conditional` mediation) on the login screen so returning users don't have to hunt for a passkey button.
- **Non-blocking alternatives to replace (a) and (d):**
  - If you want to reach payers: put a quiet, one-line inline prompt on the **payment receipt page** *after* the fee and receipt number are confirmed—never before clicking Pay.
  - If you want to reach existing password users who never trigger a reset: use a **dismissible** dashboard banner or post-login nudge with backoff (`Remind me later` = 30–90 days; `Don't ask again` = permanent).

---

## Decision 2: 30-Minute Inactivity Timeout for 45+ Minute Applications

First separate the two reasons contractors lose work:
1. **False inactivity:** Someone actively typing or editing inside one long section for 31 minutes without clicking "Next" looks idle to a server that only tracks page loads.
2. **True inactivity:** Someone pauses for 35 minutes to call an engineer, dig up a site plan, or walk onto a job site.

Solve both while **staying strictly compliant** with the 30-minute policy across four coordinated behaviors.

### 1. Activity Tracking & Compliance (No Fake Heartbeats)
- **Do not** run blind background keep-alive pings on a timer—that defeats the 30-minute policy and fails security audits.
- **Do** count real user interaction (typing, field changes, selection, scrolling/focus changes within the form) and extend the session via a **throttled** activity ping (at most once every 2–5 minutes while active). That prevents a contractor who is actively typing for 50 minutes from being kicked out mid-sentence.
- **Separate autosave from session extension:** Any passive or pre-expiry save request should send `extend_session: false` (or hit a save path that does not reset `last_active_at`), so an unattended tab naturally expires at 30:00.
- **Disclose the rule up front:** On the application start screen, state both facts clearly: *"Your draft saves automatically. For security, sessions time out after 30 minutes of inactivity."* Also check whether City IT enforces a separate **absolute max session lifetime** (e.g., 8–12 hours) and warn before that cutoff too.

### 2. Draft Saving Architecture (Server-First, Partial-Friendly)
- **Autosave triggers:**
  1. Debounced on edit (2–5 seconds after typing pauses; immediately on select/radio/checkbox change and `blur`).
  2. Immediately on section switch (`Back`, `Next`, sidebar nav).
  3. Explicitly via a visible **`Save draft`** / **`Save & exit`** button (many contractors won't trust silent autosave without a control they can click).
  4. Best-effort flush right before expiry *while the token is still valid* (when the warning opens and optionally ~30s before timeout, with `extend_session: false`).
- **Draft validation ≠ submission validation:** Never block saving because a required field is blank, formatted partially, or missing an attachment. Save partial drafts cleanly; reserve hard blocking validation for final Submit (and use non-blocking warnings inside sections).
- **Honest, timestamped status indicator:** Show `Saving…` → `Saved at 2:42 PM` persistently near the form header/footer. If a save fails (offline, 5xx), switch immediately to a visible warning (`Not saved — retrying…` + `Retry` action). Never silently fail.
- **Upload attachments immediately:** Stream blueprints/PDFs to draft storage on selection (resumable/chunked for large files, tied to `draft_id`) with per-file progress—never hold files in browser memory until final Submit.
- **Dashboard & concurrency:** Surface an **`In-progress drafts`** list at the top of the portal home (permit type, address/label, `3 of 6 sections`, last-saved timestamp, `Resume`). Use optimistic concurrency (`draft_version` / ETag) so two tabs or a coordinator + contractor can't silently overwrite each other.
- **Shared-device safety for local caching:** Treat **server-side drafts** as the source of truth. Avoid dumping sensitive PII or payment fields into persistent `localStorage`. On explicit sign-out, flush pending edits (if valid) and wipe all client-side buffers immediately. Only fire `beforeunload` when there are actually unsaved dirty edits.

### 3. Timeout Warning Behavior
- **Timing:** Open the warning at **25 minutes idle (5 minutes remaining)**—long enough for someone on a phone call or pulling up a PDF to respond calmly, and comfortably above WCAG 2.2 SC 2.2.1's 20-second minimum. (An optional visual/tone shift at 1 minute remaining is fine; avoid constant pulsing/nagging.)
- **Content:** Exact countdown (`4:58 remaining`), last-saved timestamp (*"Draft saved at 2:42 PM"*), and two clear actions:
  - Primary: **`Stay signed in`** (one click or Enter/Space resets the 30-minute clock and returns focus to the exact field they were editing).
  - Secondary: **`Save & sign out`** (clean exit for shared machines).
- **Multi-tab sync:** Sync activity, extensions, and sign-outs across tabs via `BroadcastChannel` (with `storage` event fallback) so checking a fee schedule or parcel map in Tab B keeps Tab A alive and dismisses stale modals everywhere.
- **Accessibility:** Use `role="alertdialog"`, `aria-modal="true"`, trap focus, and move focus into the dialog on open. Do **not** attach `aria-live="assertive"` to every countdown second—screen readers will chatter nonstop and drown out the button. Announce once on open (5 min left) and optionally at 1 min left, then restore focus to the previously active control on extend.
- **Error handling:** If the `Stay signed in` request fails (network drop or already expired server-side), do not close the modal as if it succeeded—transition honestly to the expired/offline state with draft status.

### 4. Expired Session & Re-Authentication Recovery
- **Conceal the form immediately at 30:00:** Replace or fully obscure the rendered permit fields (don't leave owner names, addresses, or license numbers readable behind a translucent scrim on a shared PC).
- **Dedicated "Session Timed Out" screen** (never a bare redirect to the homepage login):
  - Plain reason: *"You were signed out after 30 minutes of inactivity to protect your account."*
  - Specific data status: *"Your Building Permit draft for 412 Oak St was saved at 2:42 PM."* If final edits genuinely failed to reach the server before expiry, **say so honestly** instead of claiming everything was saved.
  - Direct CTA: **`Sign in to resume`**, carrying a validated internal return path to the exact draft and section (e.g., `?returnTo=/permits/draft/88412/section-4`).
- **Exact return & cross-user guard:** After re-auth, land them directly on the exact section and field—not Step 1 or the dashboard. Enforce draft ownership on the server so if User B signs in on a shared workstation, User A's draft is never exposed and any ephemeral state is purged.
- **Payment edge case:** If expiry happens right around submitting a fee, reconcile via an idempotency key / pending-transaction status check on re-auth so a contractor doesn't pay twice.

---

### How Decisions 1 & 2 Reinforce Each Other
Passkeys make the 30-minute timeout far less painful: when a contractor legitimately times out after a 35-minute phone call, tapping a passkey returns them to Section 4 of their exact draft in seconds instead of forcing a password lookup or reset mid-application.

### Confirm With City IT / Security Before Shipping
1. Does in-browser form interaction count as "activity" under the 30-minute policy, and is there a separate absolute max session cap?
2. Must pre-expiry idle saves (`extend_session: false`) be logged separately for audit trails?
3. What is the draft retention period (e.g., 30 vs. 90 days) and pre-deletion reminder rule under city records policy?
4. Do lobby/kiosk computers exist that should suppress passkey prompts and disable any local crash buffering by flag?
