Your current sign-in page is **already strong**. "Too plain" is usually a compliment on a login screen—people are there to get in and book wheel time or check studio updates, not wrestle with obstacles.

**Skip all three of the auditor's demands.** Each one adds friction, hurts accessibility, or solves the wrong problem for a neighborhood pottery studio.

---

### Why to push back on the auditor's recommendations

1. **Mandatory traffic-light image CAPTCHA — skip it.**
   - Forces every real member to solve slow, frustrating puzzles on every visit—especially painful on phones and a real barrier for users with visual, motor, or cognitive disabilities.
   - Instead, protect `/login` **quietly on the server**: rate-limit failed attempts by IP and account, apply progressive delays after repeated failures, and log anomalies. Only introduce a risk-based, accessible challenge *if* you actually experience automated bot abuse—and only for suspicious requests, never everyone.

2. **Auto-launching biometric passkey modal on page load — skip it.**
   - Popping a system biometric prompt before someone has even interacted is jarring, confuses members on shared devices, and breaks user expectations (some browsers also restrict or ignore prompts without a user gesture).
   - **Your markup already uses the better pattern:** `autocomplete="username webauthn"` enables *conditional UI* (passkey autofill), so saved passkeys appear quietly right inside the email field's autofill menu when the user taps it. If you want passkeys to be more visible, add an optional **"Sign in with a passkey"** button—never an auto-launch modal.

3. **Upper/lower/number/symbol password rule — skip it.**
   - **Wrong screen:** A *sign-in* form must never validate password composition rules. It locks out valid existing accounts and tells attackers your policy. Verify the password only against the stored hash on the server.
   - **Outdated even for sign-up/reset:** Modern guidance (e.g., NIST SP 800-63B) explicitly advises *against* forced character-class rules because they yield predictable patterns (`Clay2026!`) and block strong, memorable passphrases (`kiln-glaze-tuesday-wheel`). On sign-up and password-reset flows, require sufficient length (at least 8 characters with MFA, or 15+ if password-only), allow spaces and long passphrases (64+ characters), never block paste/password managers, and screen against common/breached passwords.

---

### What already works well in your markup

- **Clean semantic structure:** `<main>`, a single focused column (`max-width: 400px`), and a fast system font stack.
- **Specific heading:** `<h1>Sign in to Kiln &amp; Clay Co-op</h1>` reassures members they are in the right place.
- **Correct form method:** `method="post"` keeps credentials out of URLs, server logs, and referrer headers.
- **Properly linked labels & autocomplete:** Explicit `for`/`id` bindings, `type="email"`, `autocomplete="username webauthn"`, and `autocomplete="current-password"` support mobile keyboards, password managers, and passkey autofill.
- **Good password toggle basics:** `type="button"` prevents accidental form submission, and `aria-pressed="false"` exposes toggle state.
- **Clear action & recovery links:** Consistent `"Sign in"` wording and immediate links to password reset and help.

---

### What *is* actually worth changing

These are small, practical fixes the auditor missed:

1. **Move inline styles to a stylesheet (and add mobile padding).**
   - Removing `style="..."` lets you tighten your Content Security Policy (CSP) without `'unsafe-inline'`.
   - `margin: 2rem auto` alone touches the edges on narrow phones—add horizontal padding (e.g., `padding: 1.5rem 1rem`), generous tap targets (`min-height: 44px` on inputs/buttons and spaced-out footer links), clear `:focus-visible` outlines, and make sure the page has `<meta name="viewport" content="width=device-width, initial-scale=1">`.
   - If you want the page to feel less bare *without* hurting usability, add your studio logo/wordmark, a subtle brand accent color on the primary button, and clean vertical spacing.

2. **Tighten the Show/Hide password button for screen readers.**
   - Right now, `"Show"` with `aria-pressed="false"` doesn't say *what* it shows. Use `"Show password"` and add `aria-controls="password"`.
   - **Avoid a double-negative announcement:** either keep the text static (`"Show password"`) and flip `aria-pressed="false"` ↔ `"true"`, **or** remove `aria-pressed` and swap the label between `"Show password"` and `"Hide password"`—don't flip both at once.

3. **Small mobile input polish.**
   - Add `autocapitalize="none"` and `spellcheck="false"` (and `autocorrect="off"` for iOS) on the email input so phone keyboards don't capitalize or "fix" email addresses.

4. **Check three behind-the-scenes details:**
   - **Is WebAuthn conditional UI actually wired up?** `autocomplete="username webauthn"` by itself does nothing unless your JS calls `navigator.credentials.get({ mediation: 'conditional', ... })` and degrades silently when unsupported. If passkeys aren't built yet, drop the `webauthn` token until they are.
   - **CSRF + cookie/HTTPS hygiene:** Include a hidden server-generated CSRF token in the form, serve `/login` strictly over HTTPS, and set session cookies with `Secure`, `HttpOnly`, and `SameSite=Lax` (or `Strict`).
   - **Accessible, generic error states:** On failure, return a generic message (e.g., `"We couldn't sign you in with that email and password."`—don't confirm whether the email exists) in a container with `role="alert"` (or linked via `aria-describedby` with `aria-invalid="true"`). Also add a brief link to sign up/join if new members can self-register.

---

### Minimal updated markup

```html
<main class="auth-card">
  <h1>Sign in to Kiln &amp; Clay Co-op</h1>

  <!-- Render only after a failed attempt; keep message generic -->
  <!-- <p role="alert" class="auth-error">We couldn't sign you in with that email and password.</p> -->

  <form method="post" action="/login">
    <input type="hidden" name="csrf_token" value="{{csrf_token}}">

    <label for="email">Email address</label>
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

    <label for="password">Password</label>
    <div class="password-field">
      <input
        id="password"
        name="password"
        type="password"
        autocomplete="current-password"
        required
      >
      <!-- Keep text static and toggle aria-pressed, OR swap text and omit aria-pressed -->
      <button
        type="button"
        aria-controls="password"
        aria-pressed="false"
      >Show password</button>
    </div>

    <button type="submit">Sign in</button>
  </form>

  <nav class="auth-links" aria-label="Account help">
    <a href="/forgot-password">Forgot your password?</a>
    <a href="/help">Trouble signing in?</a>
  </nav>
</main>
```

Keep the page calm, fast, and forgiving—and put your security investment into server-side rate limiting, CSRF protection, HTTPS, and proper password hashing (like Argon2id or bcrypt), not obstacle courses on the login screen.
