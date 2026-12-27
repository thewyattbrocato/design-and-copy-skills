Treat Oakridge Learning’s identity model as **three separate layers** before designing either flow:

1. **Global account (`user_id`)** — one tutor across districts, with personal sign-in and recovery methods.
2. **External identity links (`identity_links`)** — keyed on **immutable provider IDs**, never email:
   - Google OIDC: `(provider='google', iss, sub)`
   - Microsoft Entra SAML: `(provider='entra_saml', tenant_id / entityID, oid)` (use Entra’s `objectidentifier` claim, **never** UPN or email, which can change or be recycled)
3. **District memberships (`district_memberships`)** — per-district role, auth policy (e.g., *Entra SSO required*, *MFA required*), status, and allowed verified domains.

---

## 1. Safe Email Collision Handling

**Core rule:** Never auto-link an incoming Google or SAML assertion to an existing account solely because email strings match. Email addresses can be unverified, mutated, reassigned, or asserted by a tenant that does not own the domain.

Normalize emails consistently (`TRIM`, `LOWER`, canonical Unicode normalization) with a DB-level unique constraint on verified emails and on `(provider, issuer_or_tenant_id, subject_id)`. Do **not** strip Gmail dots or `+tags` during collision matching (avoid aliasing bugs).

### Authoritative vs. Non-Authoritative Assertions

| Incoming assertion | Treat as authoritative for email? | Required checks |
| :--- | :--- | :--- |
| **District Entra SAML** | **Yes, only for that district’s verified domains** | Signature matches district-pinned IdP cert; `Issuer`, `Audience`, `Recipient`, `InResponseTo`, validity window, and Assertion `ID` replay check pass; email domain is on the district’s verified allowlist; SP-initiated only |
| **Google OIDC (`@gmail.com`)** | **Yes** | Valid `state`, `nonce`, PKCE, `iss`, `aud`, `email_verified === true` |
| **Google OIDC (Workspace / district)** | **Yes, for `hd` domain** | Same as above **plus** `hd` claim matches the district’s verified domain |
| **Google OIDC (third-party email, no `hd`)** or **`email_verified === false`** | **No** | Do not auto-claim or overwrite any existing account |

### Collision Decision Matrix

| Incoming state | Existing local account | Action |
| :--- | :--- | :--- |
| **Immutable `(provider, tenant/iss, sub)` already linked** | Any | Sign in directly. If email claim changed at the IdP, update the link’s contact metadata (do not overwrite global primary email if it collides with another row). If domain left the district’s allowlist, block district access and alert district admin. |
| **Not linked; email matches `UNVERIFIED` password signup** | Unverified local row | **Authoritative incoming:** Neutralize pre-hijacking (see below) and issue a clean SSO-backed account.<br>**Non-authoritative incoming:** Reject claim; require mailbox verification or district-verified assertion. |
| **Not linked; email matches `VERIFIED` password account** | Verified local row | **Google sign-in OR District Entra SAML:** Require **step-up proof of ownership + explicit confirmation** before linking (do **not** auto-link or bypass existing MFA). |
| **Not linked; email matches `DEACTIVATED` / former staff account with *different* `oid`** | Recycled district email | **Do not link.** Route to district admin review / create a fresh account so a new hire never inherits a former tutor’s history or other-district access. |
| **Incoming `(provider, tenant/iss, sub)` already linked to a *different* `user_id` than the signed-in user** | Split accounts | Block linking. Never silently merge accounts across districts; direct to an admin-assisted / dual-authenticated transfer flow. |

### Handling an Unverified Password Signup (Pre-Account Hijacking)

If an attacker pre-registered `tutor@oakridgeusd.edu` with their own password and left it unverified, naively attaching the victim’s SSO login to that row leaves the attacker a **password backdoor** (and any planted sessions, recovery details, MFA enrollments, or draft content).

When an **authoritative** Google or district Entra SAML assertion collides with an unverified password row, run inside a single DB transaction with a row lock:

1. **Block unverified accounts from holding sensitive state in the first place** (no student rosters, district joins, payouts, or MFA enrollment before email verification), and auto-expire stale unverified signups (e.g., 7–30 days).
2. **Invalidate every attacker-controlled artifact** on the unverified row:
   - Clear password hash and disable password login
   - Invalidate all email-verification and password-reset tokens
   - Revoke all active sessions and API/invite tokens
   - Clear any unverified passkeys, MFA factors, recovery phones/emails, or profile edits
