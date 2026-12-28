All five items contain real defects. Because Hearthstone Rentals serves two distinct risk tiers—**landlords** (high-value targets managing rent payouts, leases, and tenant PII, often as sole account admins) and **tenants** (everyday consumer users across phones and password managers)—the fix order below weighs **user blast radius**, **security/lockout severity**, and **how fast each fix stops support calls**.

---

### Ranked Fix Order

#### 1. Auto-fired WebAuthn modal & red error on Cancel *(Item 1 — Fix today)*
* **Defects:** Auto-launching a modal passkey dialog on page load hits 100% of users (including people who have never enrolled a passkey) before they touch a field. Treating a cancelled prompt as `"Hardware key authentication failed"` creates a false alarm and uses intimidating cryptographic jargon instead of familiar device-unlock language.
* **Fix:**
  * Keep email and password inputs openly visible on load with `autocomplete="username webauthn"` on the email field and `autocomplete="current-password"` on the password field so saved passkeys appear quietly inside browser autofill (Conditional UI).
  * Optionally add a calm secondary **"Sign in with a passkey"** button, explaining passkeys as Face ID, Touch ID, fingerprint, or device PIN.
  * Never auto-fire a modal prompt on load; if a user cancels or their device lacks support, return silently to the standard form with **zero error banner**.
* **Why #1:** Widest blast radius (every single login load) and the smallest, fastest change to stop routine "login is broken" calls immediately.

#### 2. Support-only 2FA recovery with no backup codes or secondary factor *(Item 5 — P0 lockout & security)*
* **Defects:** Locking landlords out behind `"Ask support to disable 2FA"` strands sole owners from rent collection, leases, and tenant requests on any lost/broken phone. It also creates the costliest manual support tickets and turns support agents into a **social-engineering target** protecting landlord payout accounts.
* **Fix:**
  * **Before finalizing MFA enrollment**, require users to generate and confirm **single-use backup codes** (starting point: 8–10 codes with copy, download, and print controls) *or* enroll a **second independent factor** (spare passkey, hardware key, or second authenticator app) with user-defined labels so a lost phone can be revoked without removing the backup.
  * **On every 2FA challenge**, show a clear fallback link (`"Enter a backup code"` or `"Try another way"`).
  * **Backfill existing 2FA-enabled landlords** with a prompt on next login/settings visit to save backup codes or add a second factor, and encourage multi-person management firms to keep at least two admins (or a documented break-glass policy) to prevent sole-admin deadlocks.
  * **Harden lost-all-factors recovery:** Never let an email-only link silently bypass 2FA for landlords; verify ownership through `[identity verification policy]` via `[support channel]`. Once recovered, revoke other active sessions and the lost factor, send an out-of-band security alert, prompt fresh passkey/MFA setup immediately, and apply a **temporary cooling-off hold or step-up check** (starting point: 24–48 hours) on high-risk actions such as changing payout bank accounts, exporting tenant records, or elevating roles.
  * In Security settings, show only the remaining unused backup-code count (never redisplay issued codes in plaintext) and let users regenerate codes after step-up re-authentication.
* **Why #2:** Highest severity per incident—total landlord lockouts plus real account-takeover exposure on financial accounts.

#### 3. Six-box 2FA input that ignores paste and auto-submits on digit 6 *(Item 4 — High daily friction & accessibility)*
* **Defects:** Ignoring pasted codes breaks password-manager TOTP copy-paste, OS SMS/code autofill, and **WCAG 3.3.8 / 3.3.9 (Accessible Authentication)**, forcing error-prone manual entry of expiring codes. Auto-submitting immediately on the sixth digit turns a single typo into a failed attempt before the user can inspect or fix it, burning retry/rate limits and risking avoidable lockouts.
* **Fix:** Replace the six boxes with **one text input** using `inputmode="numeric"` and `autocomplete="one-time-code"`, paired with an explicit **Verify** button. *(If your design system strictly requires segmented boxes, accept a full pasted string into any box, support Backspace across boxes, and keep an explicit Verify action instead of auto-submitting typos.)*
* **Why #3:** Breaks every MFA sign-in on mobile and desktop managers and is a small, self-contained frontend fix.

