**Don't replace the filter bar or the export button.** A fast table with four filters is very likely better than chat for this job. If you want AI on this page, add it as an optional shortcut that sets those filters. I'm assuming bookkeepers use the page repeatedly, for collections and month-end work; I haven't seen the product or any usage data.

**What already works:** the table is fast, the filters show what's possible, the active selection is visible, and the same clicks give the same result every time. Keep all of that.

## Problems with the plan, worst first

1. **A plausible but wrong export.** "Unpaid invoices for Harbor Mill from last month" leaves open whether "last month" means invoice date or due date, whether "unpaid" includes partial payments, and which account is meant if two names are similar. A CSV missing three invoices looks just like a correct one, and it may drive collection calls or a month-end close.
2. **Routine work gets slower.** "Overdue > 45 days" is one control. Typing it takes longer, and then the user has to check how it was interpreted.
3. **Capabilities become hidden.** Dropdowns show the options. A blank bar makes people guess, and invites questions it may not handle ("why did Harbor Mill short-pay?").
4. **New failure modes and costs.** You take on latency, outages, per-query cost and testing of many phrasings. If invoice or customer data goes to a model provider, check your customer contracts too.
5. **The evidence is thin.** A launch video shows a scripted query, not whether bookkeepers use the feature.

## What to build

```
[Describe what you're looking for… (optional)                         ]
[Status ▾] [Customer ▾] [Date range ▾] [Overdue > 45 days]  [Download CSV]
12 invoices · Unpaid · Harbor Mill · Invoice date: Nov 1–30, 2026
```
*(sample data)*

- **Text sets the filters; it doesn't answer.** The result is the same table, with the interpretation shown in controls the user can correct.
- **It never exports on its own.** "…and export them" applies the filters and highlights Download CSV.
- **It asks when unsure**, for example between two matching customers.
- **It admits limits.** "I can filter by status, customer, date and overdue age" beats silently dropping part of a request.

## Before committing engineering time

1. **Check how the page is used.** Which filter combinations are common, and what happens after export?
2. **Watch about five bookkeepers do real AR work.** If they keep rebuilding the same view, **saved views** will probably help more than AI. If they export to fix things up in Excel, add the missing columns or sorting.
3. **If they do struggle to express queries**, prototype the text box and compare it with the filters on time to a *correct* export. Agree on the pass mark beforehand.

## For your VP

> "Replacing the filters risks making daily billing slower and exports less trustworthy. Let's keep them, check where bookkeepers actually lose time, and put AI where it removes real work."

To give him an AI bet worth announcing, test **drafting collection follow-ups** for overdue invoices, with the bookkeeper reviewing every message before it's sent. It could save writing time, which filtering can't. It's still a hypothesis, so ask about it in the same five sessions.

If leadership insists on a visible AI entry point now, ship the optional box above and keep everything else.
