Below is a wireframe-ready UX specification for **Harborview Treasury** covering all three flows, including branching logic, screen layouts, drop-in microcopy, restricted post-recovery states, and security/compliance handoff rules.

---

## Baseline Policy & Factor Model

*Assumptions to confirm with Security/Compliance before engineering handoff:*

| Tier | Factor | Permitted Roles | Wire / Payee Step-Up? | Notes |
| --- | --- | --- | --- | --- |
| **1 (Primary)** | Passkey / FIDO2 hardware key | All roles (**required** for Finance Admins & Wire Approvers) | Yes | Phishing-resistant; supports Touch ID / Windows Hello + YubiKey-class roaming keys. |
| **2 (Primary / Backup)** | Authenticator app (TOTP, 6-digit) | Viewers, AP Preparers; *backup only* for Finance Admins if paired with Tier 1 | AP/Viewer only (not solo for wires) | Works offline when traveling or in dead zones. |
| **3 (Recovery only)** | 10 single-use recovery codes (`XXXX-XXXX`) | All roles | **No** | Sign-in recovery only; never unlocks outgoing wires or MFA changes. |
| **Blocked** | SMS / voice OTP, email magic links | None | No | Excluded due to SIM-swap and Business Email Compromise (BEC) risk. |

**Global rules across all flows:**
- Password verification alone **never** fetches balances, vendor lists, or payout history.
- Every pre-dashboard gate screen includes a persistent **`Sign out`** action (shared-device safety) and an explicit **session TTL** (e.g., 10 min during enrollment/challenge).
- All timestamps display an explicit timezone (e.g., `Dec 29, 2026, 2:00 PM ET`) to avoid Fedwire/ACH cutoff confusion.
- **Step-up is transaction-bound:** Logging in with MFA never waives fresh re-auth on outgoing wires, payee bank changes, or admin policy edits.

---

## Flow 1: First-Time Mandatory MFA Setup

### Flow Map

```text
[Password OK]
     │
     ▼
  S1.1 Mandatory MFA Gate  ──(Sign out)──▶ [Login]
     │ (Set up MFA)
     ▼
  S1.2 Choose Primary Factor
     ├── [Passkey / Hardware Key] ──▶ S1.3a Register Key/Passkey ──(No key / Unsupported)──┐
     │                                       │                                            │
     └── [Authenticator App]* ──────▶ S1.3b Pair TOTP App ◀──(Standard role fallback)─────┘
               *Disabled/Backup-only         │            (Wire/Admin role: IT Key Request)
                for Finance Admin &          ▼
                Wire Approver         S1.4 Add Backup Factor
                                        ├── Admin / Wire Approver: REQUIRED (no skip)
                                        └── Viewer / AP Preparer: Optional skip w/ friction
                                             │
                                             ▼
                                      S1.5 Save 10 Recovery Codes
                                        ├── Admin / Wire Approver: Save + verify 1 code
                                        └── Standard role: Save + acknowledge checkbox
                                             │
                                             ▼
                                      S1.6 Setup Complete & Summary ──▶ [Treasury Dashboard]
```

*(Rollout note: Before the mandatory enforcement date, show a dismissible dashboard banner with a countdown and link straight into `S1.2`. On/after the deadline, hard-gate at `S1.1`.)*

### Screen Specifications

#### `S1.1` — Mandatory MFA Gate
- **Layout:** Centered single card (max-width 520px), Harborview wordmark + `Sign out` top-right, stepper preview (`Step 1 of 4` muted), concise explainer, role pill (`Finance Admin — 2 factors required` or `AP Preparer — 1 primary factor required`), subtle security-lock illustration.
- **Components & Copy:**
  - H1: `Protect your Harborview account`
  - Body: `Your company requires multi-factor authentication (MFA) before you can view balances or manage vendor payouts. Setup takes about 2 minutes.`
  - Checklist ("What you'll need"): `• A security key or device with Touch ID / Face ID / Windows Hello` · `• Your phone with an authenticator app (optional backup)` · `• A safe place to store recovery codes`
  - Primary CTA: `Set up MFA`
  - Secondary link: `Why is SMS not offered?` (popover: *"Text messages can be intercepted through carrier SIM swaps. Harborview uses security keys, passkeys, and authenticator apps to protect treasury accounts."*)
- **Edge states:** Show inline amber notice if approaching deadline inside grace period (`Skip for now — 2 days left`); hide skip completely after deadline.

#### `S1.2` — Choose Primary Factor
- **Layout:** Card header + `Step 1 of 4` progress bar + stacked radio/selection cards (max 2 visible primary options, plus muted footnote explaining no SMS).
- **Cards:**
  1. **Security key or passkey** — badge: `Recommended` (or `Required for wire approvals` for Wire Approvers/Admins). Subtext: `Use a hardware key (YubiKey) or your device's biometrics. Strongest protection against phishing.`
  2. **Authenticator app** — subtext: `6-digit codes from Google Authenticator, Microsoft Authenticator, 1Password, or Authy.` *(For Wire Approvers/Admins: card is shown disabled with inline note `Available as a backup factor in Step 2. Wire-approval accounts must start with a security key or passkey.`)*
