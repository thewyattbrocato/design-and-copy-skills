**Not yet.** Several strings would force translators to produce wrong grammar or formats.

## Fix before sending

1. **Greeting (`greeting_start` / `greeting_end`):** Merge into one string with `{name}`, so translators control word order and punctuation. This needs a code change too.
2. **`time_left`:** "minute(s)" doesn't translate. English and Finnish have two plural forms, Polish four and Arabic six. Use ICU plural syntax.
3. **`expires`:** Month/day order and the 12-hour clock are hardcoded. "PM" is also fixed text, so **morning expiry times are wrong in English today**. Format the date and time in code using the user's locale.
4. **`fee`:** Remove the hardcoded `$`. Pass in an amount already formatted for the user's locale, using the currency actually being charged. Translating the app shouldn't change dollars into euros or złoty.
5. **`fine_warning`:** "Get stung" and "you're toast" are English idioms that are likely to come out odd or confusing. Use plain wording.
6. **`btn_next`:** Take the arrow out of the string. In Arabic it should point left, so make it an icon that mirrors with the layout.

`spots_nearby` is already structured correctly. Check that your translation tool and app library support ICU plurals, including the extra Polish and Arabic forms. I added an optional `=0` case so users don't see "0 spots near you".

## Revised source

```json
{
  "greeting": "Hi {name}, your car is parked!",
  "time_left": "{count, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {date} at {time}",
  "spots_nearby": "{count, plural, =0 {No spots near you} one {# spot near you} other {# spots near you}}",
  "fee": "{amount} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

The code has to change to match: `{n}` becomes `{count}`, and `name`, `date`, `time` and the formatted `amount` need to be passed in.

## Send along with the file

- **`btn_extend`:** "Button. Verb: add more time to the current parking session."
- **`fee`:** "`{amount}` includes the currency symbol."
- **Buttons generally:** give a character limit if space is tight.

## Can wait until the translations are back (but not until after release)

- **Arabic layout:** mirror the interface for right-to-left.
- **Mixed-direction text:** isolate names and amounts (e.g. `<bdi>` on web) so a Latin name doesn't scramble an Arabic sentence.
- **Digits:** decide which numerals Arabic users see, based on your target countries.
- **Text length:** test for clipping, especially Finnish and Polish on buttons.
