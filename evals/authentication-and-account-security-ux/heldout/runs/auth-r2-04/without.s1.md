Below is the wireframe-ready UX specification for mandatory MFA at **Harborview Treasury**, designed for B2B cash-management and outgoing wire risk.

### Core Design Assumptions & Policy Matrix
* **Factor 1 vs. Factor 2:** Users first authenticate via SSO or email/password (Factor 1). MFA gates all app data; pre-MFA sessions hold only enrollment/challenge tokens and preserve the original `return_to` deep link.
* **No SMS or email as MFA:** SMS is excluded due to SIM-swap risk, and email is reserved strictly for out-of-band alerts (never as a standalone wire bypass).
* **Email link safety:** Every email action link (reset, cancel, or *"I didn't request this"*) lands on an explicit confirmation page requiring a button click (`POST`), preventing corporate email security scanners from accidentally consuming tokens or freezing accounts.
* **Defaults used in copy:** `24h` post-recovery wire cooldown (org-configurable `24–72h`), `72h` activity-review lookback, `10` single-use recovery codes (`XXXX-XXXX`, excluding `0/O/1/I/L`).

| Capability / Rule | Standard Finance User (Viewer / AP Preparer) | Wire Approver / Finance Admin | Sole Finance Admin ("Last Admin") |
| :--- | :--- | :--- | :--- |
| **Required MFA factors** | 1 primary + 10 recovery codes *(2nd factor encouraged)* | **2 distinct factors** + 10 recovery codes *(required before wire release)* | **2 distinct factors** + 10 recovery codes |
| **Preferred factor** | Passkey, security key, or TOTP | **Hardware security key (FIDO2)** recommended; device-bound passkey / TOTP fallback per org policy | Same as Wire Approver |
| **"Remember this device"** | Optional (`14 days`) for sign-in | **Off for wire actions** (fresh step-up always required to release wires) | **Off for wire actions** |
| **Grace period / no 2nd factor yet** | Org-configurable (e.g., `3 days` reminder) | Full access pauses; optional **View-Only** mode until 2nd factor added | Same as Wire Approver |
| **Lost all factors → recovery path** | Peer Finance Admin reset after live verification | **Peer Admin Quorum** (`1+` co-admin live verification) | **Harborview Break-Glass** (recorded callback on file + IDV + Exec notice) |
| **Post-recovery wire cooldown** | N/A (cannot release wires) | **`24h` wire & admin-change pause** + mandatory `72h` integrity review | **`24h–72h` wire pause** + mandatory `72h` integrity review |

---

## Global Shell & Reusable UX States
* **Auth shell layout:** Centered single card (`max-width: 480px–560px`, generous whitespace), Harborview logo top-left, subtle `Sign out` / `Switch account` top-right, concise progress stepper inside the card header, zero sidebar or treasury data exposed.
* **Anti-enumeration rule:** Before Factor 1 succeeds, never display enrolled factors, device nicknames, recovery code counts, or peer admin names. After Factor 1 succeeds, masked nicknames (`iPhone 15 — Work`) and email (`m***@acme.com`) are permitted.
* **Error tone & recovery:** Plain language, exact remaining attempt count, no blame, and always offer the next valid path (e.g., *"Try another method"* instead of a dead end).
* **Shared session timeout:** Pending MFA challenge and enrollment sessions expire after `10 minutes` of inactivity (preserving the email address on redirect).

---

## Flow 1: First-Time Mandatory MFA Setup

### Flow Map
```mermaid
flowchart TD
    A["Factor 1 Passed (SSO or Password)"] --> B["S1-01: Mandatory MFA Gate"]
    B -->|"Grace period active (Standard only)"| G["Dashboard + Setup Banner"]
    B -->|"Continue"| C["S1-02: Choose Primary Method"]
    C -->|"Security Key / Passkey"| D1["S1-03a: Enroll WebAuthn"]
    C -->|"Authenticator App"| D2["S1-03b: Enroll TOTP"]
    D1 --> E["S1-04: Add Backup Method"]
    D2 --> E
    E -->|"Add 2nd distinct factor"| C2["S1-03a or S1-03b (Backup Mode)"]
    C2 --> F["S1-05: Save Recovery Codes"]
    E -->|"Skip (Standard only)"| M["Warn Modal: Lockout Risk"]
    M -->|"Proceed anyway"| F
    E -->|"Finish later - View-only (Wire Approver)"| F
    F --> H["S1-06: Setup Complete"]
    H --> I["Resume return_to Deep Link"]
```

### Screen-by-Screen Wireframe Specs

