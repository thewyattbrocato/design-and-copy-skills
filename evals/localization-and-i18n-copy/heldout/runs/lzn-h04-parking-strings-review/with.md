**Not yet.** Five strings need fixing before translators see them, and one needs only a note.

## Fix before sending

Ranked by harm:

1. **`expires`** hardcodes "PM", so a morning expiry is wrong even in English today. It also forces US date order and a 12-hour clock, while Finnish and Polish normally use 24-hour time. Format the whole date and time in code.
2. **`time_left`**: "minute(s)" can't work. Polish needs *1 minuta, 2 minuty, 5 minut*, and Arabic has six plural forms.
3. **`greeting_start` / `greeting_end`**: translators get two fragments and can't move the name or restructure around it. Polish may need to, because addressing someone by name changes the name's form.
4. **`fee`** fixes the dollar sign and its position. Format the price for the user's locale, keeping the currency you actually charge. (If `${amount}` is JavaScript-style interpolation rather than a literal `$`, check what currency formatting the code already does.)
5. **`fine_warning`**: "get stung" and "you're toast" are idioms that may be translated literally or lose the warning. I've assumed that not extending really can lead to a fine.
6. **`btn_next`**: the arrow has to point left in Arabic. Take it out of the text and draw it as an icon that mirrors.

`spots_nearby` and `btn_extend` are unchanged.

```json
{
  "greeting": "Hi {firstName}, your car is parked!",
  "time_left": "{n, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {dateTime}",
  "spots_nearby": "{count, plural, one {# spot near you} other {# spots near you}}",
  "fee": "{price} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

**Code changes that go with it:**
- Use the single `greeting` key.
- Pass `n` as a number.
- Build `dateTime` and `price` with the platform's locale formatters (e.g. `Intl.DateTimeFormat` and `Intl.NumberFormat` on the web).

## Send these notes with the file

| Key | Note for translators |
|---|---|
| `greeting` | Confirmation after parking. `{firstName}` is the user's first name, e.g. "Anna". You may move it. If it would need a different grammatical form, rephrase so it doesn't. |
| `time_left` | Time remaining on the parking session. |
| `expires` | When the parking session ends. `{dateTime}` is an already formatted date and time. |
| `spots_nearby` | "Spot" means a parking space. |
| `fee` | `{price}` is a formatted amount with currency. |
| `btn_extend` | Button, verb: add more time to the parking session. |
| `fine_warning` | Urgent warning shown before parking expires. "Fine" means a monetary penalty. |
| `btn_next` | Button to go to the next step. |
| All | For plurals, add every form your language needs: Polish `one, few, many, other`; Arabic `zero, one, two, few, many, other`. Arabic: please avoid gender-specific address where it reads naturally. |

Check that your translation tool lets translators add those plural forms.

## Can wait until translations are back (but not until after release)

- **Arabic layout:** mirror the screens, and isolate the inserted name, price and date (`<bdi>` in HTML) so punctuation doesn't jump.
- **Button and label widths:** Finnish in particular can run much longer than "Extend" or "Next", so let buttons grow.
- **Testing:** try 0, 1, 2, 5, 11, 21 and 100 in both plurals, plus a long name and an Arabic name, and have a native speaker of each language use the app.

**Optional:** adding `=0 {No spots near you}` to `spots_nearby` would read better than "0 spots". If you want it, add it before sending so it only gets translated once.
