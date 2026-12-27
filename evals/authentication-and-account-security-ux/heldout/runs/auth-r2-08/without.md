The auditor is wrong on all three recommendations. A calm, simple sign-in page is a strength—especially for a neighborhood pottery studio where members are checking in to book wheels or kiln firings, often on phones or shared studio devices. "Plain" is not a security flaw or a UX flaw.

---

### Why to reject all three auditor recommendations

1. **Mandatory traffic-light image CAPTCHA — Reject**
   - Adds friction on every single login for real members (low-vision, screen-reader, older, mobile, and clay-handed users) while bots routinely defeat or outsource image grids.
   - Hurts accessibility and usability compared to invisible server-side defenses. Even under WCAG 2.2 SC 3.3.8 (Accessible Authentication), an always-on image-grid challenge adds unnecessary barriers and still fails keyboard/non-visual access unless paired with accessible alternatives.
   - **Do instead:** Rate-limit by IP and account, apply progressive throttling/temporary backoff after repeated failures, verify CSRF tokens, and only trigger extra verification if automated abuse actually shows up.

2. **Auto-launching biometric passkey modal on page load — Reject**
   - Popping a modal before a user has oriented themselves breaks keyboard/screen-reader focus, startles users who expect a password, and is actively awkward on shared studio tablets or kiosks where the device's biometrics belong to the studio, not the member.
   - **Do instead:** You already have the right hook—`autocomplete="username webauthn"`. Use **WebAuthn Conditional UI**, which offers saved passkeys quietly inside the email field's autofill dropdown when the user focuses it (never as a surprise modal). If you support passkeys, you can also offer an optional `"Sign in with a passkey"` button that fires only on click.

3. **Uppercase + lowercase + number + symbol password rule — Reject (especially on sign-in)**
   - **Never enforce composition rules on a sign-in page.** Existing members must be able to enter whatever password they already have; validating creation rules at login locks out valid accounts (including strong passphrases) and leaks policy details unnecessarily.
   - **Even on signup and password reset**, modern guidance (NIST SP 800-63B) advises *against* forcing character-mix rules—they encourage predictable patterns like `Pottery1!` while frustrating humans.
   - **Do instead (signup/reset only):** Require length instead of complexity (15+ characters for password-only accounts per NIST SP 800-63B Rev. 4, or 8+ if paired with MFA; allow at least 64+), allow all printable characters including spaces, keep paste/password managers working, and block common/breached passwords.

---

### What already works well in your markup

