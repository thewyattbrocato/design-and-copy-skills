Oakridge Learning handles sensitive K–12 student records, tutoring notes, and independent tutor payouts, so authentication should prevent silent account takeover and lockouts without blocking multi-district tutors from teaching. Below is the design for **(1) safe email-collision handling** and **(2) the Security Settings page**. All numeric windows and counts are **starting-point UX defaults** that district policy or compliance requirements override; bracketed tags are strictly for unverified organizational details.

---

## 1. Handling Email Collisions Safely (Google & Microsoft Entra SAML)

### Core Identity Rules
- **Match on immutable provider subject ID, never mutable email.** Key linked identities to `(provider_or_district_tenant_id, immutable_subject_id)` — Google’s OIDC `sub`, and Microsoft Entra’s immutable object/persistent ID (`oid` / `NameID`) scoped to the district’s tenant ID (`tid`). Email changes or recycled district addresses (`math.tutor@district.edu`) then cannot misroute access into another tutor’s account or student roster.
- **Gate every collision decision on verified ownership.**
  - *Google:* require `email_verified === true`; for district-managed Google Workspace, validate the hosted domain (`hd`) matches the district’s allowed domain.
  - *Microsoft Entra SAML:* validate signature, `Issuer`, `Audience`, and `tid` against the district configuration, and reject guest/external aliases (`#EXT#`) or unverified secondary addresses from claiming ownership of another domain.
- **Keep standard login & reset forms non-enumerating.** On unauthenticated password login, return uniform wording (*“Email or password didn’t match”*) while keeping the typed email intact. On password reset, return *“If that email is on file, a reset link is on the way”* with the echoed address and a typo-fix link, a spam/alternate-address reminder, a **1 to 5 minute** delivery window, a **60-second** resend cooldown, and a route to `[support email]`.

### Collision Decision Matrix

| Incoming Sign-In State | Existing Account State | Action |
|---|---|---|
| Linked `(provider/tenant, sub)` already exists | Any matching Oakridge account | **Sign in immediately.** Refresh display metadata and district role claims; do not create a duplicate or touch unrelated district links. |
| Provider email claim is **not** verified (or guest `#EXT#` alias) | Verified or unverified | **Block claim and do not merge.** Explain calmly that the provider has not confirmed ownership of this address and offer existing sign-in or `[district IT contact]`. |
| Unlinked, **verified** email claim (domain-matched for Entra) | **Unverified password signup stub** (pre-hijack risk) | **Neutralize stub & take ownership.** Clear/invalidate the unverified password hash and any pending verification/reset tokens, revoke all sessions tied to the stub, discard any pre-verification security/payout changes, bind the immutable `(provider/tenant, sub)`, mark email verified, and sign in. Send an out-of-band email confirming the prior unverified signup was cleared. |
| Unlinked, **verified** email claim | **Verified password account** (or verified account linked only to a different provider) | **Never auto-merge silently.** Hold the pending assertion server-side in a single-use, session-bound token (**10-minute** TTL default), prompt authentication with the existing credential (+ MFA/passkey if enrolled), and confirm linking in one step inside the authenticated session. |
| Unlinked, **verified** email claim | No matching account | **Create account** (or show a subtle link on district onboarding: *“Already use Oakridge with a personal email? Sign in to connect this school account”* to reduce duplicate accounts). |

### User Flow: Verified Password Account Collision
Because the tutor **already proved ownership** of the email via Google or Entra just before this screen, naming the sign-in method collision is safe — **as long as** you do not expose other districts, MFA factor types, phone numbers, or account history before they authenticate.

1. **Calm interstitial (no raw codes like `AADSTS...` or `account_exists_with_different_credential`):**
   - Heading: **You already have an Oakridge account**
   - Body: *“`j.rivera@oakridgedistrict.edu` already signs in with a password. Sign in with your current password to connect **Riverdale USD Microsoft Entra**.”*
   - Controls: Locked/prefilled email field, password field (`autocomplete="current-password"`, paste allowed, Show/Hide toggle with `aria-pressed`), primary **Sign in & continue**, plus secondary **Use a different account**, **Forgot password?**, and a link to `[support email]`. (Keep password-reset links behind normal MFA if enabled — email-only reset must never silently bypass MFA.)
2. **One-step link confirmation (inside the authenticated session):**
   - Show the exact identity being attached: district/provider name, email, and whether the district requires SSO for its rosters.
   - Plain button: **Connect Riverdale USD** (secondary: **Cancel**).
   - Once confirmed: bind `(tenant_id, sub)`, send an out-of-band security email (*“Riverdale USD Microsoft Entra was connected to your Oakridge account”*), and redirect directly to the original destination.
3. **Expired pending link token (after 10 minutes):**
   - Clear copy: *“This sign-in check expired. Start again with Riverdale USD to finish connecting your account.”* (Never show raw token or HTTP errors.)

