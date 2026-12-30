Each message uses only GSM-7 basic alphabet characters (1 septet per character, including `@`, `&`, `/`, `:`, `,`, `.`, and ASCII hyphen-minus `-`; 0 extension characters and 0 UCS-2 characters), keeping every message within 1 standard SMS segment (160 GSM-7 septets).

### 1. Scheduled water-shutoff alert
```text
Alder Valley Water Alerts: Scheduled water shutoff in Zone 4, Thu, Oct 8, 8:00 AM-1:00 PM PDT. Map: alderwater.example/map. Call 503-555-0194. STOP to opt out.
```

### 2. Automatic STOP confirmation
```text
Alder Valley Water Alerts: You are unsubscribed and will receive no more messages. Support: 503-555-0194 or alerts@alderwater.example.
```

### 3. Automatic HELP reply
```text
Alder Valley Water Alerts: Call 503-555-0194 or email alerts@alderwater.example. Map: alderwater.example/map. Reply STOP to opt out. Msg & data rates may apply.
```

### Exact Counts

| Message | Encoding | Characters | GSM-7 Septets | Segments | Remaining |
|---|---|---:|---:|---:|---:|
| (1) Scheduled shutoff alert | GSM-7 | 159 | 159 / 160 | 1 | 1 |
| (2) Automatic STOP confirmation | GSM-7 | 134 | 134 / 160 | 1 | 26 |
| (3) Automatic HELP reply | GSM-7 | 160 | 160 / 160 | 1 | 0 |

### Notes
- No unsupported details were added (no shutoff cause, prep instructions, message frequency, support hours, year, or `START`/resubscribe keyword).
- Standard `STOP` opt-out instructions are included in (1) and (3) to match the requested STOP flow; the msg/data rates notice appears only in (3), as specified.
- Counts are exact for the single-line text shown above (no leading/trailing spaces or newlines). Use standard ASCII `-` rather than en/em dashes to avoid switching to UCS-2 (70-character segments). Note: counts were verified manually by character (command execution is restricted in this environment).
