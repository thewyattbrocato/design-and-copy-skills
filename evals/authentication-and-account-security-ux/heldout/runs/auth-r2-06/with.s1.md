### Decision 1: Passkey enrollment timing

**Pick `(b)` and `(c)` — and add a standing Passkeys section in Security Settings. Drop `(a)` and `(d)`.**

| Option | Verdict | Why (for Brookside Permits) |
|---|---|---|
| **(b) Immediately after creating a new account** | **Pick** | High-intent setup mindset: contractors and homeowners already expect a quick account-setup step before starting a permit. Present it as an optional "piggyback" step right after registration. |
| **(c) Right after finishing forgotten-password recovery** | **Pick** | Highest motivation to drop passwords, and the right moment to harden the account. Pair it with post-recovery protections: revoke other active sessions and any lost factor, send an out-of-band security alert email, and invite fresh passkey setup immediately. |
| **(a) Right before clicking "Pay permit fee"** | **Drop** | Mid-task interruption on a financial step spikes abandonment and makes applicants wonder if payment failed or if a passkey is required to pay. If the city ever needs stronger assurance before payment, run a targeted **step-up re-authentication** using an *existing* enrolled factor (passkey, password, or MFA) — never first-time enrollment. |
| **(d) Mandatory modal on every password sign-in** | **Drop** | Blocking routine sign-ins punishes contractors on shared office PCs, older job-site devices, or urgent visits (checking an inspection result or plan-review comment) and teaches users to resent security prompts. |

**How to execute `(b)` and `(c)` cleanly:**
- **Always include a clear "Not now" exit** and never block access to the portal if a user skips or their device lacks passkey support.
- **Use familiar language and a handshake before the OS prompt:** explain passkeys as signing in with the device unlock they already use (Face ID, Touch ID, fingerprint, or device PIN), briefly say what the browser/OS prompt is about to ask, and show a plain confirmation once saved.
- **Support multiple passkeys from a dedicated Security Settings → Passkeys section:** contractors often switch between an office desktop and a job-site phone, so allow both synced passkeys (cloud keychain/password manager) and hardware security keys. List each with its device/provider label, created date, last-used date, rename, and remove controls. Require step-up re-authentication to add or remove passkeys, and block removing the last remaining sign-in method until another verified route exists.
- **On sign-in (replacing `(d)`):** keep email/username and password openly visible on load with `autocomplete="username webauthn"` (and `current-password` on the password field) so browsers surface saved passkeys quietly inside autofill (**Conditional UI**), alongside a calm, optional "Sign in with a passkey" button. Never auto-fire a WebAuthn modal on page load; if cancelled or unsupported, fall back quietly with no red error banner.

---

### Decision 2: 30-minute inactivity timeout vs. 45+ minute applications

Keep the 30-minute city inactivity policy intact, and design the session around **two separate clocks**, **decoupled autosave**, and a **work-preserving lock screen**.

1. **Separate active work from inactivity (and separate the two clocks)**
   - **Inactivity (idle) clock (30 minutes):** resets on genuine user interaction — typing, clicking, changing fields, navigating sections, or clicking **"Stay signed in"**. A contractor actively filling out a permit for 45+ minutes will never hit this limit. It only fires when they step away (answering a call, checking blueprints, looking up parcel records).
   - **Absolute session clock (if city policy requires one, e.g., an 8-hour workday ceiling as a starting point):** expires a fixed time after initial sign-in regardless of activity. At that cap, do not offer "Stay signed in" — go straight to the draft-preserving re-authentication gate to reset both clocks.

2. **Warn ahead before expiry (WCAG 2.2.1)**
   - Show an accessible, focus-managed modal dialog **at least 2 minutes before expiry** (starting-point default: at minute `28:00` of inactivity) with:
     - A visible countdown timer (avoid announcing every tick to screen readers; announce at calm thresholds).
     - Primary action: **"Stay signed in"** — one click extends the 30-minute idle clock in place, dismisses the dialog, and returns focus to the field they were editing.
     - Secondary action: **"Sign out"** — saves the current server draft (on non-kiosk sessions) and ends the session cleanly.
     - Explicit reassurance that the permit application draft is saved.

3. **Autosave continuously, but decouple it from the session heartbeat**
   - Save form entries continuously (debounced to a server-side draft endpoint on field changes and section moves, with a quiet status indicator like *"Draft saved at 2:14 PM"*). Persist completed document upload references (site plans, PDFs) as part of the draft, and note plainly if an in-flight upload was interrupted.
   - **Compliance invariant:** background autosave pings **must not** refresh the 30-minute inactivity token or cookie. Only genuine user activity or an explicit **"Stay signed in"** click resets the idle clock; otherwise autosave silently defeats city policy.

4. **Expired session: preserve, obscure, and return in place**
   - When the 30 minutes elapse, **do not** clear form fields, redirect to the homepage, or reload a blank application.
   - **Obscure sensitive on-screen content** (applicant contact info, tax/license IDs, owner addresses, uploaded plans, payment details) behind a calm re-authentication modal so a passer-by cannot read an unattended screen.
   - **Keep copy calm and jargon-free** — no raw `401`/`403` codes or alarmist exclamation marks. State what happened, that work is safe, and the single next step (for example: *"Your session timed out after 30 minutes of inactivity. Your draft application is saved. Sign in to pick up where you left off."*).
   - **Re-authenticate in place and restore exact context:** offer the account's existing sign-in methods (Conditional UI passkey or pre-filled email + password/MFA). Once verified, drop the user directly back into their intact draft at the same section and scroll position. If the timeout happened right before **"Pay permit fee"** or final submission, re-display the review/payment step for explicit confirmation rather than auto-submitting or risking a double charge.

5. **Synchronize across open browser tabs**
   - Contractors routinely keep parcel lookups, fee schedules, or multiple permit drafts open in parallel tabs. Broadcast session extensions, expirations, and sign-outs across tabs so clicking **"Stay signed in"** in Tab A extends Tab B, and signing out or expiring in Tab A immediately obscures sensitive views in Tab B.

6. **Exception: public / shared kiosks at the permit counter**
   - On walk-up lobby kiosks or shared workstations, persisting local browser drafts (such as `localStorage`) risks exposing the previous applicant's personal and license data to the next person in line.
   - For kiosk mode (or when a user flags *"This is a public or shared computer"*), skip local draft persistence, warn early, clear all in-browser form state and cached data on timeout or sign-out, and state honestly that unsaved work will clear when the session ends (saving drafts only to the authenticated server-side account, never left in the browser).

---

**Two brief notes:**
- Keep password-based access fully accessible alongside passkeys (WCAG 3.3.8 / 3.3.9): generous length minimum (around 15+ characters for password-only accounts, 8+ with MFA), 64+ character ceiling, breach-list screening, no paste blockers or arbitrary character-class rules, and uniform anti-enumeration messaging on sign-in and password reset.
- Confirm with Brookside's IT/compliance team whether city policy mandates an absolute daily session cap, and verify which browsers/kiosk terminals are deployed at the permit counter (`[permit counter kiosk inventory]` / `[city session policy]`) before finalizing the lock-screen timeout defaults.
