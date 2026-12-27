# Passkeys, passwords, and accessible authentication

Load this when designing or reviewing sign-in screens, registration policies, passkey adoption, verification codes, or WCAG 3.3.8 / 3.3.9 compliance. Numbers below are starting points; a compliance policy, design system, or platform guideline overrides defaults.

## Passkey sign-in (Conditional UI)

- **Keep standard login open on load.** Render the identifier field with `autocomplete="username webauthn"` (and `current-password` on the password field) so browsers and password managers offer saved passkeys quietly inside the autofill menu.
- **Offer an optional calm button when helpful.** A secondary "Sign in with a passkey" button works well alongside email/password for browsers or people who expect an explicit trigger, without hiding or disabling the password form.
- **Never auto-fire modal prompts on page load.** Launching an OS biometric sheet before the person taps anything surprises newcomers and creates dead-end dismissals.
- **Silent fallback on cancel or lack of support.** If the person cancels the device prompt or their device lacks passkey support, return quietly to the standard form with no red failure banner.
- **Use familiar mental models.** Explain passkeys as signing in with the device unlock they already use (Face ID, Touch ID, fingerprint, or device PIN) rather than cryptographic jargon.
- **Keep sign-in views compact and scannable.** Fit the heading, identifier/password fields, Show/Hide toggle, primary Sign in button, passkey option, and recovery/support links cleanly above the fold on standard desktop screens without vertical clipping or promotional clutter.

## Passkey creation and management

- **Prompt in account-management mindsets.** Invite passkey creation right after registration ("piggyback" step), immediately after verified account recovery, or inside security settings. Always provide a clear "Not now" skip.
- **Avoid mid-task interruption.** Never interrupt payment, form submission, or every routine sign-in with a blocking passkey nudge.
- **Give clear handshakes.** Briefly explain what the browser or OS dialog is about to ask before opening it, and confirm plainly once saved.
- **Support multiple passkeys.** Let people register both synced passkeys (cloud keychain/password manager) and device-bound security keys, and manage them in a dedicated **Passkeys** section with individual rows or cards showing provider/device label, creation date, last-used date, rename, and remove controls.

## Passwords (NIST-aligned usability)

- **Length over composition.** Starting points: require at least around 15 characters for password-only accounts, or at least 8 characters when MFA is enforced. Allow at least 64 characters (more is fine) and accept spaces plus full printable ASCII and Unicode so passphrases and generated secrets work.
- **Drop arbitrary complexity rules.** Do not demand uppercase + lowercase + number + symbol combinations; they nudge people toward predictable patterns and trigger frustration.
- **Screen against breach lists.** Check new passwords against known compromised, common, and context-specific wordlists, explaining the rejection plainly ("This password appears in public data breaches — choose another").
- **No periodic rotation or security questions.** Require password changes only on breach evidence, suspected compromise, or user request — never on a calendar timer. Drop password hints and knowledge-based security questions.
- **Always allow paste, autofill, and visibility.** Never attach `onPaste` blockers on password or confirmation fields, avoid double-entry confirm-password fields when a visible Show/Hide toggle (`aria-pressed`) lets people inspect what they typed, and keep `autocomplete="new-password"` / `autocomplete="current-password"` intact.

## Accessible authentication (WCAG 3.3.8 / 3.3.9)

- **Do not require unaided memory or puzzles.** Any step asking someone to remember a secret or transcribe a code must support assistive entry (paste, password managers, browser autofill) or offer a cognitive-test-free route such as passkeys or magic links.
- **Avoid blocking CAPTCHAs.** Replace visual puzzle or distorted-text gates on login with risk-based server throttling, honeypots, or non-cognitive verification; never force a mandatory image puzzle onto a routine sign-in form.
- **Paste-friendly verification codes.** Default to one text field with `inputmode="numeric"` and `autocomplete="one-time-code"`. If a design system requires individual digit boxes, handle pasting the entire code into any box cleanly, allow Backspace editing, and avoid auto-submitting on the final digit in a way that locks out fixing a slip.
