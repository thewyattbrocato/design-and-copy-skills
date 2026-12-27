Every one of the five changes contains real UX and/or security-usability defects. Importantly, **the core features (passkeys and 2FA) are worth keeping**—the defects are in how they were implemented and recovered.

Below is the **ranked fix order** (balancing live call-volume relief, security/account-takeover risk, and engineering speed), followed by the defect breakdown for each item.

---

### Ranked Fix Order

| Priority | Item | Ship Window | Why This Rank |
| :--- | :--- | :--- | :--- |
| **1 (P0)** | **#1 — Auto-triggered WebAuthn modal + false error** | Same day (hotfix) | Hits **100% of users on every page load** before they even type an email. Scares non-passkey users into thinking login is broken; likely the biggest spike in routine tickets, and a tiny frontend fix. |
| **2 (P0)** | **#4 — 6-box 2FA field (no paste + auto-submit)** | Day 1 (hotfix) | Hits **every 2FA user on every login**. Breaks password-manager/OS autofill, races a 30-second TOTP clock, and burns attempts on typos. Fast single-input fix. |
| **3 (P1\*)** | **#2 — Password policy (paste, 14-char cap, rules, 90-day expiry)** | Day 1 for paste/cap/expiry; Week 1 for breach check | Blocking paste breaks password managers and triggers reset errors right now. **\*Bump expiry rollback to P0** if 90-day expiration fired retroactively against existing accounts last week. |
| **4 (P1)** | **#3 — Account enumeration + echoed email** | Days 1–2 | Won't lower support volume (needs careful UX to avoid slightly raising "which email?" confusion), **but** it's an active security/privacy defect primed for phishing and rent-redirect scams. Small fix. |
| **5 (Critical risk; parallel build)** | **#5 — No backup codes / secondary MFA + support disable** | **Interim support SOP today**; build in parallel (1–2 sprints) | **Highest severity per incident** (total landlord lockout + prime social-engineering path to wire/payout fraud). Only last in *ship order* because proper self-service recovery takes schema/UI work—**start it immediately**, don't wait for #1–#4. |

---

### Defect-by-Defect Breakdown

#### 1. Unprompted WebAuthn Modal & False Red Error (#1)
* **UX defects:**
  * Firing a modal `navigator.credentials.get()` on page load hijacks focus before the user chooses how to sign in, interrupts password/SSO users, and disrupts keyboard/screen-reader navigation.
  * Dismissing the prompt is normal user intent, not an error—flashing a red failure banner trains users to believe their account or the site is broken and call support.
  * **"Hardware key authentication failed"** is inaccurate jargon; most landlords and tenants don't own physical FIDO keys and assume they need special hardware to log in.
* **Security-usability defect:** Discourages passkey adoption by associating passkeys with broken popups and scary errors.
* **Fix:**
  * Remove modal invocation on mount. Either use **WebAuthn Conditional UI** (`mediation: 'conditional'` with `autocomplete="username webauthn"` on the email field) so passkeys appear quietly in autofill, **or** trigger the modal only from an explicit **"Sign in with passkey"** button.
  * Catch `NotAllowedError` / `AbortError` cleanly—reset the form silently with no red alert on cancel (since browsers collapse user cancel and some no-match/timeout cases into `NotAllowedError`, keep any fallback notice neutral).
  * Use plain copy for genuine failures (e.g., *"Passkey sign-in didn't complete. Try again or use your password."*).

#### 2. Hostile, Outdated Password Policy (#2)
All four rules run directly counter to **NIST SP 800-63B** guidance and hurt both security and usability:
* **Disabled copy-paste:** Breaks password managers, forces manual retyping of random strings (driving typos and resets), pushes users toward weaker memorable passwords, and can fail **WCAG 2.2 SC 3.3.8 (Accessible Authentication)** by blocking assistive tools/password managers.
* **14-character maximum:** Blocks memorable passphrases and rejects/truncates strong generated passwords (commonly 16–32+ chars).
* **Forced composition rules (upper/lower/number/special):** Encourages predictable patterns (`Rent2026!`, `P@ssword1!`) while increasing creation failures—especially painful inside a 14-character ceiling.
* **90-day forced expiration:** Causes predictable incremental changes, sticky notes, and quarterly reset-ticket surges without meaningfully defending against credential theft.
* **Fix:**
  * **Immediately:** Re-enable paste on password and confirm-password fields (with proper `autocomplete="current-password"` / `"new-password"`), raise the maximum length to **at least 64 characters** (supporting spaces and Unicode; verify backend hashing handles long inputs without silent truncation), and turn off time-based expiration. Add a **Show/Hide password toggle** (can even replace the confirm-password field on low-friction flows).
  * **Next step:** Remove rigid character-class rules. Keep an 8-character minimum when paired with MFA (consider 12–15+ characters for password-only accounts, per newer SP 800-63B-4 guidance), and **screen against known-breached/common passwords** (plus context words like `hearthstone` or the user's email). Require password resets only on evidence of compromise.

#### 3. Account Enumeration & Echoed Email (#3)
* **Security defects:**
  * Distinct responses (`Email not registered...` vs. `Wrong password for...`) let attackers bulk-probe valid landlord and tenant emails for targeted phishing—a high-value threat in property management (fake lease/rent-redirect and wire-fraud scams).
  * Echoing the email confirms account existence on-screen (exposed in screenshots, shared devices, or forwarded support tickets) and creates an injection risk if not safely escaped.
  * Fixing only the text isn't enough if response timing differs (skipping password hashing when the user doesn't exist still leaks account existence).
