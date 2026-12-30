### WhatsApp Business Template Draft

- **Category to request:** Utility
- **Header (optional, static):** `Appliance repair visit scheduled`
- **Body:**

```text
[Company Name]: Hello {{1}}, a field technician is scheduled to arrive for your appliance repair visit (service ticket {{2}}).

Arrival window: {{3}}

If you need to change this appointment, visit {{4}} to reschedule.
```

- **Footer (optional, static):** `Appointment notification`

Replace `[Company Name]` with your actual static business name before submitting (keep it as fixed text rather than a `{{n}}` variable, and do not leave brackets in the submitted text). Fixed wording appears before `{{1}}` and after `{{4}}`, numbering is sequential with no gaps, no variables sit adjacent to each other, and `{{4}}` has a space after it so trailing punctuation does not attach to the URL.

### Illustrative Sample Values for Meta Review

Meta requires concrete sample text for each variable when submitting a template. The entries below are illustrative placeholder examples only—replace them with representative real data in the submission form (do not wrap sample values in brackets):

| Variable | Field | Placeholder example |
|---|---|---|
| `{{1}}` | Customer name | Alex Rivera |
| `{{2}}` | Service ticket ID | TK-10482 |
| `{{3}}` | Arrival window | Tue, Jan 12, 2027, 1:00 PM-3:00 PM |
| `{{4}}` | Reschedule URL | https://service.example/reschedule/TK-10482 |

### Notes Before Submitting

- **Utility categorization is not guaranteed:** Final classification happens during Meta review. Even a small promotional addition—such as a discount, maintenance-plan offer, cross-sell, referral ask, or review request—in the template or in runtime variable values can cause Meta to silently approve it as **Marketing** instead of rejecting it, billing at higher Marketing rates. Confirm the approved category after review and request a category review if a strictly transactional version is reclassified.
- **Formatting, button option, and consent:** At send time, runtime values for `{{1}}`–`{{4}}` cannot contain newlines (`\n`), tabs (`\t`), or more than four consecutive spaces (invalid values trigger Cloud API validation errors such as `132018`). Keep line breaks in the template body itself as shown. If you prefer to keep the link out of the body, move `{{4}}` into a dynamic URL button with your real domain hardcoded as the static base URL and only the visit-specific path as the variable, and make sure recipients have opted in to WhatsApp updates before sending outside the 24-hour customer-service window.