### Pre-Hijack Defense Detail (Unverified Password Stub)
An attacker could pre-register `tutor@riverdaleusd.edu` with a chosen password before district SSO launches and wait for the real tutor to sign in. When Riverdale USD’s verified Entra assertion arrives for that address (or a verified Google Workspace/Gmail assertion arrives for its own email):
- **Do not** let the attacker’s password survive alongside SSO, and **do not** leave pre-existing cookies, API tokens, or draft payout/profile changes active.
- After linking and signing the real tutor in, display a single calm notice banner on arrival: *“Your Riverdale USD account is now active. An earlier unverified password signup for this address was cleared.”* (Never claim an attack occurred unless telemetry warrants escalation; keep the wording calm and actionable.)

### Multi-District SSO Scoping
- **Enforce enterprise SSO on the district boundary, never globally.** If a tutor works both independently (`maya@gmail.com`) and for Riverdale USD (Entra SAML required):
  - Password, passkey, or Google continue to open her **Independent** workspace and any non-SSO districts.
  - Opening **Riverdale USD** data checks for a valid Riverdale Entra SAML authentication stamp in the session; if absent, show an inline gate (*“Riverdale USD requires Microsoft Entra sign-in to view district students”*) with **Continue with Riverdale USD SSO** — without signing her out of unrelated tabs or wiping drafts.
- **No silent lockouts on departure:** If a tutor links a district SSO account and also holds an independent workspace, prompt them (non-blocking) to keep an independent sign-in method (password, passkey, or personal Google) and an optional verified personal contact email so leaving the district never strands personal data.

---

## 2. Security Settings Page Structure

Organize the page into five scannable sections under one **Security** heading, plus a compact top-line status note only when action is genuinely needed (e.g., *“Only one sign-in method is set up — add a backup so you don’t lose access”* or *“MFA has 2 backup codes left”*).

### Two Governing Safety Invariants (Every Section)
1. **Self-lockout guard:** Never let a tutor remove or unlink their last usable sign-in method (passkey, password, or non-org-locked SSO). Disable the action with a plain inline explanation: *“Add a password, passkey, or Google account before removing this method.”* Where a tutor belongs to an independent workspace, also warn before removing the last **non-district** sign-in method.
2. **Step-up re-authentication:** Require a fresh verification check (starting-point default: within the last **5 minutes**) before high-risk edits — adding/removing passkeys, setting/changing/removing passwords, linking/unlinking Google or SSO, editing MFA factors, regenerating backup codes, or changing recovery email. Accept the strongest enrolled factor (passkey preferred, or password + MFA, or Entra re-auth for SSO-only accounts) and return the tutor straight to the pending action without restarting.

### Page Sections (Top to Bottom)

#### 1. Passkeys *(near the top)*
- **Intro (device-unlock framing):** *“Sign in faster using your device’s Face ID, Touch ID, fingerprint, or PIN. Passkeys work for your Oakridge account across independent work and districts that allow them.”*
- **Controls:** **Add a passkey** button (brief pre-dialog handshake explaining what the OS/browser prompt will ask, followed by plain confirmation; supports **multiple** passkeys across synced password managers and hardware security keys).
- **Per-passkey row/card:**
  - Editable **Label** (e.g., *“MacBook Air — iCloud Keychain”*, *“YubiKey 5C (Spare)”*)
  - **Kind badge:** `Synced` or `Hardware key`
  - **Added** date and **Last used** timestamp (or `Never used`)
  - **Rename** and **Remove** (confirmation names the passkey + step-up + self-lockout guard)
- *Context note:* Remind users quietly that saved passkeys appear in standard sign-in autofill (`autocomplete="username webauthn"`) and never replace a district’s required Microsoft Entra check.

#### 2. Linked Sign-In Methods & Password
Clean rows showing how the tutor can authenticate directly to Oakridge:
- **Microsoft Entra SAML SSO** *(one row per linked district tenant)*
  - District name, tenant domain, school email, **Last used**
  - Status badge: **`District-managed · Required`** (no self-unlink while active; points to `[district IT contact]` or *Multi-district access* below to leave the district) or **`Self-linked`** (**Disconnect** available with step-up + self-lockout guard)
- **Google sign-in**
  - Account email, type badge (`Personal Google` vs `Workspace · [domain]`), **Connected** date, **Last used**
  - Status badge: `Self-linked` or `District-managed`
  - **Connect Google** / **Disconnect** (never expose raw provider IDs/SAML claims directly on the row)
- **Password**
  - Status: `Set` (showing **Last changed** date — no periodic rotation timer), `Not set (SSO-only)`, or `Cleared after SSO verification`
  - **Change password** / **Add password** (and **Remove password** only when another independent method is active)
  - Inline rules when creating/updating (starting-point defaults): **15+ characters** for password-only accounts or **8+ characters** when MFA is enabled, **64+ character** ceiling allowing spaces and Unicode passphrases, no uppercase/symbol regex rules, breach-list check with plain explanation (*“This password appears in public data breaches — choose another”*), full paste/autofill support, Show/Hide toggle (`aria-pressed`), and zero security questions or hints.