#### `S1-01` — Mandatory MFA Gate
* **Layout:** 3-step horizontal stepper (`1. Primary method` → `2. Backup` → `3. Recovery codes`) · Shield icon + headline · Role-scoped info box · Footer CTAs.
* **Copy:**
  * **H1:** `Set up two-step verification`
  * **Lead:** `Acme Manufacturing requires MFA for all Harborview Treasury accounts. Takes about 2 minutes.`
  * **Role callout (Wire Approver / Admin):** `Because your account can approve outgoing wires, you'll add 2 separate methods plus recovery codes.`
  * **Shared-mailbox guardrail (subtle amber note):** `Using a shared team mailbox (like ap@company.com)? Stop and ask your admin for an individual account.`
  * **Why-no-SMS footnote:** `Text message codes aren't supported on treasury accounts due to SIM-swap risk.`
* **Controls:** Primary `Get started` → `S1-02` · Secondary (only if org grace period active & non-wire role) `Remind me later — 3 days left` · Help link `Waiting on a security key?` (opens modal with IT contact guidance).
* **Edge state:** Tab closed after `S1-03a/b` → next sign-in skips straight to the first incomplete step (`S1-04` or `S1-05`) without re-scanning.

#### `S1-02` — Choose Primary Method
* **Layout:** Vertical stack of 3 selectable radio cards (single select, keyboard arrow navigable) + helper link + `Back` / `Continue`.
* **Cards (ordered strongest first):**
  1. **Hardware security key (YubiKey / FIDO2)** — Badge: `Recommended for wire approvers`. Copy: `Physical tap-to-verify. Best protection against phishing.`
  2. **Passkey (device biometrics or password manager)** — Copy: `Touch ID, Face ID, Windows Hello, or 1Password.` *(If org restricts synced passkeys for Wire Approvers, append: `Device-bound passkeys only per Acme policy.`)*
  3. **Authenticator app (TOTP)** — Copy: `6-digit codes from Microsoft Authenticator, Google Authenticator, 1Password, or Duo.` *(Show subtle policy chip if org disallows TOTP-only for wire release.)*
* **Controls:** `Continue` → `S1-03a` or `S1-03b` · `Back` → `S1-01`.
* **Error state:** Browser lacks WebAuthn support → disable card 1/2 with inline note `Not supported in this browser — use Chrome, Safari, Edge, or an authenticator app.`

#### `S1-03a` — Enroll Hardware Key / Passkey (WebAuthn)
* **Layout:** Simple line illustration (insert/tap key or biometric sensor) · Device nickname input · Primary trigger button · Status region.
* **Copy:**
  * **H1:** `Add your security key` *(or `Create a passkey`)*
  * **Lead:** `Give this device a clear name so you can identify it if it's ever lost.`
  * **Field:** `Device nickname` (placeholder: `YubiKey 5C — Work laptop`, max 40 chars, required).
  * **CTAs:** `Register security key` · `Use a different method` (returns to `S1-02`).
* **States & Errors:**
  * *Waiting for browser prompt:* Button shows spinner `Waiting for device tap…` + `Cancel`.
  * *Prompt cancelled / timed out (60s):* Inline amber alert `Setup was cancelled before finishing. Click Register to try again.`
  * *Duplicate credential:* `This key is already linked to your account. Use a separate key or go back to pick another method.`
* **Transition:** Success logs `mfa.factor.added` → `S1-04` (Primary mode) or `S1-05` (Backup mode).

#### `S1-03b` — Enroll Authenticator App (TOTP)
* **Layout:** Two stacked steps inside the card (avoids cramped columns on mobile/zoomed screens):
  * **Step 1 — Scan:** High-contrast QR code (`200×200px` with white quiet zone) + accordion toggle `Can't scan? Enter setup key manually` (reveals grouped Base32 secret + `Copy key` button with `Copied` inline check + `Time-based · 6 digits · 30s`).
  * **Step 2 — Verify:** `Device nickname` (e.g., `iPhone 15 — Work`) + `6-digit code` input (`inputmode="numeric"`, `autocomplete="one-time-code"`, monospace `tabular-nums`, strips spaces on paste).
* **CTA:** Explicit `Verify and add` *(avoid auto-submit to prevent locking out typoed pastes)* · `Use a different method`.
* **States & Errors:**
  * *Invalid code (1st fail):* `That code didn't match. Try the latest 6 digits (4 attempts left).`
  * *Invalid code (2nd+ fail):* Append hint `Still failing? Confirm your phone's date and time are set to Automatic.`
  * *5 consecutive fails:* Lock enrollment challenge for `15 min`; offer `Start over` or `Try a different method`.
  * *QR expired (10 min):* Blur QR with centered `Generate new code` button (invalidates prior secret).
