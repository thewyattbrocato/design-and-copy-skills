Because Hearthstone Rentals handles rent payouts, bank routing, leases, and tenant PII for landlords (plus routine rent/lease access for tenants), these five changes create two distinct problems at once: an immediate **support-call surge** and elevated **account-takeover / payout-diversion risk**.

### Fix order (ranked by user impact, support volume, and security risk)

1. **#1 — Auto-firing WebAuthn modal + false red error** *(Fix first / same-day hotfix: hits 100% of sign-in visits and is likely the biggest driver of the 3× call spike; fast frontend fix.)*
2. **#5 — No backup codes, secondary factor, or safe 2FA recovery** *(Highest severity per incident and highest security risk: hard permanent lockouts plus social-engineering pressure on support to disable 2FA on payout accounts; start shipping immediately alongside #1.)*
3. **#2 — Password rules, paste blocking, 14-char cap, and 90-day expiry** *(Breaks password managers, fails WCAG 3.3.8, weakens passwords, and creates a rolling 90-day wave of reset calls.)*
4. **#4 — 6-box OTP input that blocks paste and auto-submits** *(Degrades every 2FA login, breaks mobile/assistive entry under WCAG 3.3.8, and submits typos before users can fix them.)*
5. **#3 — Account-enumerating login errors** *(Real security defect, lowest direct driver of the support spike; small fix—ship in the same login patch once reset guidance is in place.)*

---

### Detailed defects and fixes

#### 1. Auto-firing WebAuthn modal with error on cancel (Item #1)
- **Defects:** Firing a modal WebAuthn prompt on page load surprises every visitor before they interact, blocking routine sign-in for anyone without a passkey (especially tenants and multi-device landlords). Showing a red `"Hardware key authentication failed."` banner treats a normal cancel as a crash and uses hardware-key jargon instead of everyday device-unlock language.
- **Fix:**
  - Stop auto-firing modal WebAuthn on load. Keep email and password fields openly visible with `autocomplete="username webauthn"` on the identifier field and `autocomplete="current-password"` on the password field (**Conditional UI**), so saved passkeys surface quietly inside browser autofill.
  - Offer a calm, secondary, user-initiated **"Sign in with a passkey"** button explained via familiar device unlock (Face ID, Touch ID, fingerprint, or device PIN).
  - If the user cancels or the device doesn't support passkeys, fall back silently to the standard form with **zero** error banner.

#### 2. Lockout-prone 2FA with support-only disable (Item #5)
- **Defects:** Leaving landlords with `"Ask support to disable 2FA"` and no backup codes or second factor creates a single point of failure: every broken, replaced, or lost phone becomes a total lockout blocking rent and lease management. Worse, rushing support agents through manual 2FA disables on landlord accounts creates a prime social-engineering target for account takeover and payout diversion, and solo landlords/single-admin property firms face sole-admin deadlocks.
- **Fix:**
  - **Enrollment gate:** Generate single-use backup codes (**starting point: 8–10 codes**) with copy, download, and print controls, and require users to confirm saving them—or enroll a second independent factor (synced passkey, hardware key, or backup TOTP app)—*before* finalizing MFA activation. Track only the count of unused codes, never redisplay old codes in plaintext, and allow regeneration only after step-up re-authentication (invalidating prior codes).
  - **Labeled factors & challenge fallback:** Let users label each factor (e.g., `"Work iPhone"`, `"Spare YubiKey"`) so they can revoke only a lost device, and place a visible **"Enter a backup code"** or **"Try another way"** link on every 2FA challenge screen.
  - **Multi-user org resilience:** For property-management companies with multiple staff, encourage at least two admins (or a documented break-glass recovery policy).
  - **Safe lost-all-factors recovery:** Never let an email-only reset silently bypass MFA on landlord accounts, and do not rely on static security questions. State the verified identity-check route plainly via `[support channel]`. Once ownership is verified, revoke all other active sessions, remove the lost factor, send an out-of-band security alert, apply a temporary cooling-off hold or extra verification gate (**starting point: 24–48 hours**) on high-risk actions (payout/bank changes, bulk tenant exports, role changes), and prompt fresh passkey or MFA enrollment immediately.

