# Harborview Treasury — MFA & Account Recovery UX Flows

**Risk tier:** High-assurance B2B treasury platform (company cash, vendor ACH/wire payouts, privileged Finance Admins who approve outgoing wires).

### Global invariants & starting-point defaults
Numbers below are clearly labeled **starting-point UX defaults** (overridable by org/compliance policy); bracketed values mark unverified org facts or contacts.

- **Auth defaults:** Standard login stays visible on load (`autocomplete="username webauthn"` / `current-password`); no auto-fired WebAuthn modal; no `onPaste` blocking; no cognitive CAPTCHAs (use server-side throttling); no security questions; passwords allow 64+ chars (spaces + Unicode), 8+ char minimum with MFA, breach-list screening, no periodic rotation or character-class regexes.
- **Role boundary:** *Standard finance member* (AP/viewer/drafter) · *Finance Admin — Wire Controller* (releases outgoing wires, manages payout accounts/roles) · *Co-Admin* (second Finance Admin, strongly nudged to prevent sole-admin deadlocks).
- **No SMS-only MFA** as primary or recovery factor for wire-capable finance accounts (SIM-swap exposure); reserve SMS strictly as an optional out-of-band *alert* channel.
- **Timing & counts (starting points):** `10` single-use backup codes · `5`-attempt MFA retry throttle · `1–5 min` email delivery window · `60s` resend cooldown · `5 min` step-up freshness · `1 hr` recovery link TTL · `48 hr` post-recovery high-risk hold (24–48 hr range) · `2 min` session-timeout warning lead time.

---

## Flow 1 — First-Time Mandatory MFA Setup

```text
[S1-1 Sign-In] ──► [S1-2 Choose Method] ──┬──► [S1-3A Passkey / Security Key] ──┐
                         ▲                └──► [S1-3B Authenticator (TOTP)] ────┤
                         │                                                      ▼
         (Cancel/switch) └────────────────────────────────── [S1-4 Backup Codes Gate]*
                                                              (*required before active)
                                                                        │
                                                                        ▼
                                                             [S1-5 Complete + Admin Nudge]
```

### S1-1 · Sign-In Entry (Compact, Above the Fold)
```text
┌──────────────────────────────────────────────────────────┐
│  Harborview Treasury                                     │
│  Sign in to your workspace                               │
│                                                          │
│  Work email                                              │
│  [ maya.patel@northstarlogistics.com                  ]  │
│                                                          │
│  Password                                  [ Show ]      │
│  [ •••••••••••••••••••••••                            ]  │
│                                                          │
│  [                    Sign in                         ]  │
│  [              Sign in with a passkey                ]  │
│                                                          │
│  Forgot password?          Need help? [IT Helpdesk]      │
└──────────────────────────────────────────────────────────┘
```
- **Inputs & a11y:** Email uses `autocomplete="username webauthn"`; password uses `autocomplete="current-password"`; `Show` toggle uses `aria-pressed="false|true"`. No modal WebAuthn prompt fires on load; cancelling the optional passkey button returns quietly with zero error banner.
- **Error state (anti-enumeration):** `"Email or password didn't match."` Keeps the typed email populated.

### S1-2 · Mandatory MFA Gate — Choose Primary Method
```text
┌──────────────────────────────────────────────────────────┐
│  Step 1 of 3 · Set up two-step verification              │
│                                                          │
│  Your organization requires two-step verification to     │
│  protect company cash and vendor payouts. Setup takes    │
│  about 2 minutes.                                        │
│                                                          │
│  (•) Passkey or hardware security key     [Recommended]  │
│      Use Face ID, Touch ID, Windows Hello, device PIN,   │
│      or a USB/NFC key. Strongest phishing protection.    │
│                                                          │
│  ( ) Authenticator app (TOTP)                            │
│      Use a 6-digit code from 1Password, Microsoft        │
│      Authenticator, Google Authenticator, or similar.    │
│                                                          │
│  Note: SMS codes aren't available for treasury accounts. │
│                                                          │
│  [ Continue ]          Need help? [Treasury Support]     │
└──────────────────────────────────────────────────────────┘
```
- **Policy variant:** If the org mandates a hardware security key for Wire Controllers, badge that option `Required for Wire Approvers` and display the app as secondary/backup only.
- **No skip past enforcement:** Once mandatory enforcement starts, no bypass link is shown. (If an optional org grace period is active, show `Remind me later · 3 days left` as a tertiary link.)

