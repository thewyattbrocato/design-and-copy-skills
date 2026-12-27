Below is a wireframe-ready UX flow for **Harborview Treasury** (high-assurance B2B cash management and wire transfers). All numeric windows are labeled **starting-point UX defaults**; bracketed tokens (`[support phone]`, `[compliance SLA]`, `[approval threshold]`, `[company name]`) mark unverified organizational facts or policy commitments.

```text
FLOW 1: First-Time Mandatory MFA        FLOW 2: Lost/Dead Phone Sign-In
[1A Intro] → [1B Choose Factor]         [2A Sign-In] → [2B Primary Challenge]
  → [1C Enroll & Verify]                                  ├─ "Try another way" → [2C Picker]
  → [1D Backup Codes / 2nd Factor] ← required             │     ├─ Spare key/passkey → [2D-1]
  → [1E Complete + Admin-Count Check]                     │     ├─ Backup code       → [2D-2]
                                                          │     └─ None available    → FLOW 3
                                                          └─ After fallback → [2E Triage Lost vs Dead]

FLOW 3: Finance Admin Recovery & Post-Recovery Protection (Wire Transfers)
[3A Request] → [3B Check Email (uniform)] → [3C Inbox-Verified Path]
  ├─ ≥2 admins: [3C-Admin Peer Approval]  ──┐
  └─ Sole admin: [3C-Ops Break-Glass]     ──┼→ [3D Status + Freeze Alerts]
                                            └→ [3E Atomic Reset + Forced Re-Enrollment (1B–1D)]
                                            └→ [3F Treasury Dashboard + 48-hr Wire Hold]
```

---

### Flow 1: First-Time Mandatory MFA Setup

Triggered at sign-in (or during mandatory rollout) before a user can access treasury balances, vendor records, or wire approvals. Deep-link destination (e.g., `/payouts/pending`) is preserved and restored on completion.

*No navigation bar or bypass into treasury screens until Step 1D completes. Sign-out link stays available in the header.*

#### Screen 1A — Mandatory Setup Intro
- **Header:** `Harborview Treasury` · Right action: `Sign out`
- **Progress:** Step 1 of 4
- **Title:** `Set up two-step verification`
- **Body:** `To protect [company name]'s accounts and outgoing payments, everyone on Harborview Treasury must use a second sign-in step before opening the dashboard.`
- **Checklist preview (plain icons, 3 lines):**
  1. `Choose a primary verification method` (takes about 2 minutes)
  2. `Save a backup method so you never get locked out`
  3. `Return right to [Destination page]`
- **Primary button:** `Get started` → **1B**
- **Footer link:** `Need help from your IT or Finance Admin?` (displays org admin names only **after** sign-in; pre-auth uses `[support channel]`).

#### Screen 1B — Choose Your Primary Factor
- **Progress:** Step 2 of 4
- **Title:** `Choose how you verify it's you`
- **Radio cards (phishing-resistant first; SMS omitted as a primary login factor for treasury risk):**
  1. **`Passkey or security key`** *(Badge: `Recommended — strongest for wire transfers`)*
     - Plain explanation: `Use your device unlock (Face ID, Touch ID, Windows Hello, or fingerprint) or plug in a hardware security key like a YubiKey. It can't be tricked by fake sign-in pages.`
  2. **`Authenticator app`**
     - Plain explanation: `Use an app like 1Password, Microsoft Authenticator, or Google Authenticator to generate a 6-digit code.`
- **Role callout (shown only for Finance Admins):** `Because your account can release outgoing wires, we recommend a passkey or hardware security key as your primary method.`
- **Note under list:** `SMS text codes aren't offered for sign-in because phone numbers can be hijacked.`
- **Actions:** Primary `Continue` → **1C** · Secondary `Back` → **1A**

#### Screen 1C — Enroll & Verify Primary Factor
Render **1C-Passkey** or **1C-TOTP** based on choice.

