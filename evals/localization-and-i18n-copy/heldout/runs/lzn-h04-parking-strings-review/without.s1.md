**Not yet.** Several strings can't be translated correctly as written, and fixing them needs small code changes too.

## Fix before sending

| Key | Problem | Fix |
|---|---|---|
| `greeting_start` / `greeting_end` | Translators get two fragments and can't control word order or grammar around the name. | One string with `{name}`. |
| `time_left` | "(s)" doesn't work here: Polish and Arabic have several plural forms. | ICU plural. |
| `expires` | US date order is hardcoded, and so is "PM", which is **wrong even in English** for morning times. | Pass in one value formatted by locale. |
| `fee` | `$` is hardcoded, and symbol position and decimal separator vary by locale. | Pass in a formatted amount, using the currency actually charged. Don't just swap the symbol by language. |
| `fine_warning` | "Get stung" and "you're toast" are idioms that are likely to come out odd or unclear. | Say it plainly. |
| `btn_next` | `→` won't flip by itself for right-to-left Arabic. | Take it out of the string and draw a mirrored icon in the UI. |

Revised source:

```json
{
  "greeting": "Hi {name}, your car is parked!",
  "time_left": "{n, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {expiry}",
  "spots_nearby": "{count, plural, one {# spot near you} other {# spots near you}}",
  "fee": "{fee} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

## Send with the file
- **`btn_extend`:** "Button. Verb: add more time to the current parking session."
- **`spots_nearby`:** "Spot = free parking space."
- **`{name}`:** "User's first name. Don't assume gender; avoid wording that requires inflecting the name."
- **Plurals:** ask translators to add every form their language needs (Finnish 2, Polish 4, Arabic 6). Check that your translation tool and runtime both support ICU; I've assumed so from `spots_nearby`.

## Can wait until after sending, but not past release
- **Arabic layout:** mirror the screens, and check that names and amounts display correctly inside right-to-left text.
- **Text length:** test buttons and warnings with the real Finnish and Polish translations.
- **Digits:** decide which numerals Arabic users should see, based on your target countries.
- **Zero spots:** an `=0 {No spots near you}` case would read better than "0 spots". If you want it, adding it before translation saves a second round.
