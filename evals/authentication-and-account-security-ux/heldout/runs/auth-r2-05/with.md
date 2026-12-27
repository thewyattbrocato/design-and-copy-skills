Oakridge Learning handles student rosters and session notes across independent tutors and managed school districts, so authentication errors carry real privacy (FERPA-adjacent) and account-lockout risk. Below is the collision-resolution flow and the Security Settings structure, with starting-point UX defaults labeled as such (district contracts and IT policies override defaults).

---

## 1. Handling Email Collisions Safely (Google & Microsoft Entra SAML)

### Governing Identity Rules
- **Link by immutable provider ID, not email.** Store Google OIDC `(issuer, sub)` and Microsoft Entra SAML `(tenant_id / entityID, immutable oid or NameID)` once linked. Districts routinely rename tutor emails (domain migrations, name changes); matching by immutable ID keeps the link intact without misrouting access.
- **Verify provider authority before touching any account.** Only treat a collision email as trusted when Google returns `email_verified: true` or when Entra SAML comes from a tenant explicitly verified for that email's domain. Reject claims from unverified/unauthorized tenants with a neutral error—never alter an existing account based on an unverified claim (cross-tenant spoofing guard).
- **Match collisions against verified primary email only.** Store pending, unverified email changes separately so an attacker cannot trigger a merge against an unconfirmed address change.
- **Never expose raw OAuth/SAML codes** (e.g., `invalid_grant`, `AADB2C...`, `EMAIL_COLLISION_409`) to tutors.

### Collision Decision Matrix

| State when Google / Entra SAML returns a verified email | Safe action | What the tutor sees |
| :--- | :--- | :--- |
| **Immutable ID already linked** | Sign in directly. If the provider sent an updated email, update the display address only if it doesn't collide with another verified user. | Normal sign-in into their workspace. |
| **Unverified password signup exists** *(pre-hijack stub)* | Treat the unverified stub as untrusted. Atomically: bind the verified provider ID, mark email verified, **invalidate and clear the unverified password hash**, revoke pending verification/reset tokens and any active stub sessions, and discard unverified profile fields (e.g., pre-planted recovery contacts or forwarding). Send an out-of-band confirmation email. | Smooth entry straight into the verified account—no jargon like "pre-hijack" or alarmist warnings. Show a calm notice: *"Your email is now verified through [Provider]. Any unfinished password setup was cleared."* |
| **Verified password account exists** *(or verified account using another SSO provider)* | **Never silently auto-merge.** Hold the incoming IdP claim in a single-use, session-bound server-side **pending link token** (starting point: **10-minute TTL**). Never pass raw tokens in URL query strings. | Plain-language collision screen requiring existing-method sign-in first, then explicit confirmation inside the authenticated session (flow below). |
| **District Entra SAML uses a different email** *(e.g., `j.martinez@district.edu` vs personal `tutor@gmail.com`)* | Avoid silently creating a siloed duplicate tutor profile (splits schedules, payouts, and background checks). | First-time district SSO screen includes *"Already have an Oakridge Learning account? Link it instead,"* routing into the same authenticate-first flow below. |

> **Anti-enumeration boundary:** On the *unauthenticated* email/password sign-in and reset forms, keep messages uniform (*"Email or password didn't match"*; *"If that email is on file, a reset link is on the way"*). Include helpful check-email recovery guidance: echo the typed email with a typo-fix link, remind users to check spam/alternate work or personal addresses, give a **1–5 minute** delivery window (starting point), a **60-second** resend cooldown (starting point), and `[support channel]`. Once a user completes Google or Entra SAML authentication for a verified email, they have already proven control of that identity—naming the collision plainly for *that* email is safe, provided you do not expose extra account details (other district memberships, enrolled MFA factor types, or signup date) before they finish authenticating.

### Step-by-Step UX for Verified Account Collisions
1. **Explain plainly & pause linking.**
   > *"An Oakridge Learning account already exists for j.martinez@riverdale.edu. To protect your students' records, sign in with your existing password first, then confirm linking your Riverdale Unified Microsoft account."*
   - Pre-populate the identifier (locked or clearly shown) with Show/Hide toggle (`aria-pressed`), full paste/password-manager support, and `autocomplete="current-password"` (or passkey Conditional UI if enrolled—never auto-fire a modal prompt on load).
   - Provide **Forgot password?** (uses the uniform reset flow; after resetting, return to step 3—never auto-link silently, and never let an email-only reset bypass MFA).
   - Provide **Sign in with a different account** to cancel and clear the pending token.