- **Actions:** Primary `Continue` (disabled until selected), Secondary `Back`.

#### `S1.3a` — Register Passkey or Hardware Key
- **Layout:** `Step 1 of 4` · OS/key prompt trigger card + Device Label input + compatibility help accordion.
- **Components & Copy:**
  - H1: `Register your security key or passkey`
  - Field: `Device nickname` (placeholder: `e.g., Work MacBook Touch ID or Blue YubiKey 5C`, required, max 40 chars — shown later in recovery/audit logs).
  - Primary CTA: `Create passkey` (triggers native WebAuthn ceremony; transitions to spinner state `Waiting for your device or security key...`).
  - Secondary link: `I don't have a security key yet`
    - Standard roles: routes to `S1.3b`.
    - Admin / Wire Approver roles: opens modal **`Temporary read-only option`** / **`Request a hardware key`** (alerts Org IT/Co-Admin; blocks wire approvals until key enrolled — does *not* silently downgrade wire protection).
- **Error states:**
  - Cancelled/timeout: `Verification didn't complete. Plug in your key (or keep this tab focused) and try again.` + `Try again`.
  - Duplicate key: `This key is already registered to your account as "[Nickname]". Use a different key.`
  - Browser/MDM unsupported: concise instructions + link to supported browsers.

#### `S1.3b` — Pair Authenticator App (TOTP)
- **Layout:** Two-column card on desktop (stacked on mobile): **Left** QR code in crisp white quiet-zone container (`200×200px` min); **Right** numbered instructions + 6-digit code input.
- **Components & Copy:**
  - H1: `Connect your authenticator app`
  - Step 1: `Scan this QR code with your authenticator app.` + expandable link `Can't scan? Enter setup key manually` (reveals grouped uppercase secret + `Copy key` button with `"Copied"` toast; clears clipboard note optional).
  - Step 2: `Name this device` (e.g., `iPhone 16 — Work`).
  - Step 3: `Enter the 6-digit code` (single `inputmode="numeric" autocomplete="one-time-code"` field formatted visually as `123 456`, paste-friendly, strips spaces).
  - Primary CTA: `Verify & continue`
- **Error states:**
  - Wrong code: `That code didn't match. Wait for the next code and check that your phone's clock is set to automatic.`
  - Rate limit (5 wrong codes): `Too many incorrect codes. Try again in 5 minutes.` (countdown timer; disables Verify button).

#### `S1.4` — Add a Backup Factor
- **Layout:** `Step 2 of 4` · short rationale banner (*"If your primary phone or key is lost, a backup lets you sign in without waiting for account recovery."*).
- **Options (excludes exact device already registered in Step 1):**
  - `Add a second security key` (best for Admins — store spare off-site/in safe)
  - `Add a passkey on another device`
  - `Add an authenticator app` (available here for Admins as backup, though note: *backup TOTP allows sign-in & triage; wire approvals still need a security key or admin reset*)
- **Role-specific gating:**
  - **Finance Admin / Wire Approver:** **No skip button.** Subtle link: `I only have one device right now` -> explains consequence + opens IT key request / restricts account to read-only until backup added (if org policy allows interim grace).
  - **Viewer / AP Preparer:** Secondary link `Skip for now` -> inline warning confirmation: *"Without a backup, losing your device means waiting for an admin reset."* Buttons: `Add backup (recommended)` / `Continue without backup`.

#### `S1.5` — Save Recovery Codes
- **Layout:** `Step 3 of 4` · warning callout + 2-column monospace grid of **10 single-use codes** (`XXXX-XXXX`, `tabular-nums`, selectable) + action bar.
- **Components & Copy:**
  - H1: `Save your single-use recovery codes`
  - Banner: `Each code works once if you lose access to your MFA devices. Store them in your password manager or print and lock them away—not in email or shared drives.`
  - Action bar: `Copy all` · `Download .txt` (`harborview-recovery-codes-YYYY-MM-DD.txt` containing masked email, generation timestamp, and warning) · `Print` (clean `@media print` sheet, hides app chrome).
  - **Verification gate before `Continue` enables:**
    - *Finance Admin / Wire Approver:* Download/Copy/Print must be clicked **and** user enters **1 random code** (e.g., `Confirm you saved them: enter Recovery Code #7`).
    - *Viewer / AP Preparer:* Checkbox `I saved these codes in a secure location outside my email.`
- **Edge state:** If the user closes the tab at `S1.5`, next login resumes directly at `S1.5` with a **freshly generated** set of 10 codes (previous unconfirmed set invalidated immediately).