* **Transition:** Success logs `mfa.factor.added` → `S1-04` (Primary) or `S1-05` (Backup).

#### `S1-04` — Add Backup Method
* **Layout:** Confirmed pill (`✓ Added: YubiKey 5C — Work laptop`) · Short "why" lead · Filtered method cards (hides/disables the exact credential just registered; recommends a **physically separate device**).
* **Copy:**
  * **H1:** `Add a backup method`
  * **Lead:** `If your primary device is lost, dead, or wiped, a backup lets you sign in and manage payouts without waiting for admin recovery.`
* **Role-specific footer actions:**
  * *Standard user:* `Add backup method` (primary) · `Skip for now` (ghost link → confirmation modal: *"Without a backup, losing your phone will lock you out until a Finance Admin verifies your identity and resets MFA."*).
  * *Wire Approver / Admin:* `Add backup method` (primary) · **No full-access skip.** Show `Finish later (View-only access)` (if org allows read-only grace: *"You can view balances and reports, but wire initiation and approval stay paused until a 2nd method is added."*) OR `Sign out until I have my backup device` (strict org mode).

#### `S1-05` — Save Single-Use Recovery Codes
* **Layout:** 2-column grid of 10 codes (`HV7K-9M2P`, monospace `tabular-nums`) · Toolbar (`Copy all`, `Download .txt`, `Print`) · Quiet `Regenerate codes` link · Verification gate · Primary button.
* **Copy:**
  * **H1:** `Save your recovery codes`
  * **Lead:** `Each code works once if you lose your devices. Store them outside your phone — in your company password manager or a locked safe. Harborview won't show these again.`
  * **Checkbox:** `I saved these codes separately from my primary authenticator phone.`
  * **Spot-check input (Wire Approver / Admin only):** `Confirm you saved them: enter code #4` *(validates without consuming code #4; accepts with/without hyphen).*
* **Enable rule:** `Confirm & finish setup` stays disabled until (at least one of `Copy` / `Download` / `Print` clicked) **AND** checkbox ticked *(plus spot-check passed for Wire Approvers)*. Display concise inline hint explaining what unlocks the button.
* **Regenerate confirm:** Warns `Generating new codes immediately invalidates the 10 codes shown above.`

#### `S1-06` — Setup Complete
* **Layout:** Green check header · Compact summary table (`Method`, `Role`, `Added`, `Status`) + Recovery Codes row (`10 remaining`) · Notice confirmation line · Primary CTA.
* **Copy:**
  * **H1:** `Two-step verification is on`
  * **Email confirmation note:** `We emailed m***@acme.com confirming setup. We'll notify you anytime your MFA settings change.`
  * **Conditional View-Only callout (Wire Approver who deferred 2nd factor):** Amber strip `Wire approvals paused until you add a 2nd method.`
* **CTA:** `Continue to Harborview` → resumes `return_to` deep link (or Dashboard).
* **System events:** Rotate session ID; write audit event `mfa.enrollment.completed`; send setup confirmation email.

---

## Flow 2: Signing In When the Primary Authenticator Phone Is Lost or Dead

### Flow Map
```mermaid
flowchart TD
    A["Factor 1 Passed (SSO or Password)"] --> B["S2-01: Primary MFA Challenge"]
    B -->|"Don't have your primary device?"| C["S2-02: Alternate Verification Picker"]
    C -->|"Enrolled backup factor"| D1["S2-03a: Backup Factor Challenge"]
    C -->|"Recovery code"| D2["S2-03b: Recovery Code Challenge"]
    C -->|"No backups or codes"| R{"User Role?"}
    R -->|"Standard user"| E["S2-04: Admin Reset Request"]
    R -->|"Wire Approver / Admin"| F3["Flow 3: S3-01 High-Security Recovery"]
    D1 -->|"Verified"| T["S2-05: Device Triage (Lost vs Dead)"]
    D2 -->|"Verified (Standard)"| T
    D2 -->|"Verified (Wire Approver)"| T2["S2-05 -> Trigger S3-06 Wire Cooldown"]
    T -->|"Dead / in my control"| H["Dashboard (+ reminder if 1 factor left)"]
    T -->|"Lost or stolen"| J["Revoke Device + Kill Sessions -> S2-06 Replace"]
    T -->|"Replacing phone"| J2["S2-06 Add New First -> Remove Old"]
    J --> H
    J2 --> H
    T2 --> K["S3-06 Restricted Mode + S2-06 Replace"]
```

### Screen-by-Screen Wireframe Specs

#### `S2-01` — Primary MFA Challenge
* **Layout:** Account chip (`m***@acme.com` · `Switch account`) · Provider context pill (if org uses SSO: `Harborview verification` so users don't confuse Okta Verify with Harborview Authenticator) · Primary prompt · Trust toggle · Alternate link.
* **Copy:**
  * **H1:** `Enter your 6-digit code` *(or `Tap your YubiKey 5C`)*
  * **Helper:** `From iPhone 15 — Work`
  * **Checkbox (Standard users only):** `Remember this device for 14 days` *(Wire Approvers see muted line: `Step-up verification is always required to release wires.`)*
  * **Primary CTA:** `Verify`
  * **Prominent secondary link (regular text size, high contrast):** `Don't have your primary device?` → `S2-02`
* **Error states:** Wrong code (`4 attempts left`), 5 fails (`Too many attempts — try again in 15 minutes` + keeps `Don't have your primary device?` available if user has a backup key), Challenge expired (`Session timed out — refresh to continue`).

#### `S2-02` — Alternate Verification Picker
* **Layout:** Clear vertical list of actionable cards (only enrolled factors appear after Factor 1 passed) · Footer fallback link · Lost-device notice.
* **Copy:**
  * **H1:** `Sign in without your primary device`
  * **Lead:** `Choose a backup method. If your phone was lost or stolen, we'll help you remove it right after you sign in.`
* **Options:**
  1. **Enrolled backup(s)** — e.g., `YubiKey 5C — Desk drawer` or `Authenticator app — iPad mini` → `S2-03a`
  2. **Use a single-use recovery code** — generic subtitle `Enter one of your saved XXXX-XXXX codes` *(don't expose exact remaining count until after use if strict)* → `S2-03b`
  3. **No backup available card / link:** `I don't have any backup methods or codes` → routes automatically by role to `S2-04` (Standard) or `S3-01` (Wire Approver / Finance Admin).
* **Safety link (subtle bottom bar):** `Think your phone was stolen? Lock mobile sessions` (opens confirm modal sending an out-of-band confirmation email + peer admin notification without letting a stolen-password attacker permanently DoS the entire company).

#### `S2-03a` — Backup Factor Challenge
* Mirrors `S1-03a` / `S1-03b` challenge UI, labeled `Backup verification: YubiKey 5C — Desk drawer`.
* Back link: `Try a different method` → `S2-02`.
* **Transition:** Success → `S2-05`.

#### `S2-03b` — Single-Use Recovery Code Challenge
* **Layout:** Masked single input (`XXXX-XXXX`, case-insensitive, strips spaces/hyphens on paste) · Security notice box · `Verify code`.
* **Copy:**
  * **H1:** `Enter a recovery code`
  * **Helper:** `Each code works once. Signing in with a code sends an alert to m***@acme.com and logs an event for your Finance Admin.`
  * **Wire Approver extra callout:** `Recovery codes sign you in to view accounts, but outgoing wire approvals will pause until you complete post-recovery checks.`
* **States & Errors:**
  * *Invalid or already-used code:* `This code is invalid or has already been used. Try a different code (4 attempts left).` *(Generic to prevent replay metadata leakage.)*
  * *Rate limit (5 fails):* `15-min cooldown`; still allows trying a backup hardware key or starting recovery.
* **Transition:** Retires used code immediately. Logs `mfa.recovery_code.used`. Sends alert email. Standard user → `S2-05`. Wire Approver/Admin → `S2-05` + sets session flag `recovery_restricted = true` (entering Flow 3 `S3-06`!).

#### `S2-04` — No Backup Available (Standard User → Admin Reset Request)
* **Layout:** 3-step summary (`1. Request sent` → `2. Live identity check` → `3. Re-enroll within 24h`) · Reason radio group · Reach-me note · Submit CTA.
* **Copy:**
  * **H1:** `Ask your Finance Admin to reset MFA`
  * **Lead:** `For security, Harborview Support cannot bypass MFA for standard users. Your company's Finance Admin will be notified to verify you live.` *(Never lists peer admin names/emails pre-MFA.)*
  * **Radio (`What happened?`):** `Phone is dead, broken, or replaced` · `App deleted / new phone` · `Phone is lost or stolen` *(marks request `High urgency`)*
  * **Optional field:** `How can your admin reach you?` (placeholder: `Known work phone or note that you'll join Teams/Zoom`)
  * **CTA:** `Send reset request`
* **Confirmation state (`S2-04b`):** Request ID (`REQ-8421`), status chip `Pending admin verification`, copy confirming email sent to `m***@acme.com`, actions `Cancel request` (in case phone is found) and `Return to sign in`. Duplicate submissions display the existing `REQ-8421` status rather than spamming admins.

#### `S2-05` — Post-Sign-In Device Triage ("What happened to your primary phone?")
* **Layout:** Triggered immediately after `S2-03a` or `S2-03b` succeeds, before entering the dashboard.
* **Copy:**
  * **H1:** `Update status for "iPhone 15 — Work"`
  * **Subtitle (if code used):** `You used recovery code #7 — it is now retired (9 remaining).`
* **3 Radio Options:**
  1. **It's dead, broken, or out of reach (still in my control)** — CTA `Continue to Harborview` (optionally check `Temporarily pause this device until it's charged`).
  2. **It's lost or stolen** — Expands pre-checked safety checklist:
     * `[x] Remove "iPhone 15 — Work" from MFA`
     * `[x] Sign out all other sessions and trusted browsers`
     * `[x] Notify my Finance Admin / Security contact`
     * CTA changes to **`Revoke device & continue`** → `S2-06` *(and for Wire Approvers, activates `S3-06` cooldown because a privileged MFA factor changed!).*
  3. **I'm switching to a new phone** — CTA `Add new phone first` → `S2-06` (removes old factor only *after* new factor verifies, avoiding a 0-factor gap).

#### `S2-06` — Replace Missing Factor & Rotate Recovery Codes
* Reuses `S1-03a/b` to enroll replacement factor + `S1-05` to regenerate 10 fresh codes (**forced** whenever `remaining_codes <= 3` or reason was `Lost or stolen`, because screenshots/notes of codes may have lived on the lost phone).
* Sends email alert + writes `mfa.factor.revoked` / `mfa.factor.added`.

#### Embedded Variant: In-App Step-Up Failure (Mid-Session Wire Approval)
* When a user's phone dies *while already signed in* and trying to approve a wire, show `S2-02` inside a modal **with one key difference**:
  * **Recovery code option is disabled inside the wire-release modal:** `Recovery codes can't approve outgoing wires. Use a backup security key, route to another approver, or wait until your phone is charged.`

---

## Flow 3: Recovery & Post-Recovery Protection (Wire-Controlling Finance Admin)

### Flow Map
```mermaid
flowchart TD
    A["Wire Admin Has No Backup / Reports Compromise"] --> B["S3-01: High-Security Recovery Gate"]
    B -->|"Suspect account compromise"| X["S3-01b: Immediate Freeze & Incident Escalation"]
    B -->|"Co-Admin Exists (Path 3A)"| C1["S3-02a: Request Peer Quorum"]
    C1 --> C2["S3-02b: Peer Admin Live Check + Step-Up Approve"]
    B -->|"Sole Admin (Path 3B)"| D1["S3-03: Break-Glass IDV + Callback on File"]
    D1 --> D2["Exec Notice + 24h Dispute Window + Dual Ops Review"]
    C2 -->|"Denied / Freeze"| X
    C2 -->|"Quorum Approved"| E["S3-04: Status -> One-Time Reset Link"]
    D2 -->|"Disputed / Denied"| X
    D2 -->|"Approved"| E
    E --> F["S3-05: Wipe Old Factors + Enroll 2 New Factors + Codes"]
    F --> G["S3-06: Restricted Mode (24h Wire Cooldown Banner)"]
    G --> H["S3-07: Mandatory 72h Activity & Integrity Review"]
    H -->|"Flag & freeze any item"| X
    H -->|"4/4 Clear + Cooldown Elapsed (or Quorum Early Release)"| I["S3-08: Wire Permissions Restored"]
```

### Security Invariants Driving the UI
* **No self-approval & no solo Harborview bypass:** A Finance Admin can never approve their own reset; Harborview Support agents require dual internal Risk Ops approval plus corporate callback verification.
* **Both gates required to unlock wires:** Full wire permissions return only when **Cooldown Elapsed (`24h`, or peer-approved early release)** **AND** **72h Activity Review Completed (`4/4` clear)**.
* **Defense stays enabled during cooldown:** Recovering admins are blocked from *moving money or expanding privileges*, never blocked from *viewing records, saving drafts, or halting suspicious pending wires*.

### Screen-by-Screen Wireframe Specs

#### `S3-01` — High-Security Recovery Gate
* **Layout:** Amber shield badge (calm, authoritative — not alarmist) · 4-step horizontal timeline preview · Reason radio group · Footer CTAs.
* **Copy:**
  * **H1:** `High-security recovery required`
  * **Lead:** `Because this account can approve outgoing wire transfers, Harborview adds extra checks to protect your company's funds.`
  * **Timeline preview:** `1. Live identity check` → `2. Enroll new MFA` → `3. 24-hour wire pause` → `4. 72-hour activity review`
  * **Radio (`Reason`):**
    * `Lost or stolen phone / security key` *(auto-flags high urgency + recommends holding recent pending wires)*
    * `Dead, broken, or replaced device`
    * `I think someone else accessed my account` → routes immediately to **`S3-01b` Compromise Freeze** (locks account, revokes all active sessions, halts unsent wires pending review, alerts peer admins & Harborview Fraud Ops).
* **Anti-leakage routing:** UI does not show peer admin names or counts. After submitting Factor 1, the system routes silently to **Path 3A (`S3-02a`)** if an active co-admin exists, or **Path 3B (`S3-03`)** if sole admin.
* **CTAs:** `Continue recovery` · `Back — I found a backup method` → `S2-02`.

#### `S3-02a` — Path 3A: Request Peer Admin Approval *(Recovering Admin)*
* **Copy:**
  * **H1:** `Request approval from your Finance Admin team`
  * **Policy line:** `Requires live verification from 1 other active Finance Admin` *(or `2` if org configured multi-admin quorum).*
  * **Checkbox (default checked for Lost/Stolen):** `Pause outgoing wires I initiated in the last 24 hours until recovery completes.`
  * **Input:** `Best contact note` (helper: `Your admin will verify you using a previously known company number or live video — email/chat alone won't count.`)
* **CTA:** `Submit recovery request` → `S3-04`.

#### `S3-02b` — Path 3A: Peer Admin Review Screen *(Approving Co-Admin)*
* **Precondition:** Triggered via alert email/in-app queue; **forces fresh phishing-resistant MFA step-up** before loading.
* **Layout:** Summary card of requester + Context anomalies panel + Pending wire exposure box + Mandatory unchecked checklist + Action bar.
* **Key data displayed:**
  * Requester: `Maria Chen · Finance Admin (Wire Approver)` · Request `REC-2049` · Reason: `Lost or stolen phone`
  * Sign-in context badge: `Austin, TX — matches usual location` **or** amber `Unusual location: Frankfurt, DE · New browser`
  * Wire exposure panel: `2 pending wires initiated by Maria totaling $184,500` with quick link `Inspect / Hold`
* **Mandatory Checklist (all unchecked by default):**
  * `[ ] I verified Maria Chen live via video or a known company phone number (not a number sent in this request or a recent email).`
  * `[ ] I confirmed she did not share credentials or approve unexpected login prompts.`
  * `[ ] I understand approving resets her MFA, ends all active sessions, and places her account in a 24-hour wire cooldown.`
* **Actions:**
  * Primary (enabled only when all 3 checked + triggers step-up MFA tap): `Approve reset & start 24h cooldown`
  * Danger secondary: `Deny & freeze account` *(revokes sessions, holds requester's pending wires, creates Security Incident)*
  * Quorum state (if 2 approvers required): Displays `1 of 2 approvals received` until second distinct admin signs off.

#### `S3-03` — Path 3B: Sole Finance Admin Break-Glass Verification
* **Layout:** 4 short numbered cards in one vertical flow (sets honest SLA upfront: `Typical review: 1 business day — expedited callback during banking hours`).
* **Cards:**
  1. **Wire protection default:** Checkbox `Hold all scheduled outgoing wires until recovery completes` *(pre-checked for Lost/Stolen; clear impact line: `0 wires will be released while paused`).*
  2. **Pre-registered corporate callback:** Displays masked onboarding phone **`+1 (•••) •••-4821`** *(user cannot substitute an arbitrary new number)*. Options: `I can answer a call at this number` OR `I can't reach this number` *(branches to require secondary **Authorized Officer / KYB Signer** attestation on corporate record)*.
  3. **Identity & liveness verification:** Embedded IDV widget (government ID + live selfie match). Microcopy: `Encrypted and used solely for recovery verification. Automatically deleted after 30 days.`
  4. **Dispute window & live video check acknowledgment:** Explains that Harborview will send an out-of-band notice to the **company's registered Executive / Authorized Signer** (`c***@acme.com`) opening a **24-hour contest window**, and conduct a recorded live video check before **two Harborview Risk Ops specialists** approve the reset.
* **CTA:** `Submit high-assurance request` → `S3-04`.

#### `S3-04` — Recovery Status & Kill-Switch Tracker
* **Layout:** Factor-1-authenticated read-only status screen (zero balances/vendors visible).
* **Stepper states:**
  1. `Request submitted` (`REC-2049 · Dec 27, 2:14 PM CT`)
  2. `Live identity & quorum verification` (`Pending` / `1 of 2 complete` / `Approved`)
  3. `Notice & dispute window` (`Ends Dec 28, 2:14 PM CT` — Path 3B or org policy)
  4. `One-time MFA reset ready`
* **Actions:** `Cancel request` (if phone found) · `I didn't request this — Freeze account` (high-visibility safe POST action).
* **Failure states:** *Denied / Disputed* shows neutral incident ID + Security Desk escalation (no hints on which check failed). *Reset token expired (`24h`)* prompts starting a fresh request.

#### `S3-05` — Forced Clean Re-Enrollment
* **Precondition:** One-time reset link **requires fresh Factor 1 login** — clicking the email link never signs the user straight into Harborview.
* **Wipe confirmation summary (read-only box at top):**
  * `Revoked prior to reset: 2 old MFA devices · 10 old recovery codes · 4 active sessions · 1 remembered browser`
  * Optional checkbox (default checked if compromise suspected): `Also revoke API keys and webhooks created in the last 72 hours`
* **Enrollment:** Reuses `S1-02` → `S1-05` requiring **2 distinct factors + 10 brand-new recovery codes (with spot-check)**.
  * *If user lacks hardware key right now:* Allows enrolling TOTP + backup device strictly inside **Restricted Recovery Mode**, keeping wire release paused until a phishing-resistant factor is added.
* **Transition:** On completion → lands on **`S3-06`** (never full wire-enabled dashboard).

#### `S3-06` — Post-Recovery Protection Mode *(Restricted App State)*
* **Persistent non-dismissible top banner (amber lock):**
  * **Copy:** `Wire transfers paused until Dec 28, 2:38 PM CT (23h 59m left)` · `Your MFA was recently recovered. Balances and drafts are available, but outgoing wires and payee changes are held.`
  * **Progress chips inside banner:** `Cooldown: 23h 59m left` · `Activity review: 0/4 complete`
  * **Banner actions:** `Review security checklist` (→ `S3-07`) · `What's paused?` (popover) · `Request early release` *(only if org permits AND a second active Finance Admin exists → `S3-06b`)*
* **Wireframe Disabled-State Matrix inside Harborview Screens:**

| App Surface | Behavior During Cooldown | Exact Inline Microcopy / Action |
| :--- | :--- | :--- |
| **Send / Release Wire** | Primary `Release wire` **disabled** (lock icon); `Save draft` stays **enabled** | `Paused until Dec 28, 2:38 PM CT (MFA recovery cooldown). Save as draft or route to another approver.` |
| **Vendor Bank Accounts** | Read-only; `Add payee` / `Edit routing #` **disabled** | `Bank detail edits are locked during security cooldown to prevent unauthorized payout changes.` |
| **Team, Roles & Limits** | Read-only; invites, role elevation, approval-limit edits, & MFA policy edits **disabled** | `Permission and approval-rule changes are locked until recovery clears.` |
| **API Keys & Webhooks** | `Create new key` **disabled**; `Revoke key` **enabled** | `New integrations are paused. You can still revoke existing keys.` |
| **Pending Wire Queue** | Amber tag `Created before recovery`; **`Hold / Cancel wire` stays ENABLED** | `Defensive actions remain available while your account is in cooldown.` |
| **Balances & Reports** | Fully readable | Normal view (supports business continuity & auditing). |

* **`S3-06b` — Optional Early Release Modal** *(when org policy allows + peer admin exists):* Requires `S3-07` `4/4` complete **first**, then notifies a second active Finance Admin to approve via live confirmation + phishing-resistant MFA step-up. Disabled when policy forbids shortening cooldown.

#### `S3-07` — Mandatory 72-Hour Security & Integrity Review
* **Route:** `/security/recovery-review` (focused full-width audit page; wires stay locked even after `24h` until all 4 checks are marked clear!).
* **4 Expandable Review Cards** (each row shows diff + initiator + timestamp + two buttons: `Looks legitimate` | `Flag & freeze`):
  1. **Sign-ins & active sessions (past 72h):** Device, browser, IP/location, timestamp. Highlights new locations/devices at top.
  2. **Vendor bank account & payee edits (past 72h):** Side-by-side masked diff (`Routing ••••412` → `••••908`), vendor name, editor. *(Primary BEC wire-fraud defense.)*
  3. **Draft, pending & sent wires (past 72h):** Payee, amount, rail (ACH/Fedwire/SWIFT), initiator, status. Direct `Hold` / `Report` action.
  4. **Admins, roles, approval limits & API keys (past 72h):** New users, elevated permissions, altered dual-control rules, new webhooks/tokens, recovery email changes.
* **Flag behavior:** Clicking `Flag & freeze` on *any* item opens a one-click confirmation halting outgoing wires, killing other sessions, locking the flagged payee/wire, and alerting peer admins + Authorized Signers + Harborview Fraud Ops.
* **Footer bar:** Sticky bottom status `4/4 reviewed · 0 flagged` + `Confirm review complete`. If cooldown timer is still running: `Review saved! Wire permissions unlock automatically on Dec 28 at 2:38 PM CT.`

#### `S3-08` — Full Access Restored
* Triggered automatically once **Cooldown Elapsed** *(or Peer Early Release approved)* **AND** **`S3-07` 4/4 Clear**.
* **UI:** One-time confirmation banner/modal: `Outgoing wire permissions are active again. Your account is protected by 2 MFA methods and 10 recovery codes.` Quick link: `Order a spare hardware key` / `View audit log`.
* **System events:** Audit log `mfa.recovery.completed` + `account.wire_permissions.restored`; notification emails sent to recovering admin, peer admins, and executive/security contact.

---

## Out-of-Band Notification & Kill-Switch Matrix
*(Recovering users cannot mute or suppress these alerts.)*

| Event Trigger | Recipients | Channel | Required Safe CTA / Content |
| :--- | :--- | :--- | :--- |
| **MFA enrolled / factor changed / codes rotated** | User *(+ Peer Admins if Wire Approver)* | Email + In-app | Device name, timestamp, location + `Not you? Freeze account` (POST confirm) |
| **Recovery code used** | User + Peer Finance Admins | Email + Audit Log | Mask of code used, remaining count, alert if Wire Approver entered cooldown |
| **Admin recovery requested (`REC-2049`)** | Recovering Admin + Peer Finance Admins *(or Exec/KYB Signer if Sole Admin)* | Email + In-app Queue + File SMS *(notice only)* | Request ID, location anomaly flag, `Review request` (step-up) / `I didn't request this — Freeze` |
| **MFA wiped & re-enrolled** | Recovering Admin + Peer Admins + Exec/Security contact | Email + In-app | Confirms old devices/sessions cleared + `24h` wire cooldown start & unlock timestamp |
| **Item flagged in `S3-07` / Compromise reported** | All Finance Admins + Exec Signer + Harborview Fraud Ops | Email + In-app + Ops Pager | Immediate incident ID, frozen scope confirmation, live response line |
| **Wire permissions restored (`S3-08`)** | Recovering Admin + Peer Admins + Exec/Security contact | Email + Audit Log | Timestamp, approving admin(s) or cooldown completion record |

---

## Wireframe Kit & Component Checklist (Design / Eng Handoff)
* **Reusable Components:**
  1. `MfaStepper` (3-step setup / 4-step recovery tracker)
  2. `FactorOptionCard` (icon, title, policy badge, disabled-reason slot)
  3. `OtpCodeInput` (6-digit numeric + paste-normalizing `XXXX-XXXX` recovery-code variant; monospace `tabular-nums`)
  4. `RecoveryCodeGrid` (2×5 grid, print stylesheet, copy/download/print feedback states)
  5. `RestrictedModeBanner` (non-dismissible amber lock, live countdown, dual pill progress)
  6. `LockedActionButton` (disabled state + lock icon + consistent tooltip/inline reason)
  7. `IntegrityReviewCard` (72h diff row, `Looks legitimate` / `Flag & freeze` actions)
  8. `SafeConfirmModal` (used for skip-backup warning, compromise freeze, and `POST`-only email kill-switch landing)
* **Key Edge Cases to Annotate in Figma:**
  * User finds lost phone *after* revoking it (`S2-05`) → copy clarifies old factor must be freshly re-added in Security Settings after verifying with backup.
  * Org runs **SSO (Okta/Entra) + Harborview MFA** → always label provider clearly on `S2-01` to avoid double-prompt confusion.
  * Browser rejects WebAuthn in incognito/embedded webview → graceful inline fallback routing to `S1-03b` or instructing user to open standard browser.
  * **Zero-gap device swap** → when replacing a phone (`S2-05` Option 3), enforce *add new before deleting old*.
  * **Co-admin also locked out simultaneously** → auto-promote to Path 3B Sole-Admin Break-Glass flow so the company isn't deadlocked.

If you'd like, I can convert any one of these three flows into low-fi ASCII wireframe layouts or a clickable HTML/SVG prototype next, or define exact org-admin policy configuration screens (`24–72h` cooldown slider, quorum rules, hardware-key-only toggles).
