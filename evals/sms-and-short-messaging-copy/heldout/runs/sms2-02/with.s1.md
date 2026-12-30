```text
[clinic]: Pickup ready for [pet_name] ([item]). [address], [hours]. Portal: [link]
```
`36/160 septets fixed | GSM-7 | 1 segment (max 156/160 rendered with budgets below)`

### Placeholder budgets (124 variable septets available)

| Placeholder | Max septets | Wiring notes / allowed values |
|---|---:|---|
| `[clinic]` | 22 | Finalized clinic name (kept first for lock-screen sender recognition) |
| `[pet_name]` | 12 | Pet's first name |
| `[item]` | 14 | `lab results` (11), `prescription` (12), or `prescriptions` (13) |
| `[address]` | 26 | Compact street address (abbreviate `St`, `Ave`, `Ste`) |
| `[hours]` | 18 | Pickup hours using ASCII hyphen (format examples: `Mon-Fri 8am-6pm` = 15, `M-F 8:30am-5:30pm` = 17) |
| `[link]` | 28 | Branded portal URL including `https://` (leaves 20 chars for domain + path); no trailing punctuation |
| **Total variables** | **120** | **156/160 rendered (4 septets of headroom)** |

- **Sanitize and count before sending:** Normalize incoming CMS/PMS fields to GSM-7 ASCII (especially curly apostrophes/quotes, en-dashes `–` in hours like `Mon–Fri`, em-dashes `—`, non-breaking spaces, and emojis) and never rely on gateway smart-encoding — one character outside GSM-7 shifts the entire message to UCS-2 (70 UTF-16 code units for 1 segment, 67 per part once concatenated). Count the 2-septet GSM-7 extension characters (`^ { } \ [ ~ ] | €` and form feed) as 2 each. If a rendered message legitimately needs non-GSM-7 characters (such as `á`, `í`, `ó`, `ú`, `ç`, or a non-Latin script), keep the script intact and budget it against UCS-2 instead of stripping it.
- **Unfinalized fields, links, and opt-out caveat:** Confirm all five open fields before launch and use a branded domain for `[link]` (never a generic public shortener, which triggers carrier spam filtering). Because total variable room is 124 septets, you can reallocate unused space if one finalized field runs over its cap — or drop `Portal: ` to reclaim 8 septets (fixed boilerplate drops from 36 to 28). As a transactional pickup notice, this omits `Reply STOP to opt out` to preserve space; keep automated single-segment GSM-7 `STOP`/`HELP` keyword replies wired up, and check with your carrier campaign/legal counsel on whether an opt-out footer is required for your opt-in flow (appending ` Reply STOP to opt out` adds 22 septets).
