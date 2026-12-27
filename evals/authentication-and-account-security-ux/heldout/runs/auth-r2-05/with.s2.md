### Context & Risk Tier

Oakridge Learning tutors access student rosters and tutoring notes across independent and district-managed workspaces. Because accounts span mutable personal emails and district-managed identities, authentication needs to protect against silent account takeover and cross-tenant spoofing while never locking legitimate tutors out of unrelated districts or wiping active session notes.

> All numbers below (timers, code counts, password lengths) are labeled **starting-point UX defaults**; override them where a district contract or compliance policy sets stricter rules. Bracketed placeholders (`[support channel]`, `[district IT contact]`) mark org-specific details to fill in.

---

## 1. Handling Email Collisions Safely

### Core identity rules (applies to every flow)
- **Match by immutable subject ID, not email.** Once linked, key external logins on `(provider_type, issuer/tenant_id, immutable_subject_id)` — Google `sub`, and Entra tenant ID + `oid` (or persistent `NameID`, never mutable `UPN` or `email` alone). If a tutor's district email changes later, they still land in the same account. Update the linked provider's display email from the signed assertion; do not silently overwrite the primary account email across other districts without confirmation.
- **Require authoritative email verification before trusting a collision.** Validate cryptographic signatures, issuer, audience, and tenant binding. For Google, require `email_verified: true`. For Microsoft Entra SAML, trust an asserted email for collision resolution **only if its domain is verified on that district's Entra tenant configuration in Oakridge** — an external guest/B2B Entra user carrying `@gmail.com` or another district's domain must be treated as unverified so one district tenant cannot pre-hijack or overwrite an account elsewhere.
- **Never show raw protocol errors** (`AADSTS...`, `email_already_exists`, `invalid_grant`).

### Collision decision matrix

