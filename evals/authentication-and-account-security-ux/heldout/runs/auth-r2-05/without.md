Treat Oakridge Learning's identity layer around **three decoupled records** before implementing either flow:

1. **`users`** — immutable internal `user_id` plus contact `email_normalized` (trimmed, NFKC-normalized, lowercased; do **not** strip dots or `+` aliases) and `email_verified_at`.
2. **`auth_identities`** — credentials bound by `(provider, issuer_or_connection_id, subject_id)`, **never** keyed by mutable email alone:
   - **Google OIDC:** `sub` (plus `email_verified` and `hd` hosted-domain claim).
   - **Microsoft Entra SAML:** district `connection_id` + `tid` + **Entra `oid`** (`objectidentifier` claim) rather than default `NameID`/UPN, which can change or be recycled. Always validate XML signature (via a vetted library to prevent XSW), `Issuer`, `Audience`, `Destination`, `InResponseTo`, timestamps, and assertion replay cache.
   - **Local password:** Argon2id/scrypt hash + independent MFA factors.
3. **`memberships`** — `(user_id, workspace_id, role, status, auth_policy, provisioning_source)` separating the tutor's **Independent workspace** from each **District workspace** (critical for FERPA boundaries and multi-district access).

---

## 1. Handling Email Collisions Safely

### What Counts as an Authoritative Email Claim
Before deciding how to resolve a collision, verify whether the incoming IdP actually owns that email address:

- **Google OIDC — authoritative:** `email_verified == true` **and** either an `@gmail.com`/`@googlemail.com` address **or** a Google Workspace `hd` claim matching the email's domain (and matching the district's verified domain, if it's a district sign-in).
- **Google OIDC — non-authoritative:** `email_verified == false`, or a **non-Gmail email with no `hd` claim** (an unmanaged personal Google account created using an external work address). Never let that auto-link to a domain-managed or verified account.
- **Microsoft Entra SAML — authoritative only inside allowlisted domains:** the asserted email/UPN domain must be in the **DNS-verified domain allowlist** for *that specific district connection*. If District A's tenant asserts `tutor@district-b.edu` or `tutor@gmail.com`, **fail closed**, reject login, and log a security event.

### Collision Decision Matrix

