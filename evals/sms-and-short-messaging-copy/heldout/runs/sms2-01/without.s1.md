All three messages use only standard **GSM-7 basic** characters (no extension-table characters such as `^ { } \ [ ~ ] |` and no non-GSM-7 characters such as smart quotes or en/em dashes), so each character counts as **1 septet** and fits within 1 standard SMS segment (**160 GSM-7 septets max**).

### 1. Scheduled Water-Shutoff Alert
```text
Alder Valley Water Alerts: Scheduled water shutoff in Zone 4, Thu, Oct 8, 8:00 AM-1:00 PM PDT. Map: alderwater.example/map. STOP to opt out, HELP for help.
```

### 2. Automatic STOP Confirmation
```text
Alder Valley Water Alerts: You are unsubscribed and will receive no further messages. Questions? Call 503-555-0194 or email alerts@alderwater.example.
```

### 3. Automatic HELP Reply
```text
Alder Valley Water Alerts: Call 503-555-0194 or email alerts@alderwater.example. Map: alderwater.example/map. STOP to opt out. Msg & data rates may apply.
```

### Exact Counts

| Message | Characters | GSM-7 Septets | Extension / Non-GSM-7 Chars | Encoding | Segments | Remaining (of 160) |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| 1. Scheduled shutoff alert | 155 | 155 | 0 / 0 | GSM-7 | 1 | 5 |
| 2. STOP confirmation | 150 | 150 | 0 / 0 | GSM-7 | 1 | 10 |
| 3. HELP reply | 154 | 154 | 0 / 0 | GSM-7 | 1 | 6 |

### Notes
- `@` (in `alerts@alderwater.example`), `&`, `/`, `-`, `:`, `,`, `.`, and `?` are all in the GSM-7 basic table (1 septet each); the shutoff window uses an ASCII hyphen-minus (`-`) rather than an en-dash (`–`) to avoid switching to UCS-2 (70-character limit).
- Unsupplied details—such as shutoff cause, restoration guidance, message frequency, and a resubscribe keyword like `START`—were intentionally omitted, and the msg/data rates notice appears only in the HELP reply as specified.
- Counts were verified manually (shell execution was denied in this environment), with the same totals across chunk, word, and running-sum checks.
