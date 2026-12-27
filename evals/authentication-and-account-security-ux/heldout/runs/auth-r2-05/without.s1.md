Two core architectural principles drive both parts of this design for Oakridge Learning:

1. **Identity is not email.** Use an immutable internal `user_id` and key federated identities on immutable provider identifiers (`sub` for Google; `tid` + `oid` for Microsoft Entra SAML), never email strings.
2. **Account auth is separate from district tenancy.** Keep `users` / `identities` separate from `tenant_memberships` (districts + personal/independent workspace) so one district's SSO rollout or deprovisioning never hijacks or wipes a tutor's access to another district or independent tutoring.

---

## 1. Handling Email Collisions Safely

### Prerequisite Data Model & Verification Rules
* **`identities` table:** Unique constraint on `(provider, issuer_or_connection_id, external_subject)`.
  * **Google OIDC:** `provider = 'google'`, `iss = 'https://accounts.google.com'`, `external_subject = sub` (plus `hd` for Workspace domains). Always require `email_verified === true`.
  * **Microsoft Entra SAML:** `provider = 'saml'`, `connection_id = <district_conn_id>`, `external_subject = oid` (`objectidentifier` claim, **not** `NameID` if it is email-shaped or mutable UPN). Enforce DNS-TXT **domain verification** per `connection_id`, prefer SP-initiated SAML (gate or disable IdP-initiated), validate XML signature, `Issuer`, `Audience`, `Destination`, `InResponseTo`, clock skew (`NotBefore`/`NotOnOrAfter`), and cache assertion `ID` for replay protection.
* **Email normalization:** Normalize to lowercase + Unicode NFC + trim for collision checks. Do **not** strip Gmail dots or `+tags` for cross-provider merging.
* **Pending-link handoff state:** When a collision requires user verification, hold the verified IdP claims in a short-lived (10–15 min), single-use, server-side record bound to an `HttpOnly; SameSite=Lax; Secure` cookie/CSRF nonce—never in URL parameters.
* **Unverified signup hygiene:** Gate unverified password signups tightly—no district joins, no student PII, no MFA/passkey registration, no recovery-email edits, and TTL cleanup (e.g., 7–14 days).

---

### Collision Decision Matrix

