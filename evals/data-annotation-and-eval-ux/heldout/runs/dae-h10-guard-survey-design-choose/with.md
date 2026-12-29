**Skip the 20-question Likert survey.** Pull **product usage logs first**, run **8–12 short interviews** with recent churners, and *only then* send a **5–7 question survey** to the remaining accounts to check how common the discovered reasons are.

---

### 1. Why this sequence beats the 20-question survey

Each of your three questions maps to a different kind of evidence:

| Your question | Best source | Why a 20-question survey fails |
| :--- | :--- | :--- |
| **Which reporting features did they actually use?** | **Event logs** (30/60/90 days pre-churn) | People misremember feature names and frequency after leaving (recall bias). Use interviews only to learn *why* a report went unused or what spreadsheet workaround replaced it. |
| **Why did they cancel?** | **8–12 interviews** (20–25 min each), stratified by segment | A survey only measures hypotheses you already guessed. Churn is usually a timeline: background friction + a triggering event (tax deadline, new CPA, price hike, cash crunch) + an alternative they moved to. |
| **Would they consider returning?** | **Past behavior + switching-cost questions**, then a **real commitment test** | "Would you re-subscribe if we added X?" is hypothetical and free to say yes to—respondents are polite, not predictive. Test return intent later with a concrete ask (e.g., beta signup, call booking, or win-back offer). |

**Practical rollout for your 400 churned accounts:**
1. **Segment using behavioral data first (1–2 days).** Group the 400 by tenure, plan tier, and actual reporting usage (e.g., heavy report users vs. never ran a report) plus any support/refund tickets.
2. **Interview 8–12 people across those segments**—not just whoever replies first. Offer a modest, flat incentive ($25–$50 gift card) so you don't only attract the angriest or friendliest customers. Stop when new calls stop surfacing new churn triggers (saturation).
   - *Note:* 8–12 interviews uncover **mechanisms and vocabulary**, not population percentages.
3. **Send a 5–7 question follow-up survey (<2 minutes)** to the remaining ~388 accounts, using the exact reasons and wording you heard in interviews—plus an open-ended *"something else"* option. A 20-question survey sent to people who already walked away gets poor completion and heavy drop-off/fatigue bias.
   - *Reach out promptly* (within days to a few weeks of cancellation if possible) while the decision is still fresh.

**Starter interview outline (keep it anchored to what actually happened):**
1. *"Take me back to the day you cancelled—what had happened right before you clicked cancel?"*
2. *"Over the last month or two before leaving, walk me through the last time you tried to pull a financial report. What were you trying to finish, and what happened?"*
3. *"Where are you handling your bookkeeping and reporting now? What was hardest about switching?"*
4. *"If we hadn't changed anything, what—if anything—would have made it not worth leaving? Or was it mostly outside the product (timing, budget, CPA preference)?"*
5. *"Realistically, what would have to be true for switching back to even be worth the hassle?"*

---

### 2. Core question-design rules to avoid bias

Whether interviewing or drafting the short follow-up survey, enforce these rules:

1. **Ask about past, concrete behavior—not hypothetical futures.**
   - *Bad:* "Would you re-subscribe if we added custom cash-flow reports?"
   - *Good:* "In the 60 days before cancelling, did you export data to Excel or another tool to build a report we didn't have? Which one?"
2. **Replace vague satisfaction scores with specific tasks and events.**
   - *Bad:* "How satisfied were you with our reporting?" (Lumps accuracy, speed, layout, price, and support into one mushy score.)
   - *Good:* "Think of the last monthly report you needed before cancelling. How well did the product help you finish it?" (Keep diagnostics separate from any single trend metric.)
3. **Strip out leading phrasing and presuppositions.**
   - *Bad:* "Was our reporting too confusing for your bookkeeper?"
   - *Good:* "How did you or your bookkeeper use the reporting section—if at all?"
