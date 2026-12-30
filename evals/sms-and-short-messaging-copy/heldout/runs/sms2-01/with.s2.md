### 1. Scheduled water-shutoff alert

```text
Alder Valley Water: Zone 4 water shutoff scheduled Thu, Oct 8, 8:00 AM-1:00 PM PDT. Map: https://alderwater.example/map Reply STOP to opt out.
```
`142/160 septets | GSM-7 | 1 segment`

### 2. Automatic STOP confirmation

```text
Alder Valley Water Alerts: You are unsubscribed and will not receive more texts. For support, call 503-555-0194 or email alerts@alderwater.example
```
`146/160 septets | GSM-7 | 1 segment`

### 3. Automatic HELP reply

```text
Alder Valley Water Alerts: Call 503-555-0194 or email alerts@alderwater.example for help. Msg/data rates may apply. Reply STOP to opt out.
```
`138/160 septets | GSM-7 | 1 segment`

**Notes**
- `https://` was added to `alderwater.example/map` for reliable mobile tap-to-open detection; confirm the map resolves over HTTPS (dropping the scheme trims message 1 to 134/160 septets if needed).
- `START` re-entry, message frequency, and any extra notice on messages 1–2 were left out because they are not in the fact sheet; keep `STOP` (and standard opt-out synonyms) to a single final confirmation, and add `START` re-entry only if your program enables it.
