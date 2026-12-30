**Category to submit:** `Utility` *(final classification is set by Meta during review and cannot be guaranteed)*
**Header (optional, static):** `Appliance repair visit scheduled`
**Body:**

```text
Hello {{1}}, [Company Name] has scheduled a field technician to arrive for your appliance repair visit.

Service ticket: {{2}}
Arrival window: {{3}}

If you need to update this appointment, visit {{4}} to reschedule.
```

**Footer (optional, static):** `Automated appointment update from [Company Name].`

### Illustrative sample values for Meta submission

Placeholder examples only — replace with realistic examples matching your live format before submitting (leave values unbracketed):

| Variable | Field | Illustrative example |
| --- | --- | --- |
| `{{1}}` | Customer name | `Jordan Lee` |
| `{{2}}` | Service ticket ID | `SR-40218` |
| `{{3}}` | Arrival window | `Tue, Jan 5, 2027, 9:00 AM to 12:00 PM ET` |
| `{{4}}` | Reschedule URL | `https://appointments.example/reschedule/SR-40218` |

### Key notes before submitting and sending

- **Replace `[Company Name]` as fixed text:** Hardcode your business name in the body (and optional footer) once finalized rather than spending a runtime variable on a single static brand; keep numbering sequential (`{{1}}`–`{{4}}`) with fixed text before the first variable, between every pair, and after the last variable. If you send for multiple brands from one WhatsApp Business Account, convert it to `{{1}}` and renumber the rest `{{2}}`–`{{5}}`, keeping fixed text before and after. For `{{3}}`, include day, calendar date, and time zone rather than relative words like "tomorrow"; for `{{4}}`, use your branded HTTPS domain rather than a generic public shortener (or move the link to a dynamic **Call-to-Action URL button** with a fixed HTTPS base URL and suffix variable, ending the body with fixed text such as `Use the button below if you need to reschedule.`).
- **Protecting Utility categorization and runtime validity:** Keep both the template and runtime variable values strictly factual — even one line of discount, upsell, maintenance pitch, referral ask, or review request can cause Meta to **silently approve the template as Marketing** (rather than rejecting it), billing at Marketing rates. Verify the approved category after review and request a category review if a purely transactional template is misclassified. Ensure recipients have opted in to WhatsApp notifications before messaging outside the 24-hour customer-service window, and keep Cloud API runtime parameter values free of newlines (`\n`), tabs (`\t`), or more than 4 consecutive spaces (hardcode line breaks in the template body to avoid validation errors such as `132018`).
