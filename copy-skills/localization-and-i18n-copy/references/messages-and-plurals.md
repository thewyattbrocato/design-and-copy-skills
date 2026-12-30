# Messages and plurals

## Whole messages

Word order, agreement and punctuation all differ, so the translator needs the full sentence.

```js
// Breaks: three fragments, English order
t("sharedWith") + " " + n + " " + t("people")
```
```json
"album.sharedCount": "{count, plural, =0 {Not shared yet} one {Shared with # person} other {Shared with # people}}"
```

- Links and bold: keep them in the sentence with named tags, `Read the <guide>printing guide</guide> first.`
- Colons, full stops and quotation marks belong in the string. French puts a space before a colon; Japanese and Chinese use their own marks.
- A control inside a sentence ("Remind me [3] days before") cannot be reordered. Make it a label, a control and a unit.
- Do not insert a translated noun into another sentence (`Delete {itemType}?`). Its gender and case change the words around it. Use one message per type or a `select`.

## Placeholders

Named by meaning: `{ownerName}`, not `{0}` or `%s`. Where the platform requires printf style, number them (`%1$s`, `%2$d`) so they can move. Same names in every language. Say what each contains.

## Plurals

Languages have between one and six forms. The names are grammatical categories, not numbers.

| Language | Categories for whole numbers |
|---|---|
| Japanese, Chinese, Korean, Thai, Vietnamese, Indonesian | other |
| English, German, Dutch, Swedish | one (1), other |
| French | one (0 and 1), other; many for exact millions |
| Spanish, Italian, Portuguese | one, other; many for exact millions |
| Polish | one (1), few (2-4, 22-24...), many (0, 5-21...) |
| Russian, Ukrainian | one (1, 21, 31...), few (2-4, 22-24...), many (0, 5-20...) |
| Czech, Slovak | one (1), few (2-4), other |
| Arabic | zero, one, two, few (3-10), many (11-99), other |

Fractions often use another category, which is why `other` is always required. Confirm any language not listed in the Unicode plural rules.

- Put the whole clause in each branch, including the verb.
- Write source branches for the source language only. Translators add theirs: tell them they may, and check that the tool allows it.
- `one` in Russian covers 21, so "one" without a number there would be wrong. Keep `#` in `one`. Arabic `one` and `two` are exact, and natural Arabic often drops the numeral.
- `=0` is for exact zero ("No photos yet"). The category `zero` does nothing in English.
- Pass a number, not a formatted string. `#` formats it.
- Ordinals (1st, 2nd) use `selectordinal`.
- Two counts in one sentence multiply the branches. Split into two sentences or two messages.
- With `select` and `plural` together, put `select` outside.

A list of languages in a brief does not mean you must write their translations; when you do supply target branches, include every category from the table and mark them for native review.

## Gender

First rewrite so it does not matter ("{name} left a comment"). Use `select` only if the product really knows the person's form of address, and always with `other`. Never guess from a name.

## Escaping

In ICU messages an apostrophe directly before `{` or `}` (and before `#` in a plural) starts quoted text, so `l'{item}` prints the braces. Double it (`''`) or use a typographic apostrophe. Other apostrophes are fine in most modern libraries; older Java formatting needs every one doubled. Plain JSON, Fluent and default i18next do not use this rule: a doubled apostrophe there shows as two.

i18next without an ICU plugin does plurals with key suffixes (`photo_one`, `photo_other`) and `{{count}}`. Android uses `<plurals>`; Apple uses string catalogs with variations. Fluent example:

```ftl
shared-count = { $count ->
    [0] Not shared yet
    [one] Shared with { $count } person
   *[other] Shared with { $count } people
}
```

## Dates, money, numbers, lists

| Data | Pitfall | Do |
|---|---|---|
| date | 03/04 is two different days | locale date format with the month in words, or a skeleton |
| calendar date with no time | read as midnight UTC, it can show the day before | parse as a local or plain date |
| time | 12-hour assumed, zone missing | locale time format; add the zone when readers are elsewhere |
| money | symbol fixed in the text; `$` is many currencies | locale currency format with the currency code as data |
| number, percent | separators and spacing differ | locale number format |
| "3 days ago" | plural and word order | relative-time format |
| list | `join(", ")` | locale list format |
| sorting | accented letters land last | locale collation |

In the message leave a placeholder for the formatted value and say so in the note. Do not convert currency; formatting a price is not changing it.