### S1-3A · Primary Setup — Passkey / Hardware Security Key
```text
┌──────────────────────────────────────────────────────────┐
│  Step 2 of 3 · Create a passkey or connect a key         │
│                                                          │
│  Next, your browser or device will ask for Face ID,      │
│  Touch ID, device PIN, or a tap on your security key.    │
│  Harborview Treasury never receives biometric data.      │
│                                                          │
│  Name this key (helps you identify it if lost)           │
│  [ Maya's MacBook Pro — Touch ID                      ]  │
│                                                          │
│  [ Create passkey ]          Switch to authenticator app │
│  ◄ Back                                                  │
└──────────────────────────────────────────────────────────┘
```
- **Behavior:** User-initiated click only (never auto-fires). Label is editable right here (or immediately on return) so a lost phone can later be distinguished from a desk YubiKey.
- **Cancel / unsupported state:** Return quietly to S1-3A with calm inline info (no red alert): `"No passkey was created. Try again or use an authenticator app instead."`

### S1-3B · Primary Setup — Authenticator App (TOTP)
```text
┌──────────────────────────────────────────────────────────┐
│  Step 2 of 3 · Connect an authenticator app              │
│                                                          │
│  1. Scan this code with your authenticator app.          │
│     ┌──────────┐   Can't scan?                           │
│     │  [ QR ]  │   Setup key: JBSW Y3DP EHPK 3PXP        │
│     └──────────┘   [ Copy key ]  (aria-live: "Copied")   │
│                                                          │
│  2. Name this device                                     │
│     [ iPhone 15 Pro — Microsoft Auth                  ]  │
│                                                          │
│  3. Enter the 6-digit code shown in your app             │
│     [ 482910                                          ]  │
│                                                          │
│  [ Verify & continue ]       Switch to passkey / key     │
│  ◄ Back                                                  │
└──────────────────────────────────────────────────────────┘
```
- **Input & a11y:** Single text field with `inputmode="numeric"` and `autocomplete="one-time-code"`. Full paste allowed; **no auto-submit** that traps typos before review. (If design system uses 6 segmented visual cells, pasting a 6-digit string into any cell must populate all cells and preserve Backspace editing.)
- **Error state:** `"That code didn't match. Check that your device clock is set to automatic and enter the newest 6-digit code."` Keeps QR and device label intact.

### S1-4 · Mandatory Lockout-Prevention Gate (Backup Codes)
MFA **is not activated** until the user completes this step (saving codes **or** adding a second independent factor — Wire Controllers are prompted for both).