| Existing Account | Incoming Sign-In | Safe Handling | Credentials, Sessions & Data |
| :--- | :--- | :--- | :--- |
| **Unverified password signup** (`email_verified_at IS NULL`) | **Authoritative Google** or **Domain-verified Entra SSO** | **Reclaim without asking for the unknown password.** Never let an attacker's unverified stub lock out or share access with the real owner. | **Preferred: tombstone & replace** the unverified stub with a fresh `user_id` (see details below). Notify the owner out-of-band. |
| **Unverified password signup** | **Non-authoritative Google** (`email_verified: false` or non-Gmail with no `hd`) | **Block auto-link.** Direct `email_verified: false` users to verify with Google; for unmanaged external-domain emails, require a fresh email-ownership link or district SSO. | Leave stub untouched; avoid revealing account details. |
| **Verified password account** (`email_verified_at IS NOT NULL`) | **Authoritative Google** | **Step-up confirmation to link (recommended).** Bind the OIDC proof to a short-lived pending-link token and ask the user to prove ownership via **existing password (+ MFA if enabled)** or **email reset/magic link + existing MFA**. *(Lower-friction alternative: auto-link only if no MFA is enabled and no privileged/multi-district access exists—never silently bypass MFA.)* | Preserve existing verified data. Record `(google, sub, hd)`. Send immediate email alert ("Google sign-in linked"). Rotate session ID on completion. |
| **Verified password account** (using e.g. `jane@district.edu`) | **District Entra SAML SSO** (verified owner of `district.edu`) | **Controlled claim with MFA & workspace warning.** Because the district controls the mailbox/domain, link the Entra `(tid, oid)`—**but** if the account has existing MFA/passkeys, still require MFA before exposing non-district data, and warn the tutor if the account also holds independent or other-district data (offer an email-change/split option). | Preserve verified tutor records. If the district mandates **SSO-only** for `district.edu`, disable password login for that district email/context and notify before cutover. |
| **Verified account on personal email** (`jane@gmail.com`) | **District Entra SSO** (`jane@districtA.org`) | **No collision—create separate account unless explicitly linked.** Never guess-match by display name. Allow linking only when initiated from inside an already-authenticated Oakridge session (plus step-up re-auth). | One `user_id` holds both identities, but District A access still enforces District A's SSO session requirements. |
| **Existing SSO/Google account** | **New password signup** with same email | **Block duplicate creation; prevent enumeration.** Return the exact same generic UI/HTTP response as a normal signup ("Check your email to continue"). | Email the real owner: *"Someone tried to create a password account with your email, which uses Google / [District] SSO."* No password hash written; rate-limit attempts. |
| **Existing SSO account** (`District A`, stored `oid` = `111`) | **District A Entra SAML**, same email, **new `oid` = `222`** (recycled email!) | **Never auto-link.** Block and route to district admin review (offboard old tutor's District A membership; provision fresh `user_id` for `222`). | Prevents a new hire from inheriting a departed tutor's records, payouts, or other-district memberships. |
| **Existing SSO account** (`District A`) | **Different IdP** claiming same verified domain (e.g., District B SAML or Google → Entra switch) | **Fail closed** on cross-tenant mismatch. For legitimate Google-to-Entra migrations, require an **admin-configured migration mapping** keyed on verified domain + admin approval rather than ad-hoc collision linking. | Alert tenant IT/security contacts on unexpected cross-tenant claims. |

### Handling Unverified Password Signups (Pre-Account Takeover Defense)
The classic bug is flipping `email_verified = true` and attaching the Google/SSO identity while leaving the attacker's state behind. Treat any unverified password stub as **attacker-controlled**:

1. **Prefer tombstone-and-replace over scrub-in-place.** If the unverified record has zero verified/trusted artifacts, archive it as `reclaimed_unverified` (audit-only), create a clean `user_id`, and attach the verified SSO/Google identity. This eliminates the risk of forgetting a stray field.
2. **If you must preserve an admin-created resource** (for example, a district admin pre-invited `tutor@district.edu` before signup), copy over **only the admin-created pending invitation/membership**—never user-supplied data.
3. **Explicitly purge/invalidate everything from the stub:**
   - password hash and pending password-reset tokens
   - all active sessions, refresh tokens, and API keys
   - any unverified MFA factors, passkeys, recovery emails/phones, or backup codes
   - any attacker-entered profile fields, payout/bank details, or pending email-change requests
4. **Never prompt the incoming SSO/Google user to "enter the password you created."** They didn't create it, and prompting creates a denial-of-service / confusion loop.

### Transaction, Cutover & Isolation Guardrails
- **Pending-link transaction:** Store the verified incoming assertion server-side under an opaque single-use token (5–10 minute TTL, `HttpOnly`/`Secure`/`SameSite=Lax`, bound to CSRF `state`/`nonce` + PKCE or SAML `InResponseTo`). Issue **no** session until the flow completes, then rotate the session ID.
- **No SSO bypass via personal password:** For domains under a district's **"Require SSO"** policy, use email-first Home Realm Discovery to route `@district.edu` straight to Entra SSO, block password login for that domain/district context, give existing tutors advance notice to migrate independent work to a personal email, and maintain a dedicated **non-SSO break-glass district admin account** protected by phishing-resistant MFA + alerting.
- **Audit & notifications:** Emit immutable audit events (`user_id`, `district_id`, `event`, `provider`, `issuer`, `oid`/`sub`, `ip`, `outcome`, `reason_code`) and email alerts on reclamation, new identity links, password disabling, and blocked cross-tenant attempts.

---

## 2. Security Settings Page Structure

Use a **left sticky section nav** on desktop (stacked cards on mobile), opening with a **compact factual summary** instead of a gamified "security score."

```text
Security Settings
├── Status Summary & Action Banner (only shows alerts that need action)
├── 1. Passkeys
├── 2. Linked Sign-In Providers & Password
├── 3. Two-Factor Authentication (MFA)
├── 4. Multi-District Access
├── 5. Active Sessions & Devices
└── Recent Security Activity (compact tail + link to full log)
```

### Section-by-Section Spec

#### Status Summary & Action Banner (Top)
- Three concrete facts: **Sign-in methods** (*Passkey + 2 SSO providers*), **MFA status** (*Authenticator app active* / *Managed by District SSO*), **Active scope** (*2 districts · 3 sessions*).
- Contextual banners only when actionable (e.g., *"Northside ISD requires Entra SSO by Jan 15"*, *"Only 1 sign-in method configured—add a backup"*, or *"District B requires MFA for local access"*).

#### 1. Passkeys
- **Purpose:** Fast, phishing-resistant sign-in for Oakridge local/independent access.
- **Rows display:** Editable device label (*"MacBook Pro — iCloud Keychain"*, *"YubiKey 5C (Backup)"*), **Synced vs. Device-bound / Hardware key** badge (important if a district disallows synced passkeys), date added, and last used.
- **Actions:** **Add a passkey**, **Rename**, **Remove** (step-up re-auth + lockout guard).
- **Important clarity note:** State explicitly that an Oakridge passkey **does not bypass district-enforced Entra/Google SSO** for that district's workspace. Encourage registering ≥2 passkeys or keeping a recovery method; handle unsupported-browser/cancelled WebAuthn ceremonies inline without alarming error copy.

#### 2. Linked Sign-In Providers & Password
Show *every* door into the account in one scannable group:
- **District Entra SAML SSO (one row per district connection):** District name, verified email, Entra tenant badge, status (*Linked & Verified* / *Required by district* / *Re-verify needed*), linked date, last sign-in. Actions: **Link**, **Re-verify**, **Unlink**.
- **Google Sign-In:** Clearly badge **Personal Google (`@gmail.com`)** vs. **Google Workspace (`district.edu`)** so users never confuse them. Same metadata and actions.
- **Email & Password:** Needed explicitly for migrated tutors—states *Active*, *Not set*, or *Disabled by [District] SSO policy*. Actions: **Set / Change password**, or **Remove password** (enabled only when another verified sign-in method exists).
- **Lockout & policy rules:** Never show silent dead buttons. If **Unlink** or **Remove password** is blocked, disable it with plain-language inline copy explaining why (e.g., *"Your only remaining sign-in method"* or *"Required for Northside ISD—leave Northside ISD under Multi-District Access to unlink"*).

#### 3. Two-Factor Authentication (MFA)
- **Critical separation:** Label **Oakridge Account MFA** (protects password/independent sign-ins) separately from **District IdP MFA** (enforced inside Microsoft Entra or Google Workspace before Oakridge is reached), plus an **Effective Policy** summary naming any district that imposes requirements.
- **Supported methods:**
  - **Passkey / Security key** — cross-referenced directly to Section 1 (*"Already satisfies phishing-resistant MFA for Oakridge sign-ins"*—never force duplicate registration).
  - **Authenticator app (TOTP)** — QR/manual key setup, label, last used, **Rotate / Remove**.
  - **SMS** — only shown if no joined district bans SMS; otherwise show *"Disabled by [District] policy"* rather than hiding why it's missing.
  - **Recovery codes** — show **remaining count** (e.g., *7 of 10 remaining*) and generation date; **Regenerate** warns that old codes stop working immediately; display codes **once** at creation (Copy / Download / Print)—never redisplay stored codes later.
- **Lockout guard:** Cannot disable the last MFA factor while any active membership requires MFA. Offer a *"Sign out other devices"* checkbox when removing/resetting an MFA factor.

#### 4. Multi-District Access
This is the table that makes multi-tenant behavior understandable. Visually separate **Independent (Personal) Workspace** from **Managed School Districts**.
- **Per-row fields:**
  - District name & verified domain (`Northside ISD · northside.edu`)
  - Role & status (*Tutor · Active*, *Pending invite*, *Suspended / Offboarded*)
  - Sign-in policy badge (*Entra SSO required · 12h session* / *Google or Password + MFA*)
  - **Current session unlock state** (*Unlocked in this session* vs. *Sign in via Entra SSO to open*—explains upfront why switching districts may prompt for SSO)
  - Expandable **"What this district controls & sees"** disclosure (e.g., *Admins manage your Northside access and session logs; they cannot view your independent clients or other districts*).
- **Actions:** **Open / Switch**, **Verify SSO now**, **Accept / Decline invite**, **Leave district** (destructive confirmation explaining lost district access and whether a district-only SSO link will be detached; clarifies SCIM-managed rows if an admin re-provisions on sync).
- **Separation escape hatch:** Subtle helper link—*"Using a district email for independent work? Switch your personal login email"*—giving tutors a clean way to untangle personal vs. district control.

#### 5. Active Sessions & Devices
- **Per-session rows:** Browser/OS, approximate city/region (never claim street accuracy), created time, last active time, **`This session`** badge.
- **Multi-district tags (essential):** Auth method used (*Entra SSO — Northside*, *Passkey*, *Password + TOTP*), **which districts are unlocked** in that session, and **remaining session lifetime** where a district enforces a shorter TTL.
- **Actions:**
  - **Sign out** (single other session) — **allow immediately without step-up re-auth** for fast containment if compromised. Clarify honestly that signing out of Oakridge does **not** end the user's global Microsoft 365/Google session.
  - **Sign out all other sessions** — keeps current session alive; confirm before executing.
  - **Inline "Don't recognize a session?" guide** pointing to: revoke session → rotate credentials/MFA/SSO → contact Oakridge or district IT.
- **Recent Security Activity tail:** Last 5–10 events (passkey added, SSO linked, MFA reset, blocked policy attempt, new-device login) with a link to full history.

### Cross-Cutting Guardrails
- **Fresh re-authentication (`sudo` mode, 5–10 min TTL):** Required for credential, passkey, SSO-link, MFA, recovery-code, and leave-district mutations. For **passwordless/SSO-only users**, re-auth must work via **passkey or fresh IdP assertion** (OIDC `prompt=login` / SAML `ForceAuthn="true"`, verifying the returned `auth_time`/`AuthnInstant` server-side)—never trap them on a password prompt.
- **Conflicting district policies:** Enforce the **strictest rule per district context** (e.g., District A's 8-hour TTL forces Entra re-auth *only* to open District A, rather than logging the tutor out of their independent workspace or District B).
- **Server-side invariants & alerts:** Enforce "cannot remove last sign-in method," "cannot remove required district SSO while holding membership," and "cannot drop below required MFA" on the **backend**, not just in disabled UI controls. Send out-of-band email alerts and write immutable audit entries on every change.
- **Accessibility:** Keyboard-reachable controls, descriptive disabled states (`aria-describedby` pointing to the policy reason), `aria-live` announcements for passkey/revocation states, and text labels alongside every status badge (no color-only meaning).

---

### Key Architecture Decision to Lock Early
Decide explicitly whether Oakridge uses **(A) one global `user_id` with strictly scoped per-district memberships** (recommended for cross-district tutors who want one dashboard, paired with per-context SSO session claims and district-scoped deprovisioning so District A offboarding never deletes independent or District B data) or **(B) separate accounts for district-managed identities** (simpler when a district's FERPA/DLP contract demands full lifecycle ownership over the entire user account). If districts vary, default to **A** and offer the clear separation flow in Section 4 for tutors whose districts mandate **B**.
