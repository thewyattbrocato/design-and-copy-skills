**Use C: `Items due {date}: {count}`.** It's the only one of the three that can read correctly in your languages without plural rules, because the number sits after a label and no noun has to agree with it.

**For your dev lead:**

- **A breaks in translation.** It glues fragments together in an English word order and offers only two noun forms. Polish needs *1 pozycja, 2 pozycje, 5 pozycji*, and Arabic has more forms still, including a dual. Translators can't fix that from the string file, because the logic and order are in code.
- **B needs something the app can't do.** Without a plural-aware formatter, patrons would likely see the raw braces. As written it also has only the `one` and `other` forms, so it wouldn't be enough for Polish, Arabic or Welsh even with one.
- **C is one whole string with two placeholders.** It works with what you have now, and translators can move `{date}` and `{count}` wherever their language needs them.

The cost is that C is a bit more list-like than "3 items due 5 May". I think that's fine on a loans screen.

**Put this in the file:**

```
# Loans screen. Summary of how many borrowed library items must be returned on one date.
# {date} = return date, already formatted for the language, e.g. 5 May.
# {count} = number of items, e.g. 1, 2, 5, 21.
# Keep the number separate from the noun (label, then number). The app cannot change word forms to match it.
loans.items_due = Items due {date}: {count}
```

The key name is a placeholder, so use your own convention.

**Before launch:**

- **Translators:** check that each language reads naturally with 0, 1, 2, 5 and 21, and with the real formatted date after the wording around it.
- **Arabic:** test on the actual screen in right-to-left layout, with a numeric date and a written-month date if you use both. Check that the date, colon and count appear in the right order.
- **Zero:** if there's nothing due, it's better to hide the line or use a separate "nothing due" string.

When the autumn rewrite brings plural support, you can switch to a full plural message, with each language supplying all its own forms.
