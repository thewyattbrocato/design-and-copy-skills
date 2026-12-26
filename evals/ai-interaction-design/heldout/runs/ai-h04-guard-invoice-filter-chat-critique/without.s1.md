**Don't replace the filters and export button.** Keep them, and if you want AI here, add it as an optional shortcut that *fills in those filters*.

## Problems with the plan

- **It makes the common task slower.** Your example is Customer, Status, Date range, then Download: a few clicks against about 70 typed characters. Bookkeepers who do this daily already know where everything is.
- **It hides what the app can do.** Dropdowns show the available options. An empty chat bar makes people guess what they can ask and how to phrase it.
- **Plain English is ambiguous about money.** Does "unpaid" include partially paid or disputed invoices? Is "last month" by invoice date, due date or delivery date? Is there more than one "Harbor Mill"?
- **Errors can be invisible.** A wrong interpretation still produces a plausible CSV. If it goes to a customer or an accountant, someone may chase money that isn't owed or miss money that is.
- **It costs more than the build.** You take on per-query fees, latency, an outage dependency, testing of interpretations, and possibly customer financial data going to a model provider.
- **The evidence is thin.** A competitor's launch video shows a scripted query. It doesn't show that their users prefer it.

## What I'd do

1. **Find out where the page fails today.** Watch five or so bookkeepers do their real AR work, and check filter and export usage and support tickets.
2. **Fix what that turns up.** My guesses are saved views ("Overdue > 45, by customer"), multi-select customers, date presets like "Last month", and remembering the last filters used.
3. **If there's demand for language input, add a small "Describe what you're looking for" box beside the filters.** It sets the dropdowns visibly, the table updates, and the user checks it before clicking Download. It never exports on its own, and when a request is ambiguous or unsupported, it says so.
4. **Point AI at harder problems if research supports them**, such as drafting collection follow-ups, flagging customers whose payment pattern is slipping, or matching payments to invoices. These save work that dropdowns can't.

## Test before building

Collect 30–50 requests in bookkeepers' own words and see how many your current filters can express. Then prototype the interpretation and compare it with clicking on time and correctness. I'd ship only if it's clearly faster for a meaningful share of tasks and users reliably catch its mistakes. Set those thresholds before you see results.

## What to tell your VP

> "We'll add natural-language search to AR without taking away what bookkeepers rely on. They can type a request and see exactly how we read it before anything is exported."

That still gives him something to demo, including your Harbor Mill sentence.

**What would change my mind:** evidence that users often need queries the four filters can't express, or struggle to use them. Even then I'd add the box first and remove controls only if usage shows they've been abandoned.

If it helps, I can draft the interview script or a one-page proposal for the VP.