3. **Replace or quarantine instead of merging:**
   - **If empty (preferred):** Delete/tombstone the unverified row and create a **fresh `user_id`** bound exclusively to the verified `(provider, tenant/iss, sub)`.
   - **If any non-empty draft data somehow exists:** Move the unverified row to a quarantined state (`pre_hijack_quarantined`) for admin review rather than silently attaching attacker-planted records to the victim.
4. **Log and notify:** Emit an immutable audit event (`pre_hijack_neutralized`) and show a calm one-time notice (*"Your account uses Oakridge USD sign-in. A previous unverified password signup for this email was cleared."*).

### Handling a Verified Password Account (Step-Up Linking Flow)

Do **not** silently auto-link—even when `email_verified === true`—because auto-linking would bypass an existing Oakridge MFA enrollment or let a single district’s SSO take over a tutor’s personal/multi-district account.

1. Store a short-lived (e.g., 10-minute), single-use, CSRF-bound **`pending_link_token`** server-side containing the verified `(provider, iss/tenant_id, sub, email, hd)`. Never put assertion details in URLs or logs.
2. Prompt the user: *"An Oakridge account already exists for `alice@oakridgeusd.edu`. Sign in with your existing method to link [Provider]."*
   - Include **"Use a different account"** and **"Forgot password?"**.
   - **Trap to avoid:** Completing *Forgot password?* during a collision proves mailbox control, **not** possession of an enrolled MFA factor. Always still require existing MFA before completing the link.
3. After full authentication on the existing account (password **plus** MFA/passkey if configured), show an explicit confirmation naming both identities and clarifying scope (*"Oakridge USD can manage your access to Oakridge USD data only—not your independent account or other districts."*).
4. Atomically insert the `identity_links` row (verifying uniqueness constraints to prevent TOCTOU races), delete `pending_link_token`, keep the existing password active unless the user chooses to remove it or a district scopes SSO-only access to *that district*, write an audit event (`identity_linked`), and email the primary address with a direct link to Security Settings.

**Note on district rollouts:** If many verified `@district.edu` tutors forgot old passwords, do **not** weaken the link rule globally. Use **district-scoped SSO enforcement** ("Require Oakridge USD SSO to enter Oakridge USD data") and route legacy accounts cleanly through Forgot Password (+ MFA if enabled) or a documented admin-verified recovery path.

### Additional Hardening Rules

- **Never link on IdP-initiated SAML.** Unsolicited SAML assertions lack `InResponseTo` / SP-initiated `state` and allow Login CSRF linking attacks. Either disable IdP-initiated SAML or restrict it strictly to already-linked `(tenant_id, oid)` logins.
- **No email-enumeration oracle.** Only reveal *"An account exists for this email"* **after** the user has proven ownership via the IdP. On unauthenticated password signup/reset forms, return neutral messaging.
- **Separate email collisions from dual-email tutors.** A tutor with verified personal `jane@gmail.com` and district `jdoe@oakridgeusd.edu` is **not** a collision; handle that via explicit SP-initiated **Connect district account** inside Security Settings (or an invite requiring login to the existing account + district SSO auth).
- **Atomic transactions & audit logs.** Lock rows during claim/link; log `account_collision_detected`, `pre_hijack_neutralized`, `identity_linked`, `identity_link_aborted`, and `sso_domain_mismatch` without logging raw tokens or full SAML XML containing unnecessary PII.

---

## 2. Security Settings Page Structure

