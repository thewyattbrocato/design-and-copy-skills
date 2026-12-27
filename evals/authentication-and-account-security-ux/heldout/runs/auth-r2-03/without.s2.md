These five changes compound into a single broken sign-in funnel: a scary modal stops visitors at the door (**#1**), forced resets collide with hostile password rules (**#2**), the 2FA screen rejects pasted codes and submits typos (**#4**), and users who get stuck or lose a phone are funneled into a single overworked support queue (**#5**)—which also turns support into an account-takeover target. Meanwhile, the login error message leaks valid accounts (**#3**).

**Keep the underlying goals**—passkey support and 2FA for landlords are the right security investments for a property-management app handling rent payouts and tenant PII. Fix the implementation, not the goal.

---

## Ranked Fix Order

Ranked by **immediate support-call reduction, lockout/security severity, and rollout speed** (note the split on Item 5: mitigate manually today, build self-service next sprint, and bundle Item 3's small fix right after Wave 1).

| Rank | Item | Support-Call Impact | Security / Lockout Risk | Effort | Target |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **#1** Auto-triggered passkey modal & false error | **Very High** — hits 100% of visitors on page load | Low (drives users to ignore real security warnings) | **Hours** | **Today** |
| **2** | **#2** 90-day expiry, blocked paste, 14-char cap, complexity rules | **Very High** — creates forced-reset loops (especially if applied retroactively) | **High** — weakens passwords & blocks password managers | **Hours–1 day** | **Today** |
| **3** | **#4** 6-box OTP input, no paste, auto-submit | **High** — hits every 2FA login & burns retry limits | **Medium** — encourages turning off 2FA; fails WCAG | **Hours–1 day** | **Within 1–2 days** |
| **4** | **#5** Support-only 2FA disable (no backup codes / 2nd factor) | **High cost/ticket** — multi-day manual lockouts | **Critical** — social-engineering ATO on landlord payout accounts | **SOP: today; Build: 1–2 sprints** | **Mitigate today; build next sprint** |
| **5** | **#3** Account enumeration & echoed email in login errors | **None directly** (naive fix can slightly *raise* calls without good recovery UX) | **High** — enables targeted phishing & credential stuffing | **Hours** | **This week** (paired with recovery copy) |

> **Why #5 sits ahead of #3 in priority—even though #3 ships faster:** Item 5 creates both hard lockouts and Hearthstone's worst account-takeover risk (pressuring a flooded support desk to disable 2FA over the phone). Ship Item 3's quick patch right after Wave 1 rather than waiting for Item 5's full build, *not* behind it.

---

## Defect Breakdown & Fixes (in Priority Order)

### 1. Login Page Passkey Modal & False Red Error (Item 1)

**Defects**
* **Unsolicited modal WebAuthn prompt on load:** Hijacks focus, interrupts password login and password managers, and confuses tenants/landlords who have no passkey registered (or are on a shared device). Calling `navigator.credentials.get()` modally without a user gesture can also be blocked or fail awkwardly across browsers.
* **User cancellation treated as an error:** Clicking Cancel (`AbortError` / `NotAllowedError`) is normal intent, not a failure. Flashing red makes non-technical users assume their account or device is broken and call support.
* **Misleading jargon ("Hardware key"):** Most passkeys are platform/synced authenticators (Face ID, Touch ID, Windows Hello, password managers)—not USB security keys. Saying "hardware key" convinces everyday users they are missing physical hardware.
* **No graceful fallback path:** Errors don't steer users back to email + password.

**Fix**
* **Remove the modal call on page load.** Replace it with an explicit **"Sign in with a passkey"** button and/or WebAuthn **Conditional UI** (`mediation: "conditional"` with `autocomplete="username webauthn"`), which quietly offers saved passkeys inside the browser's autofill dropdown.
* **Suppress errors on Cancel/abort.** Return focus cleanly to the email input with no red banner.
* **Fix real-error copy:** Only show a message on genuine failure (timeout, no matching passkey, device error), in plain neutral language:
  > *"Couldn't use a passkey on this device. Try again, or sign in with your email and password."*

---

### 2. Password Length Cap, Composition Rules, Blocked Paste & 90-Day Expiry (Item 2)

This single policy contains **five separate defects** (plus a missing defense):

* **14-character maximum:** Destroys passphrase entropy and breaks password-manager-generated passwords (typically 16–32+ chars). It also raises a red flag for legacy column truncation or unsafe storage.
* **Forced composition rules (upper + lower + number + special):** Explicitly discouraged by NIST SP 800-63B. Drives predictable patterns (`Rentals2026!`, `Summer1!`) and mobile typing errors without adding meaningful resistance compared to length.
* **Disabling copy-paste on password and confirm-password inputs:** Breaks password managers and forces weaker, re-typeable passwords. Also violates **WCAG 2.2 SC 3.3.8 (Accessible Authentication)**, which prohibits blocking copy-paste or password-manager assistance on authentication inputs.
* **90-day forced expiration:** Rejected by NIST SP 800-63B and modern security guidance. Users predictably increment passwords (`Rentals1!` → `Rentals2!`) or write them down. For landlords and tenants who only log in monthly or quarterly, **every returning visit becomes a forced reset**—a direct driver of the 3× call spike.
* **Missing breached-password screening (and redundant double-entry friction):** Strict character rules don't block leaked passwords like `P@ssword1!`. Requiring a confirm-password field without a visibility toggle compounds typos when paste is blocked.

**Fix**
* **Remove 90-day expiration immediately.** Require resets *only* on evidence/suspicion of compromise (breach alert, suspicious login, exposed credential).
* **Re-enable copy-paste** on all password inputs and set proper `autocomplete="current-password"` / `"new-password"` attributes. Add an accessible **Show/hide password** toggle (and consider dropping the confirm-password field once visibility toggling is in place).
* **Raise the max length to at least 64 characters** (128+ preferred) and allow spaces and Unicode passphrases.
  * *Backend check:* Verify there is no column truncation or silent hashing cap (e.g., bcrypt's 72-byte limit—use Argon2id/scrypt, or pre-hash safely if migrating takes time).
* **Align rules with NIST SP 800-63B-4:** Drop mandatory character-class rules. Require **≥15 characters** for password-only accounts (or **≥8 characters**—12+ recommended—when paired with MFA), and screen new/changed passwords against **common and breached password lists** (e.g., HIBP k-anonymity API) plus Hearthstone/email terms. State the rule upfront in plain text instead of failing after submit.

---

### 3. Segmented 2FA Code Input, Blocked Paste & Auto-Submit (Item 4)

**Defects**
* **Six separate `<input>` elements:** Unreliably breaks OS/browser SMS and email autofill (`autocomplete="one-time-code"`), complicates TOTP password-manager fill, degrades screen-reader announcements ("edit text, 1 of 6"), and makes editing a middle digit or navigating with Backspace/arrows fragile.
* **Ignoring pasted codes:** Forces manual transcription of expiring 30-second digits from authenticator apps, SMS, or email. Violates **WCAG 2.2 SC 3.3.8** and spikes typos, timeouts, and frustration—especially on mobile.
* **Auto-submitting immediately on the sixth digit:** Causes unexpected form submission (**WCAG 3.2.2 On Input** concern), removes any chance to catch a typo before sending, risks clearing valid digits on failure, and **wastes 2FA rate-limit/lockout attempts** on harmless finger-slips.

**Fix**
* **Use a single real input:** `<input type="text" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]*" />`. Avoid `type="number"` (it drops leading zeros like `042819` and accepts `e`, `+`, `-`, and scroll-wheel changes). If designers want the segmented visual look, render the dividers with CSS behind a single input.
* **Accept and sanitize pasted codes:** Don't let `maxlength="6"` truncate pasted formats like `123 456` or `123-456` before cleanup—strip non-digits in your `paste`/`input` handler, then validate 6 digits.
* **Remove auto-submit; add an explicit primary button** (`"Verify"` / `"Continue"`) and support pressing `Enter`. Disable/debounce while submitting to avoid double-submit errors.
* **Recover cleanly on error:** Keep the typed digits in place so users can fix one character without retyping all six, and allow modest server-side clock-skew tolerance (±1 TOTP step) for slow entries.

---

### 4. No Self-Service 2FA Recovery / Support-Only Disable (Item 5)

**Defects**
* **Single point of failure / hard lockouts:** Lost, broken, stolen, or upgraded phones happen constantly. Making support the sole exit turns routine device events into multi-day lockouts for landlords managing active leases, maintenance, and rent.
* **Severe social-engineering & ATO vulnerability:** During a 3× call surge, overwhelmed support agents face pressure to resolve tickets fast—making `"please disable my 2FA"` the easiest attack path into Hearthstone accounts, bank/payout routing, and tenant PII.
* **Account downgrade trap:** Disabling 2FA outright leaves the account single-factor unless re-enrollment is immediately enforced.
* **No backup codes or secondary authenticator:** Users have no way to prepare for phone loss even if they want to.

**Fix (two tracks)**
* **Today — harden the manual runbook (interim):**
  * Require strong step-up identity verification (never just email + public property address or phone number).
  * Notify **all** registered channels (email/SMS) immediately when a 2FA reset is requested, apply a **cooling-off hold and/or payout freeze** where feasible so the real owner can abort a hijack, revoke existing sessions, audit-log the agent + proof, and **force immediate 2FA re-enrollment** on next login.
* **Next 1–2 sprints — build self-service recovery:**
  * **Multiple authenticators:** Allow enrolling a secondary factor (e.g., synced passkey + TOTP app, or backup passkey/hardware key).
  * **Single-use recovery codes:** Generate a set (e.g., 8–10) during 2FA setup; **hash them on the server** like passwords, show once with Copy/Download/Print actions, invalidate old sets on regeneration, and warn users when only a few remain.
  * **Backfill existing users:** Prompt landlords who already enabled 2FA (without backup codes or a second factor) to save recovery codes on their next successful login. Keep hardened support recovery strictly as the rare last resort.

---

### 5. Account Enumeration & Echoed Email on Login Errors (Item 3)

**Defects**
* **Account enumeration oracle:** Telling attackers whether an email is registered lets them validate scraped landlord/broker email lists to focus credential-stuffing and spear-phishing campaigns against high-value payout accounts.
* **Unnecessary email echo (`Wrong password for owner@hearthstone.example`):** Reinforces account confirmation, exposes PII to shoulder-surfing on shared devices, and leaks addresses into screenshots pasted into support tickets or client-side error telemetry.
* **Hidden side-channels (often missed):** Fixing the wording alone fails if nonexistent emails return faster than real emails (no password hash computation), return different HTTP status codes, or behave differently on `/forgot-password` and `/signup`.

**Fix (preserving usability)**
* **Use a uniform, plain message**—never name which field failed and never echo the email:
  > *"That email or password didn't match. Check both and try again."*
* **Match backend timing & status codes:** Run a dummy hash check for unknown emails and return identical HTTP statuses/response shapes. Apply the same enumeration-safe copy to **password reset**:
  > *"If an account uses that email, we've sent a reset link. Check spam or try another email you may have used."*
* **Offset the small UX tradeoff:** Keep the user's typed email in the input field on failure (don't wipe the form), keep **"Forgot password?"** prominent right next to the error, consider an optional **"Email me a sign-in link"** flow, and rely on **rate limiting / exponential backoff** instead of hard permanent lockouts (which enable denial-of-service and generate more support calls).

---

## Rollout Checklist & What to Track

* **Ship today (Wave 1):** Kill the auto-triggered passkey modal + fix Cancel handling/copy (**#1**); drop 90-day expiry, re-enable paste, raise max length (after checking hashing limits), and drop rigid complexity rules (**#2**); harden the manual 2FA-disable SOP (**#5 interim**).
* **Ship this week (Wave 2):** Replace the 6-box OTP with one sanitized input + explicit Verify button (**#4**); unify login/reset errors with timing parity and clear recovery links (**#3**).
* **Build next sprint (Wave 3):** Ship hashed backup codes, multi-factor enrollment, and a next-login nudge for existing 2FA landlords (**#5 permanent**).
* **Confirm recovery with metrics:** Passkey-dialog cancel rate, forced password-reset starts/failures, 2FA verification retry/timeout rate, and weekly 2FA-disable support tickets.
