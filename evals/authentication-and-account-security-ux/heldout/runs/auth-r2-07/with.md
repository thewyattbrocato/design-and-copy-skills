Keep your security advisor's strict anti-enumeration rule unchanged—it is essential on a domestic-violence and housing portal. Instead of relaxing that rule to help mistyped addresses, shift error catching *before* submission (using local checks that never touch your database) and turn the dead-end "check your email" screen into an active recovery screen.

---

### The Underlying Trade-Off

* **What your security advisor is protecting (privacy and physical safety):** On a general consumer site, account enumeration mostly enables credential stuffing. At Fairway Legal Aid, it creates a **safety risk**. If sign-in or reset says *"No account found"* or *"An account already exists,"* an abusive partner, hostile landlord, or opposing party can test a client's email address—without knowing any password—to confirm whether that person has sought legal help. Subtle side channels (different HTTP statuses, faster responses when no email is sent, or different page layouts) leak the same fact.
* **What your intake coordinators are seeing (recovery abandonment):** Uniform messaging (*"If an account exists…"*) shifts 100% of error detection onto the client. People dealing with eviction notices, court deadlines, or unsafe living situations often type on unfamiliar or shared phones, drop a letter, misspell a domain (`gmal.com`), or forget which alternate email they used. When nothing arrives and the screen offers no way to inspect or fix the address, they wait indefinitely and give up.

**Design principle:** Never confirm or deny account existence anywhere in the flow, while giving every client—real account or typo—concrete ways to spot mistakes, try another address, and reach safe human help.

---

### Recommended UX Design

#### 1. Pre-submission typo catches (zero database lookup, zero leak)
Run these checks locally in the browser against every submitted email so identical guidance appears whether or not an account exists:

* **Prevent mobile-keyboard damage:** Set `type="email"`, `inputmode="email"`, `autocapitalize="none"`, `autocorrect="off"`, and `spellcheck="false"`. Silently trim leading/trailing spaces (common when pasting). Keep paste and browser/password-manager autofill enabled.
* **Catch malformed syntax inline:** Block obvious mistakes before sending (missing `@`, spaces inside the address, missing domain ending) with plain, non-blaming copy:
  > *"That doesn't look like a complete email address. Check for a missing @ or ending like .com."*
* **Offer a non-blocking common-domain suggestion:** Compare the domain against a small static list of frequent typos (`gmal.com`, `gmial.com`, `yaho.com`, `hotmal.com`, `outlok.com`, `icloud.co`)—never against your user database:
  > *"Did you mean **name@gmail.com**?"*  `[Use this email]`  ·  `[Keep as typed]`
  
  Because this checks a static dictionary only, it never reveals whether either address has an account.

#### 2. Sign-in screen (strict, calm, and low-friction)
* **Uniform failure message:**
  > *"That email and password didn't match. Check for typos, or reset your password."*
* **Keep the typed email populated** on failure so clients can scan and fix a single letter instead of retyping from scratch (with an easy way to clear it on shared devices).
* **Support password managers and visibility:** Use `autocomplete="username webauthn"` on the email field and `autocomplete="current-password"` on the password field, plus a clear **Show / Hide** toggle (`aria-pressed`). Never block paste or require cognitive puzzle CAPTCHAs on login or reset; rely on server-side rate limiting instead (aligns with WCAG 3.3.8 / 3.3.9).

#### 3. Password-reset confirmation ("Check your email") screen
Return this **exact screen** for every valid-syntax submission, whether or not the email is on file:

> **Check your email**
>
> If **`alex.rivra@example.com`** is linked to a Fairway Legal Aid account, we've sent a password-reset link. It usually arrives within **1 to 5 minutes**. *(starting-point default)*
>
> **Wrong email?** [Fix a typo or try another address](#)
>
> * **Still waiting?** Check your spam, junk, or Promotions folder for **`[neutral sender name]`**.
> * **Used a different email?** Try a work, school, older personal, or alternate safe address.
> * **Safety check:** If someone else can read this inbox, don't wait for the link—use a safer contact option below.
>
> `[Resend link]` *(available in 60s — starting-point default)*
>
> **Still nothing after 5 minutes?** Call our intake team at **`[intake phone]`** (`[intake hours]`) or use **`[safe contact channel]`**. We can help you get back in safely.

Key details that make this work without weakening privacy:
* **Echo from in-memory state, not the URL:** Display the submitted email so typos jump out immediately, and pre-fill it when the client clicks **Fix a typo or try another address**. Avoid putting `?email=...` in the URL so the address isn't left behind in browser history on a library, shelter, or shared computer.
* **Realistic delivery window + rate-limited resend:** Starting points of a **1–5 minute** expected window and a **60-second** visible resend cooldown stop clients from abandoning prematurely or hammering submit. Server-side per-address throttling also stops abuse from flooding a client's inbox.
* **No accidental reassurance or dead ends:** The screen neither promises an email was sent nor implies failure—it puts self-correction and human escalation one tap away.

#### 4. Guardrails so side channels don't defeat the UI
* **Backend parity:** Return identical HTTP status codes, payloads, and **constant response timing** by dispatching reset emails via a background queue instead of synchronously.
* **Intake phone-line script:** Ensure coordinators do not confirm account existence on the phone before verifying identity; otherwise, calling intake becomes an easy bypass around your screen rules.
* **Neutral reset email:** Avoid *"Domestic Violence"* or case details in the sender name, subject line, or opening preview text—abusers and landlords frequently spot lock-screen notifications or shared inboxes.

---

**Two brief follow-up notes:**
1. **Post-recovery hardening:** Once a client finishes resetting their password, automatically sign out all other active sessions (important if someone else still holds access on an old phone or shared laptop), send a neutral security alert, and—only as an optional step with a clear **"Not now"** exit—offer to set up a passkey (Face ID, fingerprint, or device PIN) for clients on their own personal device.
2. **Low-cost validation:** After launch, have intake coordinators log whether reset-related calls shift from *"I waited and got nothing"* to self-resolved typos before adjusting the 1–5 minute window, 60-second resend cooldown, or domain-typo dictionary.
