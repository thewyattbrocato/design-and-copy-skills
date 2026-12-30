**1. Scheduled water-shutoff alert**

```text
Alder Valley Water: Zone 4 water shutoff, scheduled Thu, Oct 8, 8:00 AM-1:00 PM PDT. Call 503-555-0194. Map: alderwater.example/map
Reply STOP to opt out
```
`153/160 septets | GSM-7 | 1 segment`

**2. Automatic STOP confirmation**

```text
Alder Valley Water Alerts: You are unsubscribed and will not receive more alerts. For support, email alerts@alderwater.example or call 503-555-0194.
```
`148/160 septets | GSM-7 | 1 segment`

**3. Automatic HELP reply**

```text
Alder Valley Water Alerts: Call 503-555-0194 or email alerts@alderwater.example for support. Msg/data rates may apply. Reply STOP to opt out.
```
`141/160 septets | GSM-7 | 1 segment`

**Notes**

- **Link scheme tradeoff (Message 1):** `alderwater.example/map` omits `https://` to match the fact sheet and keep the phone number and opt-out inside 1 segment (`153` septets, including `1` LF newline). Adding `https://` pushes it to `161` septets (`2` concatenated segments capped at `153` septets each due to the 7-septet UDH overhead); if you prefer `https://` for more reliable mobile tap-to-open detection (after confirming HTTPS is active), drop `Call 503-555-0194. ` to bring it to `142/160` septets.
- **Keyword and encoding details:** No `START` rejoin instruction or rate notice is added to the STOP reply because neither was supplied for it; add `START` only if your program supports re-opting in (and keep the total at or under `160` septets). Configure `STOP` (plus standard synonyms such as `CANCEL`, `END`, `QUIT`, and `UNSUBSCRIBE`) and `HELP`/`INFO` case-insensitively. All three drafts use GSM-7 basic characters only (zero UCS-2 triggers or two-septet extension characters); confirm your gateway does not convert straight hyphens or append extra footers.