| Existing Account State | Incoming Login | Safe Action | Why |
| :--- | :--- | :--- | :--- |
| **No match** on email or `(provider, sub/oid)` | Google (`email_verified: true`) or valid District SAML | Create new `user_id` with `email_verified_at = now()`, link identity, apply district membership if eligible. | Clean onboarding. |
| **Match on `(provider, sub/oid)`**, even if email changed | Google or District SAML | Sign into that existing `user_id`; update display email/UPN attribute (checking for collision with another user's primary email first). | Handles name/email changes safely without splitting accounts. |
| **Unverified email claim** (`email_verified: false` or SAML email domain **not** verified for that district connection) | Google or District SAML | **Hard reject.** Do not link, reclaim, or reveal whether an Oakridge account exists. (For Entra B2B guests using e.g. `gmail.com`, see *Multi-District Edge Case* below.) | Blocks rogue-tenant / nOAuth-style impersonation. |
| **Verified password account** | Google (`email_verified: true`) | **Require step-up proof before linking.** Prompt for existing password (+ MFA if enabled, or passkey) to attach `(google, sub)`. Wait to link until verified. *(See trade-off note below.)* | Prevents silent hijacks via recycled emails, stale non-Gmail Google verification, and unintended account merging. |
| **Verified password account** | District Entra SAML (domain **verified** for that district) | **Require step-up proof + scope disclosure before linking.** Authenticate with existing password (+ MFA/passkey), then show what the district will and won't control before binding `(saml, conn_id, oid)`. | Protects independent/multi-district tutors from having their whole account silently taken over by one district. |
| **Verified password account** where email matches, **but a *different* Entra `oid` is already linked** | District Entra SAML | **Hard block & alert District IT.** Never auto-link or overwrite. | Almost certainly a **recycled district email** (e.g., `mathtutor@district.edu` reassigned to a new hire)—auto-linking causes a FERPA breach. |
| **Unverified password signup** with **no data / no memberships** (standard pre-hijack case) | Google (`email_verified: true`) or verified-domain District SAML | **Reclaim & wipe atomically** (prefer replacing with a **new `user_id`** inside one DB transaction). Never keep attacker credentials. | Stops classic pre-account takeover attacks completely. |
| **Unverified password signup** that **has legacy data, payouts, or memberships** | Google or verified-domain District SAML | **Do NOT silently delete.** Route to a legacy verification/migration flow (email OTP + password reset/session wipe, or support/admin review). | Protects pre-enforcement legacy tutors from losing real history while still invalidating stale passwords. |
| **Incoming `sub`/`oid` already linked to a *different* `user_id`** | Any link attempt | **Fail safely.** Never silently detach or merge accounts; direct user to sign into the other account or initiate a verified merge flow. | Enforces 1-to-1 identity binding and prevents account hijacking. |

> **Policy trade-off note on Google `@gmail.com`:** For consumer B2C apps, auto-linking `email_verified: true` `@gmail.com` accounts without a password prompt is sometimes accepted *when MFA is off*. For Oakridge (student PII / FERPA / multi-district), requiring explicit existing-credential verification on first link is the safer default.

---

### Step-by-Step: Reclaiming an Unverified Password Signup (Atomic Transaction)

When a cryptographically verified federated login collides with a clean, unverified password signup:

1. **Double-check eligibility:** Confirm `email_verified_at IS NULL`, no privileged roles, no district memberships, no student records, and no payout history.
2. **Replace atomically in one transaction** (creating a fresh `user_id` is cleaner than mutating in place, because it avoids lingering foreign keys, caches, and session fixation):
   * Delete/tombstone the unverified row (preserving only a minimal anonymized audit reference).
   * Invalidate and purge **every** artifact attached to the unverified row: password hash, active sessions, refresh tokens, password-reset/email-verification/invite tokens, any MFA factors, passkeys, recovery email, and API keys.
   * Drop attacker-supplied profile fields (display name, phone, avatar, locale).
3. **Create the verified account:** Insert new `user_id` with `email_verified_at = now()`, attach `(provider, iss/conn_id, sub/oid)`, and record `unverified_signup_reclaimed_by_sso` in the audit log.
4. **Notify transparently:** Send a confirmation email (and optional first-login banner): *"An unverified password signup existed for this email. For your security, it was replaced with your verified [Google / District] sign-in, and the previous password and pending links were cleared."*

### Step-by-Step: Linking to a Verified Password Account

1. **Anti-enumeration boundary:** Only after the IdP has *already* proved control of the email, tell the user: *"An Oakridge account already exists for this email. Verify with your password to link [Google / District Name SSO]."* (Never expose account existence on unauthenticated email-lookup endpoints.)
2. **Verify existing ownership:** Require existing password (+ MFA if enrolled) or passkey. **Never** allow the incoming Google/SSO assertion to bypass existing account MFA during linking.
   * *Forgot password path:* Send a reset/verification link to the email (still enforcing existing MFA if enrolled); once verified, resume the pending link token.
3. **Show scope disclosure (for District SAML):** Clarify that linking lets them sign in with the district account and that District IT manages only their membership/data inside that district—not their personal workspace or other districts.
4. **Persist & notify:** Bind the identity, issue a fresh session (rotate session ID to prevent fixation), emit a security audit event, and send an email alert (*"Google Sign-In / District X SSO was linked to your Oakridge account"*).

### Two Important Multi-District & Reverse-Flow Edge Cases
* **Reverse collision (password signup onto an SSO-only email):** Never return *"email already exists"* to the unauthenticated caller. Show a neutral message (*"Check your email to continue, or sign in with your existing provider"*), create nothing, and email the account owner informing them of the attempt and reminding them which provider they use (and how to add a password inside Security Settings if desired).
* **Independent tutors invited to Entra as B2B guests (external email):** If an independent tutor uses `alex@gmail.com` or `alex@tutoring.org` in District A, District A cannot claim DNS ownership of that domain. Do **not** force domain-wide collision auto-takeover; either allow them to accept a district invite using their existing verified Oakridge auth (enforcing MFA/session rules scoped to District A), or link the district's B2B guest `oid` explicitly from inside an authenticated session.

---

## 2. Security Settings Page Structure

### Design Principles
* **Scope visibility:** Every section/row uses explicit badges distinguishing **`Account-wide`** settings from **`District-managed` / `Required by [District]`** rules.
* **No self-lockout invariant:** Both UI and API block removing, disabling, or unlinking the user's **last remaining sign-in method** or a **district-required SSO/MFA control** while that membership is active.
* **Step-up ("sudo") re-authentication:** Gate sensitive mutations (passkey changes, SSO link/unlink, password changes, MFA removal, recovery-code regeneration) behind recent strong auth (e.g., last 5–10 minutes).
* **One source of truth:** Keep WebAuthn credentials in one place (Passkeys & Security Keys) and cross-reference compliance from MFA rather than duplicating rows.

### Recommended Page Layout (Top-to-Bottom)

```text
Security Settings
├── Status Summary Banner (posture + district policy gaps + single next-step CTA)
├── 1. Passkeys & Security Keys       [Account-wide · Passwordless / Phishing-resistant]
├── 2. Linked SSO Providers & Password [Account-wide sign-in · District SSO rules]
├── 3. Multi-District Access          [Per-district policies, scope & admin boundaries]
├── 4. Multi-Factor Authentication    [Account-wide factors · District compliance check]
├── 5. Active Sessions & Devices      [Current session pinned · District tags · Revoke]
└── 6. Recovery & Security Activity   [Recovery email · Locked alerts · Audit preview]
```

*(Place a compact **Status Summary Banner** at the top—e.g., `"Compliant with 2 of 3 districts · Cedar Creek ISD requires MFA by Jan 15"` with one action button `[Complete MFA setup]`. Avoid gamified scores.)*

---

### Section-by-Section Specification

#### 1. Passkeys & Security Keys (`Account-wide`)
* **Purpose:** Primary phishing-resistant sign-in and MFA credential.
* **Displayed per credential:**
  * User-editable label (e.g., *MacBook Pro — Touch ID*, *YubiKey 5C*).
  * Credential type badge: `Synced passkey` vs. `Device-bound / Hardware key`.
  * Capability badge: `Sign-in & MFA` (discoverable + user verification) vs. `MFA only` (non-discoverable security key).
  * Created date, last used timestamp, and rough device/OS hint.
* **Actions:** `Add passkey` (primary button; prompt to name immediately and encourage registering a second/backup), `Rename`, `Remove`.
* **Invariants & policy handling:**
  * If a district prohibits synced passkeys (hardware-key-only policy), mark synced keys `Not accepted for [District]` without deleting them for personal/other-district use.
  * Block `Remove` if it is the last sign-in method or last compliant MFA factor for an active district.
  * Include a short note on removal: *"Removing a passkey here doesn't delete it from your device or password manager."*

#### 2. Linked SSO Providers & Password (`Account-wide`, with district badges)
* **Why structured as individual district rows:** A tutor may belong to **two** districts on Microsoft Entra, so never collapse SAML connections into a single "Microsoft" slot.
* **Rows:**
  * **Google Sign-In:** Linked email, type badge (`Personal Gmail` vs. `Google Workspace — domain.edu`), linked date, last used. Actions: `Link` / `Unlink`.
  * **District Microsoft Entra SAML SSO (one row per district):** District name, tenant email/UPN (display only; keyed on `oid`), status (`Active`, `Re-auth needed`, `Disabled by district`), linked date, last used. Actions: `Link`, `Re-verify`, or `Unlink`.
  * **Email & Password (companion row):** `Set (updated 4 months ago)` or `Not set — signing in with passkey/SSO`. Actions: `Change password`, `Set password`, or `Remove password` (allowed only if another verified sign-in method exists).
* **Invariants & edge cases:**
  * Disable `Unlink` with inline reason when it is either the **last sign-in method** (*"Add a passkey, password, or another provider first"*) or **required by a district** (*"Required for Cedar Creek ISD — leave that district below to unlink"*).
  * Clarify that unlinking an SSO provider does **not** change the account's primary notification email.
  * Linking an already-claimed `sub`/`oid` from inside Security Settings fails safely with no silent merge.
  * Emit an email alert on every link, unlink, and password add/change/remove.

#### 3. Multi-District Access (`Per-district tenancy & policy matrix`)
* **Purpose:** Answers the tutor's biggest trust question: *"What does each school district enforce, and what can their admins see or revoke?"*
* **Rows:** One row per district membership, plus an `Independent / Personal` row if applicable.
* **Displayed per row:**
  * District name + verified domain badge + `SCIM-managed` indicator (if directory-provisioned).
  * Role (`Tutor`, `Lead Tutor`, `Admin`).
  * Sign-in requirement (`Entra SSO required`, `Any verified method`, `Google Workspace preferred`).
  * MFA compliance (`Compliant — Passkey`, `Action required — due Jan 15`, `Not required`).
  * Session lifetime rule (e.g., `Re-verify every 12 hours when opening Cedar Creek rosters`).
  * Plain-language boundary line: *"Controls your Cedar Creek rosters, sessions, and audit logs. Cannot view your personal tutoring or other districts."*
* **Actions:** `Open workspace`, `Fix requirement` (deep-links to Section 1, 2, or 4), and `Leave district` (for self-managed memberships; show *"Managed by [District] IT"* for SCIM-managed rows).
* **Policy-scoping rule (call this out explicitly):** Enforce district-specific SSO/MFA requirements **at district access time** (per-workspace step-up) rather than globally locking a tutor out of unrelated personal/District B work during a new district's onboarding grace period—while clearly displaying any upcoming cutoff. When SCIM deprovisions a tutor from District A, revoke **only** `tenant_membership(District A)` and sessions holding District A scope.

#### 4. Multi-Factor Authentication (`Account-wide` + district compliance)
* **Header status:** `"2 factors configured · Satisfies all 3 districts"` (explicitly links to Passkeys above when a passkey already satisfies phishing-resistant MFA—never force duplicate WebAuthn registration).
* **Rows:**
  * **Passkeys / Security keys (cross-reference row):** Read-only summary (`2 active · counts as phishing-resistant MFA`) with `Manage in Passkeys →`.
  * **Authenticator app (TOTP):** Configured date, last used. Actions: `Set up` / `Replace` / `Remove`.
  * **SMS / Phone (if supported at all):** Recommended **off by default** for K-12 student-data protection. If allowed as a legacy fallback, mark clearly `Less secure — not accepted by [District]`.
  * **Recovery codes:** Count remaining (e.g., `8 of 10 unused`), generated date. Store **hashes only** and display plaintext **once** at generation—label action `Regenerate codes` (invalidating the prior set), plus `Download / Print` during that one-time modal.
  * **District-delegated MFA (read-only informational row):** Explains whether signing in via Entra SSO satisfies District A's MFA policy (trusting IdP `amr` / `AuthnContextClassRef`) or whether Oakridge still prompts separately.
* **Invariants:**
  * Block disabling/removing the last compliant MFA factor while any active district requires it (list which districts depend on it).
  * Disabling or resetting MFA requires step-up auth, clears trusted-device cookies, and sends an email alert.
  * A District A admin can reset District A SSO linkage or trigger district-access re-verification, **never** unilaterally strip a multi-district tutor's personal Oakridge MFA.

#### 5. Active Sessions & Devices (`Account-wide`, with district tags)
* **Current session pinned at top** with a clear `This device` badge so users don't accidentally sign themselves out.
* **Other active sessions** (sorted by most recently active):
  * Readable device/browser (e.g., `Chrome on macOS`), approximate city/region (GeoIP, labeled approximate), IP address (expandable/secondary).
  * **Auth method used** (`Passkey — MacBook Pro`, `Cedar Creek Entra SSO`, `Google Sign-In`, `Password + TOTP`).
  * **District scopes touched in this session** (compact chips: `Cedar Creek ISD`, `Independent`).
  * Created date, last active relative time, and expiration/re-auth countdown if a district enforces short lifetimes.
* **Actions:**
  * Per-row: `Sign out` (immediate server-side session + refresh-token revocation).
  * Bulk: `Sign out all other sessions` (revokes all other sessions, refresh tokens, and remembered-device trusts; sends confirmation email and suggests reviewing linked providers/changing password if unrecognized).
* **Shared-computer SSO caveat (critical for schools):** Include a concise note in the Sign Out flow/footer: *"Signing out ends your Oakridge session. On a shared school computer, also sign out of Google or Microsoft."*

#### 6. Recovery & Security Activity (Compact Footer Section)
* **Recovery email** (if distinct from primary; strictly verified before active, never populated from an unverified signup).
* **Critical security alerts** (locked ON, non-toggleable): SSO link/unlink, password changes, MFA resets, new district joins, unverified-signup reclamations, new unrecognized devices.
* **Recent security activity:** Compact preview of the last 3–5 events (with `View full activity log →`) covering sign-ins, failed link checks, district revocations (don't clutter Active Sessions with dead rows), and credential mutations—retained 30–90+ days depending on district compliance requirements.

---

### Quick Implementation Guardrails Checklist
* Rotate session IDs immediately upon login, SSO link, password reset, and privilege/district elevation.
* Enforce all invariants (`last sign-in method`, `district-required SSO/MFA`, `domain ownership`, `1-to-1 sub/oid`, `step-up freshness`) **server-side**, not just by disabling buttons in the UI.
* Rate-limit link-confirmation password attempts and email-triggered flows independently from IdP redirects.
* Verify how `idp_mfa` claims (`amr`, `AuthnContextClassRef`) and Entra `oid`/`tid` claims are mapped in your SAML integration before onboarding the first district.

If you'd like, I can turn either part into concrete API contracts / database schema DDL or an interactive reviewable HTML wireframe of the Security Settings page.
