**Template name:** `appliance_repair_visit_scheduled`  
**Requested category:** `Utility` *(final category is set during Meta review and is not guaranteed)*

```text
Header (optional, static):
Appliance Repair Visit Scheduled

Body:
Hello {{1}}, a field technician from [Company Name] is scheduled to arrive for your appliance repair visit.

Arrival window: {{2}}
Service ticket: {{3}}

To reschedule this appointment, visit {{4}} prior to the arrival window.

Footer (optional, static):
Service appointment notification
```

### Illustrative sample values (for Meta's submission form only)

Replace these fictional examples with realistic samples of your own when submitting — do not copy `[example: ...]` brackets into the form values.

| Variable | Field | Illustrative sample value |
| --- | --- | --- |
| `{{1}}` | Customer name | `Jordan Lee` |
| `{{2}}` | Arrival window | `Tue, Jan 5, 2:00 PM - 4:00 PM` |
| `{{3}}` | Service ticket ID | `SR-48219` |
| `{{4}}` | Reschedule URL | `https://service.example/reschedule/48219` |

### Key checks before submitting

- **Replace `[Company Name]` before submission:** Hardcode your actual business name as fixed text if you send for a single brand (it improves static-to-variable balance and keeps numbering tight). If one WhatsApp Business account sends for multiple brands, change it to `{{1}}` and renumber the remaining placeholders sequentially (`{{2}}`–`{{5}}`, no gaps). Once you have your branded domain and path prefix, you can also move the reschedule link out of the body into a dynamic **Visit website** URL button instead of `{{4}}`; avoid generic public URL shorteners.
- **Keep Utility review and runtime payloads strictly transactional:** Fixed text appears before `{{1}}` and after `{{4}}`, with no trailing punctuation touching the URL and zero promotional language. Meta can silently approve a template as **Marketing** rather than rejecting it if even one line looks like an upsell, discount, warranty pitch, or referral ask — check the assigned category after review (and request a category review if misclassified), and keep dynamic runtime values equally free of promotional text. Also ensure your integration strips newlines (`\n`), tabs (`\t`), and runs of more than 4 consecutive spaces from runtime parameters, since those trigger Cloud API validation errors (such as `132018`).
