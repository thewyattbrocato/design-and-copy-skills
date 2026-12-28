Below is a wireframe-ready UX flow specification for **Harborview Treasury**, covering policy prerequisites, screen-by-screen wireframes, exact microcopy, error/edge states, and backend/security triggers across all three flows.

---

## 0. Policy & Role Matrix (Applies to All Flows)

MFA strictness scales with wire risk so standard staff aren't blocked needlessly while wire-controlling admins stay phishing-resistant.

| Role Tier | Primary Factor (Required) | Backup Factor (Required) | SMS / Voice OTP | Recovery Code Sign-In | Recovery Approver |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Viewer / Analyst** *(read-only)* | Passkey / Hardware key **or** TOTP app | 2nd factor **or** 10 recovery codes | Off by default *(org opt-in)* | Full read-only session + banner | 1 Peer Finance Admin |
| **AP Preparer / Initiator** *(drafts payouts, edits drafts)* | Passkey / Hardware key **or** TOTP app | 2nd device/app **+** 10 recovery codes | **Not allowed** | Restricted session *(can draft, cannot submit)* | 1 Peer Finance Admin |
| **Finance Admin / Wire Approver** *(releases wires, edits payees, manages rules)* | **Phishing-resistant required** *(Hardware security key or device passkey)* | **2nd distinct phishing-resistant factor** *(different device/key)* **+** 10 recovery codes | **Blocked** *(notification-only alerts allowed)* | **Restricted Recovery Session only** *(no wires, payee edits, or admin actions)* | 1 active Peer Finance Admin *(>14 days old, or 2 peers if policy/limit requires)* |
| **Sole Finance Admin** *(no peer admin in org)* | Same as Finance Admin | Same as Finance Admin *(recommended: 2 hardware keys in separate locations)* | **Blocked** | Same as Finance Admin | **Harborview Trust & Security** + KYB Authorized Signer callback |

**Global rules**
- **Shared logins** (`finance@company.com`) are rejected at mandatory enrollment; users must migrate to named accounts.
- **No silent downgrade:** Email links and SMS messages never unlock MFA resets or satisfy wire step-up checks.
- **Wire step-up stays independent of SSO:** Even if a customer signs in through Okta/Azure AD, Harborview still enforces its own MFA step-up for outgoing wires and MFA changes.
- **Paste & password-manager friendly:** Never block paste on OTP or recovery-code fields; set `autocomplete="one-time-code"` and `inputmode="numeric"` on 6-digit inputs.
- **Two distinct failure modes:** Keep *dead battery / temporary loss* separate from *lost or stolen* so users don't accidentally wipe their phone during a dead-battery lockout.

### End-to-End Flow Map

```text
[First Login / Cutover] ──► FLOW 1: Mandatory MFA Setup (S1.0–S1.5)
                                  │
                                  ▼
[Normal Sign-In] ────────► Primary MFA Challenge (S2.1)
                                  │
                    "Phone lost, dead, or unavailable?"
                                  ▼
                           FLOW 2: Lost/Dead Phone (S2.2–S2.6)
                            ├── Backup Key / Passkey ──► Dead? Full access
                            │                            Lost? Revoke old + enter
                            ├── Single-Use Recovery Code ──► Restricted session + banner
                            └── Nothing available ─────────► Route to FLOW 3 (Admins)
                                                             or Admin Reset Queue (Staff)
                                  │
                                  ▼
                           FLOW 3: Finance Admin Recovery (S3.0–S3.6)
                            ├── Triage & Immediate Containment (S3.0–S3.1)
                            ├── Peer Admin OOB Approval (S3.2A)  ──┐
                            │   OR Sole-Admin Trust/KYB (S3.2B)  ──┤
                            ├── Out-of-Band Kill-Switch Notice (S3.3)
                            ├── Re-Enroll New MFA + Rotate Codes (S3.4)
                            ├── Post-Recovery Quarantine Hold (S3.5)
                            └── 7-Day Activity Review & Release (S3.6)
```

---

## 1. Flow 1: First-Time Mandatory MFA Setup

### Entry Triggers
- **Pre-cutover grace window** (`T−14d` to `T−0`): Dismissible banner/interstitial (`S1.0`). Deadline enforced automatically by org policy. *(Wire approvals can be blocked immediately while read-only access continues until `T−0`.)*
- **Post-cutover / new invite**: Hard gate at sign-in (`S1.1`). Only **Sign out**, **Switch organization**, and **Contact your Finance Admin** remain accessible.
- **Half-finished setup**: Closing the tab mid-flow leaves **no partial enrollment** active; next login restarts cleanly at `S1.1`.

### Screen `S1.0` — Pre-Cutover Grace Banner (Optional)

```text
┌────────────────────────────────────────────────────────────────────┐
│ [!] Action required by Jan 15: Set up mandatory MFA to keep access │
│     Wire approvers need MFA before approving outgoing payments.    │
│                                     [Set up MFA]   [Remind later]  │
└────────────────────────────────────────────────────────────────────┘
```
- **States:** `T−14d..T−3d` amber banner (`Remind later` snoozes 24h); `T−3d..T−0` sticky modal once per session; `T−0` becomes hard gate (`S1.1`).

### Screen `S1.1` — Setup Gate & Primary Method Selection

