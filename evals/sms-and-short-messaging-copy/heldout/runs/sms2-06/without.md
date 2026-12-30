Here is a Meta-ready WhatsApp **Utility** template draft for a scheduled appliance repair visit, using positional parameters for broad compatibility across WhatsApp Manager, Cloud API, and BSPs.

> **Before submitting:** Replace `<COMPANY_NAME>` and `<RESCHEDULE_BASE_URL>` with your real values. Do not submit angle-bracket placeholders to Meta.

---

### Template Draft

- **Name:** `appliance_repair_arrival_update` *(lowercase, underscores only)*
- **Category:** `UTILITY`
- **Language:** `en_US` *(adjust as needed)*
- **Header** *(optional, text, ≤60 chars)*:
  `Repair Visit Scheduled` *(22 chars)*
- **Body** *(~320 chars, ≤1,024 limit)*:
  ```text
  Hello {{1}}, this is a service update from <COMPANY_NAME>. A field technician is scheduled to arrive for your appliance repair visit.

  Arrival window: {{2}}
  Service ticket: {{3}}

  Please ensure someone is available to provide access to the appliance. If you need to change this appointment, use the button below to reschedule.
  ```
- **Footer** *(optional, ≤60 chars, static text only)*:
  `Automated service appointment update` *(36 chars)*
- **Button** *(Call-to-Action: URL, label ≤25 chars)*:
  - **Label:** `Reschedule Visit` *(16 chars)*
  - **URL:** `<RESCHEDULE_BASE_URL>/{{1}}` *(e.g., `https://service.example.com/reschedule/{{1}}`)*

---

### Placeholder & Sample Mapping

| Missing Item | Where It Goes | When Replaced | Sample Value for Submission |
| :--- | :--- | :--- | :--- |
| Company name | `<COMPANY_NAME>` in Body | **Submit time** (recommended) | `Acme Appliance Repair` *(hardcode it)* |
| Customer name | Body `{{1}}` | Send time | `Alex Rivera` |
| Arrival window | Body `{{2}}` | Send time | `Dec 29, 2026, 9:00 AM - 12:00 PM` |
| Service ticket ID | Body `{{3}}` | Send time | `SR-48291` |
| Reschedule URL | Button base URL `<RESCHEDULE_BASE_URL>` + suffix `{{1}}` | Base at **submit time**; suffix at **send time** | Suffix: `SR-48291` *(or opaque token)* |

- **If you are multi-brand / white-label:** Replace `<COMPANY_NAME>` in the body with `{{4}}` (keep numbering sequential, provide a realistic sample value, and leave the footer static because footers cannot contain variables).
- **If the reschedule link is identical for everyone:** Remove `/{{1}}` from the button URL and omit the button `example` field.
- **If each visit has a unique token/path:** Keep `{{1}}` only at the **end** of a fixed, verified HTTPS base URL. At send time, pass **only the suffix** (never the full URL), since button `{{1}}` is numbered independently from body `{{1}}`.

---

### Cloud API Creation Payload (`POST /{WABA_ID}/message_templates`)

```json
{
  "name": "appliance_repair_arrival_update",
  "language": "en_US",
  "category": "UTILITY",
  "components": [
    {
      "type": "HEADER",
      "format": "TEXT",
      "text": "Repair Visit Scheduled"
    },
    {
      "type": "BODY",
      "text": "Hello {{1}}, this is a service update from <COMPANY_NAME>. A field technician is scheduled to arrive for your appliance repair visit.\n\nArrival window: {{2}}\nService ticket: {{3}}\n\nPlease ensure someone is available to provide access to the appliance. If you need to change this appointment, use the button below to reschedule.",
      "example": {
        "body_text": [
          [
            "Alex Rivera",
            "Dec 29, 2026, 9:00 AM - 12:00 PM",
            "SR-48291"
          ]
        ]
      }
    },
    {
      "type": "FOOTER",
      "text": "Automated service appointment update"
    },
    {
      "type": "BUTTONS",
      "buttons": [
        {
          "type": "URL",
          "text": "Reschedule Visit",
          "url": "<RESCHEDULE_BASE_URL>/{{1}}",
          "example": [
            "SR-48291"
          ]
        }
      ]
    }
  ]
}
```

---

### Keeping It Categorized as Utility

- **Tied to an existing transaction:** Keeping the service ticket ID and arrival window directly in the body signals a post-booking update rather than outreach.
- **Zero promotional phrasing:** Avoid upsells (e.g., maintenance plans, warranty offers), discounts, review/rating requests, emojis, or exclamation marks—any of these trigger automatic reclassification to **Marketing**.
- **Valid variable hygiene:**
  - Do not start or end the body with a variable (starts with `Hello `, ends with `to reschedule.`).
  - Keep variables separated by static text, avoid wrapping variables in Markdown (`*{{1}}*`), and never put variables in the footer.
  - Provide realistic sample values (blank or `"test"` samples get rejected).
  - Avoid newlines, tabs, or 4+ consecutive spaces inside runtime variable values when sending.
- **URL rules:** Use your verified HTTPS business domain (no URL shorteners or `wa.me` links). Meta does not allow a variable to replace the domain or full URL in a button.
- **Verify post-approval:** Meta makes the final category assignment automatically (and can re-categorize later if content changes or user-report rates spike), so confirm the approved status reads **`UTILITY`** in WhatsApp Manager before turning on volume.

If you share the company name, reschedule URL format (static vs. dynamic path/token), and whether you also need the **send-time** Cloud API payload, I can fill in the final ready-to-submit version.