#### `S1.6` — Setup Complete & Security Summary
- **Layout:** `Step 4 of 4` · green check badge + compact summary table + optional browser checkbox + primary CTA.
- **Summary rows:** `Primary method` (nickname + type + added timestamp) · `Backup method` (nickname + type or amber `Not added — Add later`) · `Recovery codes` (`10 of 10 unused · Generated today`) · `Session notice` (`Wire approvals always ask for your security key, even on this browser.`).
- **Optional control (non-shared computers only):** Unchecked checkbox `Keep me signed in for 12 hours on this browser (still asks for MFA for wires and payee changes).` *(Disabled/hidden if org policy prohibits trusted sessions.)*
- **Actions:** Primary `Go to Harborview Treasury` · Secondary link `Manage MFA in Security Settings`.
- **Side effect:** Sends confirmation email: `"MFA was turned on for your Harborview account"` (includes device nicknames + timestamp + `This wasn't me` abort link).

### Flow 1 Edge Cases
| Scenario | Handling |
| --- | --- |
| Enrollment session hits 10-min TTL | Redirect to Login with `"Setup timed out for security. Sign in to pick up where you left off."` Keep already-verified Step 1 factor saved; invalidate any unconfirmed recovery codes. |
| Browser autofill clashes with TOTP field | Set `autocomplete="one-time-code"` and `name="totp"`, not `password`. |
| Corporate laptop blocks WebAuthn via policy | Inline diagnostic message + IT help snippet showing required domain/passkey allowlist. |

---

## Flow 2: Signing In When Primary Authenticator Phone Is Lost or Dead

### Flow Map

```text
[Password OK]
     │
     ▼
  S2.1 Primary MFA Challenge
     │ (Can't access your authenticator?)
     ▼
  S2.2 Choose Alternate Sign-In Method
     ├── [Backup passkey / security key] ──▶ S2.3a Verify Backup Factor ──┐
     ├── [Single-use recovery code] ───────▶ S2.3b Enter Recovery Code ───┼──▶ S2.4 Lost-Device Triage
     │                                                                    │      ├── "Lost / Stolen" ──▶ Revoke + Replace + Alert Admins
     │                                                                    │      └── "Dead / Temp." ───▶ Dashboard + Persistent Banner
     └── [I don't have any of these] ──────▶ S2.5 Locked Out Fork                 (Wire approvals restricted if no Tier 1 factor)
                                               ├── Viewer / AP Preparer ──▶ Send Request to Company Admin ──▶ S2.6 Admin Approval
                                               └── Finance Admin / Wire ──▶ [Handoff to Flow 3: Admin Recovery]
```

### Screen Specifications

#### `S2.1` — Primary MFA Challenge
- **Layout:** Centered card (440px), Harborview logo, masked identity pill (`j***@northstarlogistics.com`), active challenge block, tertiary escape link below primary CTA.
- **Components & Copy:**
  - H1 (TOTP): `Enter your 6-digit code` · Subtext: `Open your authenticator app ("iPhone 16 — Work").`
  - H1 (Passkey): `Confirm with your security key` · Subtext: `Tap your security key or use biometrics on "Work MacBook Touch ID".`
  - Primary CTA: `Verify` (or `Use security key`)
  - Secondary link (always visible, never buried in a tooltip): **`Use a different verification method`**
  - Footer links: `Sign out` · `Wrong account?`
- **Edge state:** 5 consecutive wrong codes trigger a 15-min cooldown and notify the user's email (*"Multiple failed MFA attempts"*). Never confirm whether the account is locked before password verification completes.

#### `S2.2` — Choose Alternate Sign-In Method
- **Layout:** Vertical list of enrolled fallback cards (generic labels only — never display serial numbers or full phone models) + bottom escape link.
- **Options:**
  1. **Backup security key / passkey** — badge: `Fastest` · subtext: `"Blue YubiKey 5C"` (shown only if enrolled).
  2. **Single-use recovery code** — subtext: `Enter one of the 10 codes you saved during setup.` (shown if ≥1 unused code remains — **do not show exact remaining count** until *after* sign-in to prevent probing).
  3. Bottom row (neutral divider): **`I don't have any of these`** -> subtext: `Request an account reset (requires admin or identity verification).` -> `S2.5`.
- **Actions:** `Continue` / `Back to primary method`.

#### `S2.3a` — Backup Factor Verification
- Reuses WebAuthn prompt (`S1.3a` style) or TOTP input (`S1.3b` style) labeled `"Verifying backup method: [Nickname]"`.
- Success -> `S2.4`. Failure -> retry + link back to `S2.2`.

#### `S2.3b` — Single-Use Recovery Code Entry
- **Layout:** Centered card (460px), amber info strip (`Recovery codes let you sign in and view accounts. Outgoing wires and security changes require a registered security key or authenticator app.`).
- **Components & Copy:**
  - H1: `Enter a recovery code`
  - Single input: `XXXX-XXXX` (auto-uppercases, accepts with or without hyphen/spaces, supports paste, `autocomplete="off"`).
  - Primary CTA: `Sign in with recovery code`
  - Secondary link: `Back to other methods`
