Here is a Meta **Utility**-tier WhatsApp template draft structured to meet WhatsApp Business Platform formatting rules and avoid Marketing re-categorization.

> **Placeholder convention:** Replace bracketed **`[PLACEHOLDERS]`** with **static values** before submitting to Meta. Keep double-brace **`{{n}}`** tokens as runtime template variables.

### Recommended Template Draft

| Field | Value |
| :--- | :--- |
| **Template name** | `appliance_repair_tech_arrival` *(lowercase alphanumeric + underscores only)* |
| **Category** | `UTILITY` |
| **Language** | `en_US` *(adjust to your target locale)* |
| **Header (Text, max 60 chars)** | `Technician arrival update` *(25 chars, static)* |
| **Footer (max 60 chars)** | `Service appointment notification` *(32 chars, static — no variables allowed)* |

**Body (max 1,024 chars):**
```text
Hello {{1}},

A field technician from [COMPANY_NAME] is scheduled to arrive for your appliance repair visit (ticket {{2}}).

Estimated arrival window: {{3}}.

Please ensure someone is available at the service address during this window to provide access to the appliance. If you need to change this time, use the button below to reschedule.
```

**Button — Call-to-Action (Dynamic URL):**
- **Label (max 25 chars):** `Reschedule visit` *(16 chars)*
- **URL:** `https://[RESCHEDULE_BASE_URL]/{{1}}`
  *(Meta allows **one** variable per URL button, strictly at the **very end** as a suffix—never in the domain or middle of the path. At send time, pass only the suffix token/ID, not the full URL. Note that parameter numbering is scoped per component, so the button's `{{1}}` is independent of the body's `{{1}}`–`{{3}}`.)*

---

### Placeholder & Meta Sample-Value Mapping

Meta requires realistic sample values for every `{{n}}` variable at submission time. Replace the example values below with realistic dummy data matching your actual formats before submitting:

| Token | Type | Meaning | Example Submission Value |
| :--- | :--- | :--- | :--- |
| `[COMPANY_NAME]` | Static (replace pre-submit) | Your business name | *Your actual company name* |
| `[RESCHEDULE_BASE_URL]` | Static (replace pre-submit) | Fixed domain + path prefix | *e.g., `service.yourcompany.com/reschedule`* |
| Body `{{1}}` | Runtime variable | Customer name | `Alex Rivera` |
| Body `{{2}}` | Runtime variable | Service ticket ID | `SR-482910` |
| Body `{{3}}` | Runtime variable | Date + arrival window | `Dec 29, 2026, 2:00 PM–4:00 PM` |
| Button `{{1}}` | Runtime URL suffix | Ticket ID or signed token | `SR-482910` |

*(If your integration uses **named** variables instead of positional ones, swap `{{1}}`–`{{3}}` for `{{customer_name}}`, `{{ticket_id}}`, and `{{arrival_window}}`, plus a matching suffix name for the button.)*

---

### If You Cannot Use a Fixed Reschedule Base URL

If reschedule links come from varying third-party domains (so a fixed URL button prefix won't work), omit the button and replace the last sentence of the body with:

```text
If you need to change this time, reschedule here: {{4}}. Please contact us if you need further assistance.
```
*(Keeping static text after `{{4}}` satisfies Meta's rule against ending a body with a variable.)*

---

### Why This Targets Utility (and Pitfalls to Avoid)

- **Strictly transactional framing:** Explicitly ties the message to an existing repair appointment (ticket ID + arrival window) with neutral, factual wording—no emojis, exclamation marks, discounts, review requests, warranty/maintenance upsells, or promotional CTAs.
- **Formatting compliance:** Does not start or end with a variable, has no adjacent variables, and keeps a high static-word-to-variable ratio so Meta does not reject it for low text density or vague intent.
- **Hardcoded brand name:** Keeping `[COMPANY_NAME]` static rather than turning it into a variable reduces variable count and helps avoid rejection or recategorization (only make it a variable if you send on behalf of multiple distinct brands from one template).
- **Avoid "Do not reply" unless true:** The footer omits `Do not reply` in case customers reply to message support.
- **Recategorization safeguard:** Even after approval, Meta's automated checks can re-categorize a template from Utility to Marketing if wording looks promotional or vague; submit realistic sample values and appeal in WhatsApp Manager if a clean transactional draft is misclassified.

### Details Needed to Finalize

Share these when ready and I can return a submission-ready version (plus the Cloud API JSON payload if you'd like):
1. **Company name**
2. **Reschedule URL format** (fixed base domain + suffix token/ticket ID, static portal link, or variable third-party URL)
3. **Sample customer name**, **ticket ID format**, and **arrival window format** (e.g., whether date is included and timezone)
4. Whether you prefer **positional (`{{1}}`)** or **named (`{{customer_name}}`)** variables and your target **language/locale**
