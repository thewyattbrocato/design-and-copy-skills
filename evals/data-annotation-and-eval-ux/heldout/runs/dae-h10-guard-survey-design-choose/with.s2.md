### Recommendation: Skip the 20-question Likert survey. Pull usage logs first, run 10–15 interviews, then send a 3–5 question survey.

Sending a 20-question Likert survey to 400 churned subscribers is the worst starting point for all three of your questions:

- **Length destroys representativeness.** Churned small-business owners have almost no incentive to spend 8–10 minutes helping a vendor they just left. Expect a low response rate skewed toward the angriest users and the unusually polite.
- **"How satisfied were you?" hides the cause.** A 2/5 could mean their CPA insisted on QuickBooks/Xero, their business shut down, a bank feed kept breaking, or they hit a price hike. You cannot act on an averaged satisfaction score.
- **"Would you re-subscribe if we added X?" produces false positives.** Hypothetical intent invites courtesy bias—saying "4/5 likely" costs nothing, while switching bookkeeping tools carries real migration pain, tax-season risk, and habit inertia.
- **Memory is a bad way to measure feature usage.** Churned users forget which report they clicked or confuse your feature names. **Product telemetry** answers *what they used*; **interviews** answer *why*.

#### The better sequence for your 400 churned accounts

1. **Audit behavioral data first (1–2 days).** Before talking to anyone, segment the 400 accounts using existing logs:
   - Separate **involuntary churn** (failed cards) from **voluntary cancellations**—they are different problems.
   - Tag tenure (e.g., `<60 days` vs. `6+ months`), MRR/plan, business type, whether an accountant/bookkeeper seat was active, support tickets, and **actual reporting usage** (views, filters, PDF/CSV exports, and exports right before cancellation).
2. **Run 10–15 exploratory interviews first (1–2 weeks).** Purposively recruit across distinct segments from your audit (for example: short-tenure churn, long-tenure heavy report users, zero-report users, and accounts with an external accountant). Keep calls to 20–30 minutes. Offer a fair, **product-neutral** thank-you incentive (e.g., a $40–$75 gift card)—never a subscription credit, which skews your sample toward people open to returning. Stop adding interviews once new calls stop surfacing new cancellation stories within each segment.
3. **Send a 3–5 question survey to the remaining ~385 accounts (Week 3).** Build the answer choices from the *actual* reasons you heard in interviews, using customers' own phrasing. Use the survey strictly to **size how common each pattern is**, not to discover new ones. *(If you genuinely cannot run interviews on your timeline, still cut the 20-question Likert survey down to 3–5 focused questions with an optional opt-in for a 15-minute call.)*

---

### Core Question-Design Rules to Avoid Bias

| Rule | What goes wrong (bookkeeping example) | Better phrasing |
|---|---|---|
| **Ask about past behavior, not hypotheticals** | *"Would you re-subscribe if we added automated cash-flow forecasting?"* | *"Walk me through the last time you checked whether you could cover upcoming bills. What did you actually do?"* And for returning: *"What are you using for bookkeeping now, and what would have to change there before you'd even consider switching again?"* |
| **Don't lead or pitch your roadmap** | *"How frustrating was it that we didn't support custom CPA reports?"* | *"Take me back to the week you decided to cancel. What was going on in your business, and what finally pushed you to click cancel that day?"* |
| **Anchor to concrete moments, not vague satisfaction** | *"How satisfied were you with our reporting features? (1–5)"* | Pull actual report clicks from logs, then ask: *"Think about the last report you ran in the 30 days before cancelling—what decision or task were you trying to finish, and did you end up exporting it anywhere?"* |
| **Keep every question single-barreled** | *"Did you leave because pricing felt too high or reporting didn't fit your accountant's workflow?"* | Split them: ask for the **single primary reason** you cancelled (mutually exclusive list + "Other"), then an optional multi-select for **secondary contributing factors**. |
| **Provide neutral options, randomization, and escape hatches** | Forced ratings with no opt-out, fixed option order, or loaded labels (*"terrible"* → *"amazing"*). | Randomize categorical answer order to limit primacy bias. Always include **"I never used this / Don't remember / N/A"** and **"Other (please specify)"** so respondents don't invent answers. |
| **Make blunt honesty safe** | Running an "exit call" through sales/CS, defending features, or pitching a discount mid-call. | Have a PM or researcher run it and state up front: *"I'm not here to win you back or pitch anything. Blunt feedback is the most useful—we're trying to understand where the product stopped fitting."* |
| **Probe the replacement, not a wishlist** | *"What feature should we build next?"* (people recite competitor marketing pages). | *"What happened right after you cancelled? What are you doing for bookkeeping today instead?"* |