```text
┌──────────────────────────────────────────────────────────┐
│  Step 3 of 3 · Save your backup codes before turning on  │
│                                                          │
│  Save these 10 single-use codes so you can sign in if    │
│  your phone is lost or dead. Store them in your password │
│  manager or a locked place — not email or chat.          │
│                                                          │
│  ┌──────────────────────┬──────────────────────┐         │
│  │  1. K7MP-482Q        │  6. N3VR-91HX        │         │
│  │  2. B9LT-650W        │  7. F4YC-274K        │         │
│  │  3. X2DP-193J        │  8. M8SW-536B        │         │
│  │  4. Q6GN-847F        │  9. R5KJ-709D        │         │
│  │  5. H1ZB-328T        │ 10. T9PL-612M        │         │
│  └──────────────────────┴──────────────────────┘         │
│  [ Copy all ]  [ Download .txt ]  [ Print ]              │
│  ⚠ Stored hashed — won't be shown again after this step. │
│                                                          │
│  Confirm you saved them (enter code #4 from above)       │
│  [ Q6GN-847F                                          ]  │
│                                                          │
│  [ + Also add a second passkey or security key ]         │
│                                                          │
│  [ Turn on two-step verification ]             ◄ Back    │
└──────────────────────────────────────────────────────────┘
```
- **Copy/print UX:** `Copy all` announces `"Copied 10 backup codes"` via `aria-live="polite"`; `Print` applies a clean print stylesheet (strips navigation chrome).
- **Confirmation invariant:** For Finance Admins, require entering one selected code from the visible list (paste allowed; WCAG 3.3.8 friendly because it checks the saved artifact, not memory) rather than a blind checkbox. Alternatively, registering a second independent factor via `+ Also add a second passkey or security key` satisfies the lockout guard while keeping codes strongly recommended.
- **Exit guard:** Leaving mid-step warns: `"Two-step verification isn't on yet. Leaving now discards this draft setup."` No half-locked account state is created.

### S1-5 · Activation Complete + Sole-Admin Deadlock Guard
```text
┌──────────────────────────────────────────────────────────┐
│  Two-step verification is on                             │
│                                                          │
│  ✓ Primary: iPhone 15 Pro — Microsoft Auth               │
│  ✓ Backup codes: 10 unused codes saved                   │
│                                                          │
│  ┌────────────────────────────────────────────────────┐  │
│  │  You're the only Finance Admin for [Company Name]  │  │
│  │  Add a second Finance Admin so your team isn't     │  │
│  │  locked out of wire approvals if a device is lost. │  │
│  │  [ Invite second Finance Admin ]   I'll do it later│  │
│  └────────────────────────────────────────────────────┘  │
│                                                          │
│  [ Continue to Treasury Dashboard ]                      │
│  Review security settings                                │
└──────────────────────────────────────────────────────────┘
```
- **Sole-admin banner rule:** Renders only when org Finance Admin count is `1`. Clicking `I'll do it later` preserves a non-blocking reminder inside Security Settings until a second admin accepts.

---

## Flow 2 — Signing In When Primary Authenticator Phone Is Lost or Dead

```text
[S2-1 Sign-In] ──► [S2-2 MFA Challenge] ──► ("Phone lost or dead? Try another way")
                         │                                │
                         │ (valid TOTP)                   ▼
                         ▼                  [S2-3 Alternate Method Picker]*
                    [Dashboard]              (*only shown AFTER Factor 1 succeeds)
                                               ├──► [S2-4A Backup Code] ──┐
                                               ├──► [S2-4B Alt Passkey] ──┼──► [S2-5 Post-Sign-In
                                               └──► "None of these" ──────┤      Safety Banner]
                                                           │              │      (Dead vs Lost/Stolen)
                                                           ▼
                                                     [Flow 3: S3-1]
```

### S2-1 · Standard Sign-In
- Same layout as **S1-1**. If the user tries `Sign in with a passkey` and their only passkey was on the missing phone, cancelling the OS prompt returns quietly with no error banner so they immediately enter email + password.

### S2-2 · MFA Challenge (Prominent Non-Dead-End Fallback)
```text
┌──────────────────────────────────────────────────────────┐
│  Verify it's you                                         │
│  maya.patel@northstarlogistics.com · Switch account      │
│                                                          │
│  Enter the 6-digit code from your authenticator app      │
│  (iPhone 15 Pro — Microsoft Auth).                       │
│                                                          │
│  Verification code                                       │
│  [                                                    ]  │
│                                                          │
│  [                     Verify                         ]  │
│                                                          │
│  Phone lost or dead? Try another way                     │
│  Use a backup code                                       │
└──────────────────────────────────────────────────────────┘
```
- **Input & throttling:** Single `inputmode="numeric"` `autocomplete="one-time-code"` field, paste allowed, no auto-submit. Starting point: progressive server-side cooldown after `5` consecutive failed attempts (calm message, never reveals lock state prematurely).
- **Visibility rule:** `Phone lost or dead? Try another way` sits directly beneath the primary button at readable contrast — never buried in tiny footer text.