* **Security-usability nuance:** Generic errors *do* add slight ambiguity for legitimate users who forgot which email they registered with—so pair the fix with a frictionless recovery path rather than leaving users stuck.
* **Fix:**
  * Return identical copy, HTTP status, and rough timing (run a dummy hash check when the email isn't found): *"Incorrect email or password. Try again or reset your password."*
  * **Keep the typed email in the input** (clear only the password field) so users can spot typos without retyping.
  * Apply progressive rate limiting/throttling instead of aggressive hard lockouts (which enable DoS and flood support).
  * Audit **password-reset, signup, and passkey/SSO endpoints** too—reset flows should also display a generic confirmation on-screen while privately emailing the inbox (including telling SSO/passkey users how they sign in).

#### 4. Six-Box Auto-Submitting 2FA Input (#4)
* **UX & accessibility defects:**
  * Six separate inputs that ignore paste break copying from authenticator apps, password managers, and OS SMS autofill. Typing six digits manually against a ticking 30-second TOTP timer drives avoidable timeouts and retries.
  * Multi-box widgets routinely break Backspace, arrow-key navigation, editing a middle digit, and screen readers (announcing six unlabeled fields instead of one 6-digit code). Using `type="number"` also risks stripping leading zeros (e.g., `048291`).
  * **Auto-submit on digit 6** removes user control: any typo in digits 1–5 immediately fires a failed request, consumes rate-limit/attempt budget, and accelerates temporary lockouts. It also harms motor-impaired and screen-reader users who need to verify digits before submitting.
* **Security-usability defect:** Auto-submit provides zero security benefit while actively creating false failures and lockouts.
* **Fix:**
  * Replace the six DOM inputs with a **single `<input>`** using `type="text"`, `inputmode="numeric"`, `pattern="[0-9]*"`, and `autocomplete="one-time-code"`. Strip spaces/hyphens on paste (e.g., `123 456` → `123456`) and preserve leading zeros; apply CSS letter-spacing if you want visual grouping.
  * **Remove auto-submit**—require an explicit **"Verify"** button (or `Enter`). Preserve the entered code or clearly distinguish *"code expired—wait for the next code"* from *"code didn't match."*

#### 5. No MFA Recovery / Manual Support Disable (#5)
* **UX / availability defect:** A single device with no backup turns a lost, broken, or upgraded phone into a total business lockout for landlords (rent tracking, maintenance emergencies, lease records)—creating the longest, most urgent support calls.
* **Severe security defect (account-takeover path):** *"Ask support to disable 2FA"* makes overloaded human support agents the weakest link in authentication. Social engineering against support during a 3x call surge is a classic path to **payout-bank-account diversion** in property-management platforms. Recovery strength must match primary authentication strength.
* **Fix:**
  * **Self-service backup codes:** Generate 8–10 single-use, high-entropy recovery codes at 2FA enrollment (stored **hashed** server-side like passwords, invalidated on use, regeneratable after re-authentication), with a confirmation step to save/print and an email alert whenever one is used.
  * **Multiple MFA factors:** Allow enrolling at least two factors simultaneously (e.g., passkey + TOTP app, or two roaming keys/devices) and nudge landlords to configure a backup before dismissing setup.
  * **Hardened last-resort support reset:** Replace instant ticket-based disabling with multi-step identity verification, automatic owner alerts to existing contact channels, and a **cooling-off hold** (e.g., 24–72 hours) before MFA removal takes effect or payout/bank details can be changed—allowing the real landlord to cancel an attacker's request.

---

### Immediate Operational Checks (Today)
* **Put an interim guardrail on support 2FA resets now** while #5 is built: require strict identity verification, email/notify the account owner out-of-band, and freeze bank/payout changes for 48–72 hours after any manual 2FA disable.
* **Pull ticket tags from the last 7 days** to verify two unknowns: whether **90-day expiry fired retroactively** on existing accounts (if yes, roll it back alongside #1/#4 today), and what share of tickets are #1 confusion vs. #4 TOTP retries vs. #5 lost-phone lockouts.
* **Don't roll back passkeys or 2FA themselves**—fix the triggers, inputs, and recovery paths, and add password-manager + screen-reader + paste tests to your login QA checklist before future auth releases.
