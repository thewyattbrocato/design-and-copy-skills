**Don't replace the filter bar or the export button.** If you want AI on this page, add it as an optional shortcut that fills in the existing filters.

## Why the replacement is a problem

- **It makes the common task slower.** Your example is three dropdowns and a button. The chat version is a 70-character sentence, a wait, and then a check that it was understood.
- **Money queries are ambiguous.** "Unpaid invoices from last month" could mean issued last month or due last month. Does "unpaid" include partially paid or disputed? Is "Harbor Mill" also "Harbor Mill Logistics"? Dropdowns force those choices into view; chat can guess silently.
- **Errors are hard to spot and can travel.** A CSV missing six invoices looks just like a complete one. It may go to an accountant or drive collection calls before anyone notices.
- **A blank box hides what's possible.** "Overdue > 45 days" tells a bookkeeper that this matters and is one click away. A chat bar makes them remember to ask.
- **It adds ongoing costs.** You take on model fees, latency, outages, evaluation work and a review of what customer financial data goes to a model vendor.

A competitor's launch video shows that they shipped something, not that their users like it or use it.

## What to do instead

1. **Keep the table, filters and Download CSV.**
2. **Check what people actually do (about a week).** Look at which filter combinations and exports are common, and watch five bookkeepers do their month-end work. Collect the questions they *can't* answer on this page today.
3. **Fix the obvious friction.** Likely candidates are saved views, remembered filters, multi-select status and totals for the filtered rows. Let the research decide.
4. **Prototype "Ask" as a compact input beside the filters.**
   - It sets visible, editable filters: `Customer: Harbor Mill` · `Status: Unpaid` · `Issued: Nov 1–30`.
   - It never exports on its own. The user checks the rows and clicks Download.
   - If it can't express a request, it says so rather than approximating.
5. **Set the bar before building.** For example: the filters it produces are right on at least 95% of a test set of real phrasings, and a meaningful share of users come back to it after the first few weeks. If it misses, cut it.

The bigger AI opportunity may be elsewhere, such as suggesting which overdue accounts to chase first or drafting reminder emails. Those save real work instead of re-skinning a filter. Treat them as hypotheses for step 2.

## What to tell your VP

> "I want us to have an AI story too. Replacing the filters risks slower work and wrong exports on the page where customers track their money. Let's add 'Ask Copperline' on top of the filters, where you can type a sentence and watch it set them. It demos well, and if it gets something wrong, the user can see it and fix it. I'd like a week of user research first so we point it at a real problem."

I haven't seen your usage data or your users. If logs showed people regularly struggling to build queries, or needing questions the four filters can't express, I'd push harder on the natural-language input. I still wouldn't remove the direct controls.
