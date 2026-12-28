Hearthstone handles rent payouts, bank details, leases, and PII, so landlords are high-value phishing/takeover targets while tenants include many casual, non-technical users. The update hurt usability *and* weakened real security.

### Fix Order (Highest Impact & Urgency First)

*Note: #1 goes first because it hits 100% of users on every visit and is the fastest stop-the-bleeding fix. #5 is the **highest individual severity** defect (hard lockout + fraud vector).*

---

#### 1. Auto-firing passkey modal & error on Cancel — Item #1 *(P0 · Ship today)*
* **Defects:**
  * Firing a modal WebAuthn prompt on page load interrupts every landlord and tenant before they interact—including users who have never set up a passkey.
  * Showing a red `"Hardware key authentication failed."` banner on Cancel looks like a broken account or intrusion, almost certainly driving the biggest share of the 3× call spike.
  * `"Hardware key"` uses technical jargon that confuses people who think in terms of phone/laptop unlock.
* **Fix:**
  * Keep standard email/password inputs visible above the fold on load with `autocomplete="username webauthn"` (identifier) and `autocomplete="current-password"` (password) so saved passkeys surface quietly inside browser autofill (**Conditional UI**).
  * Add an optional, calm secondary button (`"Sign in with a passkey"`), explaining passkeys as device unlock (Face ID, Touch ID, fingerprint, or device PIN).
  * Fall back silently to the password form when a prompt is cancelled or unsupported—**zero error banner**.
  * Invite passkey creation only at high-intent moments (right after sign-up, post-recovery, or inside security settings) with a clear `"Not now"` skip and support for multiple labeled passkeys (synced + hardware keys).

---

#### 2. Dead-end MFA recovery for landlords — Item #5 *(P0 · Highest severity)*
* **Defects:**
  * Offering only `"Ask support to disable 2FA"` creates an unrecoverable lockout the moment a landlord loses or breaks a phone—guaranteeing high-urgency support tickets and sole-owner portfolio deadlocks.
  * Routing 2FA removal through support turns your help desk into a prime social-engineering target for account takeover and rent-payout redirection.
* **Fix:**
  * **Lockout-proof enrollment:** Before MFA activation completes, require users to generate and acknowledge **8–10 single-use backup codes** (starting point; with copy, download, and print controls) *or* enroll a second independent factor (e.g., spare hardware key or second authenticator). Store and show only the count of remaining unused codes—never redisplay issued codes in plain text—and allow regeneration (invalidating prior codes) after step-up re-authentication.
  * **Labeled factors & sole-admin guard:** Let landlords label each device (e.g., `"Work iPhone"`, `"Spare YubiKey"`) so revoking a lost phone is unambiguous, and encourage multi-property accounts to register at least two admins (or a documented break-glass policy).
  * **Challenge fallback & no email bypass:** Put a visible `"Enter a backup code"` / `"Try another way"` link on every MFA challenge. If both primary factor and backup codes are lost, **never** let an email-only reset silently bypass MFA on landlord accounts or use static security questions; state the real path plainly (`[verified support identity-check policy]`).
  * **Post-recovery hardening:** Immediately revoke other active sessions, remove the lost factor, send an out-of-band security alert, apply a **24–48 hour cooling-off hold** (starting point) or extra verification gate on high-risk actions (payout bank changes, bulk tenant-data exports, role changes), and prompt fresh passkey/MFA enrollment right away.

---

#### 3. Hostile password rules, paste-blocking & 90-day rotation — Item #2 *(P1 · High recurring risk)*
*(Quick win to pull forward: remove paste-blocking and raise the 14-char cap immediately so the current wave of resets stops breaking.)*
* **Defects:**
  * **14-character maximum** blocks passphrases and password-manager-generated secrets.
  * **Forced character-class mix** (upper + lower + number + symbol) pushes people toward predictable substitutions (`Spring2026!`) instead of genuine entropy.
  * **8-character minimum** is workable *only* when paired with enforced MFA (e.g., landlords); it is too weak for password-only accounts (e.g., tenants without MFA).
  * **Paste-blocking** breaks password managers, creates copy errors, and fails **WCAG 3.3.8 / 3.3.9 (Accessible Authentication)** by forcing unaided transcription/memory.
  * **90-day expiry** guarantees another support-call spike in three months and encourages sticky-note/incremented passwords.
  * Missing breach-list screening lets compromised passwords through even when they pass the regex.
