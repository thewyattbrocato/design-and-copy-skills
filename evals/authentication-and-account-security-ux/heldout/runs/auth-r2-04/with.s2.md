Below is the wireframe-ready UX flow for **Harborview Treasury** (high-assurance B2B cash management and outgoing wire payouts). All numeric windows below are clearly labeled **starting-point UX defaults** (organizational or compliance policy overrides them); bracketed tokens like `[support phone]` mark unverified company facts, contacts, or SLAs.

### Shared guardrails across all flows
- **Factor priority:** Lead with phishing-resistant **passkeys / hardware security keys** and **authenticator apps (TOTP)**. Do **not** offer SMS-only as a primary factor or email-only links as an MFA bypass.
- **No cognitive gates or legacy rules:** No puzzle CAPTCHAs, no security questions, no password paste blocking. For non-SSO accounts (with mandatory MFA), require **8+ characters** (accept **64+** including spaces and Unicode, screen against breached lists, no arbitrary character-class regexes, no calendar rotation).
- **Org SSO scoping:** When a customer enforces enterprise SAML/OIDC SSO with MFA, satisfy MFA at the IdP within that organization's boundary without locking multi-org users out of unrelated workspaces. Require step-up auth locally only where Harborview policy mandates it (e.g., wire release).
- **Accessible inputs (WCAG 3.3.8 / 3.3.9):** Never block paste or autofill; use one `inputmode="numeric" autocomplete="one-time-code"` input for TOTP codes (if segmented boxes are required, support pasting the full string, Backspace editing, and explicit submit rather than auto-submitting typos).

---

## Flow 1: First-time MFA setup (mandatory enrollment)

**Entry trigger:** Runs immediately after sign-in or new-user onboarding (or at the next clean login after rollout). **Never** interrupt an in-progress wire draft, payment approval, or form submission.

```text
[Sign in] --> [1.1 Enrollment gate]
                  |-- Passkey / Key --> [1.2A Register factor] --+
                  |-- Authenticator --> [1.2B QR + verify]    --+--> [1.3 Backup codes gate] --> [1.4 Complete + Admin check]
```

### Screen 1.1 — Enrollment gate & factor chooser
- **Layout:** Centered single-column card; no side nav; fits above the fold on desktop.
- **Header:** `Set up two-step verification`
- **Body:** `Harborview Treasury requires two-step verification for all finance team accounts to protect balances and outgoing wire transfers. This takes about 2 minutes.`
- **Optional rollout status pill (only during grace period):** `Required by [rollout deadline]` *(hidden once mandatory cutover hits)*.
- **Option cards (radio or stacked selection, ordered strongest first):**
  1. **Passkey or security key** *(Badge: `Recommended`)* — `Use Face ID, Touch ID, Windows Hello, or a USB/NFC hardware key (such as a YubiKey). Protects against phishing sites.`
  2. **Authenticator app** — `Scan a QR code with an app like 1Password, Microsoft Authenticator, or Google Authenticator.`
- **Primary CTA:** `Continue`
- **Footer / escape hatch:** `Sign out` · `Need help? Contact [internal IT / Treasury admin]` *(no `Skip` once mandatory)*.

### Screen 1.2A — Passkey or hardware security key setup
- **Pre-handshake copy (shown *before* launching OS/browser dialog):** `When you select Create passkey, your browser or device will ask you to unlock with Face ID, Touch ID, fingerprint, PIN, or your security key.`
- **Device label input (required before or right after save):**
  - Label: `Name this factor` | Placeholder: `e.g., Work MacBook Touch ID` or `YubiKey 5C — Blue lanyard`
  - Helper: `Labels help you tell devices apart if one is lost later.`
- **Primary CTA:** `Create passkey` *(never auto-fire WebAuthn on page load)*.
- **Secondary CTA:** `Back to options`
- **States:**
  - *Cancelled / unsupported device:* Return quietly to Screen 1.2A with **no red error banner**. Show calm helper: `No passkey was created. You can try again or choose an authenticator app.`
  - *Success:* Inline check + `Add a second key or passkey` (optional, e.g., spare hardware key stored safely) + primary `Continue`. *(If a second independent factor is registered here, Screen 1.3 still offers backup codes, with confirmation optional because a second factor already exists.)*

