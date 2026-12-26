**Don't replace the filter bar and export button.** If you want an AI feature here, add it as an optional shortcut that *sets* the existing filters, and only after a cheap test shows bookkeepers want it.

## What's wrong with the plan

- **The showcase query is slower than what you have.** "Show me unpaid invoices for Harbor Mill from last month and export them" is about 70 characters of typing. Today it's three filter picks and a button.
- **Wrong answers can look right.** Does "last month" mean invoice date, delivery date or due date? Calendar month or past 30 days? Does "unpaid" include partially paid or disputed invoices? A bookkeeper could send a customer or accountant a CSV that's missing rows and never know.
- **You lose discoverability.** The dropdowns show what's possible. An empty chat box makes users guess, and "Overdue > 45 days", presumably there because it matters to collections, stops being visible.
- **Repeat work gets worse.** AR is a routine. People want the same view, the same way, every time, not slightly different phrasings that may be read differently.
- **It costs more than a text box.** You'd own intent parsing, customer name matching, ambiguity handling, accuracy testing, latency, per-query cost, outages and a review of what customer data goes to a model provider.
- **The evidence is a launch video.** It shows a scripted query working once. It doesn't show adoption, error rates or whether filters were removed.

## What to do instead

1. **Check how the page is used now.** Which filters, which combinations, how often people export, and what they do with the CSV afterwards.
2. **Talk to 5–8 bookkeepers.** Watch them do collections and month-end. Ask where they leave Copperline for a spreadsheet; that's where your opportunity is.
3. **Fix what that turns up.** Likely candidates are saved views ("Harbor Mill, unpaid, last month"), multi-select customers, sorting and totals, and remembering the last filters.
4. **Test natural language cheaply.** Put an optional "Describe what you're looking for" field beside the filters. It fills in the dropdowns visibly, so the user can check and correct them, then click Download. It never exports on its own.
5. **Set the bar before building.** For example: repeat use after the first few weeks, how often users correct the filters it set, and time to export compared with dropdowns. Agree what result means you remove it.

If "AI-first" is the real goal, look for work filters can't do: drafting overdue reminders, flagging short pays and why, or matching remittances to invoices. These are guesses until your interviews confirm them, but they could save hours rather than a few clicks.

## What to tell your VP

> "I want us to have an AI story that holds up with customers, not just in a video. Replacing filters risks wrong exports in the part of the product where people handle money. Let's keep them, test a plain-English shortcut with a few customers, and use the same research to find an AI feature that saves real time."

I haven't seen your usage data or users. If it turns out people regularly need combinations the four filters can't express, the case for natural language gets much stronger, though I'd still keep the results shown as editable filters.
