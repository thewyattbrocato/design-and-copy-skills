---
name: authentication-and-account-security-ux
description: >-
  Use when designing, building, reviewing or fixing login, sign-in, passkey, MFA, account recovery, SSO linking,
  session timeout, or API key and token management UX, in any words - "how should passkeys work", "people lock
  themselves out of 2FA", "re-auth wipes their form", "OAuth account collision", "rotate a production API secret",
  "pass accessible authentication". Covers Conditional UI passkey autofill and enrollment timing, password and OTP
  usability without paste blocking or arbitrary character rules, backup codes and lost-device recovery,
  anti-enumeration messaging, verified SSO linking and security settings hubs, work-preserving session warnings and
  step-up re-authentication, and one-time secret reveal with zero-downtime key rotation. Not for general form
  layout or non-auth fields (form-design), dark-pattern consent flows (fair-persuasion), single-string copy rewrites
  (ux-microcopy), or backend cryptography.
---

# Authentication and account security UX

Security controls fail when an interface punishes legitimate people into insecure workarounds or locks them out of their own work. Make the safest path the lowest-friction path, never trap someone without a recovery route, and protect in-progress work whenever a session ends.

## When to use

- Designing, building or reviewing sign-in, registration, passkey, MFA, or account-recovery screens and flows.
- Structuring an account security hub (passkeys, linked SSO/OAuth providers, password/MFA, active sessions).
- Handling OAuth or enterprise SSO email collisions safely without silent account takeover or raw error codes.
- Designing session-expiry warnings, draft-preserving re-authentication, or step-up verification for sensitive actions.
- Building or auditing developer API key, personal access token, and secret-rotation screens.
- Auditing login and recovery flows for accessible authentication (WCAG 3.3.8 / 3.3.9) and password-manager support.

## When not to use

- General form layout, label placement, or non-auth input validation: `form-design` if installed.
- Deceptive sign-up defaults, dark-pattern consent nudges, or cancellation hurdles: `fair-persuasion` if installed.
- Rewriting one isolated error sentence or button label with no auth architecture change: `ux-microcopy` if installed.
- General pre-release UI sweeps, happy-path visual polish, or generic loading states: `ui-polish-pass` if installed.
- Backend cryptography, password hashing, token signing, or server-side OAuth protocol code.
- Local-only utilities, anonymous tools, or read-only public sites with no server-side accounts or sensitive data: skip login, passkeys, MFA, and inactivity locks altogether instead of inventing security theater.

An explicit product requirement, regulatory standard, existing design system, or platform convention beats every default below. If an existing sign-in or security screen is already sound, say so plainly and keep edits small; never bolt on extra hurdles to make a clean screen look "more secure." Tailor every recommendation concretely to the product's actual risk tier, user roles, and domain rather than giving generic boilerplate.

## Judgment calls

**Auth necessity and proportion.** Default: match authentication friction to actual account risk and data sensitivity. Never add accounts, MFA enrollment, passkey walls, or inactivity timeouts to local-only browser tools or anonymous public utilities. Change only when real server-side personal, financial, clinical, or organizational data needs protection.

**Passkeys and Conditional UI.** Default: keep standard email/username and password inputs openly visible on load with `autocomplete="username webauthn"` so saved passkeys surface inside browser autofill, paired with a calm, user-initiated passkey sign-in option when useful. Explain passkeys through familiar device unlock (fingerprint, face scan, or device PIN). Never auto-fire a modal WebAuthn prompt on page load; if a passkey prompt is cancelled or unsupported, fall back quietly to password or another sign-in route with zero error alarm. Change to passkey-first only in closed managed organizations where every person is already provisioned with a security key or synced passkey. See [passkeys and passwords](references/passkeys-and-passwords.md).

**Passkey enrollment timing.** Default: invite passkey creation only during high-intent account-management moments — right after registration, right after completing account recovery, or inside security settings — with a clear "Not now" exit and support for registering multiple passkeys (synced and hardware keys). Never interrupt checkout, form submission, or every routine sign-in with a blocking passkey prompt.