### Screen 1.2B — Authenticator app (TOTP) setup
- **Step 1 — Scan:** Crisp QR code (`alt="QR code for authenticator setup"`) + disclosure toggle `Can't scan? Enter setup key manually` revealing a monospace selectable key, explicit `Copy key` button, and polite `aria-live="polite"` confirmation (`Copied`).
- **Step 2 — Label:** `Name this device` | Placeholder: `e.g., Work iPhone — Authenticator`.
- **Step 3 — Verify:** Single input (`inputmode="numeric"`, `autocomplete="one-time-code"`, paste enabled, no auto-submit): `Enter the 6-digit code from your app`.
- **Primary CTA:** `Verify and continue` · **Secondary:** `Back to options`.
- **Error state:** Keep device label intact; inline error below field: `That code didn't match. Wait for the next 6-digit code and try again. Make sure your phone's clock is set to automatic.`

### Screen 1.3 — Backup codes gate *(mandatory lockout-proof step)*
- **Cannot finalize MFA activation** until the user saves codes **and** acknowledges them (or has already enrolled a second independent factor in 1.2A).
- **Header:** `Save your single-use backup codes`
- **Body:** `If your phone is lost or dead, each code signs you in once. Store them in your company password manager or a locked place — not in email. You won't see these codes again.`
- **Code panel (starting point: 10 single-use codes, e.g., `K4MP-9X2R`):** Two-column monospace grid with crisp contrast.
- **Action row (all three present):** `Copy all` (polite `aria-live="polite"` -> `Copied 10 codes`), `Download (.txt)`, `Print`.
- **Confirmation control:**
  - *Minimum gate:* Checkbox `I've saved these backup codes in a secure location.` *(becomes enabled after clicking Copy, Download, or Print, or let users confirm directly if they wrote them down)*
  - *Optional stricter org setting:* Single input `Paste or enter one saved code to confirm` (paste allowed, whitespace/hyphen-insensitive).
- **Primary CTA:** `Activate two-step verification` *(disabled until confirmed)*.

### Screen 1.4 — Enrollment complete & sole-admin readiness check
- **Summary list:** Shows enrolled factor(s) with editable labels + `Backup codes: 10 of 10 unused` *(never redisplays codes)*.
- **Conditional sole-admin banner (shown only to Finance Admins when org admin count = 1):**
  - `You're the only Finance Admin on Harborview Treasury. Adding a second admin prevents a company-wide lockout if your device is lost.`
  - Actions: `Invite a second admin` · `Remind me later`
- **Primary CTA:** `Go to Harborview Treasury` *(returns to intended destination URL)*
- **Secondary link:** `Manage security settings` *(opens the hub organized into four scannable sections: **Passkeys**, **Sign-in methods & linked accounts**, **Two-step verification (MFA)**, and **Active sessions & devices** — enforcing self-lockout guard and step-up re-auth on every edit)*.

---

## Flow 2: Signing in when the primary authenticator phone is lost or dead

```text
[2.1 Sign in] --> [2.2 MFA challenge] --("Try another way")--> [2.3 Factor chooser]
                        |-- "Forgot password?" -> [2.5 Check email (MFA still required)]
                                                                |-- Backup code   -> [2.4] -> [Dashboard + triage banner]
                                                                |-- Passkey / Key -> [OS prompt] -> [Dashboard + triage banner]
                                                                |-- None of these -> [2.6 Lost-all-factors routing]
```

### Screen 2.1 — Primary sign-in (above the fold, desktop-compact)
- **Fields (kept openly visible on load — never hide password behind passkey):**
  - Work email: `autocomplete="username webauthn"` *(Conditional UI surfaces saved passkeys in browser autofill)*
  - Password: `autocomplete="current-password"`, `Show / Hide` toggle (`aria-pressed`), paste enabled
