In domestic-violence and housing legal aid, **your security advisor is right to hold the line on non-enumeration**—the goal isn't to weaken that rule, it's to replace the silent dead end around it so real clients catch mistakes immediately and never sit waiting indefinitely.

---

### 1. The Underlying Trade-off

| Priority | Security / Client Safety (Non-Enumeration) | Usability / Access to Justice |
| :--- | :--- | :--- |
| **Core concern** | Confirming whether an email has an account discloses *sensitive contact with legal aid*. | Telling everyone *"if an account exists, we sent an email"* leaves stressed clients waiting on nothing after a typo or wrong-inbox guess. |
| **Why Fairway's stakes are higher** | Beyond typical account-takeover or spam risks, account existence is a **physical- and legal-safety disclosure**. An abuser, stalker, landlord, or opposing party entering a client's email could confirm they sought DV or housing help. | Clients in crisis are often on phones, rushing, sharing devices, or juggling multiple emails (e.g., a new private address). Abandonment means missed deadlines, lost housing, or delayed safety planning. |
| **Typical shortcut—and why it breaks here** | Lower-risk consumer apps sometimes reveal "no account found" on password reset, or send an unregistered-email notice saying "click here to sign up." | Disclosing on screen breaks DV safety. Even emailing an unregistered address saying *"no account with Fairway Legal Aid"* risks harassment or outing someone if an abuser or partner checks that inbox. |

**Bottom line:** The web portal should never leak account status based on a database lookup. Instead, it should fix the problem using **input-only feedback** (which reveals nothing about who has an account), **clear time bounds**, and **actionable recovery paths**.

---

### 2. Practical UX Design (Zero Enumeration Risk)

#### A. Catch typos *before* and *at* submission (client-side only)
These checks run purely on the text the user typed—identical for registered and unregistered emails—so they leak nothing about the database.

- **Prevent mobile keyboard mangling:** Set `type="email"`, `autocomplete="email"`, `autocapitalize="none"`, `autocorrect="off"`, and `spellcheck="false"` on email fields.
- **Suggest fixes for common domain typos (non-blocking):** If someone types `gmal.com`, `gmial.com`, `yaho.com`, `hotmial.com`, `.con`, etc., show a gentle inline prompt *before* submit:
  > *Did you mean **name@gmail.com**?*  
  > `[Use gmail.com]` · `Keep name@gmal.com`  
  Never silently auto-correct—unusual valid domains exist.
- **Echo the exact submitted email on the confirmation screen:** Bold the address they entered so a transposed letter stands out right away, and put an **"Edit email"** button right beside it.

#### B. Replace the passive confirmation screen with a guided recovery screen
Most abandonment comes from open-ended waiting with no next step. Give every user the same calm, scannable checklist with a clear clock:

> **Check name@gmal.com in the next 5 minutes**
>
> If there's an account using this email, we'll send a reset link from **[Neutral Sender Name]**.
>
> **Didn't get it?**
> 1. **Check for a typo:** `[Edit email]` or `[Try a different email]`
> 2. **Check Spam, Junk, or Promotions** (school and work filters can delay or block links).
> 3. **Think you used a different email?** Try another address you may have used when you started intake.
> 4. **Resend:** Available in *0:30* (keeps the exact same confirmation message—never reveals whether an account matched).
>
> **Still nothing after 5 minutes?**  
> You can **[start a new intake]**, **[call intake at (XXX) XXX-XXXX]**, or **[use live chat]**. Reaching out won't hurt your case or lose your place.

Why this helps coordinators: clients stop waiting passively after 5 minutes, catch their own typos in seconds, and have a clear human off-ramp when a reset truly fails—without needing the system to confirm whether their email is on file.

#### C. Tighten the sign-in screen too
- **Keep the error generic, without clearing the form:**
  > *"That email or password didn't match. Check for typos, or reset your password."*
- **Run the same client-side domain-typo hint** on sign-in.
- **Include a "Show password" toggle** so stressed mobile users don't misread password typos as an email problem.
- **Carry the typed email over** when clicking **Forgot password?** so they don't retype and introduce a new mistake.

#### D. Close the quiet leaks & reduce resets upstream
If you protect the reset screen but leave other doors open, the protection collapses:

- **Close sibling enumeration paths:**
  - **Sign-up / Create account** must *also* avoid saying *"This email is already registered."* Return the same *"Check your email to continue"* message on screen.
  - **Response timing, HTTP codes, rate limits, and CAPTCHAs** must behave identically for existing and non-existing addresses (queue outgoing reset emails asynchronously so SMTP delay doesn't leak matches; apply identical cooldowns and bot checks to all submissions).
- **Use DV-safe email content:** Send reset emails from a neutral, pre-agreed sender name and subject line—never put *"Domestic Violence"*, *"Eviction"*, or case details in the subject or preview text, in case an inbox is monitored. Pair DV-facing pages with a quick-exit control where appropriate.
- **Verify emails during intake, not during a crisis:** Confirm the email address (and ask *"Is this email private and safe to use?"*) when creating the account, so typos are caught upfront rather than weeks later.
- **Offer SMS/phone recovery only if it stays non-enumerating and opt-in:** Don't display *"We texted the phone on file"* only for matching accounts. Only allow phone recovery as an explicit, private opt-in set during intake (shared phone plans and lock-screen previews carry DV risks), with identical confirmation wording whether a number matches or not.
- **Reduce reliance on forgotten passwords:** Support password-manager autofill (`autocomplete="current-password"`) and consider passkeys for returning clients. Magic-link sign-in also removes passwords, *but* still requires strict non-enumeration on the request screen and DV-safe email headers.

---

### 3. Don't Ship Blind—Verify It Works Without Logging Sensitive Emails
To give both the security advisor and intake coordinators objective feedback after rollout, track **aggregate, privacy-safe counts** (never storing raw email addresses in analytics):
- Click rate on the client-side typo suggestion (*"Use gmail.com"*)
- Click rate on **"Edit email"** / **"Try a different email"** from the confirmation screen
- Drop-off or support/intake call volume citing sign-in or password-reset trouble
- Aggregate ratio of reset requests to successful sign-ins within 15 minutes

### Quick Summary for Team Alignment
- **Security advisor gets:** Strict non-enumeration across sign-in, password reset, registration, timing, and email subjects/headers—no database existence leak anywhere.
- **Intake coordinators get:** Immediate client-side typo rescue, echoed email confirmation, a 5-minute expectation instead of an open-ended wait, a visible resend cooldown, and a safe human off-ramp for urgent cases.
