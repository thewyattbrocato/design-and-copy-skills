Across the 14 entries (**8 cancellations**, **6 support tickets**), **6 of the 8 cancellations** and **5 of the 6 tickets** cluster around three recurring themes tied directly to how independent vet clinics and kennels actually operate. Only **2 cancellations** are one-off exits, and **1 ticket** is an isolated billing-UX accident.

---

### 1. What’s Actually Driving Cancellations vs. One-Off Exits

| Theme | Cancels (8) | Tickets (6) | Total (14) | Signal |
|---|---:|---:|---:|---|
| **Payroll export paywall ($49 vs. $89 Plus)** | 3 (`#2`, `#6`, `#10`) | 1 (`#14`) | 4 | **#1 cancellation driver**; hits after setup/onboarding investment, triggering trust damage. |
| **Login / verification friction for frontline staff** | 2 (`#8`, `#13`) | 1 (`#3`) | 3 | **#2 cancellation driver**; locks out part-time/young/smartphone-averse staff. |
| **Wi-Fi dead zones & no offline resilience** | 1 (`#1`) | 3 (`#5`, `#9`, `#12`) | 4 | **#1 ticket driver (half of all tickets)** — biggest *latent* churn risk even though only 1 has canceled so far. |
| **One-off exits** | 2 (`#4`, `#11`) | 0 | 2 | Uncontrollable/idiosyncratic: clinic closing/retirement (`#4`) and new front-desk hire preferring Excel (`#11`). |
| **Isolated billing-UX incident** | 0 | 1 (`#7`) | 1 | Not churn intent — accidental click trying to update a card (risks accidental churn and schedule-loss panic). |

**Key patterns beyond the raw counts:**
- **Paywall shock happens *after* sunk effort:** Customers discover the $40/month jump (`$49` → `$89`) `"after entering 14 staff"` (`#2`), `"until our first payroll run"` (`#6`), or `"till week two"` (`#10`). That timing turns a pricing tier boundary into perceived deception.
- **Offline drops compound login friction:** `#5` bridges two themes—losing signal in the tub room doesn't just drop a punch, it `"logs them out mid-shift"`, multiplying missed clock-outs and re-authentication friction.
- **All three core themes reflect vertical realities:** Back runs (`#1`), grooming tub rooms (`#5`), boarding wings (`#9`), and isolation wards (`#12`) predictably have poor signal; kennel teams mix part-time high schoolers who `"don't check email on shift"` (`#3`, `#13`) with older, `"smartphone"`-averse managers (`#8`).
- **Don’t conflate `#7` with churn:** An accidental cancel-vs-update-card click is a billing-UI risk to audit—if others did the same without submitting a ticket, your raw cancel count may even include unintended exits.

---

### 2. Expectation Gaps for Marketing to Fix in Pricing & Signup Copy

| Surface | Gap to Close | Exact Customer Phrases to Address | Recommended Copy Change |
|---|---|---|---|
| **Homepage / sales page** | Implies direct payroll sync is part of the core product without tying it to Plus. | `"export straight to Gusto like the homepage implied"` (`#2`); `"sales page didn't say I needed Plus for that"` (`#14`) | Tag Gusto/ADP integration and payroll export clearly as **“Plus plan ($89/mo)”** wherever payroll integrations appear—never as an unqualified platform capability. |
| **Pricing page ($49 vs. $89 boxes)** | Vague feature label hides a $40/mo difference and bundles CSV/ADP expectations into Standard. | `"'Payroll-ready timecards' under the $49 box"` (`#10`); `"Gusto sync costs $40 extra a month"` (`#10`); `"ADP export wasn't in the base plan"` (`#6`); `"Not paying $89/mo just for a CSV"` (`#6`); `"Feels like bait and switch"` (`#2`) | Replace `"Payroll-ready timecards"` with concrete bullets explaining exactly what `$49 Standard` includes (e.g., view/print/manual entry vs. CSV vs. direct Gusto/ADP sync). Put **“No automated payroll sync or export”** (or whatever the true boundary is) visibly under Standard—and add a comparison line for CSV, Gusto, and ADP. |
| **Product / FAQ / hardware-requirements copy** | Complete silence on connectivity requirements—buyers don’t know it’s online-only until punches fail. | `"Does ShiftPeg work offline at all? Couldn't find anything about this on your site."` (`#9`); `"cinderblock kills the wifi"` (`#1`) | State plainly (until offline mode exists) that clocking in requires an active Wi-Fi or cell connection where staff punch in. Setting this expectation up front avoids bad-fit signups and blind-sided ops managers. |
| **Signup / onboarding overview** | Doesn’t preview how frontline staff actually log in, creating friction for non-desk teams. | `"hates smartphones"` (`#8`); `"email verification loop"` (`#8`); `"password reset link expires in 10 minutes"` (`#3`); `"Too many login hoops for part-time high schoolers"` (`#13`) | Clarify before signup what staff need (smartphone + email access, no shared PIN kiosk yet—if that’s true), and highlight how to set up staff logins smoothly during onboarding. |