- **Buttons:** Primary `Sign in` · Secondary calm button `Sign in with a passkey` *(never auto-fires modal on load; cancelling returns silently with no error banner)*.
- **Links:** `Forgot password?` · `Need help signing in?`
- **Error state (uniform anti-enumeration, rate-limited):** Keep the typed email intact; show: `Email or password didn't match. Check your details and try again.` *(Do not reveal whether the account exists or which field failed.)*

### Screen 2.2 — Primary MFA challenge
- **Header:** `Verify it's you`
- **Subtext:** `Enter the 6-digit code from Work iPhone — Authenticator.` *(Uses the label assigned in Flow 1; omit raw phone numbers or serials.)*
- **Input:** Single numeric field (`inputmode="numeric"`, `autocomplete="one-time-code"`, paste allowed, editable before submit).
- **Primary CTA:** `Verify`
- **Always-visible fallback links directly below the button:**
  - `Enter a backup code` *(jumps straight to Screen 2.4)*
  - `Try another way` *(opens Screen 2.3)*
- **Optional checkbox (disabled by default for wire-approving admins; org-configurable):** `Trust this browser for 30 days`.
- **Error state:** `That code didn't match or expired. Try the next code, or use a backup code below.`

### Screen 2.3 — Method chooser (`Try another way`)
- **Header:** `Choose another verification method`
- **List of available verified alternatives** *(do not display exact remaining backup-code counts before factor 2 succeeds)*:
  - `Passkey — Work MacBook Touch ID`
  - `Security key — YubiKey 5C`
  - `Single-use backup code`
- **Bottom route (always visible):** `I don't have any of these` → routes to Screen 2.6.
- **Secondary link:** `Back to authenticator code`

### Screen 2.4 — Backup code sign-in & post-login triage banner
- **Challenge screen:**
  - Header: `Enter a backup code`
  - Input: Single text input (`autocomplete="one-time-code"`, accepts paste, ignores spaces/hyphens/case).
  - Primary CTA: `Verify and sign in` · Secondary: `Try another way`.
  - Error state: `That backup code isn't valid or has already been used.` *(uniform; no hint on valid formats or code count).*
- **Post-login triage banner (calm amber/neutral info bar on arrival; distinguishes *dead battery* from *lost/stolen*):**
  - Copy: `Signed in with a backup code — 9 of 10 unused remaining. Is your phone temporarily dead or lost/stolen?`
  - Actions:
    - `Phone is lost or stolen` → **Immediately triggers Flow 3 containment** (revokes lost factor + other sessions, starts recovery hardening & wire hold for admins).
    - `Phone is just dead / unavailable` → Offers `Manage factors` (non-blocking for read-only tasks; `Dismiss for now` hides banner until next login).
  - **Low-code warning (triggered at ≤ 2 unused codes, starting point default):** `Only 2 backup codes left. Regenerate a new set in Security settings once you've verified another factor.`

### Screen 2.5 — Forgot password / Check-email *(when password is also forgotten)*
- **Request screen:** Work email input + `Send reset link`.
- **Check-email confirmation (uniform anti-enumeration):**
  - Header: `Check your email`
  - Copy: `If [typed@company.com] is on file, a password reset link is on the way. Resetting your password won't turn off two-step verification.`
  - Echoed address + action: `Entered [typed@company.com]` · `Fix typo or try another email`
  - Guidance: `Allow 1–5 minutes for delivery. Check spam or junk folders, or try another work address you might have used.` *(starting point default: 1–5 min window)*
  - Rate-limited resend: `Resend link (available in 60s)` *(starting point default: 60s cooldown)*
  - Support link: `Still stuck? Contact [support channel]`

### Screen 2.6 — Lost-all-factors routing
- **Header:** `Can't verify your account?`
- **Plain statement:** `For your company's security, email reset links can't bypass two-step verification on Harborview Treasury.`
- **Role-agnostic options (avoid leaking whether the user is an admin before verification):**
  1. `Ask a company Finance Admin to reset your MFA` — Primary button: `Send reset request` → shows pending state echoing email, typo-fix link, expected `[internal admin approval SLA]`, and `Cancel request` link.
  2. `No admin available? Start verified recovery` — Routes to `[Treasury Support Desk / support phone]` with a generated reference ID (`HV-XXXX-XXXX`) and links directly into **Flow 3.1B** if the account holds admin/wire authority.

