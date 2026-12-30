**Use C: `Items due {date}: {count}`.** It's a label followed by a number, so no word has to change form to agree with the count. That makes it work without plural rules.

**For the dev lead:**

- **A builds the sentence in code.** It fixes the word order and allows only two forms, chosen by the English rule. Polish needs different forms for 1, 2 and 5 (roughly *pozycja, pozycje, pozycji*), and Arabic and Welsh have up to six plural categories. Translators can't fix that from a string file.
- **B needs plural support the app doesn't have**, so readers would probably see the raw braces and keywords. As written it also has only `one` and `other`, so it would need more branches for all three languages even after the rewrite.
- **C is one whole string.** Translators can reword it and move `{date}` and `{count}`, and it needs only placeholders and date formatting, which you already have.

The cost is that C reads a bit more like a table than a sentence. On a loans screen I think that's fine, and you can revisit it after the autumn rewrite.

**Send this note to translators with the string** (put it wherever your process carries comments):

> Loans screen in a public library app. Shows how many borrowed things must be returned by a date. `{date}` is an already formatted date (e.g. 14 January). `{count}` is a number (e.g. 1, 2, 5, 21). Keep it as a label followed by a number: the wording must be correct for any number, so don't make any word agree with `{count}`. You may reorder the placeholders, but don't translate or change them.

**Check before launch:**

- **Numbers:** view it with 1, 2, 5 and 21 in each language, and with 0 if the screen can show it.
- **Dates:** have each translator read it with a real formatted date. Polish and Welsh wording around a date can require the date itself to change form. If it reads wrong, a layout like `Return date: {date}` with the count on its own labelled line may work better.
- **Arabic:** test on a device in right-to-left layout and check that the date, colon and number appear in the intended order.
