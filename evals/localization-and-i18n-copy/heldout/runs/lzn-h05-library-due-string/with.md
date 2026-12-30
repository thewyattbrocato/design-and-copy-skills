**Use C.** It's the only one of the three that works within your constraint: a whole string the translator can reorder, with no plural logic.

```
loans.items_due = Items due {date}: {count}
```

**The case for your dev lead**

- **A breaks in translation.** It glues fragments together in English word order, and its `count == 1` test is an English plural rule. Polish needs different noun forms for 1, 2 and 5, and Arabic has more forms still. Translators can't fix either problem from the string file.
- **B won't run.** It's ICU plural syntax, which the app can't process until the rewrite, so users could see the raw braces. Its `one`/`other` branches would also need expanding for Polish, Welsh and Arabic.
- **C needs no plural forms.** The number sits after a label, so no word has to agree with it. Translators can move `{date}` and `{count}` wherever their language needs them.

The cost is that C reads a bit more like a label than a sentence. "Items due 14 January: 1" is slightly stiff but correct.

**Note to send translators**

```
# Loans screen. {count} = number of library items (books, DVDs etc.), e.g. 3.
# {date} = their due date, already formatted for your language, e.g. 14 January.
# Keep this as a "label: number" structure. No word should change form
# depending on {count}. You may reorder the placeholders.
```

**Check before launch**

- **Welsh and Polish:** ask translators to check that the words around `{date}` work with real formatted dates. A preceding preposition or article can require a different form.
- **Arabic:** test on a device, right-to-left, with a real date, and check that the date and count appear in the right places.
- **Zero loans:** if the screen can show this with a count of 0, use a separate "nothing on loan" string.
