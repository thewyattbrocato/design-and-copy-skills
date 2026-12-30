**Use C: `Items due {date}: {count}`.** It's the only one that works in all your languages with the app as it is.

**The case for your dev lead:**

- **C needs no plural rules.** The number sits after a colon as a value, so the noun doesn't have to agree with it. It's one key with two placeholders, and translators can move both to suit their language.
- **A builds English grammar into the code.** `count == 1 ? … : …` allows two forms. Polish needs different forms for 1, 2–4 and 5+ (with exceptions such as 12–14 and 22–24), and Arabic and Welsh each have up to six plural categories. Joining fragments also fixes the word order, so translators can't rearrange the sentence.
- **B needs ICU MessageFormat support,** which you don't have until the autumn, so users would likely see the raw braces and syntax. As written it also has only `one` and `other`, so it would need expanding per language even after the rewrite.

**The trade-off:** C reads a bit like a form label, less natural than "3 items due 5 May". For a loans screen I think that's fine, including "Items due 5 May: 1".

**Before launch:**

- **Give translators a note:** "{count} is a number of library loans. Keep the wording so it doesn't change with the number. You can reorder the placeholders." Otherwise someone may translate it back into "{count} items". In Polish, for example: `Do zwrotu {date}, liczba pozycji: {count}`.
- **Test Arabic on a real screen.** Mixed right-to-left text, dates and numbers can display in the wrong order.
- **Check how `{count}` is formatted.** You said dates are localised, but that may not cover numbers, which matters if your Arabic version should use Arabic-Indic digits.
- **Ask the Welsh and Polish translators to see real formatted dates in the sentence,** since the surrounding wording can affect the form a date needs.