> **Important guardrail:** Marketing should **only** remove ambiguity—do not imply offline punching or PIN/kiosk support until the product ships them. Fixing copy stops *surprise/trust-breakage* churn, but won’t persuade good-fit clinics that genuinely need those capabilities.

---

### 3. Copy Fix vs. Product / Packaging Issue

| Issue | Can Copy Fix It? | What’s a Copy / Pricing-Page Fix | What’s a Product, Packaging, or UX Fix |
|---|---|---|---|
| **Payroll export paywall** (`#2`, `#6`, `#10`, `#14`) | **Partially** (stops *angry* churn, not price sensitivity) | Clarify `$49` vs. `$89` upfront; drop ambiguous `"Payroll-ready timecards"` phrasing; label Gusto/ADP/CSV explicitly. | **Packaging decision:** Consider whether basic CSV export belongs in `$49 Standard` (while automated Gusto/ADP sync stays in `$89 Plus`), per `#6`. **In-app UX:** Don’t wait until payroll day to reveal a silent grayed-out button (`#14`); surface plan gating during setup/onboarding with a clear upgrade tooltip. |
| **Wi-Fi dead zones & dropped punches** (`#1`, `#5`, `#9`, `#12`) | **No** (copy only filters out bad-fit buyers) | Disclose online-only requirement in FAQ/signup (`#9`). | **Engineering:** Offline punch queueing/local caching with timestamp sync on reconnect (eliminates spinning wheel and Friday manual fixes), graceful handling of weak signal vs. hard disconnects, and **persistent login sessions** so signal dips stop logging staff out mid-shift (`#5`). |
| **Auth / login friction for frontline staff** (`#3`, `#8`, `#13`) | **No** (copy only warns buyers; vet/kennel teams still work this way) | Document smartphone + email requirement before signup. | **Product/Auth:** Shared-device kiosk or **4-digit PIN clock-in** (explicitly requested in `#3`), longer-lived or manager-assisted password resets / SMS codes instead of 10-minute email links, and fixing whatever triggers recurring `"email verification loop"`s (`#8`). |
| **Accidental cancel vs. card update** (`#7`) | **No** | N/A | **Billing UX:** Separate `Update payment method` from `Cancel subscription`, add a confirmation step summarizing what happens (and reassuring users their schedule isn’t immediately wiped). |
| **Retirement / Excel preference** (`#4`, `#11`) | **N/A** | N/A | Not worth building against `#4`. `#11` is a single data point—no action unless spreadsheet switching shows up repeatedly. |

---

### 4. What You Still Can’t Tell From This Log Alone

1. **Denominator and churn rate:** Are these *all* cancellations and tickets from last quarter or a curated subset? Out of how many active clinics, new signups, and total tickets? Without the base rate, you can't tell whether 3–4 items per theme is a crisis or background noise.
2. **Plan mix, tenure, and MRR lost:** Only `#2`, `#6`, `#10`, and `#14` mention the `$49` plan. We don’t know which plan the Wi-Fi, login, or one-off accounts are on, their seat count, tenure (week two vs. year two), or revenue lost per theme.
3. **Vet clinics vs. boarding kennels:** Anecdotally, dead-zone and part-time-staff mentions skew kennel/boarding/grooming (`#1`, `#3`, `#5`, `#8`, `#9`, `#13`), while `#4` is a clinic—but 14 rows can’t tell you whether product fit differs sharply by segment.
4. **Exact current site copy and actual feature boundaries:** We only have customer paraphrases (`"homepage implied"`, `"Payroll-ready timecards"`). Before rewriting anything, verify what the homepage, pricing page, and sales page currently say, whether CSV export is truly gated behind Plus alongside Gusto/ADP, and whether offline/PIN features already exist in any beta or hidden setting.
5. **Ticket outcomes and silent churn:** We don’t know whether `#3`, `#5`, `#9`, `#12`, or `#14` later canceled or upgraded, whether `#7`’s April schedule stayed intact, or how many clinics quietly canceled with blank notes / abandoned signup without filing a ticket.
6. **Conversion tradeoff of stricter copy:** Making the `$89` paywall and online-only/smartphone requirements louder will reduce angry week-two churn, but this log can't tell you how many prospects would abandon signup vs. upgrade straight to `$89 Plus`.
7. **Exact technical root causes:** For `#1`, `#5`, `#9`, and `#12`, we don’t know if signal is completely absent (requiring true offline queueing) or merely flaky (where better retry/timeout handling and keeping sessions alive fixes most pain quickly). For `#3`/`#8`/`#13`, we don’t know if reset emails are also getting delayed/spam-filtered on top of the 10-minute expiry.
8. **Payroll-provider demand & competitive alternatives:** Gusto appears 3 times (`#2`, `#10`, `#14`) and ADP once (`#6`), which hints at Gusto dominance, but 4 mentions is too small to generalize. Outside a wall punch clock (`#8`) and Excel (`#11`), we also don’t know which competitors canceled clinics moved to—or what those competitors charge for Gusto/CSV export and offline/PIN clock-ins.