| Scenario | Security risk | Action & UX behavior |
| --- | --- | --- |
| **Unverified password signup exists** + trusted, verified Google or Entra SAML login matches email | Pre-hijack squatting: attacker planted a password before the real owner signed up. | **Clear the stub and claim for SSO.** Atomically attach the verified provider subject ID, **invalidate/clear the unverified password hash**, revoke pending verification tokens and unverified sessions, and mark the email verified. Do not allow the planted password to survive alongside SSO. Send an out-of-band alert explaining that an unconfirmed password setup was cleared. (Ensure unverified accounts cannot hold student or district data beforehand.) |
| **Unverified password signup exists** + *unverified* email claim (or Entra domain outside that district's verified domains) | Cross-tenant spoofing or unverified alias takeover. | **Block automatic takeover.** Do not clear the stub or merge. Show a plain message asking the user to sign in using their assigned district email or contact `[support channel]`. |
| **Verified password account exists** + unlinked Google or Entra SAML login matches email | Silent auto-merge risks takeover via recycled emails, overlapping consumer/work aliases, or misconfigured tenants. | **Require verified link-before-merge.** Never silently merge. Hold the verified external identity server-side in a short-lived pending-link state (**10 minutes**, bound to the browser session/CSRF token), require authenticating with the existing credential (and MFA if enrolled), then show a one-step confirmation inside the signed-in session. |
| **Verified password account exists** + tutor belongs to a district enforcing Entra SAML (including mismatched email like `maya@mayatutoring.com` vs. `maya.r@riverdale.edu`) | Account lockout or duplicate tutor profiles across districts. | **Scope SSO enforcement to the district membership.** Never lock the whole account behind one district's SAML policy. Allow explicitly linking a verified secondary district SSO identity to the existing account rather than creating a duplicate profile. |
| **Deactivated / suspended account** matches email | Accidental resurrection or bypassing admin suspension. | **Block linking and sign-in.** Display a calm status message pointing to `[district IT contact]` or `[support channel]`. |

### Step-by-step UX flow: Verified password account collision

1. **Neutral redirect / prompt (balances clarity with anti-enumeration):**
   - Plain message without exposing whether MFA is active, which other districts exist, or other linked providers:
     > *"This email already uses an Oakridge password account. Sign in with your existing method to link **Riverdale ISD SSO** (`alex@riverdale.edu`)."*
   - For unverified/consumer Google collisions where no prior district trust exists, keep pre-auth copy even more restrained (*"We couldn't sign you in with Google automatically. Sign in with your existing method, then link Google from Security Settings."*).
   - Rate-limit collision and login attempts server-side with uniform response timing.
2. **Authenticate with existing credential first:**
   - Keep the typed email pre-filled and editable; render the standard password form (`autocomplete="username webauthn"` and `current-password`, Show/Hide toggle with `aria-pressed`, full paste/password-manager support, no auto-fired WebAuthn modal on load, calm optional passkey button with silent fallback on cancel).
   - If MFA is enrolled, run the normal MFA challenge — **never let an SSO collision bypass MFA**. Keep a visible fallback link (*"Enter a backup code"* or *"Try another way"*).
   - Include a **"Cancel"** exit and **"Forgot password?"** link. On password reset, keep responses anti-enumerating (*"If that email is on file, a reset link is on the way"*), echo the typed address with a typo-fix link, remind users to check spam/alternate work addresses, state a **1–5 minute** delivery window, offer a **60-second** resend cooldown, and provide `[support channel]`. (If both password and all MFA factors are lost, route to verified admin reset or `[support channel]` identity verification — never email-only MFA bypass.)
3. **One-step confirmation inside the authenticated session:**
   - Prompt clearly: *"Link **Google** (`alex@oakridge.org`) to your Oakridge account?"* (or district Entra name + domain).
   - State what happens in plain terms: both methods will sign in to this account; existing passkeys, password, and other districts stay unchanged.
   - Actions: **Link account** (primary) and **Not now** (discards pending link cleanly).
   - If the tutor signs in cleanly without finishing the link before the **10-minute** pending window expires, discard the pending token and let them link later from Security Settings.
4. **Post-link confirmation & alerting:**
   - Persist the immutable subject ID, send an email security alert noting the new linked provider and time, and — if the tutor has no passkey yet — offer an optional, skippable passkey invite (*"Not now"*).
5. **Post-claim alert (unverified stub case):**
   - After clearing an unverified password stub via verified SSO, display a calm inline banner on first landing:
     > *"You're signed in with Riverdale ISD SSO. An unverified password setup for this email was cleared to protect your account."*
   - Send a matching out-of-band email alert.

### Multi-district SSO boundaries
- **Enforcement lives on the district membership, not the global account.** If Pine Valley USD allows password/Google and Riverdale ISD requires Entra SAML, failing or unlinking Riverdale's SSO blocks **only** Riverdale rosters and notes.
- **Offboarding isolation.** When a district suspends or deletes a tutor in Entra, immediately revoke that district's membership access and district-scoped session grants while leaving the tutor's personal account, passkeys, and other districts intact.

---

## 2. Security Settings Page Structure

Organize the page into five predictable, scannable sections (logical `h2` headings, clean card/row lists, mobile-friendly single-column stacking, no security-theater "score" meter). Top summary line shows only the essentials: verified primary email and compact status counts (e.g., *2 passkeys · MFA on · 3 districts · 2 active sessions*).

### Cross-cutting safety invariants (apply across the whole page)
- **Self-lockout guard:** Block removing or unlinking the last usable sign-in method (password, passkey, or SSO) until another verified method is active. Similarly, block removing the last MFA factor while MFA is required by the account or any active district membership. Disable the button with a clear inline explanation linked via `aria-describedby` (never hover-only tooltips).
- **Step-up re-authentication:** Require a fresh check (starting point: verified within the last **5–10 minutes**) before high-risk changes: adding/removing passkeys, changing password or primary email, linking/unlinking SSO, adding/removing MFA factors, regenerating backup codes, or leaving a district. Accept the user's strongest enrolled factor (passkey, TOTP, or password + MFA) and return them directly into the action once verified.
- **Security alerts:** Send an out-of-band email alert whenever a sign-in method, passkey, MFA factor, backup-code set, or primary email changes, or after account recovery.

### Section 1: Passkeys
Place near the top to make phishing-resistant sign-in the lowest-friction path.
- **Plain-language intro:** Frame around familiar device unlock (*"Sign in using your fingerprint, face scan, or device PIN — no password needed."*).
- **Passkey list (supports multiple synced + hardware keys):** Each row shows:
  - Editable label (e.g., *"MacBook Air — iCloud Keychain"*, *"YubiKey 5C (spare)"*)
  - Type badge (*Synced* vs. *Security key*)
  - Added date and last-used date (or *"Never used"*)
  - **Rename** and **Remove** actions (subject to step-up + self-lockout guard)
- **Add a passkey** button: Briefly explains what the browser/OS prompt will ask before launching it; confirms plainly once saved. Clarify whether passkeys satisfy MFA directly or pair with district rules.
- *(Note on sign-in screen pairing: keep passkeys discoverable via `autocomplete="username webauthn"` plus a calm secondary button, never auto-firing on load.)*

### Section 2: Linked SSO Providers & Password
Keep **all** account sign-in credentials visible together so tutors clearly see fallback routes before editing or unlinking anything.
- **Password row:**
  - Status (*Set* with last-changed date, or *Not set* for SSO-only accounts) + **Change password** / **Add password**.
  - Enforce length over composition (**15+ characters** starting point for password-only, **8+ characters** with MFA; **64+ character** ceiling allowing spaces and Unicode; breached-password blocklist with plain rejection copy; no regex composition rules, no periodic calendar rotation, no security questions/hints; always allow paste, autofill, and Show/Hide toggle).
- **Linked external sign-in rows (Google & Microsoft Entra SAML):**
  - Provider name, linked email (flag clearly when it differs from the primary account email), tenant/district label (e.g., *Microsoft Entra — Riverdale ISD*), connected date, and last used.
  - Clear ownership badge: **Self-linked** vs. **Required by district**.
  - **Link** / **Unlink** controls. If a provider is **Required by district**, keep Unlink disabled with an inline note explaining the dependency (*"Required for Riverdale ISD. Contact `[district IT contact]` or leave the district below to unlink."*).
  - Brief note on primary email changes (step-up + inbox verification required; immutable SSO links stay intact).

### Section 3: Multi-District Access
Separate district *workspace policies* from account *credentials* so independent tutors immediately grasp how one district's rollout affects (and doesn't affect) the rest.
- **Workspace list/table** (each active or pending district, plus *Independent / Personal* if applicable):
  - District name and role (*Tutor*, *Lead Tutor*, *District Admin*)
  - Sign-in policy badge: **Any verified method**, **Google Workspace required**, or **Entra SAML SSO required**
  - MFA expectation note (e.g., *"Satisfied via Entra SSO"* vs. *"Requires Oakridge MFA"*)
  - Mapped district identity (`maya.r@riverdale.edu`) and status (*Active*, *Link needed*, *Pending invite*, *Suspended*)
  - Contextual action: **Link SSO**, **Open workspace**, or **Leave district** (confirming clearly that leaving affects only that district and preserves personal credentials and other districts)
