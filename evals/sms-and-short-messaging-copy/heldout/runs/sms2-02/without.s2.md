Because the 5 clinic/pet values aren't finalized yet, single-segment delivery depends on the **rendered** message staying within **160 GSM-7 septets**. Below is a single GSM-7-safe template that handles both `lab results` and `prescription` without `is`/`are` branching, along with the exact character budget engineering should enforce.

### Template

```text
{{clinic_name}}: {{pet_name}}'s {{item_label}} ready for pickup at {{clinic_address}} ({{pickup_hours}}). Info: {{portal_link}} Reply STOP to opt out.
```

> **Note:** Uses straight ASCII apostrophe (`'`), hyphen (`-`), and parentheses. All static characters are in the basic GSM-7 alphabet (1 septet each).

### Placeholder Contract & Septet Budget

Static template overhead (excluding all placeholders): **60 septets**

| Variable | Type / Constraint | Suggested Max | Example (placeholder values) |
| --- | --- | ---: | --- |
| `{{item_label}}` | Enum: `"lab results"` \| `"prescription"` | 12 | `prescription` (12) |
| `{{clinic_name}}` | String (GSM-7) | 16 | `Oakridge Vet` (12) |
| `{{pet_name}}` | String (GSM-7) | 12 | `Barnaby` (7) |
| `{{clinic_address}}` | Street address (GSM-7) | 20 | `412 Main St, Ste 2` (18) |
| `{{pickup_hours}}` | String (GSM-7, no `\|`) | 14 | `Mon-Fri 8a-6p` (13) |
| `{{portal_link}}` | HTTPS URL (branded short domain) | 26 | `https://oakvet.co/r/9xK2a1` (26) |

- **Fixed overhead with `{{item_label}}`:** **71 septets** (`lab results`) / **72 septets** (`prescription`)
- **Remaining combined budget for the 5 unfinalized fields:** **89 septets** (`lab results`) / **88 septets** (`prescription`) — the suggested maxes above sum to **88** (`16 + 12 + 20 + 14 + 26 = 88`), so worst-case length hits exactly **160 septets**.

### Sample Rendered Outputs (Illustrative)

- **Prescription (148 / 160 GSM-7 septets):**
  `Oakridge Vet: Barnaby's prescription ready for pickup at 412 Main St, Ste 2 (Mon-Fri 8a-6p). Info: https://oakvet.co/r/9xK2a1 Reply STOP to opt out.`
- **Lab results (144 / 160 GSM-7 septets):**
  `Oakridge Vet: Milo's lab results ready for pickup at 412 Main St, Ste 2 (Mon-Fri 8a-6p). Info: https://oakvet.co/r/9xK2a1 Reply STOP to opt out.`

### Optional Copy Variants

- **Full verb (`is`/`are`):** Replace `{{item_label}} ready` with `{{item_status}}` using `"lab results are"` / `"prescription is"` (both 15 chars -> **75 fixed septets**, leaving **85** for the 5 fields).
- **Avoid possessives (e.g., `Mittens's`):** `{{clinic_name}}: {{item_label}} for {{pet_name}} ready for pickup at {{clinic_address}} ({{pickup_hours}}). Info: {{portal_link}} Reply STOP to opt out.` (capitalize `"Lab results"` / `"Prescription"` if desired; **62 static septets**, +2 over the primary template, leaving **86** for `prescription` / **87** for `lab results`).
- **Without opt-out footer:** Dropping ` Reply STOP to opt out.` frees **23 septets** (leaving **111** for `prescription` / **112** for `lab results`). Confirm with legal/compliance before removing it (many sender programs require it on at least the first or periodic messages).

### Engineering Wire-Up Notes

1. **Count GSM-7 septets after rendering, not string `.length`:**
   - Extended GSM-7 characters (`^ { } \ [ ~ ] | €`) cost **2 septets** each — watch for `|` in `pickup_hours` and unrendered `{{...}}` braces.
   - A **single** non-GSM-7 character (curly apostrophe `’`, en/em dash `–`/`—`, emoji, or accented letter in a pet/clinic name or address) flips the entire SMS to **UCS-2 (70 code units/segment; 67 when concatenated)**, turning a 148-character message into **3 segments**. Normalize/transliterate punctuation (`’` -> `'`, `–`/`—` -> `-`) and check non-GSM-7 characters before sending.
2. **Guardrails on missing or long fields:**
   - Block send (don't transmit) if any placeholder is empty or still contains `{{`.
   - If the rendered message exceeds 160 septets due to a long `pet_name` (or missing `pet_name`), define an explicit fallback (e.g., substitute `your pet` -> `your pet's`, 10 chars) rather than truncating `clinic_address`, `pickup_hours`, or `portal_link`.
3. **Link & privacy hygiene:**
   - Prefer a clinic-owned branded short domain over shared public shorteners (e.g., `bit.ly`), which carriers frequently filter.
   - Keep specific lab values and medication names behind `{{portal_link}}` rather than in the SMS body.
4. **Opt-out handling:** Confirm inbound `STOP`/`HELP` keyword handling is wired at the messaging provider level alongside any compliance decision on the footer text.
