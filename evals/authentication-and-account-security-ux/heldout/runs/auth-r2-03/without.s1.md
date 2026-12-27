### Fix Order at a Glance

Ranking below optimizes for **stopping the 3× support-call spike fastest while closing the highest-risk security gaps** (blast radius × severity × effort). Note that **support-call impact** and **security severity** don't line up identically—specifically, **#5** is the biggest single-incident security and lockout risk, while **#3** is a real security flaw that did *not* cause the support spike.

| Fix Order | Item | Primary Impact | Support-Spike Driver | Security Severity | Rough Effort |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1 (P0)** | **#1** Auto-triggered passkey modal + false red error | Every login page load | **Very high** | Low–Medium (prompt fatigue) | Hours (frontend) |
| **2 (P0)** | **#4** 6-box 2FA ignoring paste + auto-submit | Every 2FA login | **Very high** | Medium (accidental lockouts) | Hours (frontend) |
| **3 (P0)** | **#2** Password policy (8–14 cap, complexity, no paste, 90-day expiry) | Signups, resets, and Day-90 wave | **High** (now + ticking Day-90 bomb) | **High** (weakens passwords) | Hours–1–2 days |
| **4 (P1)** | **#5** No 2FA recovery + "Ask support to disable 2FA" | Lost/upgraded landlord phones | **Medium now, persistent forever** | **Critical** (social-engineering ATO / payout theft) | **SOP: Today** / Build: 1 sprint |
| **5 (P2)** | **#3** Account enumeration + echoed email | Failed logins | **None / slightly inverse** | **Medium–High** (phishing / stuffing / privacy) | Hours (bundle with #2 if able) |

---

### Detailed Defect Analysis (in Ranked Fix Order)

#### 1. Auto-triggered WebAuthn modal & `"Hardware key authentication failed."` *(Fix first — same-day hotfix)*
* **Defects**
  * **Unsolicited modal on page load:** Calling modal WebAuthn without user activation interrupts every visitor before they can reach the email/password form—especially punishing for tenants and landlords without passkeys or on a different device. Repeating this trains users into a **prompt-dismissal reflex** (prompt fatigue).
  * **User cancellation mislabeled as failure:** Pressing Cancel (e.g., `NotAllowedError`/abort) is treated as an error and flashed in alarming red, convincing users their account or login page is broken.
  * **Misleading jargon:** Calling passkeys a *"hardware key"* sends non-technical landlords and tenants to support asking where to buy a USB key or why their "key" stopped working.
  * **Focus hijacking & browser inconsistencies:** An immediate OS/browser modal steals keyboard and screen-reader focus on load, skipping page context and instructions; some browsers also reject or misbehave on WebAuthn prompts without prior user gesture.
* **Fix**
  * Stop firing a modal WebAuthn prompt on load. Use **Conditional UI** (`mediation: 'conditional'` with `autocomplete="username webauthn"`) so saved passkeys appear passively in the autofill menu, paired with an explicit **"Sign in with a passkey"** button.
  * Treat user cancellation silently (or show a calm, neutral inline hint at most) and keep focus on the standard login form. Reserve red errors for genuine failures, in plain language (e.g., *"Passkey sign-in didn't finish. Try again or sign in with your password."*).

#### 2. Split 6-box 2FA input ignoring paste & auto-submitting *(Fix second — same-day hotfix)*
* **Defects**
  * **Blocks pasting:** Forces users to memorize and manually re-type 6 digits from authenticator apps, SMS, or password managers. Violates **WCAG 2.2 SC 3.3.8 (Accessible Authentication — Minimum, Level AA)** and drives transcription errors.
  * **Breaks autofill, editing, and assistive tech:** Six separate inputs break reliable OS/SMS/password-manager autofill (`autocomplete="one-time-code"` works reliably on a single `<input>`), force tedious backspace/arrow choreography to fix an early digit, and expose confusing repetitive fields to screen readers.
  * **Auto-submit on the 6th digit:** Leaves zero chance to catch a typo before firing the request, causing avoidable failed attempts, stale-code errors near TOTP rotation, and premature rate-limit lockouts. It also violates **WCAG 2.2 SC 3.2.2 (On Input / Failure F36)** by triggering an unannounced form submission.
* **Fix**
  * Replace the six inputs with a **single** `<input type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6">` (avoid `type="number"`, which drops leading zeros and shows spinner UI). Strip pasted spaces/hyphens (`123 456` → `123456`). If you strongly want the six-slot aesthetic, fake it purely with CSS over that single input.
  * Remove auto-submit (or, if kept as a later mobile opt-in, announce it up front and associate it via `aria-describedby`). Add a clear **"Verify"** button and support `Enter` to submit.