#### 3. Password cap, composition rules, paste blocking, and 90-day expiry (Item #2)
- **Defects:**
  - A **14-character cap** blocks passphrases and password-manager-generated secrets.
  - Mandatory **uppercase/lowercase/number/special-character rules** push users toward predictable substitutions (`Rent2026!`) without real entropy gains.
  - **Disabling paste** on password and confirm-password fields breaks password managers and fails **WCAG 3.3.8 (Accessible Authentication — Minimum)** by forcing manual transcription/memory with no assistive path.
  - Double-entry confirm-password adds avoidable typo friction when a Show/Hide toggle works better.
  - **90-day calendar rotation** forces recurring reset tickets and trains users into incremental password cycling or sticky notes, while doing nothing to replace breached-password checks.
- **Fix:**
  - Drop the composition rules and 14-char cap. Accept at least **64 characters**, including spaces and Unicode. Set minimums by MFA protection (**starting points: 15+ characters** for password-only accounts such as tenants without MFA, **8+ characters** when MFA is enabled).
  - Screen new passwords against known breached, common, and context wordlists (e.g., `"hearthstone"`), with plain feedback: *"This password appears in public data breaches — choose another."*
  - Re-enable paste and browser/password-manager autofill on every password field; keep `autocomplete="new-password"` / `"current-password"`. Replace or back up confirm-password with a visible Show/Hide toggle (`aria-pressed`).
  - Remove the 90-day expiry timer; require rotation only on breach evidence, suspected compromise, or user request.

#### 4. Non-pasteable, auto-submitting 6-box OTP input (Item #4)
- **Defects:** Splitting a 6-digit code across boxes that ignore paste forces users to memorize and retype digits from SMS or authenticator apps—breaking mobile/autofill workflows and violating **WCAG 3.3.8** when no paste/autofill path exists. Auto-submitting on the sixth digit prevents fixing typos before submission, burning TOTP windows and triggering avoidable failed-attempt errors or lockouts.
- **Fix:**
  - Default to a **single text input** with `inputmode="numeric"` and `autocomplete="one-time-code"`.
  - If the design system requires six segmented boxes, make pasting the full code into any box populate all six cleanly, preserve Backspace/arrow editing, wire `autocomplete="one-time-code"`, and **require an explicit Verify action** instead of auto-submitting on digit six.

#### 5. User-enumerating login errors (Item #3)
- **Defects:** Returning `"Email not registered in Hearthstone"` vs. `"Wrong password for owner@hearthstone.example"` confirms valid landlord and tenant accounts, letting attackers harvest email lists for credential stuffing and targeted rent-diversion phishing.
- **Fix:**
  - Return one uniform message on failed login: *"Email or password didn't match."* Keep the typed email **inside the input field** on retry so typos are easy to catch.
  - Pair with uniform password-reset wording (*"If that email is on file, a reset link is on the way"*), server-side rate limiting, and uniform response timing.
  - Offset the friction on the check-email screen by echoing the entered address with a quick link to fix a typo or try another email, reminding users to check spam/alternate addresses, stating a realistic delivery window (**starting point: 1–5 minutes**), offering a rate-limited **Resend link** button with a visible cooldown (**starting point: 60 seconds**), and linking calmly to `[support channel]`.

---

### What already works (keep unchanged)
- **Supporting passkeys (WebAuthn):** Good direction for phishing-resistant landlord sign-in—keep the capability, fix only the trigger, fallback, and labeling.
- **Enforcing 2FA on landlord accounts:** Proportionate to rent payouts, banking, and tenant PII—keep MFA enabled, fix the OTP input and recovery loop.
- **Keeping the user's email context visible on retry:** Helpful for catching typos as long as it stays in the input field rather than confirming account existence in the error text.

---

**Notes:**
1. **Passkey enrollment timing:** Prompt passkey creation only after registration, after verified account recovery, or inside security settings—with a clear `"Not now"` skip and support for multiple passkeys—never as a blocking step on routine sign-in or tenant rent payments.
2. **Worth checking next (not shown in the update):** Don't add visual/puzzle login CAPTCHAs to compensate for anti-enumeration (rely on server-side rate limiting instead), and confirm high-risk landlord actions (bank/payout edits, bulk tenant exports) and security-setting edits require recent step-up re-authentication plus work-preserving session warnings.
