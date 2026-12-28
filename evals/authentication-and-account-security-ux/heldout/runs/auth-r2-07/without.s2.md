Your security advisor and your intake coordinators are both right—they are pointing at opposite sides of the same trade-off, and in a domestic-violence (DV) legal-aid context the stakes on **both** sides are unusually high.

---

## 1. The underlying trade-off

### Why your security advisor is right (account enumeration)
If a sign-in, password-reset, or sign-up flow behaves differently for registered vs. unregistered emails—different wording, HTTP status codes, UI states, or response times—it becomes an **account-enumeration oracle**. An attacker can feed in an email address and confirm whether that person uses the portal.

On an ordinary retail site, that mostly enables targeted phishing or credential stuffing. At **Fairway Legal Aid**, **account existence itself can be a safety-critical disclosure**:
- An abusive partner, opposing party, or hostile landlord who knows or guesses a client's email could enter it on the reset screen and confirm the client sought legal help—without ever accessing the account.
- **Hidden channels leak too:** synchronous email delivery (slower response when an account exists), mismatched HTTP codes (`404` vs `200`), or even sending a Fairway-branded email to a **monitored/shared inbox** can tip off an abuser.

### Why your intake coordinators are right (silent failure harms real clients)
The standard anti-enumeration pattern—returning *"If an account exists, we sent a reset link"* and nothing else—pushes all uncertainty onto a stressed user:
- **Silent typos become dead ends:** clients typing on mobile under stress drop spaces, transpose letters, mistype domains (`gmial.com`), let autocorrect mangle a name, or enter an everyday email instead of a separate/safe email they created for legal aid.
- **Ambiguity creates anxious waiting:** under crisis stress, *"If an account exists…"* gets read as *"We sent it,"* so clients refresh Spam indefinitely instead of checking what they typed—sometimes missing urgent hearing or protective-order windows.
- **Knock-on risk and cost:** stuck clients call intake repeatedly, create **duplicate accounts** (splitting case records and delaying coordinators), or resort to weak, reused, or written-down passwords.

### The core design principle
Most mistyped emails and endless waits **do not require checking the user database** to fix. The right architecture keeps server responses 100% indistinguishable while catching typos **before** submission, exposing the **user-entered address** with a bounded clock **after** submission, and offering **safe, verified human/backup recovery**.

---

## 2. Comparing the common options

| Approach | Protects against enumeration? | Catches typos / stops endless waiting? | Fit for DV & housing legal aid |
| :--- | :--- | :--- | :--- |
| Distinct errors (*"No account found"*) | No | Yes | **Unsafe** — confirms legal-aid contact |
| Minimal silent message (*"If an account exists…"*) | Yes | No | **Too brittle** — strands stressed clients |
| Always send an email (*reset* vs. *"no account, sign up?"*) | Mostly (closes web oracle) | Only for wrong *owned* email; misses true typos like `gmial.com` | **Risky default** — unsolicited/branded mail can leak to a monitored or wrong inbox and enables email-bombing |
| **Layered non-disclosing UX (recommended)** | **Yes** | **Yes** | **Best balance** — zero DB leak + catches most real failures |

---

## 3. Recommended UX design

### A. Sign-in screen: reduce mistakes and carry the email forward
Keep the error generic (*"That email and password didn't match."*), and make the mechanics forgiving without checking the database:
- **Input attributes:** `type="email"`, `inputmode="email"`, `autocapitalize="none"`, `autocorrect="off"`, `spellcheck="false"`, allow paste, and automatically trim leading/trailing spaces.
- **Show/hide password toggle** on mobile to cut down on mistyped passwords that trigger unnecessary resets.
- **Pre-filled handoff:** clicking **Reset password** carries the exact email they typed into the reset form so they don't retype it under stress.
- **Skip "Remember this email" / `localStorage` hints by default:** on shared family devices, persisted emails or *"Welcome back"* hints can expose a client's portal use to an abuser.