#### 4. Hostile password policy: 8–14 cap, composition regex, paste block, and 90-day expiry *(Item 2 — Policy, accessibility & reset spikes)*
* **Defects:**
  * **14-character maximum** rejects strong passphrases and breaks password managers (which default to 16–24+ characters).
  * **Mandatory upper/lower/number/symbol rules** drive predictable patterns (like `Rent2026!`) and validation frustration without meaningful security gain.
  * **Blocking copy/paste** on password and confirm-password inputs breaks password managers and violates **WCAG 3.3.8 / 3.3.9**.
  * **90-day forced rotation** nudges incremental weak tweaks and manufactures recurring quarterly reset surges (and password-reset tickets).
* **Fix:**
  * Switch to **length over complexity**: starting points of **at least 15 characters** for password-only accounts (e.g., tenants without MFA) or **at least 8 characters** when MFA is enforced, with a ceiling of **at least 64 characters** accepting spaces and Unicode.
  * Screen new passwords against breached, common, and context-specific wordlists (e.g., `"hearthstone"`), with plain feedback (`"This password appears in public data breaches — choose another"`).
  * Remove `onPaste` blockers on all password inputs, keep `autocomplete="new-password"` / `autocomplete="current-password"`, and replace the double-entry confirm-password box with a single field plus a Show/Hide toggle (`aria-pressed`).
  * Drop the 90-day expiry (rotate only on breach evidence, suspected compromise, or user request) and ensure no static security questions or hints are required.
* **Why #4:** Severe usability/accessibility failure and long-term ticket generator. *(See note 2 below if 90-day expiry already invalidated older passwords at launch.)*

#### 5. Account-enumerating login errors *(Item 3 — Security defect, lower ticket driver)*
* **Defects:** Returning `"Email not registered in Hearthstone"` vs. `"Wrong password for owner@hearthstone.example"` lets attackers probe which addresses belong to active landlords or tenants (valuable for targeted landlord phishing and credential stuffing) and echoes a confirmed registered address on screen (risky on shared devices).
* **Fix:**
  * Return a uniform message on any sign-in failure (`"Email or password didn't match"`) and on password-reset requests (`"If that email is on file, a reset link is on the way"`), backed by server-side rate limiting and uniform response timing.
  * **Offset the friction so you don't create new support calls:** keep the typed email populated on login retry so users can spot typos, and make the reset check-email screen genuinely helpful—echo the typed address with a quick link to edit/try another email, remind users to check spam/junk and alternate addresses, state a delivery window (starting point: 1–5 minutes) with a rate-limited **Resend** button (starting point: 60-second cooldown), and link calmly to `[support channel]`.
* **Why #5:** Genuine security defect worth fixing cleanly, but it did not cause last week's call surge—and fixing it naively without the recovery guidance above would add new "didn't get my email" tickets.

---

### What Already Works (Keep Unchanged)
* **Supporting passkeys (WebAuthn):** Phishing-resistant sign-in is the right investment for landlord accounts; only the auto-triggered modal, red Cancel banner, and jargon need fixing.
* **Requiring 2FA for landlords:** Keep MFA protection on accounts that handle rent payouts and tenant PII; fix the code input and recovery route instead of weakening or removing 2FA.
* **8-character floor (only when MFA is enforced):** Keep 8 as a minimum for MFA-protected accounts while lifting the 14-char cap and raising password-only accounts to ~15 characters.

---

### Two Brief Notes
1. **Check retroactive password expiry right away:** If the 90-day rule began forcing existing users with older passwords to reset last week, disabling calendar rotation moves up beside **Rank 1**.
2. **Passkey enrollment & settings guards:** Prompt passkey creation only during high-intent moments (right after sign-up, post-recovery, or in Security settings) with a clear **"Not now"** exit—never mid-payment or on routine logins. In Security settings, block removing the user's last remaining sign-in method and require recent step-up re-authentication before changing MFA, passkeys, primary email, or backup codes.
