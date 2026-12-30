Below is a **Utility-tier** WhatsApp template draft structured for Meta’s transactional guidelines, using placeholders for the five details you haven’t provided yet.

---

### Template Draft

* **Name:** `appliance_repair_visit_scheduled`
* **Category:** `UTILITY`
* **Language:** `en_US` *(change if targeting a different locale)*
* **Parameter format:** Positional (`{{1}}`–`{{4}}` in Body; button variables are numbered independently starting at `{{1}}`)

**Header** *(Text — 22/60 chars, no variables)*
```text
Repair Visit Scheduled
```

**Body** *(~324/1,024 chars — 47 static words across 4 variables)*
```text
Hello {{1}},

This is a scheduling confirmation from {{2}} for your appliance repair service (Ticket ID: {{3}}). A field technician is scheduled to arrive during the following window: {{4}}.

Please ensure someone is available to provide access to the appliance. If you need to change this appointment, use the button below.
```

**Footer** *(Text — 32/60 chars, no variables)*
```text
Service appointment notification
```

**Button** *(CTA — URL, 16/25 chars)*
* **Label:** `Reschedule Visit`
* **URL:** `https://<your-domain>/reschedule/{{1}}` *(replace `<your-domain>` and path with your fixed HTTPS reschedule endpoint)*

---

### Missing Inputs & Submission Placeholders

Meta requires **realistic sample values** when submitting a template (it rejects generic placeholders like `"test"` or `"TBD"`). Supply these five items and update the draft before submitting:

| Placeholder | Needed from you | Illustrative sample format *(replace before submitting)* |
| --- | --- | --- |
| Body `{{1}}` | Customer name | `Alex Rivera` |
| Body `{{2}}` | Company name | Your exact brand name *(see note below)* |
| Body `{{3}}` | Service ticket ID | `SR-10482` |
| Body `{{4}}` | Arrival window | `Jan 15, 2027, 9:00 AM–12:00 PM` |
| Button `url` + `{{1}}` | Base reschedule HTTPS URL & trailing token/ID | `https://<your-domain>/reschedule/SR-10482` |

> **Single-brand tip:** If you only send under one company name, replace `{{2}}` with your literal company name (or put it in the footer/header) instead of using a variable. Fewer dynamic tokens lowers review friction and reinforces Utility context.

> **URL button constraint:** Meta does **not** allow a full URL or domain to be a variable (`{{1}}` alone or `https://{{1}}/reschedule`). The `https://` domain and base path are locked at approval, and only **one** variable is allowed strictly at the end of the URL (e.g., `/reschedule/{{1}}` or `/manage?token={{1}}`). If your reschedule portal uses one static URL for everyone, remove `{{1}}` and the button’s `example` array.

---

### Ready-to-Adapt Cloud API Payload

```json
{
  "name": "appliance_repair_visit_scheduled",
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
      "text": "Hello {{1}},\n\nThis is a scheduling confirmation from {{2}} for your appliance repair service (Ticket ID: {{3}}). A field technician is scheduled to arrive during the following window: {{4}}.\n\nPlease ensure someone is available to provide access to the appliance. If you need to change this appointment, use the button below.",
      "example": {
        "body_text": [
          [
            "Alex Rivera",
            "<Your Company Name>",
            "SR-10482",
            "Jan 15, 2027, 9:00 AM–12:00 PM"
          ]
        ]
      }
    },
    {
      "type": "FOOTER",
      "text": "Service appointment notification"
    },
    {
      "type": "BUTTONS",
      "buttons": [
        {
          "type": "URL",
          "text": "Reschedule Visit",
          "url": "https://<your-domain>/reschedule/{{1}}",
          "example": [
            "https://<your-domain>/reschedule/SR-10482"
          ]
        }
      ]
    }
  ]
}
```

*Note:* When creating the template, `buttons[].example` expects the **full sample URL**; at send time (`POST /messages`), pass only the **trailing suffix** (`SR-10482` or URL-encoded token) as the button parameter.

---

### Utility-Tier Guardrails (Avoiding Marketing Reclassification)

* **Keep it strictly transactional:** The draft omits upsells, maintenance/warranty offers, discounts, review/survey asks, exclamation points, and emojis, and anchors directly to `Ticket ID: {{3}}`.
* **Watch the destination URL:** Avoid URL shorteners (e.g., `bit.ly`) and make sure the reschedule link opens the appointment/ticket page rather than a storefront or general marketing homepage.
* **Verify category after approval and guard live parameters:** Meta deprecated `allow_category_change`—automatic recategorization is always active. Confirm the approved category in WhatsApp Manager is still `UTILITY` before sending at scale (appeal if misclassified), and never inject promotional text or extra links into `{{1}}`–`{{4}}` at runtime.
* **Variable syntax rules:** No leading/trailing variables, no consecutive variables (`{{1}}{{2}}`), and don’t mix positional (`{{1}}`) and named (`{{customer_name}}`) formats in the same template.

Share your company name, exact reschedule URL format (static vs. dynamic token/path), ticket ID format, and target locale—plus whether you send under one or multiple brands—and I can finalize the exact submission-ready payload.