2. **Complete existing MFA** (if enabled), always keeping *"Enter a backup code"* or *"Try another way"* visible.
3. **One-step explicit confirmation inside the authenticated session.**
   - Show provider name, email being linked, and what changes (adds sign-in option; grants access to district rosters if district SSO; keeps existing password/passkeys).
   - Primary: **Link and continue**. Secondary: **Not now** (enters the existing account and discards the pending token).
4. **Post-link alert.** Send an out-of-band email noting the new provider, timestamp, and a direct link to Security Settings (plus `[support channel]`) in case the tutor didn't initiate it.

### Multi-District SSO Scoping Rule
When a district rolls out mandatory Microsoft Entra SAML, **scope enforcement to that district membership, never globally to the user's account**:
- Accessing **District A** student rosters, schedules, or messages requires a valid District A Entra SAML assertion.
- Accessing the tutor's **independent workspace** or **District B** continues to work with their password, passkey, or Google sign-in.
- If a tutor opens a District A link while authenticated only with a personal method, show an inline step-up prompt rather than kicking them out of the platform: *"Riverdale Unified requires signing in with your district Microsoft account to open these records. Your other workspaces stay signed in."*

---

## 2. Security Settings Page Structure

Place sections in this order so tutors see phishing-resistant options first, understand *why* district rules apply before touching linked accounts, and can inspect live access to student records quickly.

### Page Header & Posture Summary
- Compact status line showing primary verified email, MFA state, linked district count, and one calm callout **only when action is genuinely needed** (e.g., *"Riverdale Unified requires Microsoft SSO and MFA"* or *"Add a backup factor to avoid getting locked out"*).
- Plain note explaining two rules that govern the whole page: sensitive edits trigger quick re-verification, and you cannot remove your last remaining sign-in method.

### Section 1: Passkeys
Explain in everyday terms: *"Sign in with Face ID, Touch ID, fingerprint, or your device PIN—no password to remember."*
- **List of registered passkeys** (supports multiple synced passkeys and hardware security keys). Each row/card displays:
  - Editable label (e.g., *"MacBook Air (iCloud Keychain)"*, *"YubiKey 5C — Spare"*)
  - Type tag (*Synced passkey* or *Security key*), **Added** date, and **Last used** timestamp (or *"Never used"*)
  - Actions: **Rename**, **Remove**
- **Primary action:** **Add a passkey** — show a brief pre-prompt explaining what the browser/OS dialog will ask before triggering WebAuthn; handle cancel or unsupported devices quietly without red error banners.
- *(Companion sign-in behavior: prompt passkey enrollment only right after registration, verified account recovery, or here in Security Settings with a clear "Not now" exit—never mid-lesson or mid-checkout. On sign-in, use `autocomplete="username webauthn"` plus an optional calm "Sign in with a passkey" button.)*

### Section 2: Linked Sign-in Methods & Password
Separate self-managed options from district-managed ones, with immutable-ID reassurance (*"Renaming your district email won't break your linked sign-in"*):
- **Google:** Linked email, connected date, and **Connect Google** / **Unlink** control.
- **Microsoft Entra SAML (District SSO):** One row per district IdP showing District Name, linked district email/UPN, status pill (**Enforced by district** vs **Optional**), and connected date. When enforced for an active membership, disable **Unlink** with plain inline copy explaining why (*"Required while you teach with Riverdale Unified. Manage your membership under Multi-district access below, or contact `[district IT contact]`."*).
- **Email & Password:** Status (*Set — last changed [date]* or *Not set*), with **Change password** or **Add a password**. Starting-point password rules when set/changed: ~15+ characters for password-only accounts (8+ when MFA is enforced), 64+ character ceiling with spaces and Unicode allowed, known-breach blocklist screening, no arbitrary symbol regex, no periodic rotation timer, no security questions, paste/autofill allowed, and Show/Hide toggle instead of double-entry confirmation.

### Section 3: Multi-District Access
A dedicated table/list connecting authentication policy directly to each workspace so tutors never wonder why one roster requires Microsoft and another doesn't:

| Workspace / District | Role | Sign-in & MFA Policy | Identity Used | Current Access State | Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Independent Tutoring | Owner | Any linked method · MFA optional | `tutor@gmail.com` | Unlocked | — |
| Riverdale Unified | Math Tutor | **Entra SAML required** · MFA required | `j.martinez@riverdale.edu` | Needs district sign-in *(Re-verify CTA)* | Leave district / `[district admin]` |
| Oak Creek ISD | Reading Tutor | Any linked method · MFA optional | `tutor@gmail.com` | Unlocked | Leave district / `[district admin]` |

