**Not yet.** Five things should change before you send these, because translators can't fix them from their side.

## Fix before sending (worst first)

1. **`expires` is wrong.** "PM" is hard-coded, so morning expiry times are mislabeled, even in English today. It also forces US month/day order. Format the date and time in code using the user's locale.
2. **`fee` hard-codes the dollar sign and its position.** Pass in an already formatted amount. Set the currency from what you actually charge, not from the user's language.
3. **`time_left` can't be pluralized.** "minute(s)" has no good equivalent in Polish or Arabic, where the noun changes form across several number categories.
4. **The greeting is split in two.** Translators can't reliably move the name or see the whole sentence.
5. **`fine_warning` relies on two English idioms,** "get stung" and "toast". A literal translation could be nonsense, in a message about money. I've made it plain.

I'd also take the arrow out of `btn_next`: a typed `→` will likely still point right in Arabic, which is backward there.

```json
{
  "greeting_parked": "Hi {firstName}, your car is parked!",
  "time_left": "{n, plural, one {# minute left} other {# minutes left}}",
  "expires": "Expires {date} at {time}",
  "spots_nearby": "{count, plural, one {# spot near you} other {# spots near you}}",
  "fee": "{amount} fee",
  "btn_extend": "Extend",
  "fine_warning": "Extend your parking now to avoid a fine.",
  "btn_next": "Next"
}
```

`spots_nearby` and `btn_extend` are unchanged.

**Code changes that go with this:**
- Replace `greeting_start` and `greeting_end` with `greeting_parked`.
- Pass `date` and `time` in place of `MM`, `DD`, `h` and `m`.
- Pass `amount` formatted as currency (for example with `Intl.NumberFormat`).
- Draw the Next arrow as an icon that flips in right-to-left layouts.

This assumes your library handles ICU plurals, as `spots_nearby` suggests.

## Send these notes with the file

| Key | Note for translators |
|---|---|
| `greeting_parked` | Confirmation after parking. `{firstName}` is the user's first name, e.g. "Sam". Word it so the name doesn't need to be inflected (watch the Polish vocative). |
| `time_left` | Parking time remaining. Include every plural form your language needs. |
| `expires` | When the parking session ends. `{date}` and `{time}` arrive already formatted. |
| `spots_nearby` | Number of free parking spaces near the user. Include every plural form. |
| `fee` | Label showing a charge. `{amount}` includes the currency, e.g. "$2.50". |
| `btn_extend` | Button, verb: add more time to the parking session. |
| `fine_warning` | Warns that the user may be fined if time runs out. Urgent but not jokey. |
| `btn_next` | Button: go to the next step. |

Check that "free parking spaces" is what `spots_nearby` really counts. I inferred that, and the other descriptions, from the keys and English text.

## Before release (translation can start now)
- **Arabic layout:** mirror the screens for right-to-left.
- **Names:** isolate `{firstName}` so a Latin-script name doesn't scramble Arabic punctuation (`<bdi>` on the web, or Unicode isolate characters).
- **Digits:** decide which digits Arabic users see, and use them consistently for counts, times and money.
- **Testing:** check buttons for clipping, especially in Finnish and Polish, and try plurals with 0, 1, 2, 5, 11, 21 and 100.

## Can wait
- A friendlier zero case, such as "No spots near you".
- Bringing back a playful warning. If that voice matters to your brand, have each translator adapt it rather than translate it.