### S2-3 · Alternate Method Picker ("Try another way")
```text
┌──────────────────────────────────────────────────────────┐
│  Choose another way to verify                            │
│  maya.patel@northstarlogistics.com                       │
│                                                          │
│  [▸] Use a passkey or security key                       │
│      MacBook Pro — Touch ID  ·  YubiKey 5C (Desk)        │
│                                                          │
│  [▸] Enter a single-use backup code                      │
│      8 of 10 unused codes remaining                      │
│                                                          │
│  [▸] I don't have any of these                           │
│      Start account recovery. For security, email alone   │
│      can't turn off MFA on treasury accounts.            │
│                                                          │
│  ◄ Back to authenticator code                            │
└──────────────────────────────────────────────────────────┘
```
- **Enumeration rule:** Enrolled device labels and remaining backup-code count are shown *only* here because Factor 1 (email + password) already succeeded. Never disclose enrolled factors before Factor 1. (Unenrolled options are omitted.)

### S2-4A · Single-Use Backup Code Challenge
```text
┌──────────────────────────────────────────────────────────┐
│  Enter a backup code                                     │
│  Enter one of the 8-character codes you saved during     │
│  setup. Each code works once (8 unused remaining).       │
│                                                          │
│  Backup code                                             │
│  [ k7mp 482q                                          ]  │
│                                                          │
│  [              Verify and sign in                    ]  │
│                                                          │
│  No backup codes left? Start account recovery            │
│  ◄ Try another way                                       │
└──────────────────────────────────────────────────────────┘
```
- **Usability:** Case-insensitive, accepts spaces/missing hyphen, full paste allowed, `autocomplete="off"`.
- **Error state:** `"That backup code isn't valid or was already used. Try another code from your saved list."` (Never locks out after 1 typo; shares the `5`-attempt throttle.)

### S2-4B · Alternate Passkey / Hardware Key Challenge
- Same handshake copy as S1-3A naming the backup option (`"Use Touch ID on this MacBook Pro or insert YubiKey 5C (Desk)"`), user-initiated `Verify with passkey or key` button, silent return to S2-3 on cancel.

### S2-5 · Post-Sign-In Lost-Device Safety Banner (Dead vs. Lost/Stolen)
```text
┌──────────────────────────────────────────────────────────┐
│  Signed in with a backup code (7 remaining).             │
│  If your phone is missing or stolen, remove it and end   │
│  its sessions now.                                       │
│                                                          │
│  [ My phone was lost or stolen ]  [ Just a dead battery ]│
│                                      Review settings     │
└──────────────────────────────────────────────────────────┘
```
- **Branch — `Just a dead battery`:** Dismisses banner, leaves the phone enrolled, **no destructive wipe**. Escalates to a persistent warning only when **`≤ 2` backup codes remain** (`"Only 2 backup codes left — generate a new set"`).
- **Branch — `My phone was lost or stolen`:** Opens targeted action sheet (no extra password if still inside the `5`-minute step-up freshness window; otherwise step-up check first):
  1. Remove `"iPhone 15 Pro — Microsoft Auth"`
  2. Revoke all active sessions linked to that phone / other devices
  3. Send out-of-band security alert to account email (and Co-Admins if Finance Admin)
  4. Route straight to **S1-2** to enroll a replacement factor
- **Wire-approval nuance (Finance Admin using backup code):** Reads and wire *drafting* continue uninterrupted. If org policy requires a phishing-resistant factor to *release* an outgoing wire, show an inline step-up prompt (`"Releasing wires requires a passkey, security key, or co-admin approval"`) while keeping the entered wire draft completely intact.