- **Sole-admin safeguard (for District Admins):** Show a calm warning if the user is the only administrator for a district, encouraging at least **two admins** or a documented break-glass recovery policy so a lost device never locks out the entire district.

### Section 4: Two-Step Verification (MFA)
- **Status header:** **On** / **Off**, plus note if enforced by one or more districts.
- **Enrolled authenticators (phishing-resistant first):**
  - Passkeys / security keys (cross-linked to Section 1 rather than duplicated confusingly)
  - Authenticator apps (TOTP) — editable label (*"Work iPhone"*), added date, last used, **Remove**
  - SMS (only if offered as legacy fallback, labeled as less secure than passkeys/authenticator apps)
  - **Add authenticator** button — uses a single paste-friendly input (`inputmode="numeric"`, `autocomplete="one-time-code"`); never block paste or auto-submit typos before review.
- **Recovery / backup codes:**
  - **Never redisplay previously issued codes in plain text.** Show only remaining count (e.g., *"7 of 10 unused codes left"*, gentle nudge when **≤ 2 remain**) and creation date.
  - **Generate new codes** (step-up required; warns old codes immediately stop working; issues **8–10 single-use codes** with Copy, Download, and Print buttons).
  - **Lockout-proof enrollment gate:** MFA activation cannot finish until the tutor saves/acknowledges backup codes **or** adds a second independent factor.
- **Lost-device recovery note (1–2 lines):** Plain explanation of the real path if both device and backup codes are lost (verified district admin reset or `[support channel]` identity verification — never silent email-only bypass on accounts with student data). After verified recovery, automatically revoke other sessions, remove the lost factor, send an out-of-band alert, prompt fresh MFA/passkey setup, and apply a **24–48 hour** cooling-off hold or step-up gate on irreversible high-risk actions (bulk roster exports, payout changes, or role changes).

### Section 5: Active Sessions & Devices
- **Session list:** Each active browser/device row shows:
  - Plain-language device/browser (*"Chrome on macOS"*), approximate location (city/region; expandable for details rather than raw IP-first alarm), and **This device** badge on the current session
  - Sign-in method used (e.g., *Passkey*, *Google*, *Riverdale ISD SSO*), active district contexts in that session (e.g., *Pine Valley USD, Riverdale ISD*), signed-in date, and last active time
  - Individual **Sign out** action on every non-current session
- **Sign out all other sessions** control in the section header (styled quietly below primary actions; immediately revokes other sessions and broadcasts sign-out across open tabs without dropping the current session).
- **Session timeout behavior (district-governed, work-preserving):**
  - Note clearly if a district imposes an idle or absolute timeout.
  - Warn at least **2 minutes** before expiry in a focus-managed modal with **"Stay signed in"** and **"Sign out"**.
  - Decouple tutoring-note autosave from the inactivity heartbeat so drafts survive without silently defeating compliance timeouts; on expiry, obscure sensitive student data behind a calm re-authentication gate and return the tutor directly to their intact draft (synchronized across tabs; clear drafts on expiry only on explicitly flagged shared/kiosk terminals).

---

### Two brief implementation notes
1. **Unlinked-tutor rollout readiness:** Before district IT flips Entra SAML to *Required*, surface a non-blocking banner in **Multi-district access** (*"Riverdale ISD will require SSO on [date] — link now"*), and give district admins a read-only view of linked vs. pending tutors so cutover doesn't flood support.
2. **Non-cognitive accessibility check:** Ensure every sign-in, collision-link, MFA, and step-up screen meets WCAG 3.3.8 / 3.3.9 — paste and password managers everywhere, single `one-time-code` inputs, visible Show/Hide toggles, and risk-based throttling instead of visual puzzle CAPTCHAs.
