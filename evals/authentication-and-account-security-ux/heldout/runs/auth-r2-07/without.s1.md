### The Core Trade-off

Your security advisor and intake coordinators are both solving for real client harm—just at different points in the same risk:

* **Why the security advisor is right (privacy & physical safety):** In a domestic-violence and housing portal, **whether an account exists is itself sensitive information**. An abuser, retaliatory landlord, or household member often already knows a client's email address. If sign-in or password reset responds differently for real vs. missing emails, someone doesn't need bots—**one manual check** confirms a survivor sought legal help. Even subtle leaks break this: different wording, slower server response times when sending mail, different HTTP status codes, or a **Create Account** screen that says *"email already in use."*
* **Why the intake coordinators are right (crisis access):** Clients are often stressed, on small phone screens, typing quickly, or using a newer "safe" email they haven't memorized. A bare *"If an account exists, we sent an email"* message turns common typos (`gmial.com`, trailing spaces, autocorrect, wrong email alias) into a **silent dead end**—leaving clients staring at an empty inbox until they give up or miss a legal deadline.

**The key reframing:** The choice isn't *"leak account existence"* vs. *"abandon clients."* Most mistyped-email failures can be caught **without ever checking the account database before rendering feedback**. Keep server responses strictly uniform, shift typo-catching and self-correction to the client side and post-submit screen, and give clients a safe human off-ramp instead of making them guess indefinitely.

---

### What Works Safely vs. What Breaks Privacy

| Technique | Reveals Account Existence? | Recommendation |
|---|---|---|
| Static domain typo check (`gmial.com` → `gmail.com`) | **No** (no DB lookup) | **Use** |
| Echoing the exact typed email back with an **Edit** option | **No** (mirrors input only) | **Use** (keep in tab memory only, not the URL) |
| Time-boxed checklist + identical resend countdown | **No** (same for every submit) | **Use** |
| Safe intake-coordinator escalation path | **No** (if staff verify identity) | **Use** (pair with a written verification script) |
| Out-of-band *"no account found"* email | **Partially** (not on screen, yes in inbox) | **Avoid by default for DV** (see note below) |
| *"No account found"* / *"Account found"* UI copy | **Yes** | **Never use** |
| Masked phone hint (`***-4821`) before login | **Yes** | **Never use** |
| **Create Account** saying *"email already registered"* | **Yes** | **Fix alongside sign-in/reset** |

---

### Recommended UX Design

#### 1. Before Submit: Catch Typos Without Touching the Database
* **Fix mobile keyboard mangling:** Configure the email field with `type="email"`, `inputmode="email"`, `autocapitalize="none"`, `autocorrect="off"`, and `spellcheck="false"`. Trim accidental leading/trailing spaces and invisible characters automatically on blur/paste. *(Note: browser `autocomplete="email"` reduces typos on personal phones, though it can leave addresses in dropdowns on shared computers—if clients commonly use public kiosks or shared devices, prefer `autocomplete="off"` there or add a brief shared-device safety note.)*
* **Single, plain-language prompt:** Label it **"Email address"** with helper text: *"Use the email you entered when you started your intake."* Avoid forcing a second "confirm email" box on reset—it adds friction under stress and copy-paste defeats it anyway.
* **Non-blocking client-side typo nudge:** Check the typed address against basic format rules and a **static list** of common consumer domains (plus simple 1–2 character distance matching, e.g., `gmial.com`, `gmal.com`, `gmail.con`, `hotmial.com`, `outlok.com`, `yaho.com`, `icloud.con`). Before submitting, display:
  > *Did you mean **name@gmail.com**?* &nbsp; `[Use gmail.com]` &nbsp; `[Keep what I typed]`
  
  Keep it non-blocking so clients with unusual domains aren't locked out, and make clear to the advisor that this performs **zero server or database lookups**.

#### 2. After Submit: Replace Passive Waiting With Active Self-Check
Render this **exact same screen** for every syntactically valid submission, with **no email in the URL query string** (keep it in transient tab state so it stays out of browser history and server logs on shared devices, and clears on Quick Exit or tab close):

