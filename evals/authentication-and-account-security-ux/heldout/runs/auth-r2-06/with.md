### Decision 1: Passkey enrollment timing

**Pick (b) and (c). Drop (a) and (d).**

| Placement | Verdict | Why (for Brookside Permits) |
| --- | --- | --- |
| **(a) Right before "Pay permit fee"** | **Drop** | Interrupts a high-stakes, time-sensitive task. Contractors and homeowners at checkout want to finish payment and submit the permit—and may be on a shared office computer or job-site tablet without their preferred passkey device handy. Blocking here causes frustration, dismissals, and abandoned payments. |
| **(b) Immediately after creating a new portal account** | **Pick** | Natural "piggyback" moment when users are already in an account-setup mindset with zero permit work in progress. Explain it in everyday terms (Face ID, Touch ID, fingerprint, or device PIN), briefly preview what the OS/browser prompt will ask before opening it, never auto-fire WebAuthn on page load, and include a clear **Not now** skip. |
| **(c) Right after forgotten-password recovery** | **Pick** | Highest-intent moment: the user just felt the friction of resetting a password and understands why device unlock is easier. Pair it with post-recovery hardening: revoke other active sessions, send an out-of-band recovery alert email, and offer passkey setup immediately with a **Not now** exit (plus keep any MFA intact—don't let an email-only reset bypass MFA on higher-assurance accounts). |
| **(d) Mandatory modal on every password sign-in** | **Drop** | Forces friction onto routine sign-ins and locks out legitimate situations (older browsers, shared contractor office PCs, or homeowners on public computers). Repeated nagging trains users to work around security or share credentials. |

**Where else passkeys should live (instead of nagging modals):**
- **Sign-in screen:** Keep standard email/password fields openly visible with `autocomplete="username webauthn"` (Conditional UI) and an optional calm **Sign in with a passkey** button. Never auto-launch a biometric prompt on load, and fall back silently to password if cancelled or unsupported.
- **Account Security Settings hub:** Provide a dedicated **Passkeys** section where contractors and homeowners can add multiple passkeys (e.g., synced phone passkey + office computer or hardware key), view device/provider label, created date, and last-used date, rename or remove entries, and prevent removing the last remaining sign-in method.

---

### Decision 2: 30-minute inactivity timeout on 45+ minute permit applications

Separate compliance session tracking from draft persistence so a city-mandated idle limit never erases a contractor's work—and autosave never defeats the idle clock.

#### 1. Separate the session clocks and decouple autosave
- **Inactivity clock (30 minutes, city-mandated):** Resets **only** on real user interaction (typing, field changes, section navigation, clicks) or clicking **Stay signed in**. Active contractors working straight through a 45+ minute application should never hit an idle timeout.
- **Absolute clock (if mandated, e.g., `[city absolute session limit]`):** Runs from initial sign-in regardless of activity; if policy enforces one, word it separately from idle expiry and require re-authentication to reset both clocks.
- **Continuous draft autosave:** Save permit sections automatically (starting-point default: debounced a few seconds after edits, plus on field blur and section changes) to a server-side draft endpoint, with a quiet status line showing the last saved time (e.g., *"Draft saved at 2:14 PM"*).
- **Critical rule:** Background autosave pings **must not** refresh the 30-minute inactivity heartbeat or extend the session token. An unattended tab left open at minute 29 must still expire on time at minute 30.

#### 2. Pre-expiry warning (at minute 28 of inactivity)
- **Lead time:** Starting-point default of **2 minutes before expiry** (satisfies WCAG 2.2.1 warning/extend expectations; adjust to 3–5 minutes only if city policy or accessibility testing calls for more).
- **Behavior:** Open an accessible, focus-managed dialog showing a clear countdown, stating that the permit draft is already saved, and announcing milestone updates politely to screen readers without spamming every second.
- **Actions:**
  - Primary: **Stay signed in** — extends the idle session immediately and returns keyboard focus to the exact field the user left.
  - Secondary: **Sign out** — ends the session immediately while leaving the server-side draft safely stored under the account.
- **Copy tone:** Calm and plain—no raw HTTP status codes (`401`/`419`), stack traces, or alarmist punctuation. For example:
  > *Your session will end in 2:00 due to inactivity. Your permit draft is saved through Section 3 (2:14 PM).*

#### 3. Expired session behavior (at minute 30 without response)
- **Obscure sensitive content immediately:** Replace, hide, or heavily blur the application behind the re-authentication gate so passers-by at an unattended desk, office, or permit counter cannot read applicant details, addresses, license numbers, or uploaded plans.
- **Preserve the draft intact:** Rely on the pre-expiry server-side autosave, keeping any final unsynced keystrokes only in temporary memory until re-authentication succeeds—never flush them by extending an expired session token.
- **Re-authenticate in place:** Show a calm prompt stating what happened, that the draft is safe, and the single next step (no raw errors). Example:
  > *Your session ended after 30 minutes of inactivity. Your permit draft is saved. Sign in to pick up where you left off.*
- **Restore exact context:** Keep the user's email/username pre-filled on the re-auth modal, accept their enrolled sign-in method (passkey or password/MFA, without auto-firing WebAuthn on render), and return them directly to the **exact section and intact draft** once verified—never redirect to the dashboard or a blank application.
- **Synchronize across browser tabs:** Contractors often open zoning maps, fee schedules, or a second permit in another tab. Broadcast extensions, expirations, and sign-outs across tabs so clicking **Stay signed in** in one tab keeps the others alive, and signing out or expiring in one immediately obscures sensitive views in all tabs.

#### 4. Public / shared kiosk exception
If homeowners submit permits from public library terminals or a city-hall permit-counter kiosk, **do not persist local browser drafts (`localStorage` / `IndexedDB`)** where the next visitor could see private data. Rely exclusively on server-side drafts tied to the authenticated account, warn early, and state plainly that unsaved on-screen entries clear when the session ends.

---

**Notes:**
1. If Brookside Permits wants extra verification right before **Pay permit fee**, trigger a **step-up re-authentication** check using an *already-enrolled* factor (passkey or password/MFA) rather than prompting passkey *enrollment*, and keep the completed permit and fee summary intact afterward.
2. Confirm with city IT/legal whether there is also a mandatory absolute session limit (`[city absolute session limit]`) and which contact channel (`[permit support phone/email]`) to show on locked or recovery screens.