- **Error states:**
  - Wrong format: `Recovery codes have 8 characters (for example, A7K2-9MPQ).`
  - Invalid / already used (generic — never distinguish between "never existed" and "already used"): `That recovery code isn't valid or has already been used. Try another code.`
  - Rate limit (5 failed attempts): `Too many invalid recovery codes. Try again in 30 minutes or request account recovery.` (emits high-priority alert to user + Finance Admins).

#### `S2.4` — Post-Fallback Lost-Device Triage *(mandatory interstitial)*
- **Purpose:** Prevent users from forgetting to revoke a lost/stolen phone or running out of recovery codes silently.
- **Layout:** Focused card (540px) shown **before** dashboard access.
- **Top status pill:**
  - If backup factor used: `Signed in using backup key "Blue YubiKey 5C"`
  - If recovery code used: `Signed in with recovery code #4 · 6 codes remaining` *(if ≤3 remaining, pill turns amber: `Only 2 codes left — generate new codes right after replacing your device`)*
- **Question:** `What happened to "[Primary device nickname]"?`
  - **Radio A — Lost or stolen** *(High priority)*
    - Expanding preview: `We will immediately sign out that device, revoke its authenticator access, notify your Finance Admins, and help you enroll a replacement.`
    - Primary CTA: `Revoke device & set up replacement` -> executes revocation immediately -> routes to `S1.2` (plus refreshes recovery codes if ≤3 left or stolen).
  - **Radio B — Dead battery, broken, or left at home**
    - Expanding preview: `You can keep working now. Outgoing wire approvals stay paused until you verify with a security key` *(for recovery-code logins only)*.
    - Primary CTA: `Continue to Harborview` -> enters dashboard with **persistent slim top banner**: `"Using fallback access because 'iPhone 16 — Work' was unavailable. Revoke if lost · Add a replacement"`.
- **Critical Wire Rule for Recovery-Code Sessions:**
  - Inside the dashboard, any attempt to **send/approve a wire, add/edit vendor bank details, manage users, or view/export recovery codes** stays locked with an inline CTA: `Enroll a replacement MFA device to unlock`.
  - **Finance Admin nuance:** If a Finance Admin used a *recovery code* and reports the device **lost or stolen**, **immediately trigger Flow 3 Protected Mode (`S3.6`)** before allowing any replacement factor to unlock wires!

#### `S2.5` — Locked Out (No Backup Factor or Recovery Codes Left)
- **Layout:** Centered card (520px), role-based branch (server determines role post-password without leaking admin list).
- **Variant A — Standard User (Viewer / AP Preparer):**
  - H1: `Request an MFA reset from your admin`
  - Body: `Because you don't have a backup factor or recovery code available, a company Finance Admin must verify your identity and reset MFA.`
  - Field (optional, 140 chars): `Note for your admin (e.g., "Phone dropped in water, traveling until Tue")` — note: `Do not include passwords or sensitive bank details.`
  - Primary CTA: `Send reset request` -> Confirmation card with **Reference ID `HV-RST-4829`**, instruction to contact their admin via an established phone/Slack/video channel to confirm identity, and `Sign out`.
- **Variant B — Finance Admin / Wire Controller:**
  - H1: `Admin account recovery required`
  - Body: `Your account controls outgoing wire approvals and security settings. To protect company funds, losing all MFA factors requires high-assurance recovery and a temporary wire hold.`
  - Primary CTA: `Start Finance Admin recovery` -> routes straight to **`S3.1`**.

#### `S2.6` — Companion Screen: Company Admin Reset Approval *(for Standard Users)*
- **Where it appears:** `Settings → Security → Pending MFA Resets` (requires admin step-up FIDO2 check).
- **Layout:** Alert banner + requester summary card (`Name`, `Role`, `Ref ID HV-RST-4829`, `Requested time`, `Login IP / Country vs usual location`, `User note`).
- **Anti-Social-Engineering Gate:**
  - Warning callout: `Never approve based on an email, Slack message, or incoming call alone. Call the employee using a number saved in your HR directory or verify face-to-face on video.`
  - Required checkbox: `I verified [Name]'s identity out-of-band on a known phone number or live video.`
- **Actions:** Primary `Reset MFA & force re-setup` (revokes old factors & sessions; forces `S1.1` on next password login; sends confirmation email to user + audit log) · Secondary `Deny & lock account` (freezes login if fraud suspected).

