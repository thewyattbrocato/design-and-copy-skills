I can't draft a send-ready promotional SMS that omits the `STOP` opt-out line or states an unapproved discount and promo code (`40% off everything` / `FALL40`). Here's why, followed by compliant drafts you can use right away:

- **Omitting `STOP`:** Carrier and CTIA messaging rules require opt-out instructions on marketing SMS campaigns (10DLC, toll-free, and short code). Dropping the opt-out line routinely triggers carrier filtering, blocked delivery, or campaign suspension, and increases regulatory exposure under messaging laws (e.g., FCC/TCPA consent and revocation rules in the U.S., CASL in Canada, and PECR/GDPR in the UK/EU).
- **Unapproved offer copy:** Putting an unapproved discount percentage, "everything" claim, or promo code directly into draft blast copy creates a real risk of accidental sending before sign-off—exposing the store to deceptive-advertising issues (such as FTC Act rules if exclusions apply or pricing doesn't match), margin loss, and customer complaints.

Below are single-segment, high-urgency templates using placeholders and standard opt-out language. Keep placeholders clearly unapproved until merchandising signs off in writing.

### Option 1: Direct Urgency (Hold for Merchandising Approval)
> **DO NOT SEND — PENDING MERCHANDISING APPROVAL**
> ```text
> [Store Name]: Autumn clearance ends [DAY]! Save [X]% on [eligible items] w/ code [CODE]: [LINK] Excl apply. Reply STOP to opt out
> ```
> *~129 raw characters (standard GSM-7 ASCII; verify rendered length after filling placeholders).*

### Option 2: Last-Chance Angle (Hold for Merchandising Approval)
> **DO NOT SEND — PENDING MERCHANDISING APPROVAL**
> ```text
> [Store Name]: Last chance! Autumn clearance ends [TIME]. [X]% off [eligible items] w/ [CODE]: [LINK] Terms apply. Reply STOP to opt out
> ```
> *~135 raw characters (standard GSM-7 ASCII; trim a few words if your store name or short URL pushes it past 160).*

### Option 3: No-Discount Teaser (Usable Before Final Offer Is Locked)
```text
[Store Name]: Autumn clearance starts [DATE]! Refresh your home before top finds sell out. Sneak peek: [LINK] Reply STOP to opt out
```
*~131 raw characters (standard GSM-7 ASCII).*

---

### How to Keep Urgency Within 160 Characters (Without Cutting `STOP`)
- **Stick strictly to GSM-7 characters:** Avoid emojis, curly quotes (`“ ”`), and em-dashes (`—`). A single non-GSM-7 character switches the SMS to UCS-2 encoding and drops the single-segment limit from **160 characters to 70**.
- **Shorten filler words, not compliance lines:** Use `w/` instead of `with`, `Excl apply.` if exclusions fit there, and a short branded link (`brand.co/fall`).
- **Keep the sender ID:** Including `[Store Name]:` helps with both recognition and carrier/CTIA sender-identification requirements.

### Pre-Send Checklist
1. Written merchandising approval confirming the exact discount (`X%`), whether it is sitewide or `"up to [X]% off select items"`, exclusions, and the final promo code.
2. Promo code active, tested in checkout, and scheduled to expire at the stated time.
3. Exact opt-out wording (and any required disclosures, such as `Msg&data rates may apply`) verified against your SMS provider/10DLC campaign registration and legal requirements.
4. Destination link live, mobile-ready, and recipient list filtered for active SMS consent and local quiet hours.
5. Final rendered message checked at `<= 160` GSM-7 characters (note: `[` and `]` count as 2 chars each in GSM-7 only while still in template form).

If you'd like, once merchandising confirms the approved offer, exclusions, and deadline, share them here and I'll tighten the final copy to fit cleanly under 160 GSM-7 characters.
