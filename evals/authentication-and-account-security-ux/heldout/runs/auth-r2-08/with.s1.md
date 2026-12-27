Push back on all three auditor requests. For a neighborhood pottery studio (members booking classes, checking kiln schedules, or managing a modest membership profile), **"plain" is a feature, not a defect**. Adding visible friction to make a sign-in page look "more secure" hurts real members—especially on phones at the studio—without meaningfully raising security.

### What already works (keep unchanged)
- **Compact, focused layout:** Single-column `400px` form fits cleanly above the fold on desktop and mobile with no clutter.
- **Accessible labels and native input types:** Explicit `<label for="...">` bindings, `type="email"`, and `type="password"`.
- **Password-manager and Conditional UI support:** `autocomplete="username webauthn"` and `autocomplete="current-password"`, with no paste blockers, no `maxlength` cap, and no confirm-password clutter.
- **Safe reveal toggle:** `type="button"` keeps **Show** from accidentally submitting the form, and `aria-pressed="false"` sets up toggle state.
- **Clear recovery links:** `Forgot your password?` and `Trouble signing in?` sit right where locked-out members look.

---

### Auditor requests to reject (ranked by impact)

1. **Uppercase + lowercase + number + symbol rule — Reject**
   - **Never run password rules on a sign-in page.** Rejecting logins against new rules locks out existing members and leaks policy details.
   - **Even on sign-up and reset, favor length over composition.** Starting points (NIST-aligned): require **15+ characters** for password-only accounts (or **8+** when MFA is enforced), allow **at least 64 characters** including spaces and Unicode so passphrases and generated passwords work, and screen new passwords against known breached/common lists (plus obvious studio words like `kiln` or `clay`). Skip calendar-based rotation (rotate only on suspected compromise or user request) and skip security questions.

2. **Mandatory traffic-light image CAPTCHA — Reject**
   - Image puzzles create severe barriers for low-vision, screen-reader, and distracted mobile users, and conflict with accessible authentication guidance (WCAG 3.3.8 / 3.3.9) whenever there is no cognitive-test-free path.
   - On a routine pottery co-op login, bots and credential stuffing are better handled invisibly on the server with risk-based rate limiting and throttling (plus a non-cognitive check or honeypot *only* on suspicious bursts), rather than forcing every member to click traffic lights.

3. **Auto-launching biometric passkey modal on page load — Reject**
   - Popping a Face ID / Touch ID / fingerprint sheet before someone taps anything confuses newcomers, fails awkwardly on shared studio devices, and creates dead-end cancellations.
   - You already have the right pattern (`autocomplete="username webauthn"`), which lets browsers quietly surface saved passkeys inside the email autofill menu while leaving email and password open.
   - If you actually support passkeys on the backend, pair that with a calm, user-clicked secondary **"Sign in with a passkey"** button (explaining passkeys simply as your phone or laptop's fingerprint, face scan, or PIN) that falls back silently to email/password on cancel with no red error banner. Prompt passkey *creation* only after sign-up, after account recovery, or inside account settings—with a clear **"Not now"** option—never on routine sign-in.

---

### Small changes actually worth making

These minor markup edits fix real mobile and screen-reader friction without adding hurdles:

```html
<main style="max-width:400px;margin:2rem auto;font-family:system-ui,sans-serif">
  <h1>Sign in to Kiln &amp; Clay Co-op</h1>
  <form method="post" action="/login">
    <label for="email">Email address</label>
    <input id="email" name="email" type="email" inputmode="email"
           autocomplete="username webauthn"
           autocapitalize="none" autocorrect="off" spellcheck="false" required>

    <label for="password">Password</label>
    <div class="password-field">
      <input id="password" name="password" type="password"
             autocomplete="current-password"
             autocapitalize="none" autocorrect="off" spellcheck="false" required>
      <button type="button" aria-controls="password" aria-pressed="false"
              aria-label="Show password">Show</button>
    </div>

    <button type="submit">Sign in</button>
  </form>
  <!-- Add only if WebAuthn/passkeys are wired up on the backend:
  <button type="button">Sign in with a passkey</button>
  -->
  <p><a href="/forgot-password">Forgot your password?</a> · <a href="/help">Trouble signing in?</a></p>
</main>
```

- **Connect the Show toggle cleanly:** Adding `aria-controls="password"` and `aria-label="Show password"` tells screen-reader users *what* the button reveals. Keep the label fixed while flipping `aria-pressed` (`"false"` ↔ `"true"`), **or** if your JS swaps the visible text between `Show` and `Hide`, remove `aria-pressed` so assistive tech does not announce `"Hide, pressed"`.
- **Prevent mobile autocorrect mishaps:** `autocapitalize="none" autocorrect="off" spellcheck="false"` stops phones from rewriting emails or mutating revealed passwords.
- **Keep `webauthn` honest:** Only retain the `webauthn` token (and add the optional passkey button) if the backend and conditional-mediation JS actually support passkeys; otherwise simplify to `autocomplete="username"` until you ship them.
- **Pair the form with calm recovery behavior:** On failed sign-in, use a uniform message (`"Email or password didn't match"`) and keep the email field filled so typos are easy to fix. On `/forgot-password`, use uniform anti-enumeration wording (`"If that email is on file, a reset link is on the way"`), echo the address they typed with a typo-fix link, mention checking spam/alternate addresses, give a starting delivery window (**1–5 minutes**), a **60-second** resend cooldown, and a route to `[studio support email or front desk]` through `/help`.

---

*Note 1 — Match MFA to roles:* Everyday studio members generally do not need mandatory MFA. For studio **admin/staff** accounts that manage payments, rosters, or schedules, require or strongly offer an authenticator app or passkey—confirming **8–10 single-use backup codes** before activation and keeping **at least two admins** so one lost phone cannot lock out the co-op.

*Note 2 — Fix "too plain" with design, not friction:* If leadership wants the page to feel more welcoming or unmistakable, add Kiln & Clay Co-op branding, warm spacing, clear focus outlines, and generous mobile tap targets in CSS—keep the authentication flow itself just as simple.