### Flow 2 Edge Cases
| Scenario | Handling |
| --- | --- |
| User finds "dead" phone after clicking **Lost/Stolen** | Revoked factor stays dead (never re-activated automatically). User re-enrolls cleanly via `S1.2`. |
| Last remaining recovery code (0 left) is used | `S2.4` removes "Continue to dashboard" bypass until user either registers a replacement factor or requests reset — prevents silent total lockout. |
| Corporate email is suspected compromised too | Option on `S2.4` to flag `I think my email was also compromised` -> notifies other admins + escalates to `S3.2` Compromise Protocol. |
| User gets stuck on "dead phone" while wire cutoff is in 30 min | If user has a **backup hardware key** (`S2.3a`), wire approvals continue uninterrupted (no recovery-code block). If only recovery code, UI shows `Route pending wire to another Finance Admin` (multi-admin org). |

---

## Flow 3: Finance Admin Recovery & Post-Recovery Protection *(Wire-Controlling Account)*

**Design Principle:** Assume an attacker *may* have both the admin's password and email inbox. Recovery therefore splits cleanly into **Multi-Admin Quorum (Path A)** vs **Solo Finance Admin (Path B)**, places an **immediate protective hold** on outbound wires, enforces a **cooling-off Protected Mode** *after* sign-in, and puts a **lock-only panic button** in every notification.

### Flow Map

```text
[S2.5 Admin Lockout] OR ["Can't sign in? Admin Recovery" link]
     │
     ▼
  S3.1 Recovery Entry & Expectations (Timeframe + Wire Hold Notice)
     │
     ▼
  S3.2 Incident & Compromise Triage
     ├── "Lost / Broken (no known compromise)" ──▶ Account-scoped wire hold
     └── "Stolen / SIM swap / Suspicious alert" ──▶ COMPROMISE PROTOCOL (Global session kill + org alert + mandatory pw reset)
     │
     ▼
  S3.3 Instant Containment Confirmation & Status Tracker  [Case ID: HV-ADM-9014]
     │       (In-flight approved quorum wires vs paused admin drafts clearly separated)
     ├─────────────────────────────────┐
     ▼                                 ▼
  Path A: Multi-Admin Org          Path B: Solo Finance Admin (No Co-Admin)
  S3.4a Quorum Co-Admin Check      S3.4b Layered KYB / Officer Verification
    • 2 co-admins (or 1 + Owner      • Authorized Signer (from KYB/bank res.) notified
      / Harborview T&S video if      • Live recorded video ID + liveness check
      wire limit >$50K)              • Bank-level ownership proof (recent wire amt/date
    • Pre-saved callback only          or signed Corporate Resolution)
    • Short hold (e.g., 2h–24h)      • Mandatory 24 business-hour time-lock
     │                                 │
     └────────────────┬────────────────┘
                      ▼  (Any alert recipient clicks "This wasn't me" ──▶ S3.8 Lock-Only Abort!)
  S3.5 Recovery Approved: Purge & Re-Enroll (15-min one-time token)
    1. Force password reset (required if compromise; recommended if lost)
    2. Show purged sessions, old keys, API tokens
    3. Enroll NEW Primary Passkey/Key + Backup Factor (mandatory, no skip)
    4. Generate 10 new recovery codes + verify 1 code
                      │
                      ▼
  S3.6 Protected Mode Dashboard (24h–72h Cooling-Off Period)
    • Read balances / export reports / save drafts = ALLOWED
    • Outgoing wires / payee edits / admin/policy / API keys / alert changes = PAUSED
    • Multi-admin: "Route draft to co-admin" shortcut
                      │
                      ▼
  S3.7 Review Recent Activity & Lift Hold (or Expedited 2-Admin Lift)
    • Re-auth with NEW security key
    • Diff audit: new payees, queued wires, users, API tokens, notification emails
    • Confirm no unauthorized changes ──▶ Restore access (+ 7–14d wire guardrails)
```

### Screen Specifications

#### `S3.1` — Finance Admin Recovery Entry
- **Layout:** Wide focused card (580px), muted shield icon, neutral-calm tone (high trust, zero alarmism), transparent timeline strip before asking for input.
- **Components & Copy:**
  - H1: `Recover your Finance Admin account`
  - Body: `Because this account can approve outgoing wire transfers, recovery adds extra verification and a temporary wire hold to protect your company's funds.`
  - Three-step horizontal preview: `1. Pause wire approvals` · `2. Verify identity (typically 4–24 business hrs; faster with co-admins)` · `3. Re-enroll 2 security keys + Protected Mode`.
  - Checkbox/link: `I have reason to believe my account or phone was compromised` (pre-selects high-severity path in `S3.2`).
  - Primary CTA: `Begin recovery` · Secondary: `Back to sign in`.

#### `S3.2` — Incident Context & Compromise Triage
- **Layout:** Stacked radio cards + pre-verified contact selector (never a free-text phone input!).
- **Options:**
  1. **Phone or key lost, damaged, or unavailable** *(No sign of unauthorized access)* — explains: `Your pending approvals will be paused. Already-approved quorum wires scheduled by other admins continue as planned.`
  2. **Device stolen, SIM swap suspected, or unexpected alert** *(Compromise Protocol)* — amber/red border. Explains: `Immediately signs out all active sessions on your account, pauses outgoing payouts awaiting your approval, alerts other Finance Admins and your Authorized Signer, and requires a new password.`