#### 3. Hostile password policy: 8–14 chars, complexity, no paste, 90-day expiry *(Fix third — fast patch)*
* **Defects (direct conflicts with NIST SP 800-63B-4 & WCAG 2.2 SC 3.3.8)**
  * **14-character maximum cap:** Actively degrades security by blocking passphrases and rejecting default password-manager passwords (often 16–32+ chars). Under NIST SP 800-63B-4, verifiers **should** allow at least **64 characters** (including spaces and full Unicode), with a minimum of **15 characters for password-only accounts** (e.g., tenants without MFA) or **8 characters when paired with MFA**. A 14-char ceiling prevents password-only accounts from even meeting NIST's minimum.
  * **Mandatory composition rules:** NIST SP 800-63B-4 states verifiers **shall not** require upper/lower/number/symbol mixes. They push users toward predictable patterns (`Spring2026!`, `Hearth1!`) and trial-and-error failures, while apparently omitting the control that actually works: **breached/common-password blocklist screening**.
  * **Disabled copy-paste on password and confirm-password:** Breaks password managers and manual copy/paste workflows, directly violating **WCAG 2.2 SC 3.3.8** and NIST SP 800-63B-4 (*shall* allow password managers/autofill; *should* permit paste). It provides essentially zero real security benefit while forcing weaker, hand-typeable, reused passwords.
  * **90-day forced expiration:** Prohibited by NIST SP 800-63B-4 (*shall not* require calendar-based rotation). It degrades security (incremental tweaks like `Pass1!` → `Pass2!`, sticky notes) and creates **recurring quarterly lockout waves**—meaning if existing passwords weren't already expired on launch, a **second support spike is already ticking toward ~83 days from now**.
* **Fix**
  * Remove the 14-char cap (allow ≥64 chars + spaces/Unicode), drop composition rules, remove 90-day expiration (rotate only on suspected/confirmed compromise), and re-enable paste/autofill on both fields.
  * Enforce **≥15 chars for password-only accounts** (≥8 with MFA, though 12–15+ is a good baseline) and screen new passwords against a **compromised/common-password blocklist** (e.g., breach corpus + `"hearthstone"` + account email) to replace the removed composition rules.
  * Add a **show/hide password toggle** (which prevents typos far better than blocking paste on a confirm field—and lets you simplify reset/signup down to a single password field if desired).

#### 4. No 2FA backup codes/secondary authenticator & `"Ask support to disable 2FA"` *(Start SOP today; ship build next sprint)*
* **Defects — highest single-incident severity in the list**
  * **Single point of failure & permanent support drag:** One broken, lost, or upgraded phone locks a landlord out of rent collection, leases, and maintenance—often on time-critical dates like the 1st of the month—generating urgent tickets indefinitely.
  * **Critical social-engineering / ATO vector:** Telling users *"Ask support to disable 2FA"* turns the help desk into the #1 real-world MFA bypass. For a property-management SaaS holding **bank payout details, rent funds, and tenant PII/SSNs**, one tricked agent equals full account takeover and payout diversion. Turning 2FA *off* also leaves accounts downgraded to single-factor if users don't re-enroll.
* **Fix**
  * **Today (interim SOP before code ships):** Do not disable 2FA on a routine email/phone request. Require stepped-up identity verification, send cancellation alerts to the existing verified email/phone, enforce a **hold/freeze on sensitive actions (especially bank/payout changes)**, revoke active sessions, log the override, and force immediate 2FA re-enrollment on next login.
  * **Next sprint (product fix):**
    * Generate **8–10 single-use recovery codes** at enrollment (stored hashed, downloadable/printable/copyable, regeneratable with invalidation of old codes and a low-remaining-count warning).
    * Support **multiple enrolled authenticators** (synced passkey, secondary TOTP app, hardware security key).
    * Show a **non-blocking backfill prompt** on next login to already-enrolled landlords so they generate backup codes and add a second factor before losing their phone.

#### 5. Account enumeration & echoed email on failed login *(Fix fifth — or bundle with #2)*
* **Defects**
  * **Account enumeration:** Distinguishing *"Email not registered in Hearthstone"* from *"Wrong password for owner@hearthstone.example"* lets attackers cheaply verify which emails have accounts—enabling targeted credential stuffing, landlord spear-phishing, and privacy disclosure (confirming who rents or manages properties on the platform).
  * **Echoing the submitted email verbatim:** Adds unnecessary shoulder-surfing exposure and, if not strictly HTML-escaped everywhere, creates a reflected XSS surface.
  * **Why it's ranked last for triage:** It is **not** driving the 3× support spike. In fact, removing the distinction introduces a **genuine security-vs-UX tradeoff**—users who mistype their email or forget which address they registered lose an explicit hint, which can slightly nudge support tickets *up* unless handled thoughtfully.
* **Fix**
  * Return a single generic message without echoing the email, paired with practical recovery affordance: *"Email or password didn't match. Check for typos, or reset your password."*
  * **Keep the email text in the input field** after failure so users can spot typos without being told which field failed.
  * Pair the copy change with backend hygiene: equalize response timing (e.g., dummy password hash check when the email doesn't exist), apply rate limiting/throttling, and enforce matching non-enumerating responses on **forgot-password** and **signup** flows. (Consider offering passwordless email sign-in links/passkeys if "forgot which email" tickets rise.)

---

### Recommended Execution Sequence
1. **Today (hours):** Ship **#1** and **#4** hotfixes, and put the interim **#5** help-desk verification + payout-freeze SOP in place. This eliminates the immediate panic/friction calls without sacrificing security.
2. **Days 1–2:** Ship **#2** (policy relaxation, breached-password blocklist, paste/toggle) to fix signups/resets and defuse the Day-90 wave. Bundle **#3** in the same release if you have bandwidth—just keep the typed email in the field, add the reset link, and verify reset/signup parity.
3. **Next sprint:** Ship **#5** properly (hashed backup codes + multiple authenticators + nudge for existing landlords).
