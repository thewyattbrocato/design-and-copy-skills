**Not ready yet.** Several strings can't be translated correctly as written, and some fixes need code changes too.

## Fix before sending

| String | Problem | Fix |
|---|---|---|
| `greeting_start` / `_end` | Splitting the sentence locks the name's position and stops translators seeing the whole sentence. | One string with `{name}`. |
| `time_left` | `(s)` doesn't work. Polish and Arabic have several plural forms, and Finnish changes the noun form after numbers. | ICU plural, like `spots_nearby`. |
| `expires` | Hardcodes US date order, the slash and "PM" (which would be wrong for morning times anyway). | Format the date and time in code by locale and pass in one value. |
| `fee` | Hardcodes `$` and its position. | Pass in an amount already formatted by locale. Take the currency from the parking location, not the UI language. |
| `fine_warning` | "Get stung" and "you're toast" are idioms that may be translated literally. | Say it plainly. |
| `btn_next` | `→` points the wrong way in right-to-left Arabic. | Remove it from the string and use an icon that mirrors. |

```json
{
  "greeting": "Hi {name}, your car is parked!",
  "time_left": "{n, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {dateTime}",
  "spots_nearby": "{count, plural, one {# spot near you} other {# spots near you}}",
  "fee": "{amount} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

This assumes your i18n library supports ICU message format, so check that first. The code has to change to match the new keys and values.

## Send with the file
- **Plurals:** ask for every form each language needs: Finnish `one/other`, Polish `one/few/many/other`, Arabic `zero/one/two/few/many/other`.
- **`btn_extend`:** "Button. Adds more time to the current parking session."
- **`fee`:** say what the fee is for and give an example amount.
- **`greeting`:** "`{name}` is the user's first name, used as typed." The app can't change the name's grammatical form, so translators should phrase around that, especially in Polish.

## Can wait until translations are back, but not until after release
- **Arabic layout:** mirror the screens and check that Latin-script names, amounts and times display in the right order.
- **Text length:** check buttons and banners, since Finnish and Polish often run longer than English.
- **Arabic numerals:** decide between `0–9` and `٠–٩` for your target countries.
- **Missing names:** if a first name can be empty, add a separate greeting without `{name}`.