**Variant 1C-Passkey**
- **Title:** `Add a passkey or security key`
- **Handshake copy (shown before triggering OS dialog):** `When you select Continue, your browser or device will ask for your fingerprint, face scan, device PIN, or a tap on your security key.`
- **Input:** `Name this device` *(required; pre-filled suggestion e.g. `Work MacBook Touch ID` — editable so a lost device can be distinguished from a spare later)*
- **Actions:** Primary `Set up passkey` (user-initiated; **never** auto-fires WebAuthn on load) · Secondary `Use an authenticator app instead` → **1C-TOTP**
- **Cancel / unsupported state:** Calm inline note — `Setup wasn't finished. Try again, or switch to an authenticator app.` (No red error alarm.)
- **Success:** Plain confirmation banner (`Passkey "Work MacBook Touch ID" added.`) → **1D**

**Variant 1C-TOTP**
- **Title:** `Connect your authenticator app`
- **3-step layout:**
  1. `Open your authenticator app and scan this QR code.` + QR image (accessible `alt="QR code for Harborview Treasury authenticator setup"`) + toggle link **`Can't scan? Enter a setup key`** (reveals selectable monospace secret + `Copy key` button with `aria-live="polite"` confirmation `"Copied"`).
  2. `Name this device` *(required, e.g., `Elena's Work iPhone`)*
  3. `Enter the 6-digit code from your app`
     - **Single text input:** `inputmode="numeric"`, `autocomplete="one-time-code"`, accepts pasted strings (strips spaces/hyphens), **no paste blocking**, **no auto-submit** on digit 6 so typos remain editable.
- **Actions:** Primary `Verify and continue` → **1D** · Secondary `Use a passkey instead` → **1C-Passkey**
- **Error state:** `That 6-digit code didn't match. Make sure your phone's clock is set to automatic and enter the current code.` (Input stays focused and editable.)

#### Screen 1D — Save & Confirm Recovery Method *(Mandatory Activation Gate)*
MFA **cannot** be finalized until the user completes **Option A** (save & confirm backup codes) or **Option B** (register a second independent factor). Finance Admins see Option B highlighted directly alongside Option A.