```text
┌────────────────────────────────────────────────────────────────────┐
│ Harborview Treasury                        [Need help?] [Sign out] │
├────────────────────────────────────────────────────────────────────┤
│ Progress:  (●) 1. Primary method  ─  ( ) 2. Backup  ─  ( ) 3. Codes│
├────────────────────────────────────────────────────────────────────┤
│ Secure your Harborview account                                     │
│ Takes about 3 minutes. Required before accessing treasury tools.   │
│                                                                    │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │ (●) Passkey or Hardware Security Key  [Required for Wire Admin]│ │
│ │     YubiKey (USB/NFC) or device biometrics. Protects against   │ │
│ │     phishing links.                                            │ │
│ └────────────────────────────────────────────────────────────────┘ │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │ ( ) Authenticator App (6-digit code)      [Standard roles only]│ │
│ │     Microsoft Authenticator, 1Password, or Google Authenticator│ │
│ │     (Disabled for Wire Admins — hover/tap for why)             │ │
│ └────────────────────────────────────────────────────────────────┘ │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │ [Lock] SMS / Text Message                         [Unavailable]│ │
│ │     Not permitted for treasury accounts due to SIM-swap risk.  │ │
│ └────────────────────────────────────────────────────────────────┘ │
│                                                                    │
│ Individual account check: Signed in as m.chen@acme.com             │
│ Using a shared inbox? [Contact your admin to create your own login]│
│                                                [Continue →]        │
└────────────────────────────────────────────────────────────────────┘
```
- **Copy rule:** For `Viewer` / `AP Preparer`, show Authenticator App as enabled and Passkey as `[Recommended]`. For `Finance Admin`, visually lock TOTP as a *primary* factor (allowed only as optional extra convenience or disabled per policy).
- **Edge state:** Shared-login detection regex (`finance@`, `treasury@`, `ap@`, `accounting@`, `billing@`) triggers an inline warning banner requiring admin acknowledgment or individual account creation.

### Screen `S1.2A` — Primary Setup: Passkey / Hardware Security Key (WebAuthn)

```text
┌────────────────────────────────────────────────────────────────────┐
│ ← Back     (●) 1. Primary method  ─  ( ) 2. Backup  ─  ( ) 3. Codes│
├────────────────────────────────────────────────────────────────────┤
│ Register your primary security key or passkey                      │
│                                                                    │
│   (●) Hardware security key (USB / NFC)  [Best for Wire Admins]    │
│   ( ) Device passkey (Touch ID / Windows Hello / Face ID)          │
│                                                                    │
│ Name this factor (helps you remove it if lost):                    │
│ [ YubiKey 5C — Work Keychain                                     ] │
│                                                                    │
│ What happens next: Your browser will ask you to touch your key or  │
│ confirm with biometrics. Keep this window open.                    │
│                                                                    │
│ [Start registration]                                               │
│ Don't have a hardware key today? [See options for temporary access]│
└────────────────────────────────────────────────────────────────────┘
```
- **Validation & error states:**
  - *Required label:* Default placeholder only; require 2–40 chars (rejects generic empty names).
  - *User cancels OS dialog:* Inline amber notice (`"Registration was canceled. Touch your key when ready and try again."`) — never dump a raw WebAuthn DOMException.
  - *Duplicate credential ID:* Block with `"This key is already registered as [Label]."`
  - *Browser unsupported / private window blocks WebAuthn:* Offer browser compatibility guidance + `Copy link to open in Chrome/Safari/Edge` + option to route back to provisional/IT request.
  - *Timeout:* Set WebAuthn timeout to **90–120 seconds** (gives users time to grab a physical key).

