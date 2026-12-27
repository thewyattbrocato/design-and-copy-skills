# Session timeouts, re-authentication, and API secret lifecycle UX

Load this when designing session expiry warnings, draft-preserving re-authentication, step-up checks, or developer API key and token management screens. Numbers below are starting points; compliance requirements and organizational policies override defaults.

## Session timeouts and work preservation

Separate the two clocks clearly in behavior and wording:
- **Inactivity (idle) timeout:** Expires after no user interaction for a set window; normal user interaction or clicking "Stay signed in" resets it.
- **Absolute (overall) timeout:** Expires after a fixed period since initial login regardless of activity; requires re-authentication to reset both clocks.

Rules for humane timeout UX:
- **Warn ahead of expiration (WCAG 2.2.1).** Show an accessible, focus-managed modal dialog before the session ends (starting point: at least 2 minutes before expiry) with a clear countdown, a primary **"Stay signed in"** action that extends the session without leaving the page, and a secondary **"Sign out"** option.
- **Decouple draft autosave from the inactivity heartbeat.** Save form drafts continuously (locally or to a draft endpoint) so no typing is lost, but never let background autosave pings silently extend an idle compliance timer — only real user activity or an explicit extend click should refresh the session clock.
- **Never discard unsaved work, and obscure sensitive screens when locked.** If the timeout lapses while the person is away, keep the draft preserved (stating plainly that their draft is saved), hide or blur sensitive on-screen fields behind the re-authentication modal so passers-by cannot read private data on an unattended monitor, and return the person directly to their intact draft once verified rather than dumping them onto a blank form or home page.
- **Synchronize across open tabs.** Broadcast session extensions and sign-outs across browser tabs so clicking "Stay signed in" in one tab does not leave another tab expiring silently, and signing out in one tab immediately clears sensitive views in every other tab.
- **Keep copy calm and jargon-free.** Never expose raw HTTP status codes, stack errors, or alarmist exclamation marks. State what happened, whether work is safe, and the single next step.
- **Shared-kiosk exception.** On public or shared terminals where persisting local drafts could leak private data to the next user, warn early and state honestly that unsaved answers will clear when the session ends.

## Step-up re-authentication

- Trigger a targeted re-authentication challenge immediately before high-risk changes (payout destinations, role/admin elevation, API key creation/revocation, MFA changes, account deletion) rather than forcing short global timeouts across low-risk reading tasks.
- Accept the user's strongest enrolled factor cleanly (passkey or password/MFA) and keep them in context once verified so they do not have to repeat the action from scratch.

## API keys, personal access tokens, and rolling rotation

- **One-time secret reveal.** Display a newly created secret only once inside a visually distinct reveal banner or panel with:
  - Monospace selectable secret value and an explicit **Copy** button.
  - Polite screen-reader confirmation (`aria-live="polite"`) plus brief visual state change ("Copied") when copied.
  - Plain warning that the secret is stored hashed and will not be shown again after leaving or closing the view.
- **Masked inventory with audit metadata.** After creation, never render stored secrets in full plaintext. Show each key's name, identifiable prefix or last characters (for example `pk_live_...9a4f`), granted scope/permissions, creation date, last-used timestamp (or "Never used"), expiry date if set, and a clear **Revoke** control styled below primary safe actions.
- **Least-privilege scopes by default.** Make creating a key default to narrow, explicit resource and permission scopes (read-only vs write, specific environments or projects) with an optional expiration date rather than an all-access permanent token.
- **Zero-downtime rolling rotation.** Avoid a single destructive "Regenerate" button that breaks live production traffic immediately. Provide a rolling rotation flow:
  1. Issue a replacement key (revealed once) while keeping the previous key active for an explicit, visible grace period (starting point: 24 hours to 7 days).
  2. Show both keys clearly in the list — marking the previous key as **Expiring** with its remaining window and last-used traffic signal so engineers can confirm services migrated.
  3. Let the engineer revoke the expiring key early once traffic drops to zero, or let it expire cleanly at the end of the window.
- **Safe destructive revocation.** Require a clear confirmation naming the key and warning that requests using it will fail immediately (plus step-up auth for production secrets) before revoking an active key.