---

## Flow 3: Recovery & post-recovery protection for a company finance admin (outgoing wire control)

**Risk tier:** Highest. This account can release outgoing wires, edit vendor bank routing details, change approval limits, manage payout API keys, and reset other users' MFA. **Email-only reset or single-channel phone reset is never permitted.**

```text
[3.1A Co-admin reset]  OR  [3.1B Sole-admin break-glass]
           |                          |
           +------------+-------------+
                        v
        [3.2 Immediate containment + out-of-band alert]
                        |
                        v
        [3.3 Mandatory re-hardening stepper (cannot skip to wires)]
                        |
                        v
        [3.4 Post-recovery cooling-off hold (24–48h default)]
                        |-- Normal read-only + wire drafts intact
                        |-- Urgent wire -> Dual-control co-admin / Compliance release
```

### Screen 3.1A — Co-admin assisted recovery *(preferred dual-admin path)*
- **Where:** `Team & Security → Recovery requests` (visible only to another active Finance Admin).
- **Pre-action gate:** Step-up re-authentication for the approving Finance Admin (fresh passkey or TOTP check).
- **Verification checklist (must tick both before enabling Reset button):**
  - `[ ]` `I verified [Admin Name]'s identity out-of-band (live video call or known directory number — not email or chat alone).`
  - `[ ]` `Device status:` Radio → `( ) Lost or stolen (revoke immediately)` / `( ) Damaged or replaced`.
- **Disclosed impact box:** `Starting recovery signs [Admin Name] out everywhere, removes the affected factor, alerts all Finance Admins, and places a 24–48 hour cooling-off hold on [Admin Name]'s solo wire releases and bank-account edits.` *(starting point default: 24–48 hours; exact org policy displayed)*.
- **Primary CTA:** `Approve recovery & send link` *(single-use recovery token; starting point default: expires in **30 minutes**)*.

### Screen 3.1B — Sole-admin break-glass recovery *(when no other Finance Admin is reachable)*
- **Intake screen (uniform anti-enumeration):** Work email + optional reference note → check-email confirmation mirroring Screen 2.5 (`1–5 min` window, `60s` resend cooldown, typo-fix link, `[support channel]`).
- **Pending verification status screen (after email confirmed):**
  - Header: `Identity verification required`
  - Progress tracker: `1. Request received` → `2. Treasury verification (in progress)` → `3. Re-secure account`
  - Copy: `Because this account can manage company funds, Harborview Treasury completes a live identity check before restoring access. No email link alone will unlock this account.`
  - Required proof summary: `[live video + government/corporate ID]` and `[authorized officer attestation per onboarding record]`.
  - SLA & contacts: `Estimated review: [compliance verification SLA]` · `Urgent payroll or wire? Call [Treasury Security / fraud hotline]` · Reference ID: `HV-XXXX-XXXX`.
  - **Simultaneous out-of-band alert:** Notifies existing company contacts (`[authorized officer email]` / `[SOC or CFO alert channel]`) that recovery started, with `I didn't request this — pause request` action.
  - **User cancel control:** `Cancel this request` *(in case the phone turns up)*.

### Screen 3.2 — Automatic containment upon verified recovery *(system actions + alert copy)*
Executed atomically the moment the recovery token is accepted:
1. **Revoke all prior active sessions & trusted browsers** across all tabs/devices (global sign-out).
2. **Delete / invalidate the lost or stolen authenticator, passkey, or hardware key** (plus any old backup codes if flagged lost/stolen or compromised).
3. **Send immediate out-of-band security alert** to account email + enrolled secondary channels (`[SMS alert / Slack / SIEM webhook]`):
   - Subject: `Action check: Account recovery completed for Harborview Treasury`
   - Body: timestamp (with timezone), approximate city/region, recovery path used (`Approved by [Co-Admin Name]` or `Treasury Compliance break-glass`), summary of cooling-off hold active until `[timestamp]`, and single escalation CTA: `Wasn't you? Freeze outgoing wires and call [fraud hotline]`.

