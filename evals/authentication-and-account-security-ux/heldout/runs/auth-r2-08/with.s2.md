Your current sign-in page is **already structurally sound** for a neighborhood pottery studio (modest-risk consumer accounts for classes, kiln slots, and member profiles). "Plain" is not a security flaw—adding visual hurdles just to look serious makes legitimate members struggle on their phones or get locked out.

### Verdict on the auditor's three recommendations (reject all three)

Ranked by user and security impact:

1. **Mandatory traffic-light image CAPTCHA — Reject.** Routine login challenges punish everyone—especially older members, phone users, and people with visual or cognitive access needs—and fail WCAG 3.3.9 (*Accessible Authentication, Enhanced*) outright (and risk failing 3.3.8 unless you also maintain a non-cognitive alternative). Protect `POST /login` on the server instead with rate limiting and progressive backoff; only add risk-based invisible verification or a honeypot if you actually experience bot traffic.
2. **Auto-launching biometric passkey modal on page load — Reject.** Firing a WebAuthn prompt before anyone taps anything startles newcomers and creates confusing dead-end dismissals on shared or non-passkey devices. Your markup already uses the right pattern—`autocomplete="username webauthn"`—which lets browsers surface saved passkeys calmly inside autofill. If you want an explicit trigger, add an optional, user-clicked secondary **"Sign in with a passkey"** button that falls back silently to the password form on cancel or lack of support (no red error banner).
3. **Uppercase + lowercase + number + symbol password rule — Reject.** Arbitrary composition rules nudge people toward predictable passwords (`Pottery2026!`) and don't belong on a **sign-in** form at all (validating rules at login rejects existing valid passwords and leaks policy details). On **signup and password reset**, favor length over composition as a starting point: **15+ characters** for password-only accounts (**8+** if paired with MFA), **64+ characters** allowed including spaces and Unicode passphrases, screening against known breached/common passwords, no periodic calendar rotation or security questions, and full paste/autofill support.

### What already works (keep as-is)

- **Compact, focused layout:** Single-column `400px` centered `<main>` fits cleanly above the fold on desktop and stacks naturally on mobile, with a clear heading naming Kiln & Clay Co-op.
- **Proper form semantics:** `<form method="post" action="/login">`, explicit `<label for="...">` associations, `type="email"`, `required`, and a real `<button type="submit">`.
- **Password-manager and passkey hooks:** `autocomplete="username webauthn"` and `autocomplete="current-password"` support autofill, password managers, and WCAG 3.3.8 out of the box.
- **Safe toggle button type:** `type="button"` prevents accidentally submitting the form when revealing a password.
- **Visible help paths:** Both **Forgot your password?** and **Trouble signing in?** sit cleanly right below the form.

### Small changes actually worth making

1. **Fix the `Show` button's screen-reader behavior.** `"Show"` alone gives no context about *which* field it toggles, and mixing `aria-pressed` with label text that swaps (`"Show"` → `"Hide"`) causes awkward announcements like *"Hide, toggle button, pressed."* Pick one pattern—keeping the accessible name stable with `aria-pressed` (as below) or swapping `"Show password"` / `"Hide password"` without `aria-pressed`—and wire `aria-controls="password"`.
2. **Give mobile email entry a tiny boost.** Add `autocapitalize="none" spellcheck="false"` so phone keyboards don't capitalize the first letter or autocorrect studio members' email addresses.
3. **Match `webauthn` to real behavior.** `autocomplete="username webauthn"` only triggers Conditional UI if your page runs `navigator.credentials.get({ mediation: 'conditional', ... })` on load. If you don't support passkeys yet, drop `webauthn` until you do; when you add passkeys, invite enrollment right after signup, after recovery, or in account settings—with a clear **"Not now"** exit—rather than blocking routine sign-ins.
4. **Add calm visual polish—not extra hurdles.** If the page genuinely looks unfinished, move the inline `style` into a stylesheet: generous vertical spacing, comfortable tap targets (44px+ on the button and links), strong `:focus-visible` outlines, studio typography/colors, and a clean inline mark. Leave the interaction model alone.

```html
<main class="auth-card">
  <h1>Sign in to Kiln &amp; Clay Co-op</h1>
  <form method="post" action="/login">
    <!-- include your server-generated CSRF token input here -->
    <label for="email">Email address</label>
    <input id="email" name="email" type="email"
           autocomplete="username webauthn"
           autocapitalize="none" spellcheck="false" required>
    <label for="password">Password</label>
    <div class="password-field">
      <input id="password" name="password" type="password"
             autocomplete="current-password" required>
      <button type="button" aria-controls="password" aria-pressed="false">Show password</button>
    </div>
    <button type="submit">Sign in</button>
  </form>
  <p><a href="/forgot-password">Forgot your password?</a> · <a href="/help">Trouble signing in?</a></p>
</main>
```

*(Note 1: Keep sign-in and reset responses non-enumerating—"Email or password didn't match" with the typed email preserved on retry, and "If that email is on file, a reset link is on the way" paired with a realistic delivery window, spam reminder, 60-second starting-point resend cooldown, and a link to fix a typo or reach studio staff.)*

*(Note 2: On the backend, serve this over HTTPS with a CSRF token and rate limiting on `/login`, and make sure nothing attaches an `onPaste` blocker to the password field.)*
