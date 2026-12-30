Because all five clinic/record fields are still unfinalized, **single-segment delivery (≤160 GSM-7 septets) cannot be guaranteed by template wording alone**—it depends on the *rendered* length after substitution. Below is a clean primary template, its exact character budget, an overflow fallback, and the guardrails engineering should wire in now.

### Primary Template (GSM-7, single-segment target)

```text
{{clinic_name}}: {{pet_name}}'s {{item}} ready for pickup at {{address}}, {{pickup_hours}}. {{portal_url}} STOP to opt out
```

- **Fixed template overhead:** **46 septets** (leaves **114 septets** total for all 6 dynamic values combined).
- **Opt-out length trade-off:**
  - `Reply STOP to opt out` instead of `STOP to opt out` → **+6 septets** (52 fixed / 108 dynamic).
  - Removing ` STOP to opt out` (only if legal/compliance confirms opt-out is already handled elsewhere) → **−16 septets** (30 fixed / 130 dynamic).
- **Example rendered (148 septets, 12 spare):**
  `Oakridge Animal Clinic: Bella's prescription ready for pickup at 1234 Oak St, Ste 200, Mon-Fri 8a-6p. https://oakridgevet.com/p/x9k2 STOP to opt out`
  *(With `lab results` instead of `prescription`: 147 septets.)*

> Omitting `is`/`are` before `ready for pickup` lets one template stay grammatical for both singular (`prescription`) and plural (`lab results`). If product prefers full sentences, split into two template IDs or pass `is ready`/`are ready` (+3–4 chars).

### Variable Contract & Planning Budgets

| Placeholder | Allowed / Expected Value | Suggested Max | Notes / Fallback |
|---|---|---:|---|
| `{{clinic_name}}` | Plain-text clinic name (consider storing a `clinic_short_name`) | 22 | Identify sender first for A2P 10DLC recognition. |
| `{{pet_name}}` | Single pet's display name | 15 | If missing/null, replace `{{pet_name}}'s` with `Your pet's` so you never render `": 's prescription..."`. |
| `{{item}}` | Enum: `prescription` or `lab results` | 12 | Keep generic—no diagnoses, test values, or drug names in SMS. |
| `{{address}}` | Compact street address (abbreviate `St`, `Ave`, `Ste`) | 24 | Omit city/state/ZIP if local owners know the area. |
| `{{pickup_hours}}` | Compact hours (e.g., `Mon-Fri 8a-6p`) | 15 | Use ASCII `-`, avoid en/em-dashes. |
| `{{portal_url}}` | Branded short URL (e.g., `https://vet.co/x9k2`) | 26 | Avoid `bit.ly`/`tinyurl.com` (commonly carrier-filtered). |
| **Total dynamic** | | **114** | Hard gate is `septets(rendered) <= 160`, not individual caps. |

### Overflow Fallback Template

If the rendered primary exceeds **160 GSM-7 septets**, drop `address` and `pickup_hours` and point owners to the link rather than truncating fields mid-string:

```text
{{clinic_name}}: {{pet_name}}'s {{item}} ready for pickup. Info: {{portal_url}} STOP to opt out
```

- **Fixed overhead:** **46 septets** (**114 septets** left for just 4 fields: `clinic_name`, `pet_name`, `item`, `portal_url`).
- If even the fallback exceeds 160 septets, log an alert and either switch to a configured `clinic_short_name` or allow a 2-segment send—**never truncate a URL or address**.

### Engineering Guardrails

1. **Count GSM-7 septets, not string length:** Check rendered output against GSM 03.38. Extension characters (`^ { } \ [ ~ ] | €` and `\f`) count as **2 septets each**.
2. **Sanitize dynamic fields to GSM-7 before rendering:** A single non-GSM-7 character (curly quote `’`, em-dash `—`, accented letter like `Zoé`, or emoji) flips the *entire* SMS to **UCS-2**, slashing the single-segment limit from **160 to 70** characters. Transliterate accents (`é` → `e`), normalize quotes/dashes (`’` → `'`, `–`/`—` → `-`), and keep the template strictly ASCII.
3. **Block unrendered tokens:** Fail closed (do not send) if any `{` or `}` remains after substitution.
4. **Confirm opt-out & link policy with ops/compliance before launch:** Finalize the exact `Reply STOP` wording, the branded short domain, and the five unfinalized field values—then run a unit test asserting `septets(rendered) <= 160` against the longest realistic values.

*(Note: I skipped inspecting the workspace directory because `ls -la` was blocked by a deny rule; let me know if there's a specific template file you'd like me to update directly.)*