- **Callback selector (if authenticated/known session only; masked display):**
  - `How can our verification team reach you?` -> radio list of **pre-verified numbers on file** (e.g., `(•••) •••-4821 — Added Oct 2025`), plus `I no longer have access to these numbers` *(routes to Path B Corporate Officer / live video verification)*.
- **Actions:** Primary `Submit recovery request` · Secondary `Back`.

#### `S3.3` — Containment Confirmation & Read-Only Status Tracker
- **Layout:** Persistent status header (`Case ID: HV-ADM-9014` · Status badge: `Wire Hold Active` · `Cancel recovery` link), two-panel layout: **Left** vertical step tracker; **Right** `"What's protected right now"` matrix.
- **Matrix copy (plain, reduces Friday-payroll panic):**
  - **Paused immediately:** `Outgoing wires created or awaiting approval by this account` · `New/edited vendor bank accounts` · `User, role, and API key changes` · `All previously registered MFA devices & trusted browsers` *(revoked if compromise selected)*.
  - **Still running:** `Incoming ACH, wires, and deposits` · `Read-only access for other active team members` · `Multi-admin wires already fully approved by other signers` *(shown as count only; zero dollar amounts or payee names on unauthenticated screen!)*.
- **Privacy rule (anti-reconnaissance):** If requester has *not* completed password + email step, say `"Other Finance Admins and registered recovery contacts have been notified."` — **never** print co-admin names, email addresses, or org wire thresholds.

#### `S3.4a` — Path A: Multi-Admin Quorum Verification
- **Requester View (inside `S3.3` tracker):**
  - Shows progress bar without leaking approver identities (`Co-admin verification: 0 of 2 complete` — or `0 of 1` + `Harborview Trust & Safety live check` when org only has 2 admins total and wire limit > `$50,000`).
  - Waiting window notice: `Once verified, a 2-hour notification delay runs before recovery completes (gives you time to cancel if you didn't request this).`
- **Approver View (companion wireframe for co-admins / Authorized Signer):**
  - Entry: High-priority in-app banner + `Settings → Security → Admin Recovery Queue` (requires co-admin FIDO2 step-up).
  - Card shows: Requester name & role, Case ID, compromise flag, **Risk Signals panel** (`Last normal login: Dallas, TX · Request IP: Frankfurt, DE · 4 failed TOTP tries in 10 min`), and **3-step verification checklist** (all required before Approve unlocks):
    1. `[ ] I called [Name] back on their pre-existing HR/treasury number (not a number sent in a message) or verified them on live video.`
    2. `[ ] I confirmed they personally initiated Case HV-ADM-9014 and asked about device status.`
    3. `[ ] I reviewed queued drafts and saw no suspicious payees awaiting approval.`
  - Actions: Primary `Approve recovery (with 24h Protected Mode)` · Secondary/destructive `Deny — this may be fraud` (triggers `S3.8` lockdown + alerts Harborview Trust & Safety).
  - **Self-approval impossible:** Requester is excluded from quorum count even if they have a second admin alias with the same email domain/device.

#### `S3.4b` — Path B: Solo Finance Admin Verification *(No Co-Admin on File)*
- **Layout:** Sequential 4-stage vertical checklist inside status tracker with explicit timestamps and remaining business hours.
  1. **Authorized Signer notification** — Alerts the KYB-recorded CEO/Owner/Officer on file (`Waiting period active`).
  2. **Live video KYC & government ID check** — Launches verified third-party ID + live video check matched against the onboarding identity record (no static uploaded selfies accepted alone).
  3. **Treasury ownership proof** — Prompt to confirm **one** non-public item from the linked corporate bank statement (e.g., recent ACH/wire settlement date & exact cents amount, *or* e-signed Corporate Resolution letter on letterhead if signer changed — never just public EIN or company address).
  4. **Mandatory 24-business-hour time-lock** — Live countdown (`Unlocks Dec 28, 2026 at 2:00 PM ET`). Copy: `This waiting window cannot be skipped for solo-admin accounts. Every alert includes a one-click link to cancel if this request wasn't you.`
- **Escalation copy (if no KYB Authorized Signer reachable):** Dedicated phone instruction to Harborview Treasury Desk (requires verified callback to the business bank-of-record contact) — *no self-service bypass*.