- **Primary & recovery email row (compact sub-row):** Shows notification email; if the primary address belongs to a district domain, offer an optional verified personal notification/recovery email (clarifying it cannot bypass MFA).

#### 3. Multi-District Access
Shows each workspace and which sign-in policy applies to it so tutors understand *why* they may be prompted again for one district but not another:
- **Independent Tutors (Personal workspace)** — Role, allowed sign-in methods (`Password, Passkey, Google`), active status.
- **Each District Card** (e.g., *Riverdale USD*, *Pinecrest ISD*):
  - **Role** (`Tutor`, `Lead tutor`, `District admin`)
  - **Sign-in policy badge:** `Entra SSO required` or `SSO optional`
  - **Current session status:** `Unlocked in this session` or `Requires Riverdale USD sign-in` with a one-click **Verify with Riverdale USD SSO** button (keeps tutors from hitting a surprise prompt mid-session)
  - **Boundary microcopy:** *“Riverdale USD’s sign-in rule applies only to Riverdale rosters and student notes — it does not restrict your other districts.”*
  - **Leave district** (with plain confirmation explaining impact on district access vs. personal account). For **District admin** roles, block or warn against leaving as the sole admin and encourage **at least two admins** (or a documented break-glass policy).

#### 4. Two-Step Verification (MFA)
- **Scope explainer:** Plainly state that Oakridge MFA protects password and Oakridge-native sign-ins; when signing in via Microsoft Entra SAML (or managed Google Workspace), the district’s own MFA policy applies for that step.
- **Method priority:** Lead with **Authenticator app (TOTP)** and **Passkeys / hardware security keys** (referencing the Passkeys section cleanly so users see keys counted as phishing-resistant protection without confusing duplicates). Avoid presenting SMS-only as the primary recommendation.
- **Enrolled authenticators list:** Editable label, **Added** date, **Last used**, **Rename**, **Remove** (requires step-up; blocked if it removes the last factor while MFA is mandatory).
- **Backup codes (mandatory before activation completes):**
  - During enrollment, generate **8 to 10** single-use codes (starting-point default) and require copy, download, or print + acknowledgment — **or** registering a second independent authenticator — before MFA turns on.
  - Once active, display **only the remaining unused count** (e.g., *“7 of 10 unused”*) — **never redisplay previously issued codes in plain text**.
  - **Regenerate codes** button (step-up required; invalidates old codes immediately and requires fresh one-time save/acknowledgment).
- **Lost-device recovery note:** State clearly that email-only reset never silently bypasses MFA. On challenge screens, always show **Enter a backup code** / **Try another way**; if all factors are lost, route to verified admin reset or `[support verification channel]`. After verified recovery: revoke stale sessions, remove the lost factor, send an out-of-band alert, prompt fresh passkey/MFA setup, and place a **24 to 48 hour** cooling-off hold (starting-point default) on irreversible high-risk actions (payout changes, role elevation, bulk student-data export).

#### 5. Active Sessions & Devices
- **Header action:** **Sign out all other sessions** (plain confirmation; broadcasts sign-out immediately across open browser tabs).
- **Per-session row:**
  - Device & browser (e.g., *“Chrome on macOS”*), **Current session** badge on the active device
  - Approximate location (city/region)
  - **Signed in via:** e.g., *“Passkey”*, *“Password + Authenticator”*, plus active **district SSO unlock badges** (e.g., *“Riverdale USD unlocked”*)
  - **Last active** time and **Signed in** date (separating idle expiry from overall session expiry)
  - **Sign out** control on every other session (and *“Sign out of this device”* on current)
- **Session-expiry behavior note (for implementation alignment):** Warn **at least 2 minutes** before timeout (starting-point default) in a focus-managed modal with **Stay signed in** and **Sign out**; keep tutoring-note autosave decoupled from the idle heartbeat so background saves never defeat compliance timeouts; obscure student data behind the lock screen on expiry and restore the intact draft after re-authentication (syncing extensions and sign-outs across tabs). On shared/school-kiosk terminals, warn early and explicitly state that unsaved drafts clear on timeout.

---

**Two brief notes**
1. **Confirm policy defaults before launch:** Validate the starting-point numbers above (10-minute link token, 5-minute step-up window, 24–48 hour post-recovery hold, 15/8-character password minimums, 2-minute timeout warning) and fill `[support email]` / `[district IT contact]` against your district data-privacy agreements (e.g., FERPA requirements and state-level idle timeout caps).
2. **District pilot communication:** Before each district flips Entra SSO to *Required*, ensure each district has **at least two District Admins** configured (or a documented break-glass recovery owner) and send tutors a brief heads-up explaining that existing password accounts will ask them to sign in once to connect rather than auto-merging.
