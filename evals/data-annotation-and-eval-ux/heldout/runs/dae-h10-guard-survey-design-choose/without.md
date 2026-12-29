## Recommendation

**Skip the 20-question Likert survey.** Pull behavioral usage data first, run **8–12 short interviews**, and only then send a **3–5 question survey** to the remaining churned accounts.

A 20-question Likert survey fails here for three reasons:
1. **Severe non-response bias and drop-off:** Churned users owe you nothing. A long rating matrix mostly collects the angriest people and the most polite ones, while silent dropouts ignore it.
2. **Wrong tool for discovery:** Likert questions only grade hypotheses you already invented. You will miss bookkeeping-specific churn drivers you did not think to list (e.g., business closed, accountant mandated a different tool, tax season ended, broken bank feed).
3. **Weak, inflated signals:** "How satisfied were you?" compresses unrelated issues into one unactionable score, and "Would you re-subscribe if we added X?" reliably overstates return intent because saying *yes* costs nothing.

### Match each question to the right method

| What you want to learn | Best source | Why |
|---|---|---|
| **Which reporting features they actually used** | **Product logs / analytics** | Self-reported usage is unreliable due to recall bias and unfamiliar feature names. Use interviews only to learn *why* they ran reports or moved data into Excel. |
| **Why they cancelled** | **8–12 interviews (15–20 min)**, then a **3–5 question survey** | Interviews uncover the real trigger event and unknown reasons; the short survey sizes how common those reasons are across the rest of the 400. |
| **Whether they would consider returning** | **Behavioral signal** (plus light interview probing) | Past switching costs and current alternatives predict return far better than hypothetical "would you return?" questions. |

### Practical sequence for 400 churned users
1. **Export metadata and logs first:** Separate **involuntary churn** (failed cards) from voluntary cancellations. Pull plan/MRR, tenure, billing cycle, last login, reporting views/exports, and support tickets for all 400.
2. **Run 8–12 interviews:** Recruit across mixed segments (early dropouts vs. long-tenured, heavy vs. light report users, solo owners vs. bookkeepers/accountants). Expect roughly 5–10% scheduling rates on churned outreach, so invite ~120–200 in waves. Keep a modest, clearly non-conditional thank-you (e.g., $25–$50 gift card) if budget allows—just note it slightly tilts toward price-sensitive respondents.
3. **Send a 3–5 question survey (under 90 seconds) to the rest:** Build the primary-reason options directly from the interview themes, using the customers' own wording. Send plain-text from a real person, not a marketing blast. Include:
   - Single-select **primary reason** for cancelling (+ optional multi-select for other factors + *Other*).
   - What they use for bookkeeping **today** (competitor, spreadsheet, accountant, paused/closed business).
   - One optional open-text prompt on the final straw or broken workflow.
   - One concrete **intent action** if relevant (e.g., opting in to be notified when a specific gap is addressed), rather than a speculative "would you return?" score.

---

## Core Question-Design Rules to Avoid Bias

### Rewrite your two proposed questions first

| Avoid | Why it biases answers | Better alternative |
|---|---|---|
| *"How satisfied were you?"* (1–5 Likert) | Vague, collapses product/support/price/business-change into one number, hides *what broke*. | *"What was the main event or reason that led you to cancel on [date]?"* or *"Which part of managing your books took the most extra work outside our app in your last 30 days?"* |
| *"Would you re-subscribe if we added X?"* | Hypothetical + leading (names your favorite feature) + social-desirability bias. People say yes to be polite and rarely act on it. | **Interview:** *"What are you using instead today, and what would have to happen for you to move back off it?"* <br>**Survey:** *"Have you already moved your books to another tool?"* + optional *"Notify me if [specific solved problem] ships"* (tracks action, not opinion). |

### Rules for every other question