**Passwords, OTPs, and accessible authentication.** Default: require length rather than arbitrary character-class rules (starting points: around 15 characters for password-only accounts, or 8+ when paired with MFA), accept at least 64 characters including spaces and Unicode, screen new passwords against known breached or common lists, and drop periodic calendar rotation (rotate only on breach evidence or user request) plus security questions and hints. Never block paste, password managers, or browser autofill on password or verification-code fields, and avoid puzzle or memory CAPTCHAs that lack a non-cognitive assistive path. Use one input with `autocomplete="one-time-code"` for verification codes; if segmented boxes are required, accept a full pasted string cleanly and let people fix typos before submitting. See [passkeys and passwords](references/passkeys-and-passwords.md).

**Lockout-proof MFA and recovery.** Default: require generating and confirming single-use backup codes (with copy, download, or print controls) or registering a second backup authenticator before finalizing MFA activation. Keep a visible fallback link (such as "Enter a backup code" or "Try another way") on every MFA challenge screen, and never let an email-only reset silently bypass MFA on high-assurance accounts. For multi-user workspaces, prevent sole-admin lockouts by encouraging at least two admins or an explicit break-glass path. After verified recovery, revoke compromised sessions or lost factors, send an out-of-band security alert, invite fresh passkey or MFA setup immediately, and apply a temporary cooling-off hold or step-up check on high-risk actions (such as payout or role changes) when funds or sensitive records are at stake. See [mfa, recovery and SSO](references/mfa-recovery-and-sso.md).

**Anti-enumeration with helpful recovery.** Default: return uniform, non-enumerating messages on sign-in failure and password reset ("Email or password didn't match"; "If that email is on file, a reset link is on the way") paired with server-side rate limiting. Offset the friction by keeping the typed identifier intact on login retry and giving clear help on the check-email screen: echo the typed address with a link to fix a typo or try another email, remind people to check spam/alternate addresses, state a realistic delivery window and resend cooldown, and provide a calm route to human support. See [mfa, recovery and SSO](references/mfa-recovery-and-sso.md).

**SSO email collisions and security settings hubs.** Default: identify linked external accounts by immutable provider subject ID rather than mutable email alone, and never silently merge an unverified or unexpected OAuth/SSO login into a verified existing password account. Distinguish unverified pre-hijacked password stubs (clear or invalidate the unverified password when a verified provider claims ownership) from verified password accounts (explain plainly in non-technical language and require authenticating with the existing method before linking). Scope enterprise SSO enforcement to the organization membership so multi-org users are not locked out of other workspaces. Structure account security settings into clear sections: Passkeys (showing device/provider label, created date, last used, rename, and remove), Linked sign-in methods, Password and MFA, and Active sessions (with sign-out-other-sessions). Block removing the last remaining sign-in method unless another verified route exists, and require recent step-up re-authentication before high-risk security changes. See [mfa, recovery and SSO](references/mfa-recovery-and-sso.md).

**Work-preserving session timeouts.** Default: warn before an inactivity or absolute timeout expires (starting point: at least 2 minutes ahead) in an accessible focus-managed dialog with a one-click "Stay signed in" extend action and a "Sign out" choice. Preserve unsaved drafts through autosave or local storage, but decouple background autosave from the inactivity heartbeat so saving drafts never silently defeats compliance timeouts. If a session lapses, obscure sensitive on-screen content behind a calm re-authentication gate (no raw status codes or alarmist punctuation) and return the person directly to their intact draft once verified; synchronize sign-out and extensions across open browser tabs. Change only on shared or public kiosks where retaining local drafts would expose private data to the next person — then warn early and state clearly that unsaved work will clear on timeout. See [sessions and API secrets](references/sessions-and-api-secrets.md).

**API keys and zero-downtime secret rotation.** Default: display a newly minted secret once inside a clear one-time reveal area with an explicit Copy button, polite screen-reader confirmation ("Copied"), and an unmistakable notice that it will not be shown again. Keep existing keys masked (identifiable prefix or trailing characters only) alongside name, least-privilege scope, created/last-used timestamps, and Revoke controls. Support rolling rotation — generate a replacement key that runs concurrently with the expiring previous key during a visible grace window (starting point: 24 hours to 7 days) so teams can deploy, confirm traffic moved off the old key, and revoke it without downtime. See [sessions and API secrets](references/sessions-and-api-secrets.md).

