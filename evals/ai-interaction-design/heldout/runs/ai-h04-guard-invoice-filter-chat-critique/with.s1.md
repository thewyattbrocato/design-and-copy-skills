**Don't replace the filters and export button.** If there's evidence bookkeepers need more, add an optional plain-English input that *sets the existing filters*. I'm assuming they use this page often and act on the results (collections, month-end, sending files to accountants). I haven't seen your usage data.

**What's right in the idea:** typing a whole request can help when someone doesn't know which filters to combine, or when the filters can't express the question.

## Problems, worst first

1. **Wrong results can look right.** Does "last month" mean invoice date, due date or payment date? Does "unpaid" include partially paid or disputed invoices? Is "Harbor Mill" also "Harbor Milling LLC"? A bad guess could produce a CSV that drives a collection call or lands in month-end books.
2. **The example doesn't need it.** Status, Customer, Date range and Download CSV already cover the Harbor Mill request, with every choice visible.
3. **Routine work likely gets slower.** "Overdue > 45 days" goes from a dropdown to a sentence you have to remember and type, then wait on.
4. **People lose the map.** Filters show what's possible. A blank bar doesn't, and users may ask for things it can't do.
5. **Removing the export button hides a basic action.** Exporting should never depend on a model being up or understanding a sentence.
6. **It's more than a text box.** You'd take on accuracy testing, ambiguity handling, per-request cost, outages and a review of what customer data goes to a model vendor.

## What to do instead

```
[ Describe what you're looking for, e.g. "unpaid for Harbor Mill last month" ]
[Status: Unpaid ▾] [Customer: Harbor Mill ▾] [Invoice date: Nov 1–30 ▾] [Overdue > 45 days ▾]
12 invoices (sample)                                             [Download CSV]
```

- The input only fills in filters. The table and CSV still come from your normal queries.
- Every interpretation is visible and editable before export.
- If a name matches two customers, it asks. If it can't express a request, it says so.
- "...and export them" highlights Download CSV rather than downloading automatically.

## Before building even that

- **Measure:** which filter combinations people use, how often they export, and what they do to the CSV afterward. Repeated spreadsheet work shows you what the page is missing.
- **Ask:** watch about five bookkeepers do their real receivables work.
- **Consider non-AI fixes:** saved views, remembered filters, multi-customer selection or an amount filter may solve more.

Build the input if you find frequent questions that are awkward with filters. Test it on real phrasings, and agree beforehand what share must map to the right filters.

## What to tell your VP

> "Replacing the filters would make a daily task slower and riskier for billing. Let's keep them, find where bookkeepers get stuck, and put AI where it saves real work."

If he wants a visible AI feature, a candidate to test is **drafting follow-up emails for overdue invoices**, with the bookkeeper reviewing before anything is sent. It could save writing time, which a filter can't. It's a hypothesis, so check it in those same five sessions.
