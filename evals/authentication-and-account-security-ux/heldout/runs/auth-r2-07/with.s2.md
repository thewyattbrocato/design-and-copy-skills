Your security advisor’s core requirement is right for Fairway Legal Aid and should stay unchanged. The goal isn’t to weaken anti-enumeration—it’s to eliminate the silent dead end around it.

## The underlying trade-off

**Privacy & client safety vs. recovery clarity.**
- **Why account existence must stay hidden:** In a domestic-violence and housing portal, *whether someone has an account* is itself sensitive information. If sign-in or password-reset screens answer “No account found,” an abusive partner, opposing party, or landlord can probe an email address and confirm that a client sought legal aid—raising physical-safety and retaliation risks.
- **Why uniform messages strand stressed clients:** Returning `"If that email is on file, a reset link is on the way"` removes the exact signal that tells a rushed, anxious client they mistyped their address, used an alternate email, or never finished registering. Without concrete feedback or a next step, they wait indefinitely, assume the portal is broken, and abandon urgent intake.
- **Why “just email ‘no account found’” is risky here:** Moving that message from the browser to the inbox blocks web-form probing, but still sends a legal-aid email to whatever address was typed—potentially exposing the client’s outreach inside a shared, monitored, or stranger’s inbox. Keep browser responses uniform and solve typos locally instead.

---

## Recommended UX design

### 1. Sign-in screen (prevent avoidable resets)
- **Uniform failure message:** `"Email or password didn't match. Check both and try again."` Never specify which field failed.
- **Preserve typed email on retry** so a typo stays visible instead of forcing a stressed client to retype it.
- **Support assistive entry:** Keep `autocomplete="username webauthn"` / `current-password`, allow pasting, provide a Show/Hide password toggle (`aria-pressed`), and avoid visual puzzle CAPTCHAs (use server-side risk throttling instead so clients in crisis aren’t blocked).
- **Direct recovery & help links:** Place `"Forgot password?"` and a calm link to intake help (`[intake phone]`, `[support hours]`) right below the button.

### 2. Password-reset request screen (catch typos locally, never via the database)
- **Pre-fill if coming from sign-in** with the email the client already typed in that tab (no server lookup).
- **Prevent mobile mangling:** Use `type="email"`, `autocomplete="email"`, `autocapitalize="none"`, `autocorrect="off"`, and `spellcheck="false"`.
- **Client-side-only validation & typo hints:**
  - Block obvious syntax errors inline before submit (missing `@`, spaces, missing domain).
  - Offer a **non-blocking** `"Did you mean gmail.com?"` suggestion from a static local list of common domains (`gmial.com`, `yaho.com`, `hotnail.com`, `outlok.com`) with a one-tap fix—without checking whether either address exists.
- **Uniform submission behavior:** Show the exact same confirmation state regardless of account status, backed by uniform server response timing and server-side rate limiting.

### 3. Check-email confirmation screen (the main fix)
Give stressed clients everything they need to spot their own mistake and act quickly—without leaking account status:

> **Check your email**  
> If this address is linked to an account, we sent a password-reset link to:  
> **`jane.doe@gmial.com`**  
> [Edit email or try another address]
>
> *To protect client privacy, this page looks the same whether or not an email has an account.*
>
> Emails usually arrive within **1 to 5 minutes** *(starting-point default)*.  
> **[Resend link]** *(available again in 60 seconds — starting-point default)*
>
> **Not seeing it?**
> - Check the spelling above for a missing letter or wrong ending (like `.con`).
> - Check Spam, Junk, or Promotions, and search for `[sender name]`.
> - Try another email you might have used (work, school, or a secondary address).
>
> **Still stuck or need urgent help?**  
> Reach an intake coordinator at `[intake phone]` (`[support hours]`, `[alternate safe contact]`). For immediate domestic-violence safety support, `[24/7 crisis line]`.

**Why this works:**
- **Echoing the typed address** in clear, easy-to-scan text (where `l`/`1`/`i` and domain typos stand out) with a one-click edit link fixes most mistyped emails immediately.
- **Explaining the uniform message in one calm sentence** keeps clients from assuming the site failed.
- **Concrete timing + visible resend cooldown** replaces open-ended waiting and prevents anxious button-mashing from tripping rate limits.
- **Human & crisis exits** ensure urgent safety or eviction deadlines never depend on finishing an email reset.

### 4. Intake coordinator & post-recovery safeguards
- **Coordinator workflow:** When a client calls about a missing reset email, confirm spelling and check alternate emails live *without* confirming account existence until identity is verified under `[verification policy]`.
- **Post-reset hardening (after verified reset):** Revoke other active sessions (critical if a partner had access on another device) and send an out-of-band security alert to the account email; avoid interrupting an active intake form with mandatory MFA or passkey walls.

---

**Two brief notes:**
1. **Apply the same anti-enumeration rule everywhere:** Registration/new-intake checks, magic-link screens, response timing, and rate limits must match the reset screen—otherwise an attacker can probe account existence on sign-up instead.
2. **Confirm email visibility with your security advisor and DV advocate lead:** Decide whether reset emails should use `[neutral sender name]` and discreet subject lines so a lock-screen notification doesn’t reveal legal-aid outreach on a shared device, and whether to avoid sending “no account found” emails entirely.