## Common failures

- **Auto-firing a WebAuthn modal on page load and showing an error on cancel** -> use Conditional UI autofill or a calm user-clicked passkey button, with silent fallback on cancel.
- **Blocking paste, forcing uppercase+symbol+number regexes, capping length low, or forcing calendar rotation** -> generous length minimum, 64+ char ceiling, breach blocklist, full paste/autofill support, rotate only on compromise.
- **Segmented OTP boxes that break paste or auto-submit typos** -> single `one-time-code` input, or paste-aware boxes that preserve editing.
- **Enabling MFA with no backup codes, lost-device route, or sole-admin fallback** -> mandatory backup-code confirmation (or second factor) before activation, visible challenge fallback, and post-recovery hardening with high-risk holds where warranted.
- **Leaking "No account found" on login or leaving reset users staring at a dead end** -> uniform anti-enumeration wording plus concrete check-email guidance and a support route.
- **Silently auto-merging OAuth onto a verified password account, ignoring pre-hijack stubs, or showing raw error codes** -> distinguish unverified stubs from verified accounts, explain plainly, and require verified ownership before linking.
- **Wiping unsaved forms on timeout, letting autosave defeat idle expiry, or leaving sensitive data visible behind a lock** -> warn ahead with one-click extend, decouple autosave from session heartbeat, obscure locked screens, sync tabs, and return to the intact draft.
- **Showing stored API secrets in plaintext or forcing instant destructive regeneration** -> one-time reveal with copy confirmation, masked list with prefix/scope/last-used metadata, and overlapping rolling rotation.
- **Bolting login, MFA, CAPTCHAs, or timeouts onto a clean screen or local-only tool** -> affirm what works and match controls strictly to real risk.

## Output

- Deliver the requested screen, flow, critique, or decision concretely tailored to the product's domain and risk tier; follow with at most two brief notes unless asked for more.
- Rank critique findings by user and security impact, and name what already works and should stay unchanged.
- Honor any stated word, item, or format limit strictly and count to verify before answering.
- Propose concrete, clearly labeled starting-point UX defaults (such as a 2-minute warning lead time or 60-second resend cooldown) instead of leaving `[window]` blanks in a spec; reserve visible placeholders like `[support phone]` or `[compliance SLA]` strictly for unverified organizational facts, contact details, or legal commitments.

## Quick checks

- Standard login stays visible and usable without passkeys; no WebAuthn modal auto-fires on load; desktop sign-in views fit cleanly above the fold without clipping.
- Paste, password managers, and standard `autocomplete` tokens work on every password and verification-code input; no cognitive puzzle blocks accessible authentication.
- MFA activation cannot complete without saved backup codes or a second factor; every challenge exposes a fallback path; post-recovery revokes stale sessions and prompts re-hardening.
- Sign-in and reset responses prevent user enumeration while still helping real users recover.
- SSO/OAuth collisions handle pre-hijack and verified linking safely; security settings prevent removing the last sign-in method.
- Session timeouts warn ahead, allow one-click extension, decouple autosave from the idle heartbeat, obscure locked sensitive screens, sync across tabs, and preserve unsaved work.
- API secrets are revealed once with accessible copy feedback, stay masked thereafter, and support overlapping zero-downtime rotation.
- Scope matches actual risk: no invented auth friction on clean or local-only flows, and every length cap is respected.

## References

- [passkeys-and-passwords.md](references/passkeys-and-passwords.md): load when designing or auditing passkey sign-in/enrollment, password rules, accessible authentication (WCAG 3.3.8 / 3.3.9), or OTP inputs.
- [mfa-recovery-and-sso.md](references/mfa-recovery-and-sso.md): load for MFA setup, backup codes, lost-device recovery, anti-enumeration check-email flows, SSO/OAuth email collisions, or account security settings hubs.
- [sessions-and-api-secrets.md](references/sessions-and-api-secrets.md): load for session inactivity/absolute timeouts, draft-preserving re-authentication, step-up verification, or developer API key and rolling secret rotation UIs.