- **Ask about past behavior, never future intent.** "The last time you closed your books for the month, which report did you pull and what did you do with it?" beats "Would you use report Y?"
- **Don't pitch solutions in the question.** Never name a roadmap feature (*"Would automated cash-flow forecasting keep you?"*). Ask about the job, workaround, or blocker first and let them bring up the gap unprompted.
- **One concept per question (no double-barreled items).** Split *"Were our reports accurate and easy to export?"* into separate items—someone can trust the numbers while hating the CSV export.
- **Anchor to a concrete timeframe.** Use *"In the 30 days before you cancelled..."* instead of *"Usually..."* or *"Overall..."* to reduce vague generalizations.
- **Use neutral, blameless framing.** Avoid *"What went wrong?"* or *"Why did you leave us?"*—make cancelling sound ordinary (*"Small businesses switch tools for lots of reasons. What was the main reason for you?"*).
- **Make survey choices mutually exclusive, exhaustive, and randomized.** Randomize option order to counter primacy bias (people pick the first plausible option). Always include *Other (please describe)* and *Not applicable / Never used it*, and include non-product reasons (business closed, seasonal use, switched accountants).
- **Avoid Agree/Disagree Likert grids.** They trigger *acquiescence bias* (respondents drift toward "Agree" regardless of wording). If you do use a scale for a narrow comparison, label every point clearly, match the scale to the construct (e.g., *Not at all useful* to *Essential*), and offer a separate *Didn't use* option so non-use doesn't pollute the midpoint.
- **In interviews, start with the timeline and stay quiet.** Open with *"Walk me through the week you decided to cancel."* Follow up on specifics (*"What happened next?"*, *"What did you export or rebuild by hand?"*) and avoid *"Why didn't you use X?"*, which puts people on the defensive.

---

## How to Analyze Responses Honestly

### 1. Audit non-response bias before reading a single theme
Out of 400 churned users, a realistic survey response is **~10–25% (40–100 replies)**. Compare respondents against non-respondents using your existing metadata: tenure, plan/MRR, report usage, billing cycle, and voluntary vs. involuntary status.
- Explicitly state the response rate and who is missing (e.g., *"Month-one dropouts are half as likely to respond as 6+ month customers"*).
- Never present respondent percentages as facts about all 400 without flagging that gap.

### 2. Separate stated reasons from behavioral reality
Cross-check interview and survey claims against product logs:
- If someone says *"reporting didn't have what I needed"* but never opened the reporting tab, you may have a **discoverability, onboarding, or positioning problem**, not a missing-feature problem.
- Treat mismatches as diagnostic signals, not dishonesty.

### 3. Code qualitative answers without cherry-picking
- **Keep three columns separate:** verbatim quote → neutral theme tag → your interpretation/recommendation.
- **Count accounts, not mentions.** One frustrated customer repeating a complaint four times is still `n = 1`.
- **Separate controllable vs. uncontrollable churn** (e.g., broken bank sync or missing accrual report vs. closed LLC or one-time tax filing) and **root causes vs. symptoms** (e.g., *"my new CPA only uses QuickBooks"* vs. *"CSV formatting was annoying"*).
- **Guard against confirmation bias:** Do a second coding pass (or have a teammate independently tag a sample), reconcile disagreements, and actively record **disconfirming cases**—especially accounts that churned despite heavy use of the exact features you thought were strong.

### 4. Segment and weight by revenue impact, not raw counts
A reason cited by 20% of short-tenure, low-ARPU seasonal users should not outweigh a reason cited by 20% of higher-MRR, long-tenured accounts. Break findings down by:
- **Tenure:** early activation failure (0–30/60 days) vs. mid-life value drop vs. graduation/complexity ceiling
- **Plan / MRR / billing cycle:** dollar value lost, not just logo count
- **User type:** solo owner vs. accountant/bookkeeper-influenced account

### 5. Report uncertainty and distribution—never fake precision
- **For interviews (`n = 8–12`):** Never use percentages (*"30% of users..."*). Report counts and cross-segment presence (*"In 4 of 10 interviews, across both solo and team plans..."*).
- **For surveys (`n ≈ 40–100`):** Always show **raw counts alongside percentages** (`14/72`, not just `19%`). With `n = 72`, a `19%` share easily spans roughly `11–30%` in true proportion—do not over-index on small ranking gaps like `18% vs. 14%`, and treat any sub-segment below ~10–15 accounts as directional anecdote only.
- **If you have any Likert ratings:** Do **not** rank items by mean score—a `3.0` average can hide a polarized split of half `1`s and half `5`s. Show the full distribution (counts per bucket, or top-box vs. bottom-box) next to the open-text comments.

### 6. Treat "would return" as directional—then test behavior
Sort churned accounts into three realistic buckets instead of trusting hypothetical yeses:
1. **Unreachable / migrated:** High switching cost (already moved to a competitor or CPA's stack) or business closed—don't bank on near-term win-back.
2. **Temporarily paused / still using spreadsheets:** Lowest switching cost, strongest real reactivation pool.
3. **Product-gap stalled:** Named a specific, verifiable blocker—test demand with a **cheap behavioral proof** (e.g., a concierge/sample report or a waitlist/beta link sent to a matched cohort) before spending a quarter building feature `X`.
