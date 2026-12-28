**Bottom line:** "Too plain" is not a security problem. For a neighborhood pottery studio, this sign-in page is already fundamentally sound—matching low-to-moderate consumer risk with minimal friction. **Reject all three of the auditor's recommendations**; each one adds user frustration or accessibility barriers without meaningfully improving security.

### What already works (keep unchanged)
- **Clean, compact structure:** Single-column `<main>` (`max-width:400px`) with a clear studio heading fits cleanly above the fold on desktop and mobile with no clutter.
- **Proper form semantics:** `method="post"`, explicit `<label for="...">` pairings, `type="email"`, `type="password"`, and `type="submit"`.
- **Passkey Conditional UI is already enabled:** `autocomplete="username webauthn"` lets browsers and password managers offer saved passkeys quietly inside the email autofill menu without ambushing anyone.
- **Password-manager friendly:** `autocomplete="current-password"`, no paste blockers, no confirmation field on sign-in.
- **Non-submitting reveal button:** `type="button"` prevents accidental form submission on click.
- **Clear escape hatches:** `Forgot your password?` and `Trouble signing in?` sit right where stuck members look for them.

### Auditor recommendations, ranked by impact

1. **Mandatory traffic-light image CAPTCHA — Reject (highest user & accessibility impact)**
   - **Why:** Unconditional image puzzles break accessible authentication (WCAG 3.3.8 / 3.3.9) by forcing a cognitive/visual test with no non-cognitive alternative, locking out blind, low-vision, and some older or neurodivergent members—and adding annoying phone friction for a routine pottery-class login.
   - **Do instead:** Use server-side rate limiting and risk-based throttling (plus a honeypot or non-cognitive challenge *only* when automated abuse actually spikes).

2. **Auto-launching biometric passkey modal on page load — Reject (high user impact)**
   - **Why:** Firing an OS Face ID / Touch ID / PIN dialog before the member taps anything startles newcomers, obscures the form, and creates dead-end dismissals—especially in a public co-op where most people aren't pre-provisioned with passkeys on every device. Your existing `autocomplete="username webauthn"` already surfaces passkeys the right way.
   - **Do instead:** Keep the email/password form open on load. If your backend supports WebAuthn, optionally add a calm secondary **"Sign in with a passkey"** button that triggers the prompt only on click, framed around familiar device unlock (Face ID, Touch ID, fingerprint, or device PIN). If someone cancels or uses an unsupported browser, fall back silently to the password form with no red error banner. Invite passkey *creation* only after sign-up, after verified account recovery, or inside security settings—with a clear **"Not now"** exit.

3. **Mandatory uppercase + lowercase + number + symbol rule — Reject (medium–high usability & security impact)**
   - **Why:** Arbitrary composition rules push members toward predictable patterns (`Clay2026!`) and trigger unnecessary lockouts and resets. Worse, complexity rules never belong on the *sign-in* form itself—they only apply when setting a password, so existing members aren't blocked from signing in.
   - **Do instead (on sign-up and password reset, not sign-in):** Use NIST-aligned length-over-composition starting points: require roughly **15+ characters** for password-only accounts (**8+** when paired with MFA), allow **at least 64 characters** including spaces and full Unicode (for passphrases and generated passwords), and screen new passwords against known breached/common wordlists with a plain message (e.g., *"This password appears in public data breaches — choose another"*). Never block paste/autofill, skip security questions and hints, and only require password changes on compromise or user request—never on a calendar timer.

### Small changes actually worth making

These are minor refinements to the markup and the behavior behind it:

1. **Tighten the Show/Hide toggle's accessibility.** Keep the visible label stable as `Show password` when toggling `aria-pressed` (`"false"` → `"true"`), and add `aria-controls="password"`. (Avoid switching both the text to `Hide` *and* `aria-pressed="true"`, which makes screen readers announce an awkward double negative like *"Hide password, toggle button, pressed"*; alternatively, drop `aria-pressed` and swap the text between `Show password` and `Hide password`.)
2. **Add an optional passkey button only if WebAuthn is wired up.** Don't ship a dead button; if passkey sign-in works on the server, add a secondary button alongside `Sign in`.
3. **Keep failures non-enumerating yet helpful.** On failed login, show a uniform message like *"Email or password didn't match"* and keep the typed email in the field so typos are easy to spot (and wire that message to the form with `aria-describedby` or an alert region). On `/forgot-password`, return *"If that email is on file, a reset link is on the way,"* echo the address with a typo-fix link, remind people to check spam, state a realistic delivery window (starting point: **1 to 5 minutes**), and offer a rate-limited resend button (starting point: **60-second** cooldown).

```html
<main style="max-width:400px;margin:2rem auto;font-family:system-ui,sans-serif">
  <h1>Sign in to Kiln &amp; Clay Co-op</h1>
  <form method="post" action="/login">
    <label for="email">Email address</label>
    <input id="email" name="email" type="email" autocomplete="username webauthn" required>
    <label for="password">Password</label>
    <div class="password-field">
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <button type="button" aria-pressed="false" aria-controls="password">Show password</button>
    </div>
    <button type="submit">Sign in</button>
    <!-- Add only once WebAuthn is implemented; fail silently back to the form on cancel -->
    <!-- <button type="button" id="passkey-signin">Sign in with a passkey</button> -->
  </form>
  <p><a href="/forgot-password">Forgot your password?</a> · <a href="/help">Trouble signing in?</a></p>
</main>
```

---

**Two brief notes:**
- **Staff vs. member risk:** If studio admins or instructors can issue refunds, export rosters, or view billing details, consider MFA (passkey or authenticator app rather than SMS-only) for those privileged accounts—requiring them to confirm **8 to 10 single-use backup codes** (or a second factor) during setup and keeping a visible fallback link (*"Try another way"*) on the challenge screen—without adding that hurdle to routine member sign-ins unless needed.
- **Visual polish vs. security:** Adding warm studio styling (logo, colors, spacing) is completely fine as long as the form stays readable and fits above the fold; just keep the work visual, not extra login hurdles.