---

## Flow 3 — Recovery & Post-Recovery Protection (Finance Admin Controlling Outgoing Wires)

```text
[S3-1 Recovery Request] ──► [S3-2 Check Email]* (*uniform anti-enumeration)
                                  │
                     (user opens verified request link;
                      does NOT log in or disable MFA)
                                  │
            ┌─────────────────────┴─────────────────────┐
            ▼ (≥ 2 Finance Admins)                      ▼ (Sole Admin / all locked)
 [S3-3A Co-Admin Verified Reset]             [S3-3B Support Break-Glass KYB]
  (Peer callback + step-up approval)          (Live ID/entity check · [SLA])
            └─────────────────────┬─────────────────────┘
                                  ▼ (1 hr single-use link + password check/reset)
                   [S3-4 Hardening & Forced MFA Re-Enrollment]
                    • All other sessions revoked (tab-synced)
                    • Lost factor + old backup codes invalidated
                    • Out-of-band alerts to admin + Co-Admins
                    • Re-runs Flow 1 (no skip)
                                  │
                                  ▼
              [S3-5 48-Hr Wire Protection Hold (Dashboard & Draft Guard)]
                                  │
                                  ▼
                     [S3-6 Security Settings Hub]
```

### S3-1 · Recovery Entry (No Email-Only Bypass)
```text
┌──────────────────────────────────────────────────────────┐
│  Recover access to your account                          │
│                                                          │
│  On treasury accounts, email alone can't turn off        │
│  two-step verification. Enter your work email to start   │
│  identity verification.                                  │
│                                                          │
│  Work email                                              │
│  [ maya.patel@northstarlogistics.com                  ]  │
│                                                          │
│  [ Continue ]                        ◄ Back to sign in   │
└──────────────────────────────────────────────────────────┘
```
- Uses `autocomplete="email"`, pre-filled when arriving from S2-1/S2-3. No security questions, no knowledge hints, no CAPTCHA puzzle.

### S3-2 · Check Your Email (Uniform Anti-Enumeration + Helpful Guidance)
```text
┌──────────────────────────────────────────────────────────┐
│  Check your email                                        │
│                                                          │
│  If that email is on file, we sent recovery instructions │
│  to maya.patel@northstarlogistics.com.                   │
│  Fix typo or use another email                           │
│                                                          │
│  • Check spam, junk, or alternate work addresses.        │
│  • Emails usually arrive within 1–5 minutes.             │
│  • Opening the link starts verification — it won't       │
│    turn off two-step verification on its own.            │
│                                                          │
│  [ Resend email · 0:54 ]                                 │
│                                                          │
│  Urgent wire pending or no email? Call [Treasury Support │
│  Phone] or email [Dedicated Risk Desk Email].            │
└──────────────────────────────────────────────────────────┘
```
- Identical wording, status code, and response timing whether or not the email exists (rate-limited server-side). Resend cooldown starts at `60s` and displays live remaining time.

### S3-3A · Path A — Co-Admin Verified Reset (Organizations with ≥ 2 Finance Admins)

**Requester view (after clicking email request link):**
```text
┌──────────────────────────────────────────────────────────┐
│  Waiting for co-admin verification                       │
│  Request ID: RCV-8492 · Submitted Dec 27, 2:08 PM CST    │
│                                                          │
│  Because your account approves outgoing wires, another   │
│  Finance Admin must verify you outside Harborview before │
│  resetting your two-step verification.                   │
│                                                          │
│  Next step: Contact a Finance Admin directly on a known  │
│  phone number (don't rely only on email or chat).        │
│                                                          │
│  Found your phone? [ Cancel request ]                    │
│  Status updates automatically and by email.              │
└──────────────────────────────────────────────────────────┘
```