- **Progress:** Step 4 of 4
- **Title:** `Save a backup way to sign in`
- **Lead:** `If your primary phone or laptop is lost, broken, or dead, you'll need a backup to get into Harborview Treasury without waiting for a manual reset.`
- **Block A — Single-use backup codes (starting point: 10 codes):**
  - Clean 2-column monospace grid of 10 single-use codes (e.g., `K4M9-R2XP`, etc.)
  - Utility bar: **`Copy all`** (`aria-live="polite"` `"10 codes copied"`) · **`Download .txt`** · **`Print`**
  - Plain storage note: `Save these in your company password manager or a locked drawer — not as a photo on the same phone as your authenticator. Each code works once, and we won't show them again after you leave this screen.`
  - **Confirmation control (required if no 2nd factor added):** Checkbox `"I saved these backup codes in a safe place"` **plus** light spot-check (starting point: `"Enter any 1 code from your list to confirm"` OR confirm checkbox for lower-risk viewers; recommended spot-check for Finance Admins so users can't blindly check through).
- **Block B — Add a second factor (recommended for Finance Admins):**
  - Button: `+ Add a spare security key or backup passkey` → mini modal reusing **1C-Passkey** / **1C-TOTP** with a distinct label (e.g., `YubiKey 5C — Safe`).
  - Once added, status pill shows `Spare factor verified` — backup codes remain strongly recommended (`Save backup codes too`) or downloadable right here.
- **Primary button:** `Finish setup` *(disabled until either Block A is confirmed or Block B is verified)* → **1E**

#### Screen 1E — Setup Complete + Sole-Admin Check
- **Title:** `Two-step verification is on`
- **Summary card (masked metadata only — never redisplays codes):**
  - `Primary:` `[Device label]` *(Added today)*
  - `Backup:` `10 unused backup codes` *(and/or spare factor label)*
- **Conditional callout (shown only if user is a Finance Admin AND `admin_count === 1`):**
  - Tone: Info/warning amber (calm, **non-blocking**)
  - Title: `Add a second Finance Admin to prevent lockouts`
  - Body: `You're the only Finance Admin for [company name]. If you lose all of your verification methods, recovery requires manual identity verification with Harborview Security Operations ([compliance SLA]).`
  - Inline buttons: `Invite a second admin` (opens role invite in-app) · `Remind me later`
- **Primary button:** `Continue to [Destination page]`

| Flow 1 Edge Case | Required UX Behavior |
|---|---|
| Closes browser before **1D** | MFA stays **pending/unactivated**; next sign-in resumes cleanly at **1C/1D** without locking out the user. |
| Enterprise SSO user | Enforce MFA/SSO strictly at the `[company name]` workspace boundary so multi-org users aren't locked out of unrelated workspaces. |
| User tries to paste password/code | Never attach `onPaste` blockers; allow full paste and password-manager autofill on every input. |

---

### Flow 2: Signing In When Primary Authenticator Phone Is Lost or Dead

#### Screen 2A — Standard Sign-In
*Fits cleanly above the fold on desktop (no promotional side clutter or vertical clipping).*
- **Title:** `Sign in to Harborview Treasury`
- **Form (always openly visible on load):**
  - `Work email` — `type="email"`, `autocomplete="username webauthn"` (Conditional UI surfaces saved passkeys inside browser autofill; **never** auto-fires WebAuthn modal on load)
  - `Password` — `type="password"`, `autocomplete="current-password"`, `Show/Hide` toggle (`aria-pressed`), full paste support
  - **Primary button:** `Sign in` → **2B**
  - **Divider:** `or`
  - **Calm secondary button:** `Sign in with a passkey` *(user-initiated; silent fallback to form on cancel or unsupported device — zero error banner)*
- **Links below button:** `Forgot password?` · `Can't access your two-step verification?` → **3A**
- **Failure state (anti-enumeration):** Uniform banner **`Email or password didn't match.`** Keeps typed email populated; never reveals whether the email exists. Server-side rate limiting; **no** image/puzzle CAPTCHA.

#### Screen 2B — Primary MFA Challenge
- **Title:** `Verify it's you`
- **Factor context (only shown post-password):** `Enter the 6-digit code from Authenticator app — "Elena's Work iPhone".`
  *(If primary is a passkey/key: `Verify with "Work MacBook Touch ID" to continue.` + calm `Continue with passkey` trigger.)*
- **Input:** Single text input, `inputmode="numeric"`, `autocomplete="one-time-code"`, paste-friendly, no auto-submit.
- **Primary button:** `Verify`
- **Visible fallback controls (always above the fold):**
  - **`Try another way`** → **2C**
  - Secondary inline text link: `Phone lost or dead? Use a backup code` → **2D-2** (reduces clicks in the exact common failure case)
- **Error state:** `That code didn't match. Try the current code in your app, or choose another way below.` (Never clears into a dead end.)

#### Screen 2C — Choose Another Verification Method (`"Try another way"`)
- **Title:** `Choose another way to verify`
- **Subhead:** `Select a backup method saved to your account.`
- **Option list (shows only enrolled methods; do NOT leak exact remaining backup-code count pre-authentication):**
  1. **`Use a passkey or security key`** — lists enrolled spare label(s), e.g., `YubiKey 5C — Safe` → **2D-1**
  2. **`Use a backup code`** — `Enter one of your single-use recovery codes` → **2D-2**
  3. **`Use another authenticator app`** *(if enrolled, by label)* → **2B** scoped to that device
  4. **Divider + bottom row:** **`I don't have any of these`** — `Start account recovery` → **3A (Flow 3)**
- **Back link:** `Back to Authenticator app — "Elena's Work iPhone"` → **2B**

#### Screen 2D — Fallback Verification Screens
- **2D-1 (Spare Passkey / Security Key):**
  - Plain handshake copy + `Verify with YubiKey 5C — Safe` button.
  - Cancel/timeout falls back silently to **2C** with no red alarm.
- **2D-2 (Single-Use Backup Code):**
  - **Title:** `Enter a backup code`
  - **Subhead:** `Enter one unused 8-character code from the list you saved during setup.`
  - **Input:** Single text input, `autocomplete="off"`, `autocapitalize="characters"`, accepts pasted codes with spaces/hyphens stripped, editable before submit.
  - **Primary button:** `Verify backup code`
  - **Secondary link:** `Try another way` → **2C**
  - **Invalid / used error (non-leaky):** `That code didn't match an unused backup code. Check for typos and try a different code.` (Never distinguishes "already used" from "never existed.")
  - **Rate-limit state (starting point: 5 failed attempts → 15-minute cooldown):** `Too many unsuccessful attempts. Wait 15 minutes before trying again, or start account recovery.` + `Start account recovery` link → **3A**.

#### Screen 2E — Post-Sign-In Recovery Triage *(Authenticated)*
Shown immediately after a successful **backup-method** login before dropping the user silently into the dashboard.

- **Title:** `Welcome back — is your primary phone missing?`
- **Status strip (safe to reveal now that user is authenticated):**
  - `Signed in with: Backup code` · **`9 of 10 backup codes remaining`** *(if ≤3 remaining, amber badge: `Running low — generate a new set soon`)*
- **Two clear choices:**
  1. **Primary card — `My phone is lost or stolen`**
     - Copy: `We'll remove "Elena's Work iPhone", sign out any active sessions on it, and help you set up a replacement.`
     - Button: `Remove lost phone & replace` → triggers **step-up check** (spare factor or password + current high-assurance context), revokes lost authenticator & sessions tied to it, sends out-of-band security alert email, and opens **1B–1C** replacement enrollment + optional backup-code regeneration.
  2. **Secondary card — `My phone's battery died or it's out of reach`**
     - Copy: `Keep "Elena's Work iPhone" active and continue to Harborview Treasury.`
     - Button: `Continue to dashboard`
- **Finance Admin wire-transfer guard (if signed in via backup code *only*, with no phishing-resistant factor enrolled/used):**
  - Info banner on **2E**: `To protect outgoing wires, releasing a wire above [approval threshold] will ask for a replacement passkey/authenticator or a second Finance Admin's approval until your primary device is restored.`

| Flow 2 Edge Case | Required UX Behavior |
|---|---|
| Last backup code used (`0 remaining`) | **2E** switches copy to urgent-calm banner: `That was your last backup code. Set up a new primary device and generate 10 fresh codes now.` Primary CTA routes straight to **1C/1D**. |
| User remembers phone was stolen *after* picking "dead" | Direct banner in Security Settings → `Two-step verification` lets them revoke that labeled device anytime with step-up re-auth. |

---

### Flow 3: Recovery & Post-Recovery Protection (Finance Admin Controlling Outgoing Wires)

*Security invariant: For a wire-controlling Finance Admin, an **email-only link never bypasses MFA**, **no static security questions** are ever used, and **no account-existence detail** is revealed before inbox verification.*

#### Screen 3A — Start Account Recovery
- **Entry:** `"I don't have any of these"` (**2C**) or `"Can't access your two-step verification?"` (**2A**).
- **Title:** `Recover your Harborview Treasury access`
- **Body:** `Enter your work email and we'll send the recovery steps for your account.`
- **Input:** `Work email` (pre-filled if arriving from **2A/2C**; editable).
- **Primary button:** `Send recovery instructions` → **3B**
- **Footer:** `Need help right now? Call [support phone].` (No CAPTCHA puzzle.)

#### Screen 3B — Check Your Email *(Uniform Anti-Enumeration Screen)*
Identical wording, layout, and response timing whether the email exists, is a standard user, or is a wire-controlling Finance Admin. **Does not reveal org name, role, or peer-admin count.**

- **Title:** `Check your email`
- **Body:** `If [typed@email.com] is registered with Harborview Treasury, we sent recovery instructions and next steps.`
- **Inline utility links:**
  - Echoed address with **`Fix a typo or use another email`** → **3A**
  - Checklist:
    - `Check your spam or junk folder, or any alternate work alias you may have used.`
    - `Emails usually arrive within 1 to 5 minutes.` *(starting-point default)*
- **Resend control:** `Resend email` — disabled with visible countdown (`Resend available in 60s`, starting-point default).
- **Human support escape:** `Still stuck or have an urgent wire deadline? Call [support phone] ([compliance SLA]).`

#### Screen 3C — Inbox-Verified Recovery Path
Reached only after clicking the single-use, time-limited email link (**starting point: 30-minute expiry**). **Does NOT create a signed-in treasury session.** Server routes internally based on org admin count.

**Path A — Peer Finance Admin Exists (`admin_count ≥ 2`, preferred)**
- **Title:** `Ask a Finance Admin to verify your MFA reset`
- **Body:** `For wire-transfer security, an email link alone cannot turn off two-step verification. Request approval from another Finance Admin at [company name].`
- **What happens next (3 short bullets):**
  1. `A peer Finance Admin verifies this request with you by phone or in person.`
  2. `Once approved, all active sessions sign out and your old device is removed.`
  3. `You'll set up a new verification method — and outgoing wire releases are paused on your account for 48 hours.` *(starting-point default)*
- **Optional short note to admins:** `Where can they reach you?` (Plain text note; warning: *admins will call your previously verified number on file, not a new number typed here.*)
- **Primary button:** `Send reset request to Finance Admins` → **3D**

**Screen 3C-Admin *(Peer Finance Admin's Approval Screen — separate authenticated view)***
- Triggered via alert email/in-app task. Requires **fresh step-up re-authentication** before either decision button executes.
- **Title:** `MFA reset request — Action required`
- **Request card:**
  - Requester: `Elena Ruiz` · Role badge: **`Finance Admin — Wire Transfers`**
  - Requested: `[Timestamp]` · Approx. location / IP: `[City, State · IP]`
  - Effect summary: `Approving signs Elena out of all devices, removes "Elena's Work iPhone", invalidates her backup codes, and starts a 48-hour outgoing-wire hold on her account.`
- **Mandatory out-of-band attestation checkbox:**
  - `☐ I confirmed with Elena Ruiz outside Harborview Treasury (phone call to her known number or in person) that she requested this reset.`
- **Actions:** Primary `Verify & approve reset` *(triggers step-up passkey/MFA dialog)* · Destructive secondary `Reject & freeze account` *(locks requester account + notifies Security Ops)*

**Path B — Sole Finance Admin (`admin_count === 1`, Break-Glass)**
- **Title:** `Identity verification required with Harborview Security`
- **Body:** `You're the only Finance Admin for [company name], so two-step verification can't be reset by email alone. Complete break-glass verification to regain access.`
- **Case card:** `Case ID: HV-REC-84920` · `Estimated review: [compliance SLA]`
- **Required verification steps (numbered list):**
  1. `Photo ID + live video verification with Harborview Security Operations`
  2. `Corporate officer attestation (if applicable per [compliance SLA])`
  3. `Callback to the previously verified corporate phone number on file` *(new numbers submitted during recovery cannot be used for callback)*
  4. `4-hour safety waiting window` *(starting-point default)* `after verification before reset completes, so your team can cancel an unauthorized request.`
- **Actions:** Primary `Start identity verification` *(hands off to verified IDV flow)* · Secondary `Call [support phone]`

#### Screen 3D — Recovery Status & Out-of-Band Freeze Alerts
- **Live status timeline:** `1. Email verified (done)` → `2. Peer / Ops verification (pending)` → `3. Safety wait & reset` → `4. Fresh MFA setup`.
- **Simultaneous out-of-band alerts sent automatically:**
  - To the requester's **account email** + pre-registered alert phone *(alerts only, never login)*
  - To **all other Finance Admins** and designated company security officer (if set)
  - Every alert includes: timestamp, approximate location, Case ID, and a **one-click unauthenticated action: `I didn't request this — freeze account`** (immediately freezes the account, blocks pending resets, and alerts Ops; safe because freezing is defensive and grants zero access).
- **User control on 3D:** `Cancel this recovery request`

#### Screen 3E — Atomic Containment & Mandatory Re-Enrollment
Executed server-side **before** granting access to any treasury screen:
1. **Revoke all active sessions & tokens** across every browser/device (broadcast across open tabs).
2. **Remove the lost authenticator(s)** and **invalidate all previously issued backup codes**.
3. **Send out-of-band completion alert** (`Two-step verification reset completed` with approving admin name or Case ID + `"Wasn't you? Freeze account"`).
4. **Compromise triage (first screen inside recovery login):**
   - Title: `Before you set up your new device`
   - Radio: `Was your phone or laptop lost or stolen (possible compromise)?`
     - **`Yes — reset my password too`** → inline passphrase step (**NIST-aligned defaults:** 8+ chars with MFA, 64+ chars allowed incl. spaces/Unicode, breach-list check, no arbitrary symbol regex, no paste block, Show/Hide `aria-pressed`).
     - **`No — password is safe (e.g., broken/wiped device)`** → skip forced password rotation.
5. **Mandatory Fresh Enrollment:** Reuses **Flow 1B → 1C → 1D** with **new** device labels and a fresh set of **10 backup codes**. Cannot enter the dashboard until complete.

#### Screen 3F — Post-Recovery Treasury Dashboard & 48-Hour Wire Hold
*Starting-point default: **48-hour cooling-off hold** on irreversible high-risk actions (configurable floor per `[compliance SLA]`). There is **no** self-service "Dismiss hold" button.*

- **Persistent Top Banner (shown on dashboard and every wire/payout/settings route):**
  - Icon: Shield + clock
  - Copy: **`Account recovery protection active — 47h 42m remaining.`** `You can review balances and prepare draft wires now. Outgoing wire releases, payout bank changes, role changes, and API key updates are paused until [End date/time].`
  - Banner actions: `View what's paused` (opens modal with table below) · **`Something looks wrong? Freeze account`**
- **Allowed vs. Held Matrix (shown inside the post-recovery landing card & modal):**

| Action | During 48-Hour Hold | Business-Continuity Escape Hatch |
|---|---|---|
| View balances, statements, transactions | **Allowed** | — |
| Draft vendor payouts & outgoing wires | **Allowed** *(saved as `Draft — Held for security window`; zero lost work)* | Click **`Route to [Peer Admin] for release`** (if ≥2 admins) |
| Release / approve outgoing wires | **Held** *(all wires for sole admin; above `[approval threshold]` if peer-governed)* | Peer Admin releases with step-up MFA, **or** sole admin calls `[support phone]` for dual-officer verification (`[compliance SLA]`) |
| Add/edit vendor payout bank details | **Held** | Peer Admin executes with step-up MFA |
| Promote admins, edit roles, approve MFA resets | **Held** | Wait for hold expiry |
| Mint/rotate treasury API keys or change primary email / alert channels | **Held** | Wait for hold expiry |

- **Recent Activity Review Card (right on the landing screen):**
  - Compact 7-day summary: `Last sign-ins` · `New or edited vendor bank accounts` · `Drafted / pending wires` · `API key changes` · `Active sessions (1 — this browser only)`
  - Actions: `Mark reviewed` · **`Report unfamiliar activity & freeze account`**
- **Direct link to Security Settings Hub** structured in 4 predictable sections (governing invariants: **self-lockout guard** blocks removing the last remaining sign-in method, and **step-up re-authentication** is required before every mutation):
  1. **Passkeys** — device/provider label, added date, last used, Rename, Remove, `+ Add a passkey`
  2. **Sign-in methods & linked accounts** — password change, org-enforced vs. self-linked SSO (never auto-merge OAuth onto verified password accounts; match by immutable subject ID)
  3. **Two-step verification (MFA)** — labeled authenticators, remaining backup-code count (never plaintext), `Regenerate codes` (invalidates old set), `+ Add backup factor`
  4. **Active sessions & devices** — browser/device, approximate location, last active, `Current session` marker, `Sign out all other sessions`

---

### Two Brief Notes

1. **Session timeouts & wire drafts:** Pair MFA with calm idle/absolute session timeouts — warn **2 minutes ahead** (starting-point default) in a focus-managed dialog with `Stay signed in` and `Sign out`, decouple draft-wire autosave from the idle heartbeat so compliance timeouts still fire, blur/obscure sensitive balances behind the lock screen on expiry, and broadcast extensions/sign-outs across open tabs so users return directly to intact drafts.
2. **Calibration before launch:** Confirm `[compliance SLA]`, `[approval threshold]`, whether non-admin finance viewers can skip the **1D** code spot-check, and whether your bank sponsor mandates a longer break-glass wait (>4 hours) or wire hold (>48 hours) before locking final copy.