#### `S3.5` — Recovery Approved: Purge & Mandatory Re-Enrollment
- **Trigger:** Verification + time-lock pass -> single-use recovery token (15-min TTL) opens focused wizard (`Step 1 of 4` -> `4 of 4`, zero escape to dashboard).
- **Mandatory steps (sequential, no skip links anywhere):**
  1. **Reset password** *(Mandatory if Compromise Protocol or if >90 days old; strongly recommended otherwise — invalidates password reuse).*
  2. **Purge confirmation screen** — Table listing every item **permanently revoked**: old passkeys/TOTP devices, active desktop/mobile sessions, personal API keys/webhooks, trusted browsers. Button: `Acknowledge & continue`.
  3. **Enroll TWO new factors** — Primary **must** be Passkey or Hardware Security Key (reuses `S1.3a`). Backup **must** be a distinct second device/key (reuses `S1.4`, **no skip**). *Note: Solo admins see a dismissible prompt recommending adding a backup Authorized Signer/Co-Admin during setup.*
  4. **Generate & verify 10 new recovery codes** — All previous codes voided; re-enter 1 random code to proceed (reuses `S1.5`).
- **Final CTA:** `Enter Harborview in Protected Mode`

#### `S3.6` — Post-Recovery "Protected Mode" Dashboard Shell *(24h–72h Cooling-Off)*
- **Purpose:** Balance business continuity with theft prevention — never show a broken app or silently hide buttons.
- **Persistent Top Banner (full-width, sticky below top nav, amber-slate — cannot be dismissed):**
  - Icon: Shield + Clock · Text: **`Protected mode active until Dec 29, 2026, 2:00 PM ET (47h 12m remaining).`** `Outgoing wires, new vendor bank details, and security changes are paused after recent admin recovery.`
  - Right-side links: `Review recent activity (Required)` · `Request expedited lift` *(multi-admin orgs only)* · `Lock account`.
- **Dashboard Capability Matrix (explicit inline lock state, never hidden buttons!):**

| Area / Action | State in Protected Mode | Wireframe Treatment |
| --- | --- | --- |
| Balances, statements, cash forecasts, exports | **Allowed** | Normal interactive UI |
| Create / edit **draft** vendor payouts | **Allowed (Draft only)** | Primary button changes to `Save as draft` · Tooltip: `Wires can be sent after Protected Mode ends` (Multi-admin orgs add button: **`Send to co-admin for approval`**) |
| Initiate or approve outgoing wires | **Paused** | Button disabled with lock icon + inline note: `Paused until Dec 29, 2:00 PM ET` |
| Add or modify vendor bank details (ACH/wire) | **Paused** | Read-only fields + banner `Bank detail edits are paused during Protected Mode` |
| Invite/edit users, promote admins, lower approval limits | **Paused** | Lock badge in nav row + disabled `Save changes` |
| Create API keys, webhooks, or upload bulk payout CSV | **Paused** | Disabled card with explanation |
| Change MFA policy, email address, or alert phone numbers | **Paused** | Prevents attackers from silencing alerts mid-cooldown |

- **Prominent Home Card — `Activity Check` (must be completed before hold lifts):**
  - Shows count of changes since **last clean MFA login**: `• 0 new users` · `• 1 edited vendor bank account — Action needed` · `• 2 pending wire drafts` · `• 0 API keys created`.
  - Primary CTA: `Inspect changes now` -> `S3.7`.

#### `S3.7` — Post-Recovery Audit & Lift-Hold Screen
- **Two entry paths:**
  1. **Cooldown expired:** Banner updates to neutral slate: `Protected Mode cooling-off is complete. Confirm your recent account activity to restore wire access.`
  2. **Expedited lift (Multi-admin only):** Opens co-admin request requiring **2 co-admins** (or 1 co-admin + Authorized Signer) + live video check. *Not available if Compromise Protocol was triggered unless Trust & Safety signs off.*
- **Checklist Flow:**
  - Step 1: Fresh **FIDO2/passkey re-authentication** (proves the new key is physically present).
  - Step 2: **Diff Review Table** (`Since [Last Clean Login]`) — flags every item with `Looks expected` / `Flag & lock` radio buttons:
    - Users & roles changed
    - Vendor bank details added/edited
    - Queued/draft outgoing wires
    - API tokens & webhook endpoints
    - Alert email / phone numbers
  - Step 3: Explicit confirmation: `I verified all items above and want to restore outgoing wire permissions.`
  - Primary CTA: `Restore full Finance Admin access` *(If any item is flagged -> disables Restore and opens `S3.8` Fraud Escalation!)*
- **Extended Guardrails (Days 3–14 post-recovery — displayed as subtle footer summary):**
  - First `3` outgoing wires (or any wire above `$25,000`, configurable) require **dual approval** (or a 2-hour release buffer + out-of-band Authorized Signer confirmation email for solo admins).
  - **No solo deletion** of the audit log entry or shortening of this guardrail window.

