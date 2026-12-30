Because the five dynamic fields are not finalized yet, **single-segment delivery (≤160 GSM-7 septets) cannot be guaranteed by the template alone**—engineering will need to enforce max-length caps (or an overflow fallback) and validate the rendered message length at send time.

### Template (GSM-7 safe, 28 static chars)

```text
{{clinic_name}}: Pickup ready for {{pet_name}} ({{item_type}}). {{clinic_address}}, {{pickup_hours}}. {{portal_url}}
```

- Uses `"Pickup ready for ..."` to stay grammatical for both singular (`"prescription"`) and plural (`"lab results"`) and to avoid `'s` edge cases on pet names.
- Omits a trailing period after `{{portal_url}}` so phones auto-link the URL cleanly.
- If your SMS/10DLC campaign requires inline opt-out wording on every message, append ` Reply STOP to opt out.` (**+23 chars**):

```text
{{clinic_name}}: Pickup ready for {{pet_name}} ({{item_type}}). {{clinic_address}}, {{pickup_hours}}. {{portal_url}} Reply STOP to opt out.
```

---

### Character Budget

- **GSM-7 single-segment limit:** **160 septets** (crossing 160 splits into 153-septet segments).
- **Fixed template overhead:** `28` static + `12` (`"prescription"`, vs. `11` for `"lab results"`) = **40 septets** without opt-out, or **63 septets** with inline opt-out.
- **Remaining budget for the 5 unfinalized fields:** **120 septets** (no opt-out) or **97 septets** (with opt-out).

Suggested max-length caps (all adjustable as long as the sum stays within the remaining budget):

| Placeholder | Notes / Format | Max chars (no opt-out) | Max chars (with opt-out) |
| --- | --- | ---: | ---: |
| `clinic_name` | Brand/short clinic name | 25 | 20 |
| `pet_name` | Mapped pet name field (truncate cleanly if longer) | 15 | 12 |
| `item_type` | Enum: `"lab results"` (11) \| `"prescription"` (12) | *(12 fixed)* | *(12 fixed)* |
| `clinic_address` | Street line only (omit city/state/ZIP if tight) | 30 | 25 |
| `pickup_hours` | Compact format (e.g., `Mon-Fri 8am-6pm`) | 20 | 15 |
| `portal_url` | Shortened redirect link, no tracking/UTM params | 30 | 25 |
| **Total dynamic (5 unfinalized fields)** | | **120** | **97** |
| **Rendered max** | +28 static + 12 `item_type` (+ 23 opt-out) | **160** | **160** |

**Why capping matters (rendered examples):**
- **Short values (1 segment):** `Oakridge Vet: Pickup ready for Bella (prescription). 123 Oak St, M-F 8a-6p. https://v.co/abc12` → **94 septets** (**117** with opt-out).
- **Unformatted values (2 segments — overflow):** `Oakridge Veterinary Clinic: Pickup ready for Sir Barkington (prescription). 1234 Oakridge Blvd, Austin, TX 78701, Mon-Fri 8:00 AM-6:00 PM. https://portal.oakridgevet.com/pickups/9f8a7b` → **184 septets** (**207** with opt-out).

---

### Engineering Notes

1. **Measure GSM-7 septets, not string length:**
   - Count extension characters (`^ { } \ [ ~ ] | €`) as **2 septets** each.
   - Sanitize or transliterate dynamic values before rendering—any single non-GSM-7 character (curly quotes `‘ ’ “ ”`, em/en dashes `— –`, ellipsis `…`, non-breaking spaces, emojis, or non-GSM-7 accented letters) switches the entire SMS to **UCS-2**, cutting the single-segment limit from **160 to 70**.
2. **Validate required fields and null/missing values:**
   - Never emit raw `{{...}}` tokens or broken punctuation like `Pickup ready for ().`. If `pet_name` isn't finalized yet or a record lacks one, define a fallback (e.g., `"your pet"` = 8 chars).
   - Restrict `item_type` to an allowlist (if sending a combined notice is possible, add an explicit option like `"labs & Rx"` = 9 chars so it fits within the 12-char reservation).
3. **Define deterministic overflow behavior (don't silently bill 2 segments):**
   - When a rendered message exceeds 160 septets, apply fallbacks in order: shorten `portal_url` via a redirect domain, trim `clinic_address` to street-only, abbreviate `pickup_hours`, truncate `pet_name` using ASCII `...` (not `…`), or drop `clinic_address`/`pickup_hours` and keep `portal_url` as the source of details.
   - Log any rendered message where `segments > 1` so overflows are caught immediately.
4. **Keep clinical details out of the SMS:** Put actual results, medication names, and billing info behind `portal_url`.
5. **Confirm opt-out requirement before locking caps:** Verify with your SMS provider/compliance owner whether `Reply STOP to opt out.` must appear on every transactional message or only on initial opt-in/periodically, since it takes 23 septets out of the budget.
6. **Pre-launch test cases:** Run the final GSM-7 segment estimator against (a) `"prescription"` vs. `"lab results"`, (b) longest real pet/clinic names plus Unicode/emoji inputs, (c) a full worst-case `portal_url`, and (d) missing `pet_name`.

Once you finalize the clinic name, address, hours format, and short-link domain, share their exact lengths and I can lock the final field caps and overflow rules.