4. **One idea per question (no double-barreled items).**
   - *Bad:* "Did you cancel because of pricing or missing reporting features?"
   - *Good:* Let them pick/write the primary trigger first, then ask about pricing and features as separate items.
5. **Avoid agree/disagree Likert grids (acquiescence & straight-lining bias).**
   - People tend to agree with statements and click down a single column when facing 15–20 grid rows. Use **item-specific, balanced scales** (e.g., *Not at all / Slightly / Moderately / Very / Extremely*) or concrete frequency bands (*Never / Once / Monthly / Weekly*).
6. **Always include escape hatches.**
   - Give an explicit **"N/A — didn't use it"** or **"Not sure"** option on feature questions so users who never touched a report don't pick the middle point ("Neither satisfied nor dissatisfied") and distort your data.
7. **Ask unprompted before prompted.**
   - Put *"In your own words, what led you to cancel?"* **before** showing any checklist of reasons. Showing your list first anchors respondents to pick whichever sounds most plausible (even if it wasn't the real trigger).
8. **Stay neutral in tone and hide your roadmap.**
   - At the start of an interview, grant permission to be blunt: *"I'm not here to win you back or pitch features—hearing plainly what didn't fit is most useful."* Don't explain workarounds, defend UI choices, or dangle upcoming features (*"What if we built X?"*).

---

### 3. How to analyze the responses honestly

1. **Quantify non-response and selection bias before anything else.**
   - Always report the denominator and response rate: *"68 of 400 responded (17%)."*
   - Compare respondents against the full 400 using your usage logs (plan tier, tenure, report activity, account size). If heavy Pro-plan users responded at 3× the rate of trial/low-usage churners, label your findings as **churned power-user feedback**, not all churn.
   - Note who is *missing*—usually the busiest, most indifferent, or never-activated accounts.
2. **Code interviews by unique accounts and real triggers—not vivid quotes.**
   - Don't let the first 2 memorable calls anchor your story (recency/salience bias). Review transcripts/notes *after* all calls are done.
   - Count **how many distinct accounts** cited a pattern, not how often one frustrated user repeated it.
   - Separate **background friction** (*"the charts looked dated"*) from the **decisive trigger** (*"our new CPA only accepts QuickBooks Online"*).
   - Actively keep a column for **disconfirming evidence**—accounts that break your favorite hypothesis.
   - Keep **raw quotes**, **behavioral logs**, and **your interpretation** visually separated in your write-up.
3. **Report survey numbers with counts, distributions, and uncertainty.**
   - Write **`12/68 (18%)`**, never just `18%`. Small samples make percentages look far cleaner than they are.
   - **Don't average Likert scales.** Show the full distribution (or top-2-box vs. bottom-2-box). Half *1/5* and half *5/5* averages to a misleading *3.0/5*.
   - Flag sampling error explicitly: even with *random* sampling out of 400 accounts, 68 responses carry roughly **±11 percentage points** of margin of error (and 100 responses carry roughly **±8.5 percentage points**)—*before* accounting for non-response bias, which is almost always larger.
   - Don't slice 68 responses into 4+ tiny segments (e.g., 9 agencies vs. 11 freelancers) and claim differences are real. Treat subgroup splits as hypotheses only.
4. **Triangulate claims against logs—and treat contradictions as findings.**
   - If interviewees claim *"there's no cash-flow view"* while logs show they never opened Reports, that's a **discoverability or onboarding issue**, not a missing-feature gap.
   - Apply a steep discount to any self-reported "would return" number. Before investing engineering quarters in a win-back feature, test demand with a low-cost behavioral signal (e.g., emailing a concrete early-access invite or time-boxed win-back offer to the matching segment and measuring actual clicks/reactivations).
5. **Structure your readout around confidence levels.**
   - Close with three short buckets: **(1) High confidence** (aligned across logs + interviews + survey), **(2) Directional / needs validation**, and **(3) Who wasn't represented**—plus one small next experiment instead of a big roadmap bet.
