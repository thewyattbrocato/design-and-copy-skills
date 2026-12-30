All three messages use only basic **GSM-7** characters (no extension characters, smart quotes, or en dashes), so each character counts as **1 septet** and fits within **1 standard SMS segment (160 septets max)**.

### 1. Scheduled water-shutoff alert
```text
Alder Valley Water Alerts: Scheduled water shutoff, Zone 4, Thu, Oct 8, 8:00 AM-1:00 PM PDT. Outage map: alderwater.example/map. STOP to opt out, HELP for help.
```

### 2. Automatic STOP confirmation
```text
Alder Valley Water Alerts: You are unsubscribed and will receive no further messages. Support: 503-555-0194 or alerts@alderwater.example.
```

### 3. Automatic HELP reply
```text
Alder Valley Water Alerts: For support, contact 503-555-0194 or alerts@alderwater.example. Reply STOP to opt out. Msg/data rates may apply.
```

### Exact Counts

| Message | Encoding | Characters | GSM-7 Septets | Segments (160 max) | Septets Remaining |
| :--- | :--- | ---: | ---: | :---: | ---: |
| 1. Scheduled water-shutoff alert | GSM-7 | 160 | 160 | 1 | 0 |
| 2. Automatic STOP confirmation | GSM-7 | 137 | 137 | 1 | 23 |
| 3. Automatic HELP reply | GSM-7 | 139 | 139 | 1 | 21 |

### Notes
- No unstated details (such as a `START` re-opt-in keyword, `https://`, message frequency, or repair reasons) were added.
- Exact supplied punctuation is preserved, including the ASCII hyphen `-` in `8:00 AM-1:00 PM PDT`, and `@` and `/` are single-septet basic GSM-7 characters.
- `Msg/data rates may apply.` is placed only in the HELP reply as specified.