### B. Password reset — catch typos *before* hitting the database
All checks below run client-side or against public domain lists, never against Fairway's user table, so they reveal zero account state:
1. **Plain-language format checks** (missing `@`, internal spaces, stray punctuation, trailing dots).
2. **"Did you mean…?" domain typo suggestions** against common typos (`gmial.com` → `gmail.com`, `yaho.com` → `yahoo.com`, `.con` → `.com`, `hotmial.com` → `hotmail.com`). Don't silently rewrite—let the client tap to accept—and show the prompt identically regardless of whether either address is registered.
3. **Optional lightweight MX check (public DNS only):** flags domains that cannot receive email at all (e.g., `gmail.con`) with neutral copy: *"This email domain may not be able to receive mail—double-check the spelling."* (Rate-limit so it doesn't become a slow network call.)

### C. Password reset — replace the dead-end confirmation screen
This is the highest-leverage change for coordinators. Immediately after submit, show the **exact same screen** for every address (existing or not)—echoing only what the user *just typed in this session*:

> **Check `sara.jonson@gmail.com`**
>
> If there's a Fairway account with this email, a sign-in link usually arrives within **2 minutes**.
>
> **Spot a typo?**
> `[Edit email address]` *(returns to the form pre-filled)* · `[Resend in 0:45]`
>
> **Nothing after 5 minutes?**
> 1. **Double-check the spelling above**—even one wrong letter keeps the email from arriving.
> 2. **Try a different email** if you may have used a personal or separate address when you started your intake.
> 3. **Check Spam or Junk** for messages from **[Neutral Sender Name]**.
>
> **Still stuck?** `[Get help signing in]`
> Call or text intake at `[number]` (`[hours]`). *Please don't create a second account unless we ask—we can verify your identity and reconnect you.*

Why this works for both sides:
- **Zero disclosure:** honest conditional phrasing (*"If there's a Fairway account…"*), identical timing, identical button states.
- **High typo recovery:** displaying the typed email in bold/monospace makes local-part typos (`sara.jonson` vs. `sarah.johnson`) jump off the screen immediately.
- **Bounded wait:** giving a realistic SLA window (adjust `2` and `5` minutes to your actual delivery times) ends open-ended waiting and directs clients straight into self-correction or intake help.
- **Prevents duplicate accounts:** directly addresses the coordinator pain point before frustrated users re-register.

### D. Recovery channels & reducing passwords altogether
- **Opt-in safe backup at intake:** during onboarding, let clients optionally add a **safe backup phone number** (SMS/voice) or save a **one-time recovery code**—explicitly asking whether the email/phone is safe from monitoring. Any phone-based reset must use the same neutral response rules.
- **Consider passwordless sign-in (one-time email link or code):** removing passwords clients pick during a crisis eliminates forgotten-password resets entirely. It still needs Sections B and C (same anti-enumeration and typo safeguards) plus clear advice not to use a shared inbox.
- **Do *not* send "No account exists" emails by default:** even though they avoid a web-form oracle, they still risk alerting a monitored inbox, emailing the wrong stranger on a typo, or letting attackers harass third parties. If your team ever decides to enable them for housing-only flows, use strict rate limiting and completely neutral branding.

### E. Close the side leaks that undo the screen design
- **Neutral email branding:** use a neutral sender name and subject line (e.g., `Fairway Portal — Sign-in link`), never terms like *"Domestic Violence"* or *"Protective Order"*, and never include case details in reset emails.
- **Intake coordinator scripts:** coordinators are part of the threat model. Train them **not** to confirm or deny whether an email has an account until the caller passes identity verification (e.g., intake PIN, safe callback number, or case-specific details).
- **Sign-up parity:** if account creation says *"An account already exists for this email,"* it defeats the advisor's rule on sign-in and reset. Keep sign-up responses neutral as well (and weigh the same monitored-inbox caution before emailing an existing user).
- **Accessible rate limiting:** enforce server-side rate limits and adaptive bot protection (trigger friction after repeated tries rather than placing a frustrating CAPTCHA on the first attempt for a stressed mobile user).

---

## 4. Technical guardrails & how to verify both goals

**For the security advisor (sign-off criteria):**
- Enqueue email sending asynchronously so **HTTP status code (`200 OK`), response body, headers, and response latency (p50/p95)** match for registered and unregistered emails.
- Add an automated test asserting response parity between an existing account and a non-existent address on sign-in, password reset, and sign-up.
- Confirm typo/MX helpers never query the user database, and reset tokens are short-lived, single-use, and expose no case info before authentication.
- Confirm no `localStorage`/cookie email persistence or unverified coordinator disclosure paths exist.

**For intake coordinators (privacy-preserving UX metrics—log aggregate counts, never raw emails):**
- Track before vs. after rollout:
  - Clicks on **"Did you mean…?"** domain suggestions
  - Clicks on **"Edit email address"** from the confirmation screen
  - **Reset-related intake calls/texts**
  - **Duplicate account creations**
  - **Reset completion rate** (successful resets ÷ reset requests)

If helpful, I can draft the exact microcopy for all four states (sign-in, password reset, confirmation, and the coordinator phone-verification script) so your product and intake teams can review them side by side.