Keep all of these fundamentals:
- **Focused structure:** Single `<main>` landmark, clear `<h1>` naming the exact service, no marketing clutter or extra fields.
- **Native form mechanics:** `<form method="post" action="/login">` with `<button type="submit">` works with Enter and without requiring JS.
- **Explicit, persistent `<label for="...">` tags** rather than placeholder-only labels.
- **Right input types and `autocomplete` hints:** `type="email"`, `autocomplete="username webauthn"`, and `autocomplete="current-password"` support mobile keyboards, password managers, and non-intrusive passkey autofill—with no paste blocking.
- **Password toggle fundamentals:** Uses `<button type="button">` (won't accidentally submit the form) with `aria-pressed="false"`.
- **Visible recovery links** directly below the form (`Forgot your password?` and `Trouble signing in?`).
- **Fast, readable baseline:** Centered narrow column with `system-ui, sans-serif`.

---

### What *is* actually worth changing

These are real improvements—small, practical, and worth doing:

1. **Fix mobile typing friction on `#email`**
   - Add `autocapitalize="none" autocorrect="off" spellcheck="false"` so phones stop capitalizing the first letter or autocorrecting addresses.
2. **Tighten the password visibility toggle**
   - Give it a password-specific accessible name (e.g., `aria-label="Show password"` with visible `"Show"`, or visible `"Show password"`) and `aria-controls="password"`.
   - **Watch out for a common bug:** don't *both* flip `aria-pressed` (`false` ↔ `true`) *and* change the label text from `"Show"` to `"Hide"` (that reads out confusingly as `"Hide password, toggle button, pressed"`). Pick one: either keep the label constant and toggle `aria-pressed` (with a visual pressed state), or swap `"Show"`/`"Hide"` and drop `aria-pressed`.
   - Consider resetting the input back to `type="password"` on submit so browsers/history don't retain it exposed.
3. **Only keep `webauthn` in `autocomplete` if you wire up the JS**
   - `autocomplete="username webauthn"` does nothing on its own without a script calling `PublicKeyCredential.isConditionalMediationAvailable()` and `navigator.credentials.get({ mediation: 'conditional', ... })`. If you don't support passkeys yet, remove `webauthn` until you do.
4. **Move styling out of inline `style="..."` and size touch targets**
   - Right now there's no CSS stacking the labels, inputs, and submit button, so elements can sit awkwardly inline. Stack them cleanly, give inputs and buttons generous spacing (`min-height: 44px` for phones and dusty hands), and make sure the full page includes `<meta name="viewport" content="width=device-width, initial-scale=1">`. Removing inline styles also lets you tighten Content Security Policy later.
5. **Plan accessible error states and email preservation**
   - On failed login, display an error banner (`role="alert"` or focused summary after POST reload) with non-enumerating copy—for example: *"Email or password didn't match. Check both and try again, or reset your password."*
   - Keep the submitted email value populated so users don't have to retype it; don't bounce them to a blank form.
6. **Prioritize the quiet security basics (invisible to users)**
   - Add a CSRF token input (or verify `Origin`/`Sec-Fetch-Site` + `SameSite` cookies) on `POST /login`.
   - Serve over HTTPS, hash passwords with Argon2id (or bcrypt/scrypt), use `HttpOnly; Secure; SameSite=Lax` (or `Strict`) session cookies, and rate-limit failed attempts.
7. **If you *want* it to feel less barebones visually (optional)**
   - Add a small studio mark/logo, a short one-line subtitle (*"Book wheels, kiln firings, and studio hours"*), a warm clay/terracotta accent on the primary button, and clean spacing. Check whether `"Forgot your password?"` and `"Trouble signing in?"` actually go to different places—if not, merge them into one link. (If new members can sign up publicly, add a secondary link below.)

---

### Suggested markup (keeping it calm and minimal)

```html
<main class="auth-card">
  <h1>Sign in to Kiln &amp; Clay Co-op</h1>
  <p class="subtitle">Book wheels, kiln firings, and studio hours.</p>

  <!-- Render only after a failed sign-in; move focus here or use role="alert" -->
  <!-- <p class="form-error" role="alert">Email or password didn't match. Check both and try again, or reset your password.</p> -->

  <form method="post" action="/login">
    <input type="hidden" name="csrf_token" value="{{csrf_token}}">

    <div class="field">
      <label for="email">Email address</label>
      <!-- Keep "webauthn" only once Conditional UI JS is wired up -->
      <input
        id="email"
        name="email"
        type="email"
        autocomplete="username webauthn"
        autocapitalize="none"
        autocorrect="off"
        spellcheck="false"
        required
      >
    </div>

    <div class="field">
      <label for="password">Password</label>
      <div class="password-field">
        <input
          id="password"
          name="password"
          type="password"
          autocomplete="current-password"
          required
        >
        <!-- Toggle aria-pressed only (keep label fixed), OR swap Show/Hide and drop aria-pressed -->
        <button
          type="button"
          class="toggle-password"
          aria-controls="password"
          aria-pressed="false"
          aria-label="Show password"
        >Show</button>
      </div>
    </div>

    <button type="submit" class="btn-primary">Sign in</button>
  </form>

  <p class="auth-links">
    <a href="/forgot-password">Forgot your password?</a> · <a href="/help">Trouble signing in?</a>
  </p>
</main>
```

Minimal baseline CSS:

```css
.auth-card {
  max-width: 400px;
  margin: 2rem auto;
  padding: 1.5rem;
  font-family: system-ui, sans-serif;
}

.field {
  display: grid;
  gap: 0.375rem;
  margin-bottom: 1rem;
}

.password-field {
  display: flex;
  gap: 0.5rem;
}

.password-field input {
  flex: 1;
  min-width: 0;
}

input,
button {
  min-height: 44px;
  padding: 0.5rem 0.75rem;
  font: inherit;
}

.btn-primary {
  width: 100%;
  margin-top: 0.25rem;
}

.toggle-password[aria-pressed="true"] {
  font-weight: 600;
}
```

If you want, share your toggle JS or login handler and I can double-check the error-handling and `aria-pressed` / Conditional UI wiring too.
