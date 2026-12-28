# MFA, recovery, anti-enumeration, and SSO account linking

Load this when designing MFA setup, lost-device recovery, check-email screens, OAuth/SAML email collisions, or account security settings hubs. Numbers below are starting points; organizational policies override defaults.

## Lockout-proof MFA enrollment

- **Prefer phishing-resistant factors.** Lead with passkeys/security keys and authenticator apps (TOTP) rather than SMS-only, while still giving a clear choice where organizations support multiple methods.
- **Confirm recovery before locking in MFA.** Generate single-use recovery/backup codes (typically 8 to 10 codes as a starting point) and require the person to copy, download, or print and acknowledge them — or register a second independent factor — *before* MFA activation becomes mandatory.
- **Show code status safely.** Record only how many unused backup codes remain and let people regenerate a fresh set (invalidating prior codes) after step-up re-authentication; never redisplay previously issued codes in plain text.
- **Allow multiple factors with clear labels.** Let users name each authenticator, passkey, or hardware key so they can tell a lost phone apart from a spare key when revoking one later.
- **Prevent sole-admin deadlocks in multi-user organizations.** Encourage registering at least two administrators (or a documented break-glass recovery policy) so an organization never loses access when its single owner loses a device.

## Lost-device challenge and post-recovery hardening

- **Always expose a fallback on the challenge screen.** Pair the primary MFA prompt with a visible backup link (such as "Enter a backup code" or "Try another way") so someone whose phone is dead or missing sees an immediate route instead of a dead end.
- **Lost-all-factors recovery.** When someone loses both primary factor and backup codes, never let an email-only link silently bypass MFA on high-assurance accounts, and never rely on static security questions. State the real verification path plainly (verified admin reset, support identity verification, or secondary recovery channel) without leaking account existence.
- **Harden immediately after recovery.** Once ownership is verified and the person regains access:
  - Revoke other active sessions and remove the lost factor so an attacker holding the missing device cannot stay signed in.
  - Send an out-of-band security alert to the account email/channels noting that recovery completed.
  - On high-stakes accounts (financial, clinical, payroll, admin), place a temporary cooling-off hold or extra verification gate (starting point: 24 to 48 hours) on irreversible high-risk actions such as changing payout accounts, exporting bulk data, or elevating roles.
  - Prompt immediate enrollment of a fresh passkey or MFA authenticator while the person is already focused on security.

## Anti-enumeration without leaving users stranded

- **Uniform responses.** On sign-in failure, report that the email and password do not match without naming which failed, and keep the email field populated so typos are easy to spot. On password reset or magic-link request, show the same confirmation whether or not the address is registered ("If that email is on file, a reset link is on the way"). Pair with server-side rate limiting and uniform response timing.
- **Make the check-email screen genuinely helpful.** Because uniform wording means someone who mistyped their address will not get an email, give concrete next steps right on the confirmation screen:
  - Echo the address they typed so they can spot a typo immediately, with a quick link to correct the address or use another email.
  - Remind them to check spam/junk folders and any alternate work or personal address they may have used.
  - State a realistic delivery window (starting point: 1 to 5 minutes) and provide a rate-limited "Resend link" control with a visible cooldown (starting point: 60 seconds).
  - Include a calm route to human support (`[support channel]`) if they still cannot get in.

## OAuth / SSO email collisions and pre-hijack defense

- **Match by immutable subject ID, not mutable email alone.** Store the provider's stable subject identifier (`sub`) once linked so an email change at the identity provider does not break or misroute access.
- **Handle unverified pre-hijack stubs safely.** If an unverified password account already exists for that email (someone started sign-up without proving inbox ownership) and a trusted provider returns a verified email claim (`email_verified`), invalidate the unverified password and active sessions rather than letting an attacker's pre-planted password survive alongside the victim's SSO login.
- **Never silently auto-merge onto a verified password account.** When a verified password account already exists and the person tries an unlinked OAuth/SSO provider, do not merge silently or show raw OAuth/SAML error codes. Explain clearly that this email signs in another way, have them authenticate with their existing credential first, and then offer a one-step confirmation inside the authenticated session to link the provider.
- **Scope enterprise SSO to the organization.** When a person belongs to multiple workspaces or has both personal and managed memberships, enforce SAML/OIDC SSO on the managed organization's boundary rather than locking them out of unrelated workspaces.

## Security settings hub structure

Organize security settings into predictable, scannable groups:
1. **Passkeys:** Dedicated section near the top with per-passkey cards/rows (provider or device name, added date, last used, rename, remove) plus "Add a passkey."
2. **Sign-in methods & linked accounts:** Password change/add, connected OAuth/SSO providers (showing org-enforced vs self-linked status), and explicit Link/Unlink controls.
3. **Two-step verification (MFA):** Enrolled authenticators with editable labels, remaining backup-code count, regenerate codes, and add backup factor.
4. **Active sessions & devices:** List of signed-in browsers/devices with approximate location or last active time, current-session marker, and "Sign out all other sessions."

Two safety invariants govern every edit inside this hub:
- **Self-lockout guard:** Never let someone remove or unlink their last remaining sign-in method until another verified method is active.
- **Step-up re-authentication:** Require a fresh authentication check before high-risk mutations (adding/removing MFA or passkeys, unlinking SSO, changing primary email, or regenerating backup codes).
