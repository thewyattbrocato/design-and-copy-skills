### The Underlying Trade-Off

Your security advisor is right to hold the line on **anti-enumeration** — and at Fairway Legal Aid, the risk goes beyond generic phishing or spam. In domestic-violence (DV) and housing cases, merely confirming that an email address has an account can expose a client to physical danger or retaliation. An abusive partner or hostile landlord who guesses a client's email could probe the login or reset form to learn that the person is seeking legal help.

The trade-off is that **removing account-existence feedback also removes the client's typo detector.** When a stressed client enters `j.doe@gmal.com` or an alternate address, a silent uniform message gives them no signal that anything went wrong, so they wait, lose trust in the portal, and abandon intake.

The right fix is **not** to soften anti-enumeration. It is to keep server responses completely uniform while shifting typo recovery **client-side (before submit) and onto the confirmation screen (after submit)** — helping real clients catch their own mistakes without the server ever revealing whether an email is on file.

---

### Recommended UX Design

#### 1. Sign-in screen
- **Uniform failure copy:** `"That email or password didn't match. Check your spelling and try again."` Never say `"No account found"` or `"Wrong password."`
- **Keep the typed email populated** after a failed attempt so clients can spot a typo immediately instead of retyping from scratch.
- **Prevent mobile typing errors & preserve assistive entry:**
  - Use `type="email"`, `autocomplete="username webauthn"`, `autocapitalize="none"`, `autocorrect="off"`, and `spellcheck="false"` so phones do not auto-capitalize or autocorrect email addresses.
  - Keep paste and password managers enabled on all fields, and include a visible **Show / Hide** password toggle (`aria-pressed`).
  - Avoid image/puzzle CAPTCHAs that block stressed or assistive-tech users; rely on server-side rate limiting instead.
- **Carry the typed email into recovery:** Clicking `"Forgot password?"` can pass whatever the client just typed straight into the reset field client-side (zero server lookup, zero leak).

#### 2. Password-reset request screen
- **Zero-leak client-side checks before submit:** Because these inspect only the characters typed — never the account database — they catch most real typos without disclosing account status:
  - **Format validation:** Catch missing `@`, stray spaces, or trailing dots (e.g., `"Check the email format — for example, name@example.com."`).
  - **Non-blocking common-domain typo nudge:** Flag obvious misspellings of major providers (`gmal.com`, `gmial.com`, `yaho.com`, `outlok.com`, `hotnail.com`, `iclould.com`) with a one-tap suggestion: `"Did you mean gmail.com?"` + **`Use gmail.com`** button. Keep it dismissible so unusual legitimate domains can still submit.
- **Clear expectation setting on the button:** Label the submit button `"Send reset link"` (avoid vague labels like `"Submit"`).
- Skip a redundant `"Confirm email"` second input — on mobile under stress it adds friction and often gets pasted blindly. Echoing the address prominently on the next screen works better.

#### 3. "Check your email" confirmation screen *(the main recovery fix)*
Return this **exact** screen — same layout, copy, timing, and button state — whether or not the email has an account. *(Values like delivery window and cooldown below are starting-point UX defaults; adjust if your infrastructure requires different numbers.)*

```text
Check your email

If that email is on file, we sent a password-reset link.
It usually arrives in 1 to 5 minutes.

You entered: jane.doe@gmal.com
[Fix typo or try a different email]

Not seeing it after 5 minutes?
• Check the address above for a typo.
• Look in Spam, Junk, or Promotions for an email from [neutral sender name].
• Try another email address you may have used (personal, work, or backup).

[Resend link]  (available in 60s)

Still stuck? Call or message an intake coordinator: [intake phone] ([office hours]).
Please don't send case details by email.
```

Why each piece matters:
- **Prominent address echo + one-tap edit:** Displaying what the user just typed reveals nothing from the database, yet lets clients spot `gmal.com` or a missing character instantly. Clicking `"Fix typo or try a different email"` returns them to the form with that text pre-filled and focused for quick editing.
- **Realistic delivery window (`1 to 5 minutes`, starting point):** Eliminates open-ended waiting and gives clients a clear moment to act on the checklist or call for help.
- **Rate-limited `"Resend link"` with visible cooldown (`60 seconds`, starting point):** Absorbs anxious repeat clicks without spamming inboxes — and runs the exact same 60-second timer for unregistered emails so the UI cannot leak account status.
- **Calm, concrete human fallback:** Instead of abandoning intake, clients know exactly when to stop waiting and how to reach a real coordinator without putting sensitive facts in email.

#### 4. Post-recovery hardening *(for clients who do get in)*
Once a client resets their password via a valid link:
- **Revoke other active sessions** immediately so an abusive partner or shared device cannot stay logged in.
- Send a neutral security confirmation email (`"Your password was changed"` — no legal-aid case details).
- Optionally offer a non-blocking prompt to add a **passkey** (explained simply as Face ID, fingerprint, or device PIN) with a clear `"Not now"` skip, making future sign-ins typo-proof for returning clients.

---

### Two Brief Notes

1. **Close side channels that defeat uniform copy:** Dispatch reset emails asynchronously so response times match on hit and miss, apply uniform server-side rate limiting, and make sure **account creation / sign-up** also avoids `"That email is already registered"` (otherwise an adversary can enumerate accounts there instead).
2. **Protect DV inbox privacy in the email itself:** Use a neutral sender name and subject line (no `"domestic violence"`, `"housing eviction"`, or case references visible on lock-screen previews), and **do not** send `"No account exists"` emails to unregistered addresses — on a shared or monitored inbox, that both reveals non-existence and can alert an abuser that someone tried to contact legal aid.