Use a single-column layout with a desktop anchor rail (`Linked SSO`, `Passkeys`, `MFA`, `Districts`, `Sessions`, `Activity`). Lead with the exact sections tutors check after an SSO rollout—starting with **Linked SSO Providers** clarifies *"what can sign me in?"* before deeper controls.

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ Security Settings                                                       │
│ Summary: alice@example.com (Verified) · Google + Oakridge USD · MFA on  │
│ [Conditional Alert Banner — shown ONLY for active gaps/policy blocks,   │
│  e.g. "Oakridge USD requires SSO before you can view Oakridge rosters"] │
├─────────────────────────────────────────────────────────────────────────┤
│ 1. Linked Sign-In Providers (+ compact Email & Password row)            │
│ 2. Passkeys                                                             │
│ 3. Multi-Factor Authentication (MFA)                                    │
│ 4. Multi-District Access                                                │
│ 5. Active Sessions                                                      │
│ 6. Recent Security Activity (compact 30–90 day read-only audit list)    │
└─────────────────────────────────────────────────────────────────────────┘
```

### Section 0 — Compact Status Summary & Policy Banner
- Display factual state only (no gamified "82% secure!" scores): primary verified email, active method count, MFA status, district count.
- Show an action banner **only** when action is required (e.g., district policy remediation needed, `<= 2` recovery codes left, password-only with no MFA, or a recent unlinked/suspicious alert).

### Section 1 — Linked Sign-In Providers *(+ Primary Email & Password anchor)*
Groups everything that answers *"Which credentials can open my Oakridge account?"*
- **Separate Personal vs. District-Managed rows:**
  - `Google (Personal)` — `alice@gmail.com` · Verified · Linked / Last used · `Unlink`
  - `Microsoft Entra · Oakridge USD` — `j.doe@oakridgeusd.edu` · Managed by Oakridge USD · *"Required for Oakridge USD"* · `Unlink` (disabled with inline reason if required)
- **Status badges:** `Active`, `Required by district`, `Needs re-verification`, `Disabled by district admin`.
- **Actions:** `Connect Google`, `Connect a district SSO account` (domain/district picker → SP-initiated flow with step-up + collision check).
- **Compact Primary Email & Password strip below the SSO list:**
  - Primary email with `Verified` badge and `Change email` (requires step-up + new-email verification + collision check).
  - Password state: `Password set (updated May 2026)` → `Change` / `Remove`, or `No password set` → `Add password`. When a district requires SSO, clarify: *"Accepted for independent access only — Oakridge USD requires Entra SSO."*
- **Inline unlink guardrails:** Never hide or let `Unlink` fail after click; disable with inline `aria-describedby` reason when it is (a) the last sign-in method or (b) mandated by an active district (prompt to leave the district or add a personal fallback first). Warn explicitly before removing the last *personal* login method.

### Section 2 — Passkeys
- **Per-passkey row:** Editable nickname (defaulted cleanly, e.g., `MacBook Pro · iCloud Keychain` or `YubiKey 5C`), **`Synced` vs. `Device-bound`** indicator (from WebAuthn backup flags—matters for district/auditor policies), Created date, Last used date, `Rename`, `Remove`.
- **Primary action:** `+ Add a passkey` (prompts for nickname right after registration).
- **Clarity rules:**
  - Explain plainly whether a passkey counts as **passwordless sign-in + MFA** (discoverable, `userVerification: required`) versus a second-factor-only security key so users aren’t confused between Sections 2 and 3.
  - Note district boundary: passkeys sign into personal/independent and non-SSO contexts, **not** districts that mandate Entra SAML.
  - Warn before removing the final passkey or sole device-bound key; if removed due to theft/loss, link straight to **Active Sessions** to revoke that device.

### Section 3 — Multi-Factor Authentication (MFA)
- **Policy header:** Current state (`On` / `Off`) and which districts require MFA (e.g., *"Required by Riverview ISD"*).
- **Factors ordered strongest-first:**
  1. **Authenticator app (TOTP):** label, added/last used, `Replace` / `Remove`.
  2. **Hardware keys / MFA passkeys:** compact summary cross-linking Section 2 (avoid duplicate enrollment flows).
  3. **SMS fallback** *(only if supported)*: clearly marked *Backup only — disallowed for districts requiring phishing-resistant MFA*.
  4. **Recovery codes:** count remaining (`8 of 10 unused`), generated date, `Regenerate codes` (invalidates old set immediately). Never display stored codes retroactively after initial generation.
- **Explicit SSO & MFA interaction copy** (removes the #1 enterprise user confusion):
  - *Password sign-in:* always requires Oakridge MFA when enabled.
  - *District Entra SAML SSO:* if Entra asserts strong MFA (`amr` / `authnContextClassRef`) and the district policy allows it, Oakridge trusts Entra’s MFA **for that district’s data only**—personal/other-district access still requires Oakridge MFA.
  - *Passkey (`uv=required`):* satisfies Oakridge MFA for personal sign-in unless a district requires a separate factor or fresh IdP assertion.
- **Guardrail:** Disable turning off MFA or removing the last factor while any active district requires it (explain which district and link to **Multi-District Access**). Removing the last factor invalidates any "trusted device" tokens.

### Section 4 — Multi-District Access
Makes the **one tutor, isolated districts** model unmistakable.
- **Per-district card / row:**
  - District name, role (`Independent Tutor` / `District Staff Tutor`), status (`Active`, `Paused — SSO required`, `Pending invite`, `Offboarded`).
  - **Auth policy for this district:** e.g., `Entra SAML required (re-auth every 12h)` or `Any verified method + MFA`.
  - **Identity used:** e.g., `j.doe@oakridgeusd.edu via Oakridge USD Entra` (anchors to Section 1).
  - **Expandable trust boundary ("What Oakridge USD can see & control"):**
    - *Can manage:* your Oakridge USD membership, rosters, sessions accessing Oakridge USD data, district SSO compliance.
    - *Cannot see or control:* your password, personal Google login, personal passkeys, MFA secrets, independent clients, or other districts’ data.
  - **Actions:** `Re-authenticate` (when district session assurance expired), `View sessions` (jumps to Section 5 pre-filtered to that district), `Leave district` (confirmation explains data/payout retention and confirms personal & other-district access remain intact; disabled if IT-mandated, showing admin contact).
- **Pending invites:** Preview required SSO/MFA policy *before* clicking `Accept` / `Decline`.
- **Dual-account hint:** Small link (*"Missing a district? It may be under a separate email."*) pointing to admin-assisted review—never an unverified self-merge button.

### Section 5 — Active Sessions
- **Filter chips:** `All (5)` · `Personal` · `Oakridge USD` · `Riverview ISD`.
- **Per-session row:**
  - Device / browser / OS + `This device` pill.
  - **Sign-in method & assurance badge** (e.g., `Oakridge USD Entra · MFA via IdP`, `Passkey`, `Password + TOTP`, `Google`).
  - **Access scope tags** (`Personal + Riverview ISD`, `Oakridge USD only`).
  - Approximate city/region (derived from IP, clearly labeled approximate) + masked/expandable IP.
  - `Last active` + district re-auth expiry (e.g., `Oakridge USD re-auth in 6h`).
  - Action: `Sign out` (or `Current`).
- **Bulk actions:** `Sign out all other sessions` (with explicit count confirmation), plus context-filtered `Sign out all Oakridge USD sessions`.
- **Shared-device & SLO disclosure:** Note explicitly that *"Signing out ends your Oakridge session. On a shared school device, also sign out of Microsoft or Google directly."*
- **Deprovisioning scope:** SCIM/admin revocation in Entra immediately kills that district’s scoped sessions and membership without kicking the tutor out of independent or other-district sessions.

### Section 6 — Recent Security Activity *(compact footer)*
Read-only 30–90 day log of logins, links/unlinks, pre-hijack clearances, passkey/MFA changes, district joins/leaves, and session revocations—giving tutors a self-service landing spot for *"Not you?"* security emails without bloating the page.

---

### Cross-Cutting Guardrails

1. **Step-up re-authentication (sudo mode):** Require fresh auth within 5–10 minutes for sensitive mutations (link/unlink, add/remove passkey, change email/password, MFA changes, regenerate recovery codes, leave district, bulk sign-out). For SSO-only users, trigger `ForceAuthn="true"` on Entra SAML rather than demanding a nonexistent password.
2. **Server-enforced lockout invariants:** Enforce *"at least 1 active verified sign-in method"*, *"cannot unlink district-mandated SSO while active"*, and *"cannot disable MFA while required by any district"* in the **API**, not just disabled UI controls.
3. **Policy-remediation mode (avoid redirect loops):** When a district turns on mandatory SSO or MFA mid-lifecycle, block district data endpoints while keeping Security Settings accessible under a scoped remediation session so tutors can satisfy the requirement themselves.
4. **Scoped notifications & privacy:** Email the verified primary address on every high-risk mutation. Emit district-facing audit events only for actions inside that district—never expose personal auth changes or other-district memberships to district admins.
5. **Accessibility & mobile:** Responsive card stacking for tables; explain every disabled button inline via `aria-describedby` (never hover-only tooltips).