* **Fix:**
  * Require length over composition (starting points: **~15+ characters** for password-only accounts, **8+ characters** when MFA is enforced), allow **at least 64 characters** including spaces and Unicode, and drop uppercase/lowercase/number/symbol rules.
  * Screen new passwords against known breached/common lists with a plain message (`"This password appears in public data breaches — choose another"`).
  * Remove calendar-based expiration; force rotation only on breach evidence, suspected compromise, or user request. Avoid security questions and hints.
  * Allow paste and password managers (`autocomplete="new-password"` / `"current-password"`). You can drop the double-entry confirm-password field altogether if you include a visible Show/Hide toggle (`aria-pressed`).

---

#### 4. Segmented 6-digit OTP boxes ignoring paste & auto-submitting — Item #4 *(P1 · Frequent daily friction)*
* **Defects:**
  * Ignoring pasted codes breaks SMS/authenticator copy-paste and password-manager autofill, risking **WCAG 3.3.8 / 3.3.9** failures and pushing users to retype under time pressure.
  * Auto-submitting on the sixth digit traps typos immediately, triggers avoidable failed attempts/lockouts, and prevents fixing a slip before submission.
  * Missing an explicit fallback link compounds Item #5.
* **Fix:**
  * Replace the six boxes with a **single text input** using `inputmode="numeric"` and `autocomplete="one-time-code"`, paired with an explicit `Verify` button. (If your design system requires segmented boxes, accept a full pasted 6-digit string in any box, support smooth Backspace/arrow editing, and do not auto-submit before the user can review/fix a typo.)
  * Add a calm fallback link directly underneath (`"Enter a backup code"` / `"Try another way"`).

---

#### 5. Account-enumerating login errors — Item #3 *(P2 · Real security defect, lower immediate call driver)*
* **Defects:**
  * Distinguishing `"Email not registered in Hearthstone"` from `"Wrong password for owner@hearthstone.example"` lets attackers harvest valid landlord/tenant emails for targeted phishing and credential stuffing.
  * Echoing the account email inside the failure string confirms existence in screenshots, shared devices, and logs.
* **Fix:**
  * Return one uniform message on failed sign-in (`"Email or password didn't match"`) and on password-reset requests (`"If that email is on file, a reset link is on the way"`), paired with **server-side rate limiting** and uniform response timing.
  * **Prevent anti-enumeration from driving new tickets:** Keep the user's typed email intact *in the input field* on retry so typos are easy to spot. On the check-email screen, echo the submitted address with a quick link to fix a typo/try another email, remind users to check spam and alternate addresses, state a realistic delivery window (**1–5 minutes** starting point), offer a rate-limited resend button (**60-second cooldown** starting point), and show a calm route to human support (`[support channel]`).

---

### What Already Works (Keep Unchanged)
* **Keeping passkeys/WebAuthn available** — phishing-resistant auth is the right direction for landlord accounts; fix the trigger and copy, don't remove it.
* **Requiring MFA for landlords** — proportionate to payout, bank, and tenant-PII risk; fix recovery and usability rather than dropping MFA.
* **6-digit authenticator codes** — familiar and stronger than SMS-only; keep TOTP/passkeys ahead of SMS and fix the input mechanics.
* **No puzzle CAPTCHAs** — don't add cognitive image puzzles when fixing enumeration; rely on server-side throttling instead.

---

### Two Brief Notes
1. Pair these fixes with two invariants in your Account Security settings hub (Passkeys, Sign-in methods, MFA, Active sessions): block removing a user's last remaining sign-in method, and require recent step-up re-authentication before MFA/passkey edits or regenerating backup codes.
2. When rolling out the revised password and login rules, test the full flow with a password manager, paste, and screen reader on desktop and mobile so there is no clipping above the fold and no WCAG 3.3.8 regression.
