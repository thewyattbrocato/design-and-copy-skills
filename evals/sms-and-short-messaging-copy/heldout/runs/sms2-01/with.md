**1. Scheduled water-shutoff alert**

```text
Alder Valley Water: Zone 4 water shutoff scheduled Thu, Oct 8, 8:00 AM-1:00 PM PDT. Map: alderwater.example/map
Call 503-555-0194. Reply STOP to opt out
```
152/160 septets | GSM-7 | 1 segment

**2. Automatic STOP confirmation**

```text
Alder Valley Water Alerts: Unsubscribed. You will not receive more texts. For help, call 503-555-0194 or email alerts@alderwater.example
```
136/160 septets | GSM-7 | 1 segment

**3. Automatic HELP reply**

```text
Alder Valley Water Alerts: For help, call 503-555-0194 or email alerts@alderwater.example
Msg/data rates may apply. Reply STOP to opt out
```
137/160 septets | GSM-7 | 1 segment

---

- **Encoding & link note:** All three messages use plain GSM-7 basic characters only (zero extension characters, zero curly quotes or en-dashes, and no trailing punctuation touching the URL or email). Counts treat each line break as 1 LF septet (`\n`) with no trailing newline; CRLF (`\r\n`) adds 1 septet to messages 1 and 3 (still 1 segment each). Message 1 keeps `alderwater.example/map` bare to match the fact sheet and leave 8 septets of headroom—confirm HTTPS support before adding `https://` (+8 septets, reaching 160/160), and trim wording slightly if you add it.
- **Keyword & footer note:** No `START` rejoin instruction, message-frequency disclosure, or extra contact details were added because they were not in the fact sheet, and the msg/data rates notice appears only in the HELP reply. Configure `STOP` (plus standard synonyms) and `HELP`/`INFO` case-insensitively, and do not append global SMS footers or signatures that could push message 1 past 160 septets.
