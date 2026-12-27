### Decision 1: Passkey enrollment timing

**Pick:** **(b) Immediately after creating a new portal account** and **(c) Right after finishing a forgotten-password recovery** — and add **Account security settings** as the permanent place to enroll and manage passkeys later.

**Drop:** **(a) Right before clicking "Pay permit fee"** and **(d) Mandatory modal on every password sign-in until they enroll.**

| Option | Decision | Why (for contractors & homeowners) |
| --- | --- | --- |
| **(b) After creating a new portal account** | **Pick** | People are already in an account-setup mindset. Offer passkey setup as a brief, optional next step with a prominent **"Not now"** button so they can jump straight into starting a permit. |
| **(c) After forgotten-password recovery** | **Pick** | Someone who just finished a password reset is freshly motivated to avoid doing it again. After verified recovery (once stale sessions are revoked and an out-of-band security alert is sent), invite them to add a passkey — still with **"Not now"**. |
| **Account security settings** | **Add** | Give users a dedicated **Passkeys** section where they can add multiple passkeys (e.g., phone + office laptop, synced keychain + hardware security key), see device/provider label, created date, and last-used date, rename or remove entries, and stay blocked from removing their last remaining sign-in method without another verified route. Require a recent step-up check before changing passkeys. |
| **(a) Before "Pay permit fee"** | **Drop** | Interrupting payment breaks focus during a high-stakes checkout (often right before an inspection or bid deadline), driving abandoned payments and support calls about whether the fee went through. If payment risk warrants extra verification, trigger a step-up check with their *existing* credential rather than new enrollment. |
| **(d) Mandatory modal on every password sign-in** | **Drop** | A blocking wall punishes contractors checking inspection statuses from job sites and traps homeowners signing in from shared or older devices (such as a library or permit-counter kiosk) that cannot store a passkey. It guarantees drop-off and workarounds instead of adoption. |

**Enrollment & sign-in UX details to pair with (b) and (c):**
- Explain passkeys through familiar device unlock (Face ID, Touch ID, fingerprint, or device PIN), briefly state what the OS prompt will ask before opening it, and confirm plainly once saved.
- On the sign-in screen, keep email and password visible on load with `autocomplete="username webauthn"` (plus an optional, calm **"Sign in with a passkey"** button). Never auto-fire a WebAuthn modal on page load, and fall back silently to password with no error banner if someone cancels or lacks support.

---

### Decision 2: 30-minute inactivity timeout vs. 45+ minute permit applications

An active contractor filling out fields continuously will not hit a 30-minute **inactivity** clock because real typing and navigation reset it. They hit the wall when they pause (pulling license numbers, reviewing PDF site plans, taking a job-site call) or walk away from their screen. Keep full compliance *and* zero lost work with this behavior:

1. **Separate the idle timer from draft autosave.**
   - Save permit drafts continuously (e.g., debounced a few seconds after edits and on every section change) to a **server-side draft endpoint** (preferred over browser-only storage so uploads and cross-device resumes survive) and show a calm inline indicator (*"Draft saved at 2:18 PM"*).
   - **Critical compliance rule:** autosave requests must **never** refresh or extend the 30-minute inactivity timer. Only real user interaction (typing, clicking, section navigation) or clicking **"Stay signed in"** resets the clock. That way, an unattended screen still expires strictly at 30 minutes without discarding work.
   - Track an **absolute session timeout** separately only if city policy mandates one alongside the 30-minute idle limit; label it clearly if present, and require re-authentication to reset both clocks.

2. **Warn ahead of expiry (WCAG 2.2.1).**
   - Starting-point UX default: open an accessible, focus-managed modal **at least 2 minutes before expiry** (minute 28 of inactivity).
   - Show a clear countdown, state plainly that their permit draft is already saved, and provide two controls:
     - Primary: **"Stay signed in"** — extends the session in place without reloading or losing scroll/field focus.
     - Secondary: **"Sign out"** — saves the draft to the account and ends the session immediately.
   - Keep tone calm and jargon-free (no raw status codes, red error banners, or exclamation marks).

3. **Obscure content and preserve drafts when the session expires.**
   - If the timer hits 30 minutes with no response, keep the saved server draft intact and **blur or replace sensitive on-screen permit fields** (applicant contact info, parcel details, license numbers, fees, attachments) behind a calm re-authentication gate so passers-by cannot read unattended screens.
   - Copy should cover three facts only: the session timed out after 30 minutes of inactivity, the permit draft is safely saved (with the last-saved timestamp), and the single next step to sign back in (password or passkey).
   - **Return directly to context:** after successful re-authentication, land them back on the exact permit application, section, and intact draft — never on the portal dashboard or a blank form. Confirm if any in-progress document upload was interrupted and needs re-selecting.

4. **Synchronize across open tabs.**
   - Contractors routinely keep fee schedules, zoning maps, or multiple permits open side by side. Broadcast extensions, expirations, and sign-outs across tabs (e.g., via `BroadcastChannel` or `storage` events): clicking **"Stay signed in"** in Tab B keeps Tab A alive, and signing out in Tab A immediately obscures and clears sensitive views in Tab B.

5. **Handle shared and public kiosks explicitly.**
   - For walk-in applicants using permit-counter kiosks or public library computers, do **not** leave drafts in browser local storage where the next visitor could inspect them. Keep authenticated drafts strictly server-side behind the user's account, and for any unauthenticated/shared-kiosk flow, warn early and state honestly that unsaved entries will clear when the session ends.

---

**Notes:**
- The 2-minute warning lead time and continuous debounced autosave are starting-point UX defaults; adjust them if city policy specifies a longer warning window, an absolute session cap, or a `[city IT / accessibility compliance standard]`.
- If a session expires right before fee payment, return the applicant to the intact fee summary after re-authentication — never auto-submit the charge on unlock.