> **Pre-commit to your decisions.** Before launching, write down what action each pattern would trigger (e.g., *"If high-MRR churn concentrates around CSV exports to CPAs, we prioritize accountant-ready packs; if churn happens before bank linking completes, we fix onboarding rather than adding reports"*). That keeps you from retrofitting data to a favorite roadmap bet.

---

### How to Analyze the Responses Honestly

1. **Always report the denominator, response rate, and non-response skew.**
   Never write *"45% of churned customers cancelled over missing X."* Write *"45% of survey respondents (27 of 60; 16% of the 385 surveyed) cited X."* Then compare **respondents vs. non-respondents** using your Step 1 telemetry (tenure, MRR, report usage, support tickets, voluntary vs. involuntary churn). If long-tenure power users over-responded and day-10 churners stayed silent, state that gap plainly rather than extrapolating to all 400.

2. **Match your numbers to your method—and show uncertainty.**
   - **Interviews (n = 10–15):** Do **not** convert small samples into percentages (*"67% of users..."* from 8 of 12 is misleading). Report **raw counts, segments, and verbatim mechanisms** (e.g., *"6 of 12 interviewees—all using an external CPA—left after their accountant requested a different file format"*).
   - **Survey (e.g., n = 60 of 385):** Show raw counts (`n/N`) beside percentages and keep random-sampling error in mind—even at 60 replies out of 385, a 30% result carries roughly a **±11 percentage point** 95% confidence interval (and ~±12 points near 50%), *before* accounting for non-response bias. Treat two causes separated by 4–5 points as tied, not ranked winners.

3. **Separate addressable churn from structural churn, and weight by revenue.**
   Keep *unaddressable* exits (business closed, seasonal pause, sold, migrated to an ERP after hiring an in-house finance team) separate from *addressable* product/pricing/workflow churn. Report both **account count** and **share of churned MRR**—losing 25 low-tier accounts to price sensitivity is a very different business problem than losing 10 high-MRR annual accounts because reporting failed their CPA review.

4. **Triangulate what people say against what they did.**
   Cross-check survey/interview claims against usage logs. If someone cites "confusing reports" yet never connected a bank account or opened the Reports tab, that points to activation or expectations—not report UI complexity. When memory and telemetry conflict on *frequency*, trust telemetry; use interviews to explain *why*.

5. **Code open text with discipline and look for disconfirming evidence.**
   - Write short, explicit codebook definitions, including **"Unclear / insufficient detail"** so ambiguous comments aren't forced into neat themes.
   - Code **one primary cancellation trigger** separately from secondary factors so root causes don't get inflated by minor annoyances.
   - Have a second person blind-code ~20–30% of responses (or 3–4 transcripts) and reconcile disagreements.
   - Explicitly record **counter-evidence**—stories that contradict your leading hypothesis—and keep **observations** (quotes/logs), **interpretations** (themes), and **recommendations** clearly separated in the readout.

6. **Discount "would consider returning" heavily—test it with real friction.**
   Do not treat positive answers to "would you return?" as a revenue forecast. If you want to know whether a specific gap actually justifies rebuilding for win-backs, convert stated interest into a **behavioral test**: invite those respondents to a scoped early-access pilot, a migration call, or a waitlist with a concrete launch window and pricing. Count the people who actually take the step—not the ones who said "maybe" on a form.