**Co-Admin approval view (authenticated Security Queue — requires fresh step-up re-auth):**
```text
┌──────────────────────────────────────────────────────────┐
│  Approve MFA reset · Request RCV-8492                    │
│  Requester: Maya Patel (Finance Admin — Wire Controller) │
│  Origin: Austin, TX (approx.) · Dec 27, 2:08 PM CST      │
│                                                          │
│  Before approving, confirm both items:                   │
│  [ ] I verified Maya live by phone, video, or in person  │
│      using a previously known contact (not this email).  │
│  [ ] I confirmed she lost both her authenticator and     │
│      her backup codes.                                   │
│                                                          │
│  Approving immediately ends Maya's active sessions,      │
│  removes her old authenticator and backup codes, and     │
│  starts a 48-hour hold on her wire approvals.             │
│                                                          │
│  [ Approve reset & start 48-hr hold ]                    │
│  [ Deny & lock account ]                                 │
└──────────────────────────────────────────────────────────┘
```
- `Approve` stays disabled until both checklist boxes are checked **and** Co-Admin completes fresh step-up verification (passkey/TOTP). `Deny & lock account` freezes the target account and notifies `[Dedicated Risk Desk Email]`.

### S3-3B · Path B — Sole-Admin Break-Glass Recovery (No Other Finance Admin)
```text
┌──────────────────────────────────────────────────────────┐
│  Identity verification with Harborview Support           │
│  Reference: RCV-8492                                     │
│                                                          │
│  No other Finance Admin is set up for [Company Name].    │
│  To protect your funds, our Risk Desk must verify your   │
│  identity before resetting two-step verification.        │
│                                                          │
│  Have ready:                                             │
│  • Registered company callback number                    │
│  • Live photo ID / video verification [per KYB policy]   │
│  • Business entity details on file (no security Qs)      │
│                                                          │
│  Typical turnaround: [verification SLA]. Existing        │
│  approved scheduled wires and viewers are unaffected.    │
│                                                          │
│  [ Request callback ]    Call [Treasury Support Phone]   │
│  Found your phone? [ Cancel request ]                    │
└──────────────────────────────────────────────────────────┘
```

### S3-4 · Post-Verification Hardening & Forced Re-Enrollment Gate
Triggered via a single-use recovery link (TTL: `1 hr`). If compromise is suspected (or selected during approval), force a password reset first (8+ chars, 64+ allowed, breach-checked, paste enabled, no regex composition rules).

```text
┌──────────────────────────────────────────────────────────┐
│  Identity verified · Secure your account to continue     │
│                                                          │
│  Already completed for your protection:                  │
│  ✓ 3 other active sessions signed out                    │
│  ✓ Old authenticator removed (iPhone 15 Pro — MS Auth)   │
│  ✓ Previous backup codes invalidated                     │
│  ✓ Alerts sent to you and [Company Finance Admins]       │
│  ⧗ 48-hour hold active on outgoing wire releases         │
│                                                          │
│  Set up a new sign-in factor to reopen your workspace:   │
│  [ Set up passkey or security key (Recommended) ]        │
│  [ Set up authenticator app ]                            │
│                                                          │
│  New backup codes are required in the next step.         │
└──────────────────────────────────────────────────────────┘
```
- Runs **Flow 1 S1-3A/S1-3B → S1-4** immediately with **no skip**; workspace stays gated until a fresh factor **and** 10 new backup codes are confirmed.

### S3-5 · Post-Recovery 48-Hour Wire Protection Hold