### Screen `S1.2B` — Primary Setup: Authenticator App (TOTP) *(Standard Roles)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ ← Back     (●) 1. Primary method  ─  ( ) 2. Backup  ─  ( ) 3. Codes│
├────────────────────────────────────────────────────────────────────┤
│ Connect your authenticator app                                     │
│                                                                    │
│   ┌──────────────┐   1. Open your authenticator app on your phone  │
│   │  [QR CODE]   │      (1Password, Microsoft, or Google Auth).    │
│   │              │   2. Scan this code.                            │
│   └──────────────┘   3. Enter the 6-digit code shown.              │
│   [Can't scan? Show setup key]  ──►  JBSW Y3DP EHPK 3PXP  [Copy]   │
│                                                                    │
│   Name this device: [ iPhone 15 Pro — Work                       ] │
│   6-digit code:     [ _ ][ _ ][ _ ] - [ _ ][ _ ][ _ ]              │
│                                                                    │
│   Do not screenshot or email this QR code.                         │
│                                               [Verify & continue →]│
└────────────────────────────────────────────────────────────────────┘
```
- **Behavior:** Numeric keypad on mobile, full-string paste (`123456` or `123 456`) splits cleanly across cells, auto-submit once on digit 6 (disable auto-retry loop on failure).
- **Error states:** Invalid code → clear cells, keep focus on cell 1; after **2 consecutive failures**, reveal clock-sync tip (*"Make sure your phone's date & time is set to Automatic."*). After 5 failures, regenerate setup challenge or pause 60s.

### Screen `S1.3` — Add Mandatory Backup Factor (Prevents Single-Device Lockout)

```text
┌────────────────────────────────────────────────────────────────────┐
│ ← Back     (✓) 1. Primary method  ─  (●) 2. Backup  ─  ( ) 3. Codes│
├────────────────────────────────────────────────────────────────────┤
│ Add a backup sign-in method                                        │
│ If your primary phone or key is lost or dead, this gets you back   │
│ in without locking your team out.                                  │
│                                                                    │
│ Primary saved: [✓] YubiKey 5C — Work Keychain                      │
│                                                                    │
│ Choose a *different* device or key:                                │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │ (●) Second hardware security key (stored separately) [Required]│ │
│ │     e.g., spare key kept at home or in a locked desk drawer.   │ │
│ └────────────────────────────────────────────────────────────────┘ │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │ ( ) Passkey on a separate device (e.g., work laptop Touch ID)  │ │
│ └────────────────────────────────────────────────────────────────┘ │
│                                                                    │
│ [!] Don't have a second hardware key yet?                          │
│     [Continue in Provisional Mode] — view reports now, while wire  │
│     approvals stay paused until your second key is added.          │
│                                               [Add backup →]       │
└────────────────────────────────────────────────────────────────────┘
```
- **Device-diversity check:** Block reusing the same credential ID. If a user registers a synced passkey *and* TOTP on the same phone OS account, show a caution: *"Both methods may be unavailable if this phone is lost. We recommend a separate device or hardware key."*
- **Provisional Admin Mode (Critical B2B path):** Lets a newly promoted or migrating wire admin sign in and order/await a spare YubiKey without falsely marking compliance complete. Workspace shows a non-dismissible badge: `Wire approvals paused until backup key added`.

### Screen `S1.4` — Save Emergency Recovery Codes

```text
┌────────────────────────────────────────────────────────────────────┐
│ (✓) 1. Primary method  ─  (✓) 2. Backup  ─  (●) 3. Recovery codes  │
├────────────────────────────────────────────────────────────────────┤
│ Save your 10 emergency recovery codes                              │
│ Shown only once. Store them in your password manager or printed    │
│ in a locked location — never in email or Slack.                    │
│                                                                    │
│ ┌────────────────────────────────────────────────────────────────┐ │
│ │  1. 8K4M-29PQ-7X3D        6. 3N7V-62RW-9C5H                    │ │
│ │  2. 4T9J-51LB-2F8W        7. 9P2C-48QM-1K6Z                    │ │
│ │  3. 7D3X-84HY-5R9N        8. 5B8L-13TG-6M4P                    │ │
│ │  4. 2W6F-97ZC-4J1K        9. 6V1R-75DK-3X8Y                    │ │
│ │  5. 1H5M-36NP-8Q2B       10. 4G9S-24WJ-7L5C                    │ │
│ └────────────────────────────────────────────────────────────────┘ │
│  [Download .txt]    [Copy all]    [Print]                          │
│                                                                    │
│  [i] Finance Admin note: Recovery codes let you sign in to view    │
│      balances and lock a lost device. They can never approve or    │
│      release outgoing wires on their own.                          │
│                                                                    │
│  Confirm you saved these:                                          │
│  Enter Code #3:  [ ____-____-____ ]   [Can't find it? Go back]     │
│  [ ] I understand Harborview cannot view or resend these codes.    │
│                                                                    │
│                                         [Finish setup] (disabled)  │
└────────────────────────────────────────────────────────────────────┘
```
- **Download formatting:** `.txt` file includes org name, masked email, generation timestamp (UTC), and reminder never to store in plaintext email; **filename:** `harborview-recovery-codes-YYYY-MM-DD.txt`.
- **Security:** Store only salted hashes server-side; spot-checking **one** code (`Code #3`) proves the user actually captured them before continuing. `Finish setup` enables only after both the spot-check and checkbox pass.

### Screen `S1.5` — Setup Complete

```text
┌────────────────────────────────────────────────────────────────────┐
│ [✓] Multi-factor authentication is active                          │
│                                                                    │
│ Your enrolled methods:                                             │
│  • Primary:  YubiKey 5C — Work Keychain         (Added today)      │
│  • Backup:   YubiKey 5C Nano — Home Safe        (Added today)      │
│  • Recovery: 10 single-use codes available      (Generated today)  │
│                                                                    │
│ Confirmation sent to m.chen@acme.com.                              │
│ Wire approvals and payout settings now ask for a quick tap check.  │
│                                                                    │
│ [Manage security settings]       [Continue to Harborview →]        │
└────────────────────────────────────────────────────────────────────┘
```
- **Deep-link:** Returns the user to the URL they originally tried to visit (e.g., `/approvals`).
- **Side effects:** Log `mfa.enrollment.completed`, email confirmation to work email (plus Finance Admin digest if org policy logs new wire-admin enrollments).

---

## 2. Flow 2: Signing In When the Primary Phone Is Lost or Dead

### Design Split: *Dead* vs. *Lost/Stolen* vs. *Zero-Factor*
| Situation | User Has | Outcome |
| :--- | :--- | :--- |
| **Dead battery / left at home** | Backup key/passkey | Full access; old phone stays enrolled (no needless wipe) |
| **Lost / stolen** | Backup key/passkey | **Immediate revocation** of lost phone + kill its active sessions + admin alert → enter workspace |
| **Dead OR lost** | Recovery code only | Sign in to **Restricted Recovery Session** (standard users can prep drafts; **Wire Admins cannot approve wires/edit payees**) |
| **Dead OR lost** | No backup, no code | Exit to **Flow 3** (Wire Admins) or **Peer Admin Reset Queue** (Standard roles) |

### Screen `S2.0` — Standard Sign-In
- Corporate email + password (or SSO redirect).
- **Anti-enumeration rule:** Never reveal which MFA factors exist until primary authentication succeeds.

### Screen `S2.1` — Primary MFA Challenge

```text
┌────────────────────────────────────────────────────────────────────┐
│ Verify it's you                                   m.chen@acme.com  │
│                                                                    │
│ Check your registered device:                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Waiting for touch/passkey on:                               │  │
│  │  iPhone 15 Pro — Work                                        │  │
│  │                                          [Try again]         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│  (or if TOTP user: 6-digit code input + [Verify])                  │
│                                                                    │
│  [ ] Keep this device trusted for 12 hours (standard roles only;   │
│      never shown for Wire Admins or shared/public machines)        │
│                                                                    │
│  [>] Phone lost, dead, or unavailable?                             │
│      Use a backup key, recovery code, or request recovery          │
│                                                      [← Sign out]  │
└────────────────────────────────────────────────────────────────────┘
```
- **UX rule:** `"Phone lost, dead, or unavailable?"` is a prominent, high-contrast link directly beneath the prompt—not buried in muted footer text.
- **Throttling:** 5 failed TOTP attempts → 15-minute cooldown on TOTP (user can still switch to a backup hardware key) + security email alert.

### Screen `S2.2` — Backup Method Picker & Phone Status Triage

```text
┌────────────────────────────────────────────────────────────────────┐
│ ← Back to sign-in prompt                                           │
│ Sign in another way                                                │
│                                                                    │
│ 1. Why isn't "iPhone 15 Pro — Work" available?                     │
│    (●) Temporarily unavailable or dead battery                     │
│        Keep it enrolled — just use a backup for this session.      │
│    ( ) Lost or stolen — revoke it now                              │
│        Immediately disconnects it and signs out its active sessions│
│                                                                    │
│ 2. Choose an available backup method:                              │
│    ┌────────────────────────────────────────────────────────────┐  │
│    │ [Key] YubiKey 5C Nano — Home Safe             [Recommended]│  │
│    │       Last used Nov 3                                      │  │
│    └────────────────────────────────────────────────────────────┘  │
│    ┌────────────────────────────────────────────────────────────┐  │
│    │ [Key] MacBook Pro — Touch ID                               │  │
│    │       Added Oct 12                                         │  │
│    └────────────────────────────────────────────────────────────┘  │
│    ┌────────────────────────────────────────────────────────────┐  │
│    │ [###] Single-use recovery code                             │  │
│    │       Wire-approval actions stay paused in this session.   │  │
│    └────────────────────────────────────────────────────────────┘  │
│                                                                    │
│    [I don't have any of these → Request account recovery]          │
└────────────────────────────────────────────────────────────────────┘
```
- **Safe default:** Radio defaults to *Temporarily unavailable / dead battery* so tired travelers don't accidentally brick an active phone.
- **Dynamic list:** Only show factors actually bound to the account; hide unavailable types.

### Screen `S2.3A` — Backup Passkey / Hardware Key Challenge
- Standard WebAuthn prompt naming the selected backup (`"Insert and touch YubiKey 5C Nano — Home Safe"`).
- **Routing after success:**
  - If *Dead battery* → normal workspace + dismissible info toast: `"Signed in with backup key · iPhone 15 Pro remains active."`
  - If *Lost or stolen* → route through **`S2.4`** before entering workspace.

### Screen `S2.3B` — Single-Use Recovery Code Challenge

```text
┌────────────────────────────────────────────────────────────────────┐
│ ← Choose another method                                            │
│ Enter a single-use recovery code                                   │
│                                                                    │
│ Check your password manager or printed copy of                     │
│ harborview-recovery-codes.txt                                      │
│                                                                    │
│ Recovery code:   [ ____ ] - [ ____ ] - [ ____ ]                    │
│ (Case-insensitive; dashes added automatically)                     │
│                                                                    │
│ [i] For your safety, wire approvals, payee bank edits, and admin   │
│     settings stay paused during a recovery-code session.           │
│                                                                    │
│                                                    [Verify & open] │
└────────────────────────────────────────────────────────────────────┘
```
- **Validation & error states:**
  - *Already used:* `"Code #4 was already used on Dec 2, 2026. Enter an unused code."` *(revealed only after verifying format matches a previously consumed hash).*
  - *Invalid:* `"That code didn't match. You have 4 attempts left."` (5 failures → 15 min throttle + email alert to user and admins).
  - *Last code warning (after success):* `"0 of 10 recovery codes left. You must generate a new set before your next login."`
  - *Normal success:* `"7 of 10 recovery codes remaining."` (never reveal count before successful auth).

### Screen `S2.4` — Lost / Stolen Containment Confirmation *(Conditional)*

Shown whenever the user picked *Lost or stolen — revoke it now* in `S2.2`.

```text
┌────────────────────────────────────────────────────────────────────┐
│ [✓] "iPhone 15 Pro — Work" has been revoked                        │
│                                                                    │
│ What we just did:                                                  │
│  • Removed this phone from your sign-in and wire-approval methods  │
│  • Signed out 2 other active sessions (mobile app + Safari)        │
│  • Notified your Finance Admin team & m.chen@acme.com              │
│                                                                    │
│ Quick safety check — could someone have accessed your unlocked     │
│ phone or credentials recently?                                     │
│                                                                    │
│  [!] Yes, freeze my wire permissions & alert security  (Red)       │
│  [No, I'm safe — replace this device later]            (Primary)   │
└────────────────────────────────────────────────────────────────────┘
```
- **Routing:** Clicking the red button routes straight into **Flow 3 Incident Freeze Mode (`S3.1`)**. Otherwise, if the user authenticated with a backup hardware key (not a recovery code), wire admins stay on a *Provisional Backup Warning* until a 2nd phishing-resistant factor is bound again (unless org policy allows a single hardware key with 24h warning; **recommended:** pause wire approvals until 2 distinct factors exist again or peer-approved).

### Screen `S2.5` — Post-Login Restricted Workspace Banner *(Recovery-Code Session)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ [!] Recovery-Code Session · Wire approvals & admin edits are paused│
│     You can view balances, review activity, and lock lost devices. │
│     Need a wire released today? Ask an unaffected Finance Admin.   │
│                [Replace lost device]   [View pending approvals (3)]│
└────────────────────────────────────────────────────────────────────┘
```
- **Action gating inside workspace:** Disabled buttons (like `Approve Wire`, `Edit Bank Details`, `Add User`) show a lock icon + concise tooltip: `"Paused during recovery-code session. Use a registered security key or complete MFA recovery."`

### Screen `S2.6` — Zero-Factor Exit Screen *(No Phone, No Backup, No Code)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ No backup method available                                         │
│                                                                    │
│ Quick check before starting recovery:                              │
│  • Search your password manager for "Harborview recovery"          │
│  • Check if a spare hardware key is in your desk or home safe      │
│                                                                    │
│ For your account role: Finance Admin (Wire Approver)               │
│ Recovering this account requires identity verification by another  │
│ Finance Admin (or Harborview Trust if you are the only admin) and  │
│ triggers a temporary hold on your outgoing wire permissions.       │
│                                                                    │
│ Estimated time: ~15 min verification + 24 hr wire safety hold      │
│                                                                    │
│ [Start Finance Admin Recovery →]   (Routes to Flow 3, S3.0)        │
│ *(Standard roles see: [Request Reset from Your Finance Admin →])*  │
└────────────────────────────────────────────────────────────────────┘
```

---

## 3. Flow 3: Recovery & Post-Recovery Protection for a Wire-Controlling Finance Admin

### Three Recovery Topologies
1. **Scenario 3A — Multi-Admin Org (Default):** Verified by **1 active Peer Finance Admin** *(or 2 peers if org wire limit > configured threshold / strict quorum policy)*. Peer must have been active **> 14 days**, not in recovery hold themselves, and pass fresh phishing-resistant MFA step-up.
2. **Scenario 3B — Sole Finance Admin (or all admins locked out):** Cannot self-approve. Verified by **Harborview Trust & Security** via live video + ID check, callback to **pre-registered KYB business phone** *(immutable during recovery)*, and out-of-band notice to the **KYB Authorized Signer** (CEO/CFO/Board Officer).
3. **Scenario 3C — Suspected Compromise:** Any "someone else may have access" answer, unusual geo/ASN spike, or kill-switch click activates **Incident Freeze Mode** (minimum **72h hold + dual sign-off** + Harborview Fraud Ops review + freezes pending unapproved/unreleased wires).

### Screen `S3.0` — Admin Recovery Intake & Impact Preview

Show exact payment impact *before* submission so a CFO/Controller is never blindsided.

```text
┌────────────────────────────────────────────────────────────────────┐
│ Finance Admin Account Recovery                    m.chen@acme.com  │
├────────────────────────────────────────────────────────────────────┤
│ 1. What happened?                                                  │
│    (●) Device(s) lost or inaccessible — no reason to suspect theft │
│    ( ) Possible theft, phishing, or unauthorized access            │
│        (Activates Incident Freeze & alerts Harborview Fraud Ops)   │
│                                                                    │
│ 2. Can another active Finance Admin verify you right now?          │
│    (●) Yes — route to peer admin:  [D. Alvarez (d.***@acme.com) ▾] │
│        (Shows only active eligible admins >14 days old)            │
│    ( ) No / I am the only admin — verify with Harborview Trust     │
│                                                                    │
│ What will happen immediately when you submit:                      │
│  • Your active sessions and personal API tokens will be signed out │
│  • Company ERP/bank-sync service tokens stay running *(flagged)*   │
│  • Outgoing wire approvals by you pause during recovery + hold:    │
│    - Peer-verified loss: 24 hours                                  │
│    - Sole-admin / Harborview Trust: 48 business hours              │
│    - Suspected compromise: 72+ hours + dual sign-off               │
│  • Already-scheduled dual-approved wires stay paused for peer OK   │
│                                                                    │
│ [Cancel]                       [Submit recovery request & pause →] │
└────────────────────────────────────────────────────────────────────┘
```
- **Note on ERP tokens:** Distinguishing *personal user OAuth/API tokens* (killed immediately) from *org-level ERP/payroll integrations* (flagged for review, killed only in Scenario 3C) avoids breaking nightly accounting syncs on a routine lost-phone event.
- **Immutability guard:** No input field lets the requester enter a new phone number or alternate email during recovery.

### Screen `S3.1` — Immediate Containment & Live Recovery Tracker *(Requester)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ Recovery Request #HVT-90421                     [Status: Paused]   │
│                                                                    │
│ Containment complete (Dec 27, 2:14 PM CST):                        │
│  [✓] Old MFA factors paused     [✓] 3 active sessions signed out   │
│  [✓] Wire permissions paused    [✓] All Finance Admins notified    │
│                                                                    │
│ Your progress:                                                     │
│  (✓) 1. Request submitted & account protected                      │
│  (●) 2. Waiting for D. Alvarez to complete verification            │
│  ( ) 3. Enroll new security keys & recovery codes                  │
│  ( ) 4. 24-hour wire safety hold & 7-day activity review           │
│                                                                    │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ Verbal verification code:   HVT-84K                          │  │
│  │ Read this code to D. Alvarez ONLY over a known phone/video   │  │
│  │ call. Never paste it in Slack, Teams, or email.              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                    │
│  Expected wait: Usually under 15 minutes once peer responds.       │
│  [Resend alert (1 left)]  [Switch to Harborview Trust]  [Cancel]   │
└────────────────────────────────────────────────────────────────────┘
```
- **Token binding:** The verbal code (`HVT-84K`) lives only on this browser session (server-verified hash, rotates every 30 minutes) so an attacker who social-engineers Slack cannot supply the matching code to a peer admin.

### Screen `S3.2A` — Peer Finance Admin Verification Console *(Approver's Screen)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ [!] MFA Recovery Request — Action Required           #HVT-90421    │
│ Requester: Maya Chen (Finance Admin · Wire limit: $500,000)        │
├────────────────────────────────────────────────────────────────────┤
│ Risk context (review before calling):                              │
│  • Request time:   Dec 27, 2:14 PM CST (Chicago, IL)               │
│  • Usual location: Austin, TX — [!] Different city                 │
│  • Reason stated:  Device lost; no suspected unauthorized access   │
│  • Pending wires involving Maya:  2 wires totaling $184,200        │
│    (1 awaiting release, 1 draft) — [View affected wires]           │
│                                                                    │
│ Complete ALL checks before approving:                              │
│  [ ] I spoke with Maya live on a *known* company phone/video       │
│      number (not a number provided in an email, text, or chat).    │
│  [ ] Maya read back the verbal code shown on her screen:           │
│      Enter code: [ HVT-___ ]   (Required — must match live session)│
│  [ ] I checked pending wires and vendor bank changes; nothing      │
│      looks unexpected.                                             │
│  Note (logged for audit): [ Spoke via Zoom; lost phone at ORD.   ] │
│                                                                    │
│  Next step: You will confirm with your own security key.           │
│                                                                    │
│ [Deny & Freeze Account (Red)]       [Verify & Approve Reset →]     │
└────────────────────────────────────────────────────────────────────┘
```
- **Hard server rules:**
  - Approver cannot approve if session lacks a fresh WebAuthn step-up (`< 5 min` old — prompt immediately on click).
  - Self-approval, recently promoted admins (`< 14 days`), or admins in quarantine are blocked server-side.
  - **One-time reset link:** Approval issues a single-use enrollment capability bound to the requester's session, expiring in **30 minutes**.
  - `Deny & Freeze Account` immediately transitions to Scenario 3C (Incident Freeze).

### Screen `S3.2B` — Sole-Admin / Harborview Trust & KYB Verification *(Fallback)*

```text
┌────────────────────────────────────────────────────────────────────┐
│ Sole Finance Admin Verification                      #HVT-90421    │
│ Because no peer Finance Admin is available, Harborview Trust must  │
│ verify your identity directly before resetting MFA.                │
│                                                                    │
│  (✓) Step 1: Request logged & account protected                    │
│  (●) Step 2: Live Video & Gov ID check (matches KYB record)        │
│              [Join verification queue (~12 min)]  [Schedule slot]  │
│  ( ) Step 3: Automated callback to registered company line         │
│              (***) ***-4821  [Locked — KYB record only]            │
│  ( ) Step 4: Notice to KYB Authorized Signer                       │
│              Sent to: j.***@acme.com (CEO / Authorized Signer)     │
│              Includes a 1-click "I didn't authorize this" freeze.  │
│                                                                    │
│ After verification: 48-business-hour wire safety hold begins.      │
│ Pending wires remain paused until hold ends or KYB Signer approves │
│ an allowlisted emergency wire via Harborview Fraud Desk.           │
└────────────────────────────────────────────────────────────────────┘
```
- **Security invariant:** Callback phone and Authorized Signer email are strictly read-only from verified KYB onboarding records. If a sole admin needs to change company phone numbers *and* reset MFA simultaneously, route directly to manual legal-resolution review (corporate officer signature + bank micro-deposit / video call).

### Screen `S3.3` — Out-of-Band Notice & One-Click Kill Switch *(Email / SMS / Slack)*

Sent **immediately** to: (1) recovering admin's work email, (2) *all* peer Finance Admins, (3) KYB Authorized Signer (and optional org webhook/Slack security channel).

```text
Subject: [Action Check] MFA reset started for Finance Admin Maya Chen

A recovery request (#HVT-90421) was approved for m.chen@acme.com
by D. Alvarez at Dec 27, 2:22 PM CST from Chicago, IL.

Status:
• Old MFA methods were permanently removed.
• Outgoing wire approvals for Maya Chen are paused until
  Dec 28, 2:22 PM CST (24-hour safety hold).

If you DID authorize this: No action is needed.
If you did NOT authorize this (or weren't sure):
>>> [ CANCEL RESET & FREEZE ACCOUNT IMMEDIATELY ] <<<
    (Works without signing in. Locks wires & alerts Harborview Fraud.)
```
- **Link safety:** Make the kill-switch a **POST-confirm interstitial** (single click opens a page with one button: `Confirm Freeze`, so corporate email link-scanners like Safe Links/Mimecast don't accidentally trigger false freezes!).

### Screen `S3.4` — Mandatory Re-Enrollment (Zero-Grace Hard Gate)
- Reuses `S1.2A` → `S1.3` → `S1.4`, with three stricter rules:
  1. **Zero grace:** Must register a **new phishing-resistant factor** immediately; cannot reuse or re-attach any credential ID from the revoked device.
  2. **All 10 prior recovery codes permanently invalidated** — generates a fresh set with spot-check confirmation.
  3. **No backup key on hand?** Enters **Provisional + Quarantine** (view/audit access only; wire hold timer does not even start counting down to wire-release eligibility until a 2nd distinct hardware key is bound!).

### Screen `S3.5` — Post-Recovery Quarantine Dashboard *(Protection Control Plane)*

#### Quarantine Hold Duration Matrix
| Recovery Path | Default Hold | Exit Requirement |
| :--- | :--- | :--- |
| Peer-verified loss, no compromise flags | **24 hours** *(configurable higher by org)* | Timer elapsed + 2nd factor active + 7-day activity review |
| Sole-admin / Harborview Trust-verified | **48 business hours** *(skips weekends/bank holidays)* | Timer elapsed + KYB notice uncontested + 7-day activity review |
| Suspected compromise / phishing / kill-switch | **72 hours minimum** | Timer elapsed + **Harborview Fraud Ops + Peer/KYB dual sign-off** |

#### Allowed vs. Restricted Actions During Quarantine
| Action | Recovering Admin | Unaffected Peer Admin |
| :--- | :--- | :--- |
| View balances, statements, transactions, audit logs | Allowed | Allowed |
| Download/view reports *(masked account/tax IDs)* | Allowed | Allowed |
| Create/save draft vendor bills or wire drafts | Allowed *(cannot submit/approve)* | Allowed |
| Revoke sessions, report fraud, freeze account | Allowed | Allowed |
| **Approve or release outgoing wires** | **Blocked** | Allowed *(via normal dual-control)* |
| **Add or edit vendor bank details (ACH/wire routing)** | **Hard Freeze** *(user)* | Allowed w/ 2-peer approval *(paused org-wide in 3C)* |
| **Change wire limits, dual-control thresholds, workflows** | **Hard Freeze** | Paused if single-peer; allowed w/ 2-peer approval |
| **Invite users, promote Finance Admins, edit MFA/recovery policy** | **Hard Freeze** | Allowed w/ 2-peer approval |
| **Add/edit API keys, webhooks, OAuth apps, alert emails/phones** | **Hard Freeze** | Review required |
| **Export unmasked bank numbers / bulk vendor CSV** | **Blocked** | Fresh step-up MFA required |

#### In-Flight Wires Handling
- **Already approved by recovering admin + 1 peer, *not yet released*:** Held automatically with badge `Paused — Admin in MFA Recovery`. Peer admin sees `Re-approve with another admin` or `Hold until Dec 28`.
- **Submitted solely by recovering admin (under dual-control limit):** Frozen automatically; requires fresh peer approval (or Harborview callback for Sole Admin).
- **Already released to Fedwire/SWIFT/ACH rail (last 7 days):** Surfaced in the **Recent Activity Review** card so the team can trigger a bank recall immediately if fraudulent.

#### Emergency Escape Hatch: *Single-Wire Exception* (Never Full Bypass)
- Recovering admin **cannot** shorten their own hold.
- For urgent payroll or critical vendor settlement, **unaffected Peer Admin + KYB Signer** *(or Harborview Fraud Desk callback for Sole Admin)* may authorize **one specific wire** — *strictly restricted* to a beneficiary already on the **trusted payee allowlist for ≥ 90 days** with **zero bank-detail edits in the last 30 days**.

#### Wireframe — `S3.5` Post-Recovery Quarantine Banner & Activity Review

```text
┌────────────────────────────────────────────────────────────────────┐
│ [LOCK] Post-Recovery Safety Hold · Ends Dec 28, 2:22 PM CST        │
│        Remaining: 21h 14m  ·  Verified by D. Alvarez (#HVT-90421)  │
│        Wire approvals, payee edits & admin changes are paused.     │
│                      [Review 7-day activity]   [Lock account (Red)]│
├────────────────────────────────────────────────────────────────────┤
│ Pending Wires Affected by Your Hold (2)                            │
│  • Wire #W-4418  Acme Logistics  $142,000  [Paused — peer can take]│
│  • Wire #W-4421  Northstar HVAC   $42,200  [Draft — submit blocked]│
│  Urgent allowlisted vendor payment? [Request single-wire exception]│
├────────────────────────────────────────────────────────────────────┤
│ Recent Security & Payment Activity (Last 7 Days)   [Required check]│
│ Confirm every item below looks familiar before wire access resumes:│
│  [✓] 3 sign-ins (Austin, TX)             · None unexpected         │
│  [ ] 1 payee bank edit: Harbor Supply    · Dec 24 by M. Chen [Flag]│
│  [ ] 2 released wires ($310,400 total)   · Dec 22–26         [Flag]│
│  [ ] 0 role/policy changes · 0 new API keys                        │
│                                                                    │
│  [Flagged something suspicious → Lock & start bank recall review]  │
│  [Confirm all activity is mine]  (Enables release once timer ends) │
└────────────────────────────────────────────────────────────────────┘
```
- **Visual distinction for peer admins:** While Maya is in hold, peer admins see a subtle top-right pill (`1 admin in MFA recovery`) linking to her audit status and affected wires queue.

### Screen `S3.6` — Quarantine Exit & Audit Certificate
- **Exit condition:** Hold timer expired **AND** backup phishing-resistant factor active **AND** **7-Day Activity Review** confirmed **AND** (if Scenario 3C) Fraud Ops + Peer/KYB dual sign-off complete.
- **No silent auto-unlock on suspicious events:** If the user never completed the activity review when the timer expires, display `"Ready to restore — complete 1-minute activity review to unlock wires."`
- **On release:**
  - Wire-approval and admin permissions restore cleanly.
  - Emits immutable audit record + exportable PDF summary (`SOC 2 / SOX control evidence`) containing: ticket ID, requester, verifier, channel/code confirmation, revocation timestamps, enrolled credential IDs, hold duration, and activity-review attestation.
  - Sends `"Full access restored"` notification to all Finance Admins and KYB Authorized Signer.

---

## 4. Edge Cases, Audit Events & Reusable Wireframe Components

### Key Edge Cases to Annotate in Figma
- **Email-scanner prefetching:** Kill-switch links in `S3.3` must land on a confirmation screen (`POST`), never execute a destructive freeze on `GET`.
- **Compromised corporate email:** Mitigate alert deletion via multi-admin CC, optional Slack/Teams webhook, and immutable in-app Security Log.
- **Two admins locked out simultaneously:** Eligibility query returns 0 peers → automatically switches `S3.0` to Scenario `3B` (Harborview Trust + KYB).
- **Timezone & Fedwire cutoffs:** Display *both* org local time and UTC on hold countdowns, noting next bank-rail cutoff if a wire is paused.
- **Accessibility:** `aria-live="polite"` on OTP error/remaining-attempts updates; never convey hold/compromise state with color alone (always icon + text label); 44×44 px minimum touch targets on mobile.

### Core Security & Audit Events Table
| Event Name | Trigger | Notified Recipients | Channels |
| :--- | :--- | :--- | :--- |
| `mfa.enrollment.completed` | `S1.5` | User (+ Admin log if Wire Admin) | Email, Audit Log |
| `mfa.enrollment.provisional` | `S1.3` skip backup key | User, Peer Admins | Email, In-app badge |
| `mfa.device.revoked_lost` | `S2.4` | User, All Finance Admins | Email, Slack/Webhook, Audit Log |
| `mfa.recovery_code.used` | `S2.3B` | User, All Finance Admins *(if admin)* | Email, Audit Log |
| `mfa.recovery.requested` | `S3.0` | User, Peer Admin / Trust, KYB Signer | Email, SMS *(alert-only)*, Slack |
| `mfa.recovery.approved` / `denied` | `S3.2A/B` | All Finance Admins, KYB Signer | Email *(kill-switch)*, SMS, Audit Log |
| `mfa.quarantine.single_wire_exception` | `S3.5` | All Finance Admins, KYB Signer, Fraud Ops | Email, Immutable Audit Log |
| `mfa.quarantine.exited` | `S3.6` | User, All Finance Admins, KYB Signer | Email, Exportable PDF Cert |

### Reusable Component Checklist for Wireframing
1. **3-Step Progress Header** (Setup & Recovery trackers, with non-linear `Back` guards)
2. **Method Card** (`Recommended` / `Required for Wire Admin` / `Unavailable` lock variants)
3. **Segmented OTP & Recovery Code Inputs** (paste-splitting, auto-hyphen, inline error, attempt counter)
4. **Device Triage Radio Pair** (*Temporarily unavailable* safe default vs. *Lost/stolen* amber/red consequence state)
5. **Sticky Capability Banner** (`Recovery-Code Session`, `Provisional Mode`, `Post-Recovery Safety Hold` with countdown chip)
6. **Peer Verification Checklist Card** (mandatory unchecked boxes, verbal-code field, risk-context geo diff)
7. **7-Day Activity Review List** (per-row `Looks fine` / `Flag` control gating quarantine exit)
8. **Kill-Switch Interstitial** (unauthenticated `GET` landing → authenticated or signed-token `POST` freeze confirm)