#### `S3.8` — "This Wasn't Me" Abort / Hijack Response Screen *(Lock-Only)*
- **Trigger:** Clicked from any recovery alert email, co-admin `Deny` button, or `Flag & lock` in `S3.7`.
- **Security Guarantee:** Token is **abort-only** — clicking it *never* signs in, reveals balances, shows vendor names, or modifies recovery settings beyond freezing. (Safe even if forwarded or clicked from a shared inbox.)
- **Layout:** Clean high-contrast alert card (amber/red header accent, calm copy — no panic language).
  - H1: `Account recovery canceled — account locked`
  - Summary pills: `Recovery Case HV-ADM-9014 canceled` · `Outgoing wires & drafts frozen` · `All active sessions ended` · `Incident logged: [Timestamp TZ] · Ref #FRD-7712`
  - Action panel: `What to do next`
    1. `Call Harborview 24/7 Treasury Fraud Desk at [toll-free number]` *(plus microcopy: `Or dial the number on the back of your Harborview onboarding packet / bookmarked site.`)*
    2. `Change your corporate email password immediately and ask IT to check email forwarding rules.`
    3. `Check your linked bank account for any unexpected external changes.`
  - Action: `Download incident summary (PDF)` *(contains Ref #, timestamps, and actions taken — zero sensitive balances/account numbers)*.

---

## Cross-Flow Security & Design Handoff

### 1. Notification Matrix *(Never include balances, wire amounts, account numbers, or password-reset magic links)*
| Trigger | Recipients | Channel | Required Elements |
| --- | --- | --- | --- |
| MFA enabled / factor added or removed | User (+ Org Admins if Finance Admin) | Email | Device nickname, timestamp+TZ, IP city/country, **`This wasn't me` abort link** |
| Recovery code used | User + Org Admins (Finance Admin role) | Email + In-app audit | Code index used (e.g., `#4`), remaining count, **`Revoke lost device` CTA** |
| 5+ failed MFA / recovery attempts | User (+ Security Admins if Admin role) | Email + Audit log | Lockout duration, timestamp+TZ, IP region |
| Admin recovery initiated (`S3.2`) | User + All Co-Admins + KYB Authorized Signer | Email + In-app banner + Pre-verified SMS/voice alert *(alert-only, never OTP!)* | Case ID, compromise flag, **`Cancel recovery — this wasn't me`** |
| Recovery approved & Protected Mode started | User + All Co-Admins + Authorized Signer | Email + In-app | End time+TZ, summary of paused actions, abort link |
| Recovery canceled (`S3.8`) | All Org Admins + Authorized Signer + Harborview Trust & Safety | Email + Urgent alert | Ref ID, timestamp, fraud desk callback instructions |

### 2. Recommended Defaults *(confirm thresholds with Security/Compliance)*
- **Enrollment / MFA challenge TTL:** 10 minutes
- **Approved admin recovery token TTL:** 15 minutes (single use)
- **Failed TOTP / recovery-code lockout:** 5 tries -> 5 min (TOTP) / 30 min (recovery code); escalate alert to admins on 2nd lockout
- **Multi-admin recovery hold (Path A):** 2-hour pre-completion notice + 24-hour Protected Mode
- **Solo-admin recovery hold (Path B):** 24 business-hour time-lock + 72-hour Protected Mode
- **Post-recovery extended guardrail:** 14 days dual-approval / 2-hour wire release delay on wires `> $25,000` (configurable per company policy)

### 3. Accessibility & UX Polish Notes (for Figma annotations)
- **Status indicators:** Never rely on color alone — pair every amber/red/green banner or lock chip with an icon and explicit text label (`Paused`, `Required`, `Allowed`).
- **Inputs:** Use `autocomplete="one-time-code"` + `inputmode="numeric"` on TOTP, generous paste handling (auto-strip spaces/dashes) on recovery codes, and `font-variant-numeric: tabular-nums` for countdowns, codes, and timestamps.
- **QR & manual key:** Provide both high-contrast QR (min `200×200px`, intact white border) and copyable text secret reachable by keyboard; announce `"Copied"` and validation errors via `aria-live="polite"` / `role="alert"`.
- **Print stylesheet:** `S1.5` recovery-code print view strips sidebars/nav, adds date + masked account email + storage warning.

### 4. Audit Log Events to Emit (SOC 2 / Treasury Compliance)
`mfa.enrollment.started`, `mfa.factor.registered`, `mfa.factor.revoked`, `mfa.recovery_codes.generated`, `mfa.recovery_codes.verified`, `mfa.recovery_code.consumed`, `mfa.challenge.failed`, `mfa.lockout.triggered`, `mfa.reset.requested`, `mfa.reset.approved` (with OOB attestation flag + approver ID), `admin_recovery.initiated` (with compromise flag), `admin_recovery.quorum_vote`, `admin_recovery.kyc_completed`, `admin_recovery.sessions_purged`, `admin_recovery.protected_mode_entered`, `admin_recovery.protected_mode_lifted`, `admin_recovery.aborted_fraud`.

---

If helpful, I can next turn any one of these flows into low-fidelity **ASCII wireframe frames** (exact element placement + desktop/mobile breakpoints) or generate an interactive HTML/Figma-ready prototype brief.
