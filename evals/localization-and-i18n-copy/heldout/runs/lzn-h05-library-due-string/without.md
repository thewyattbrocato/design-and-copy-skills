**Use C.** It's the only one that works in all your languages without plural rules.

**The case for your dev lead:**

- **C never needs the noun to agree with the number.** The count sits after a colon as a value, so "Items due 3 May: 1" and "Items due 3 May: 7" both work. It's a plain string with two placeholders, which your app already supports, and translators can move `{date}` and `{count}` wherever their language needs them.
- **A builds English grammar into the code.** It offers only two forms, chosen by `count == 1`. Polish needs different forms for 1, 2–4 and 5+ (and again at 22–24), while Arabic and Welsh have up to six plural categories. The concatenation also fixes the word order, and `" due "` as written can't be translated.
- **B needs ICU MessageFormat, which you don't have.** With plain substitution, users could see the raw syntax. Even with ICU support, `one` and `other` alone aren't enough: each language's translation would need its own set of categories.

**The trade-off:** C reads a bit more like a form label than a sentence. That's a reasonable price for this launch, and you can revisit it with proper plurals after the autumn rewrite.

**Before launch:**

- **Add a translator note**, for example: "Keep the number separate, after a label. Don't write it as '{count} items', because the app can't change the noun to match."
- **Test Arabic on a real device.** Mixing right-to-left text with dates and numbers can put the colon or parts of the date in the wrong place. Check the layout with actual formatted dates.
- **Ask translators to check the wording around `{date}`**, since formatting the date correctly doesn't guarantee it fits the surrounding grammar. Give them sample dates from each month.
