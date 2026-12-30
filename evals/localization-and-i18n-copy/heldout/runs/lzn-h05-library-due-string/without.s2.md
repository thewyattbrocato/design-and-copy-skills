**Use C.** It's the only one of the three that works without plural rules, because the number sits after a label and the sentence doesn't have to agree with it.

**The case for your dev lead**

- **A fails in all three new languages.** It hard-codes English's two forms and English word order. Polish needs different noun forms for 1, 2–4 and 5+ (with 22–24 behaving like 2–4), and Arabic and Welsh each have up to six plural categories. Translators can't fix that from the string file, and `" due "` in code never gets translated at all.
- **B needs plural support the app doesn't have.** It's ICU MessageFormat, so your loader would most likely show the raw syntax or mishandle the nested braces. It's the right thing to move to after the autumn rewrite.
- **C needs only what you already have:** one key, two placeholders, and translators can reorder them.

```
loans.due_summary = Items due {date}: {count}
```

The cost is that it's a bit less conversational than "3 items due 5 May". In return, you avoid "5 item-wrong-form" errors on a public service.

**Send this note to translators**, since C only works if they keep the structure:

> Keep {count} separate, after a label and colon. No word should need to change depending on the number (or use whatever equivalent layout is natural in your language). {date} arrives already formatted; check that the words around it still read correctly with it.

**Before launch**

- **Dates in context:** check real dates in each language, as a preposition or case ending next to `{date}` could be wrong. A layout like "Due date: {date}" can get around that.
- **Arabic layout:** test the screen right-to-left with real values, since numbers, punctuation and dates can appear in an unexpected order.
- **Zero loans:** "Items due {date}: 0" is odd, and there may be no date to show. Use a separate "no items on loan" string, which needs only a simple `count == 0` check.
