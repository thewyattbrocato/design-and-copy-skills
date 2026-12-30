**Not yet.** Several strings would force wrong grammar or formatting whatever the translator does.

## Fix before sending

| String | What goes wrong | Fix |
|---|---|---|
| `greeting_start` / `greeting_end` | The translator gets two fragments and can't move the name or restructure the sentence around it. | One message with `{name}` |
| `time_left` | "(s)" can't express Polish (1 minuta, 2 minuty, 5 minut) or Arabic's plural forms. | ICU plural |
| `expires` | Forces US month/day order, and "PM" is shown even for morning times. | One `{expiry}`, formatted by the device's locale tools |
| `fee` | Hard-codes the dollar sign and its position. | `{amount}` arrives already formatted as currency |
| `fine_warning` | "Stung" and "toast" are English idioms, and the message never clearly mentions a fine. | Say it plainly |
| `btn_next` | `→` won't flip by itself, so in Arabic it can point backwards. | Remove it from the string and draw a mirroring icon |

```json
{
  "greeting": "Hi {name}, your car is parked!",
  "time_left": "{n, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {expiry}",
  "spots_nearby": "{count, plural, one {# spot near you} other {# spots near you}}",
  "fee": "{amount} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

I assumed your library supports ICU messages, since `spots_nearby` already uses that syntax. I also assumed the warning appears while there's still time to extend; check that the wording is true where it shows.

**Code changes that must ship with this file:**
- Replace the two greeting keys with `greeting`.
- Pass `n` as a number, not preformatted text.
- Build `expiry` and `amount` with locale formatters. Keep the currency you actually charge; only its display changes.
- Add the arrow icon to the Next button.

## Send with the file

- **`{name}`:** user's first name, e.g. "Anna". Don't rely on knowing its gender or being able to inflect it.
- **`{expiry}`:** a date and time.
- **`{amount}`:** money including the currency symbol, e.g. "$4.50".
- **`btn_extend`:** button that adds time to the current parking session. It's a verb.
- **Plurals:** Polish needs `one`, `few`, `many`, `other`. Arabic needs `zero`, `one`, `two`, `few`, `many`, `other`. Finnish needs `one`, `other`. Check that your translation tool lets translators add these.
- **Arabic address:** use wording that works for any gender where possible.

`spots_nearby` and `btn_extend` are unchanged.

## Can wait until translations are back, but not until after release

- **Right-to-left layout:** mirror the Arabic screens, and isolate `{name}` so a Latin-script name doesn't disturb the sentence order.
- **Text length:** check buttons and the warning in Finnish and Polish, which often run longer than English.
- **Review on screen:** have a native speaker of each language check the strings in the app, especially the fee and fine wording.