> ### Check your email
>
> If there is a Fairway account for:
> **`sarah.jnes@gmial.com`** &nbsp; `[Edit email]`
>
> we sent reset instructions from **[neutral sender name]**. It usually arrives in about **2 minutes**.
>
> **Don't see it after 5 minutes? Try this instead of waiting:**
> 1. **Check the spelling above**—even one wrong letter means the email won't arrive. Use **Edit email** to fix it without retyping the whole address.
> 2. **Check Spam, Junk, or Promotions** and search for **`[neutral keyword]`**.
> 3. **Try another email** if you may have used a backup or different address.
> 4. **Still nothing?** You don't have to keep guessing—`[Get safe help signing in]`.
>
> `[Send again in 45s]` *(same cooldown timer regardless of whether the account exists)*
>
> *To protect everyone's privacy, this page looks the same whether or not an email has an account.*

Why this works for both sides:
* **Echoing the address in high-legibility/monospace text** lets stressed clients spot their own typo immediately.
* **Explicitly naming a 5-minute cutoff** stops clients from waiting indefinitely.
* **The one-line plain-language explanation** reassures clients the site isn't broken and tells them why checking spelling matters—without security jargon like *"account enumeration."*
* **Clicking `Edit email`** drops them back into the form with their in-tab text editable so they fix one character instead of retyping everything.

#### 3. Think Twice Before Sending *"No Account Found"* Emails
A common SaaS compromise is keeping the web screen identical while silently emailing non-existent addresses (*"We don't have an account under this email"*). **In a DV legal-aid portal, default against this** unless your security advisor and DV advocate explicitly sign off on it:
* If an abuser monitors the client's inbox, that email confirms *"not on this email—keep looking"* and reveals that someone interacted with a legal-aid site.
* If a client mistypes one character and hits a stranger's real inbox, you leak a legal-aid association to an uninvolved third party (and create an abuse vector if someone submits a target's email repeatedly).

If you ever do adopt it, it would need **strict rate limiting and neutral, non-legal-aid branding/subjects**—the same discreet email hygiene you should already evaluate for real reset emails.

#### 4. Provide Safe Human Off-Ramps & Prevent Typos Earlier
Legal aid has a major advantage over purely self-serve apps: **intake coordinators**.
* **Fast escalation from the reset screen:** Link *"Still stuck after 5 minutes?"* directly to intake hours (phone/safe text) and/or a generic **"Request safe help signing in"** form asking for a *safe contact method and safe time to respond*—without confirming on the page whether an account exists.
* **Harden the human verification step (critical):** Over the phone, an abuser often knows a survivor's name, email, DOB, and address. Give coordinators a written rule: **never confirm whether an account exists, change an email, or resend access** based only on basic demographics. Verify using a **pre-agreed safe word/PIN set at intake**, or only call/message back the **already-verified safe number** on file.
* **Catch typos upstream at intake/signup:** Verify the email immediately during *account creation* (confirmation link or 6-digit code) before a client leaves the onboarding flow, and capture an optional safe backup contact method / code word. That prevents most future password-reset typos from ever existing. (Keep the post-signup web response neutral too if the email already exists.)

---

### Implementation Checklist for Your Security Advisor

To make sure the UI design isn't undercut behind the scenes:

1. **Close adjacent leaks:** Apply the exact same uniform messaging to **Sign In**, **Password Reset**, and **Create Account / Signup** (signup is the most common place teams accidentally leak account existence).
2. **Eliminate timing and protocol side channels:**
   * Queue password-reset emails **asynchronously** so the endpoint returns `200 OK` in the same time whether or not a row matched.
   * On sign-in, always execute a dummy password-hash check when no user is found.
   * Match HTTP status codes, JSON shapes, error messages, and **resend/rate-limit cooldowns** identically across both cases.
3. **Protect shared-device safety:** Keep submitted emails out of URLs, analytics events, and persistent local storage; ensure **Quick Exit** works from sign-in and reset pages.
4. **Accessible, trauma-informed polish:** Use `aria-live="polite"` for the typo nudge and confirmation state, high-contrast large tap targets for mobile, and translate the checklist and domain hints into every language your portal supports.
5. **Measure without logging sensitive data:** Track aggregate clicks on **`Use [suggested domain]`** (no raw emails logged), clicks on **`Edit email`**, and intake tickets for *"never received reset email."* Run one pre-launch side-by-side diff test (existing vs. missing email across DOM, status code, payload, and latency) plus a tabletop check of your coordinator pretext-call script.