**Persistent dashboard banner (calm, non-alarmist, no exclamation marks):**
```text
┌──────────────────────────────────────────────────────────┐
│  Account recovery hold · Ends Dec 29, 2:15 PM CST        │
│  (47h 48m left)                                          │
│                                                          │
│  Paused or requires co-admin approval:                   │
│  • Releasing outgoing wires   • Changing vendor bank info│
│  • Promoting/adding admins    • Creating/rotating API key│
│  • Exporting bulk treasury data                          │
│                                                          │
│  Still available: Viewing balances, audit logs, and      │
│  saving wire drafts for release later.                   │
│                                                          │
│  Urgent wire? [ Request co-admin release ]               │
│  Security activity    ·    Wasn't you? Lock account now  │
└──────────────────────────────────────────────────────────┘
```
- **Urgent wire escalation:** Multi-admin orgs route to peer Finance Admin dual-approval (step-up + audit-logged; **never** self-override). Sole-admin orgs show `[Treasury Risk Desk Phone]` manual callback review.
- **Emergency kill switch:** `Wasn't you? Lock account now` freezes the account, revokes all sessions (synced across tabs), and pages the Risk Desk.

**In-context wire-release guardrail (preserves 100% of draft data):**
```text
┌──────────────────────────────────────────────────────────┐
│  Wire draft #W-4920 · Acme Packaging · $142,500.00       │
│  Routing / account: •••• 8841                            │
│                                                          │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Outgoing wire release is paused during your       │  │
│  │  48-hour recovery hold (ends Dec 29, 2:15 PM CST). │  │
│  │  Your wire details are saved — nothing was lost.   │  │
│  └────────────────────────────────────────────────────┘  │
│                                                          │
│  [ Submit for co-admin approval ]   [ Save draft ]       │
└──────────────────────────────────────────────────────────┘
```
- Sole-admin variant replaces `Submit for co-admin approval` with `Request Risk Desk review` while keeping `Save draft` primary.

### S3-6 · Security Settings Hub (Post-Recovery Hardening Destination)
```text
┌──────────────────────────────────────────────────────────┐
│  Account Security                                        │
│                                                          │
│  1. Passkeys                             [ Add passkey ] │
│     • YubiKey 5C (Desk)  · Added Dec 27 · Last: Today    │
│       Rename  ·  Remove                                  │
│                                                          │
│  2. Sign-in methods & linked accounts                    │
│     • Password           · Changed Dec 27  [ Change ]    │
│     • Company SSO (Okta) · Org-enforced    [ View ]      │
│                                                          │
│  3. Two-step verification (MFA)                          │
│     • iPhone 16 — MS Auth · Added Dec 27  Rename · Remove│
│     • Backup codes        · 10 unused     [ Regenerate ] │
│     [ Add backup factor ]                                │
│                                                          │
│  4. Active sessions & devices  [ Sign out all others ]   │
│     • Chrome · macOS · Austin, TX  [Current session]     │
│                                                          │
│  Admin resilience: Add a second Finance Admin (if sole)  │
└──────────────────────────────────────────────────────────┘
```
- **Self-lockout guard:** `Remove` / `Unlink` is disabled (with inline explanation) on the last remaining sign-in method or last MFA factor until another verified factor is added.
- **Step-up re-authentication:** Adding/removing passkeys or MFA, unlinking SSO, changing primary email, or regenerating backup codes (which invalidates all prior codes) requires a fresh step-up check in context without discarding settings state.
- **Safe secret display:** Backup codes never reappear in plaintext here — only the unused count (`10 unused`) is shown.

---

### Two brief implementation notes
1. **Session timeouts & wire drafts:** Warn at least `2 min` before inactivity or absolute timeout with a focus-managed dialog (`Stay signed in` / `Sign out`). Autosave wire drafts locally/to draft storage **without** resetting the idle compliance heartbeat; if a session lapses, blur/obscure treasury balances behind the calm re-auth gate, broadcast sign-out/extension across open tabs, and return the user to the intact draft after verifying.
2. **SSO scoping & policy trade-offs:** Match linked SSO accounts by immutable provider subject ID (not email alone), invalidate unverified pre-hijack password stubs when a verified IdP claims the address, never silently merge SSO onto a verified password account, and scope SAML/OIDC enforcement to the Harborview org membership so multi-org users are not locked out elsewhere. Align legal sign-off on whether backup-code sign-in allows drafting only vs. wire release under `[org wire dual-control policy]`.