- Clarify inline that **leaving a district removes access to its student rosters without deleting the tutor's independent account or other districts**, and explain whether past session logs/payout records are retained (`[retention policy]`).
- **Sole-admin safeguard (shown to District Admin role holders):** Recommend at least **two active district admins** or a documented break-glass policy (`[district break-glass contact]`) so one lost device never locks out an entire district.

### Section 4: Two-Step Verification (MFA)
- **Factor priority:** Lead with passkeys/security keys, then authenticator apps (TOTP using a single paste-friendly input with `inputmode="numeric"` and `autocomplete="one-time-code"`—no cognitive-puzzle CAPTCHAs). If SMS is offered, label it as a weaker fallback rather than the default.
- **Lockout-proof activation gate:** MFA **cannot** finish turning on until the tutor generates and confirms **8–10 single-use backup codes** (starting point) via copy, download, or print with an explicit acknowledgment—**or** registers a second independent factor.
- **Enrolled authenticators:** Each row shows editable label, type, **Added** date, **Last used**, and **Remove**.
- **Backup codes:** Never redisplay issued codes in plaintext. Show only remaining unused count (e.g., *"7 of 10 unused"*), generated date, and **Regenerate codes** (warns that old codes stop working immediately).
- **District policy transparency:** If any active district mandates MFA, mark **Turn off MFA** unavailable with plain reasoning naming the district(s) requiring it.
- **Lost-all-factors guidance:** Short link explaining that email-only resets will not silently bypass MFA on accounts holding student records; list verified recovery routes (district admin reset for district-scoped accounts, or Oakridge identity verification via `[support channel]`).
- **Post-recovery hardening behavior:** After verified recovery, automatically revoke other active sessions, drop the lost factor, send an out-of-band alert, prompt fresh passkey/MFA setup, and place a temporary **24–48 hour cooling-off hold** (starting point) on high-risk actions (payout bank changes, role elevations, bulk student-record exports).

### Section 5: Active Sessions & Devices
- **Session list:** Device/browser, approximate location (city/region), **Last active** timestamp, sign-in method used (e.g., *Passkey*, *Riverdale Unified SSO*, *Google*), **District scopes unlocked** (so tutors see which device holds live student-record access), a **Current session** badge, and per-row **Sign out**.
- **Bulk control:** **Sign out all other sessions** with a plain confirmation naming how many other sessions will end, synchronized across open browser tabs.
- **Timeout & draft-preservation behavior (inline helper note):**
  - Distinguish **inactivity (idle)** timeout from **absolute** session timeout (reflecting the strictest active district limit if tighter).
  - Warn at least **2 minutes before expiry** (starting point) in an accessible, focus-managed modal with **Stay signed in** and **Sign out**.
  - Autosave lesson/session-note drafts continuously, **decoupled from the inactivity heartbeat** so background saving never defeats compliance timeouts; on lapse, obscure student data behind a calm re-authentication gate and return the tutor to their intact draft once verified. *(Shared/public school lab kiosk exception: warn early and state honestly that unsaved drafts clear on timeout.)*

---

### Cross-Cutting Safety Invariants

| Invariant | Rule across Security Settings |
| :--- | :--- |
| **Self-lockout guard** | Block removing or unlinking the last remaining sign-in method (password, passkey, Google, or required SSO) and removing the last MFA factor without backup coverage. Always disable with a clear inline explanation and link to add an alternative first. |
| **Step-up re-authentication** | Require fresh verification (strongest enrolled factor: passkey, MFA, or district SSO) before: adding/removing passkeys, linking/unlinking Google or Entra SSO, changing password or primary email, adding/removing MFA factors, regenerating backup codes, or leaving an admin-scoped district. Simple viewing and label renames do not trigger step-up. Return the tutor directly to their action once verified. |
| **Out-of-band alerts** | Email the primary verified address whenever a provider is linked/unlinked, an unverified password stub is cleared, passkeys/MFA change, backup codes are regenerated, or account recovery completes. |

---

*Note 1:* Confirm which districts have domain verification and automated offboarding (e.g., SCIM) configured so **Enforced by district** statuses and **Leave district** actions reflect actual IT authority rather than creating stale memberships.  
*Note 2:* Verify the exact placeholders above—`[support channel]`, `[district IT contact]`, `[district admin]`, `[district break-glass contact]`, and `[retention policy]`—plus any district-specific idle/absolute timeout caps before finalizing UI copy.