### Screen 3.3 — Mandatory re-hardening stepper *(blocking gate before workspace access)*
Admin cannot navigate to Transfers, Vendors, or Settings until Steps 1–3 finish:
1. **Step 1 — Enroll a new primary factor:** Passkey/hardware key prioritized first (with TOTP option), fresh editable label, clear handshake before OS prompt.
2. **Step 2 — Add backup protection:** Generate & confirm a **fresh set of 10 single-use backup codes** *(copy/download/print + acknowledge)* — displays notice: `Previous backup codes have been invalidated.` *(Also encourages a second independent key/passkey.)*
3. **Step 3 — Account integrity check (read-only snapshot):** Lists activity since the last known safe login — recent sign-ins, **new or edited vendor bank accounts**, **API keys created/rotated**, and **pending/queued outgoing wires**.
   - Actions: `Everything looks right` (continues) vs `Something looks unfamiliar — lock account & alert [fraud hotline]`.
4. **Step 4 — Admin resilience prompt (only if org has 1 active admin):** `Add a second Finance Admin` *(non-blocking: `Invite co-admin` or `Remind me later`)*.

### Screen 3.4 — Post-recovery cooling-off hold workspace *(starting point: 24–48 hours)*
- **Persistent workspace banner (calm blue/amber informational bar — not red alarm unless fraud is flagged):**
  - `Account recovered · Temporary payout hold active until [Day, Mon DD at HH:MM TZ]`
  - Body: `You can view balances, review ledgers, and draft wires as usual. Solo wire releases and sensitive security changes are paused during the cooling-off period.`
  - Links: `What's paused?` (opens matrix modal below) · `Need an urgent wire released?`

| Action | During 24–48h hold (starting point) | Notes / UX behavior |
| --- | --- | --- |
| View balances, statements, vendor list | **Allowed** | Normal access |
| Draft outgoing wires / queue approvals | **Allowed** | Drafts autosave safely for post-hold release or co-admin sign-off |
| Release outgoing wires solo | **Paused** | Button replaced with `Hold active until [time]` + `Request co-admin release` |
| Add or edit vendor bank routing details | **Paused** | Read-only lock with tooltip naming hold expiry |
| Raise wire limits / create or rotate payout API keys | **Paused** | Requires post-hold step-up auth |
| Reset other users' MFA / lower MFA policy / remove last MFA method | **Paused** | Self-lockout & takeover guard |

- **Urgent wire exception drawer (`Need an urgent wire released?`):**
  - **Option 1 (preferred):** Route the queued draft to an **unaffected Finance Admin** for dual-control release with step-up auth (`Send to [Co-Admin Name]`).
  - **Option 2 (sole admin / emergency):** Submit for manual callback verification with `[Treasury Compliance / Authorized Officer callback]` using the queued wire summary and reference ID. *(The recovered account can never self-override its own hold.)*
- **Hold expiration:** Automatic release at `[timestamp]`, confirmation email sent, step-up re-authentication remains required for every wire release/bank edit, and all queued drafts stay intact without re-keying.
- **In-flight draft & session protection (applies during and after recovery):**
  - Warn **at least 2 minutes** (starting point default) before an inactivity timeout in a focus-managed modal with `Stay signed in` and `Sign out`; separate idle timeout from absolute session timeout.
  - Decouple background wire-draft autosave from the inactivity heartbeat so saving never defeats compliance timeouts.
  - On lapse, obscure account balances, routing numbers, and wire amounts behind a calm re-authentication gate; sync lock/sign-out across open browser tabs; return directly to the intact draft once step-up completes.

---

**Two implementation notes:**
1. Confirm exact customer/compliance overrides before build — specifically the cooling-off hold length (`24h` vs `48h`), whether `Trust this browser` is prohibited for all Finance Admins, and the exact contacts/SLAs to swap into `[support channel]`, `[fraud hotline]`, `[compliance verification SLA]`, and `[authorized officer record]`.
2. In Flow 1 and Security Settings, treat `Passkey` and `Authenticator app` revocations symmetrically: require recent step-up re-authentication before removing a factor, regenerating backup codes, or changing payout/webhook API secrets, and never display previously issued backup codes in plaintext again.
