**Don't replace the filter bar or the Download CSV button.** For this page, that would make a fast, predictable task slower and less trustworthy. I'm assuming bookkeepers use it repeatedly for collections and reconciliation, and that exports sometimes go to accountants or customers.

**What works now:** the table is fast, the filters show exactly what you're looking at, the same clicks give the same result, and export is one obvious action.

**Problems with the plan, worst first**

1. **Wrong results can look right.** In "unpaid invoices for Harbor Mill from last month," does "last month" mean invoice date or due date? Does "unpaid" include partially paid or disputed invoices? Which account is it if there are two similar customer names? A wrong guess can produce a plausible CSV that's missing money.
2. **It's more work for the example itself.** That request is a few dropdown picks and a click. Typing the sentence, waiting and checking the interpretation is likely slower, especially for someone who does it all day.
3. **People lose sight of what's possible.** "Overdue > 45 days" tells a user that this view exists and matters. A blank chat bar doesn't.
4. **It adds ongoing cost.** A model in the path brings latency, per-query spend, outages, testing for misreadings, and questions about sending customer billing data to a model provider.

A competitor's launch video shows what they chose to announce, not whether their customers use it.

**What to do instead**

1. **Keep the filters and export.**
2. **Add saved views** such as "Over 45 days" or "Harbor Mill, open." This needs no AI and targets repeat work.
3. **If plain-language entry proves useful, add it as an optional box that sets the existing filters:**

```
[ Describe what you're looking for…                      ]
Status: Unpaid ×   Customer: Harbor Mill ×   Invoice date: Nov 1–30 ×
14 invoices (sample)                              [Download CSV]
```

The model translates the sentence into filters, and your existing query does the rest. The user can see and fix any mistake, then clicks Download themselves. If a name or term is ambiguous, it asks. If it can't express a request with the filters, it says so rather than approximating.

**Check before building step 3**

- Look at which filter combinations and exports people actually use.
- Ask 5–8 bookkeepers what they can't find or do on this page today.
- Collect the sentences they would type. If most map to the four filters, the box adds little. If they ask for things like "who got slower at paying this quarter," you've found a reporting need worth scoping separately.

**What to tell your VP**

> "Let's not trade our fastest billing screen for a chat box. We'll ship saved views, test whether bookkeepers want to ask in plain English, and if they do, add it on top of the filters so they can verify every result before money data leaves the app."

If he wants a visible AI story, I'd look for work that is tedious today, such as drafting overdue-payment reminders for review or matching proof-of-delivery documents to invoices. Those are hypotheses to test with users, but they could save real effort in a way that replacing four dropdowns probably won't.
