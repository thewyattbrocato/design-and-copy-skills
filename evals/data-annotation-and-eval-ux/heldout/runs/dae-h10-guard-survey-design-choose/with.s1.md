### 1. Recommendation: Do **not** send the 20-question Likert survey

Skip the 20-question survey as your first move. It will give you low response rates, distorted scores, and confident-sounding answers to the wrong questions:

* **Churned SMB owners won't finish 20 questions.** Expect low response rates skewed toward the angriest and most polite ex-customers.
* **You don't know the real options yet.** Closed-ended Likert items lock you into your own guesses and miss external causes (business closed, seasonal pause, accountant forced a switch to QuickBooks/Xero).
* **`"How satisfied were you?"` averages unrelated things** (onboarding, bugs, price, support) into a mood score that can't tell you what to fix.
* **`"Would you re-subscribe if we added X?"` measures politeness, not revenue.** Hypothetical-intent questions routinely overpredict actual return rates.

**Use this sequence instead**—matching each method to the question it can actually answer:

| Step | Method | What it answers | Scope |
| --- | --- | --- | --- |
| **1. First** | **Pull usage & billing telemetry** | *Which reporting features they actually used* (and when usage dropped before cancellation) | All **400** accounts (zero recall bias, zero non-response bias) |
| **2. Second** | **Run 10–15 short interviews** (20–30 min, modest unconditional thank-you incentive) | *Why they left*, what triggered the switch, what they use now, and why reports were used or ignored | Stratified across telemetry segments (e.g., `<30d` early churn, long-tenure churn, heavy report users, dormant accounts) |
| **3. Third** | **Send a 3–5 question micro-survey** (~60–90 sec) | *How common* the interview-discovered reasons are across the rest of the cohort | Remaining ~385 cancelled accounts |
| **4. Later** | **Run a behavioral win-back test** (beta invite, migration help, or targeted reactivation offer) | *Whether they will actually return* (revealed behavior, not survey promises) | Only the "fix-blocked / reachable" subset |

> **If you truly can't run interviews:** At least replace the 20-question survey with a **1-question plain-text email** (`"What was the main thing going on when you decided to cancel?"`) to discover themes first, then build the short structured survey from the replies.

---

### 2. Core Question-Design Rules to Avoid Bias

1. **Ask about past behavior, never hypothetical futures.** Past effort (building spreadsheets, exporting CSVs, paying a bookkeeper) proves real demand; future "would you?" answers don't.
2. **Anchor to a specific moment, not an overall rating.** Walk through the week they clicked cancel rather than asking how they felt in general.
3. **Start broad and unprompted before mentioning your own hypotheses.** Once you name pricing or a missing report, it anchors and contaminates every later answer (acquiescence bias).
4. **Stay neutral and non-leading.** Don't pitch upcoming fixes, sound defensive, or assume the product is at fault (many SMB churn events are business closures or CPA mandates).
5. **Ask one thing per question (no double-barreled items).** Split "customize and share" into separate questions.
6. **Replace `"why didn't you..."` with actual workflow.** Asking why someone skipped a feature puts them on the defensive and triggers made-up rationalizations; ask how they currently handle the job instead.
7. **Don't ask memory-heavy frequency questions.** Pull report-run counts from logs; use interviews to learn *what decision* the report supported.
8. **Design clean closed-ended options (for the follow-up survey).**
   * Separate **one primary reason** (single-select, forces trade-off) from **contributing factors** (multi-select).
   * Always include `"Not applicable / didn't use this"` and `"Other (write-in)"`.
   * Randomize answer order to cancel primacy bias.
   * If using a scale, balance positive and negative anchors and label every point.
9. **Remove courtesy / sponsor bias.** Frame outreach neutrally (`"Honest criticism helps us stop building the wrong things"`) and keep interviews separate from any sales pitch or win-back script.
10. **Measure return *friction*, not return *sentiment*.** Ask about switching costs, lock-in, and data status instead of `"Would you come back?"`.

#### Quick rewrites for your bookkeeping SaaS

| Avoid (biased / low signal) | Ask instead (behavioral / neutral) |
| --- | --- |
| *"How satisfied were you with our reporting?"* | *"Think back to the last report you ran before cancelling—what decision or person was it for, and what did you do after exporting it?"* |
| *"Would you re-subscribe if we added automated cash-flow reports?"* | *"How are you tracking cash flow this month—and what workarounds are you using right now?"* |
| *"Did missing custom P&L exports cause you to cancel?"* | *"Walk me through the week you decided to cancel. What was the main trigger?"* *(Probe `"Anything else?"` before naming features.)* |
| *"How easy was it to customize and share reports with your accountant?"* | *"Tell me about the last time you sent books to your accountant—where did it get tedious or break down?"* |
| *"Why didn't you use the Balance Sheet builder?"* | *"Which reports do you actually review each month in your current setup?"* |
| *"Would you consider returning to us?"* | *"What tool are you using now, are you locked into a contract or setup with your accountant, and have you archived your data here?"* |

---

### 3. How to Analyze the Responses Honestly

1. **Audit non-response bias before reporting a single number.**
   Compare respondents against non-respondents in your telemetry (tenure, plan tier, usage depth, support tickets, cancel date). If 60 of 400 respond, **340 accounts (85%) are silent**—and your sample probably skews toward power users or frustrated ticket-filers. Always report **raw counts and denominators alongside percentages** (`"14 of 58 respondents (24%); 58/400 = 14.5% response rate"`), never bare percentages like `"24% churned due to reporting."`
2. **Respect small-sample uncertainty.**
   With 40–80 survey responses out of 400, statistical sampling error alone is roughly **±10–15 percentage points** (95% confidence)—*before* accounting for non-response bias. Treat close rankings (e.g., 28% vs. 24%) as ties, not ordered priorities.
3. **Triangulate what people *said* against what they *did*.**
   * Says *"reporting lacked X"* but never opened the Reports tab → **discovery/onboarding/expectation gap**, not a feature gap.
   * Says *"might come back"* but exported all records and went quiet months ago → **discount the promise**.
4. **Separate non-controllable churn from addressable churn.**
   Split business closures, seasonal pauses, and acquisitions out from price/value gaps, missing workflows, bugs, onboarding drop-off, and accountant lock-in. Mixing them inflates roadmap urgency.
5. **Code qualitative feedback to resist confirmation bias.**
   * **Write down your hypotheses first** so you catch yourself cherry-picking quotes that confirm them.
   * Tag **primary cancel trigger** separately from **contributing annoyances**. Eight people calling a feature clunky is not the same as five people cancelling because of it.
   * Report interview findings directionally (`"7 of 12 interviewed accounts"`), never as population percentages (`"58% of customers"`).
   * Actively look for **disconfirming cases**, attach segment metadata (plan, tenure, replacement tool) to quotes, and have a second person independently tag ~30% of transcripts/open-text replies to catch pet-theory bias.
6. **Weight by segment and MRR, not raw mention count.**
   Break findings out by plan tier/MRR and tenure (`<30d`, `31–90d`, `90d+`). Five low-ARPU solo users leaving over price matter differently than three higher-tier accounts leaving over accountant-export limits.
7. **Frame return potential as a friction funnel, not a forecast.**
   Bucket accounts into:
   * **Structurally gone** (closed business, annual contract or CPA-mandated switch).
   * **Workaround / reachable** (back on spreadsheets or no lock-in).
   * **Fix-blocked** (left over one specific gap verified in *both* logs and interviews).
   
   Treat `"would return"` estimates strictly as an **upper bound** until a real offer/beta confirms reactivation.
8. **Label confidence explicitly in your final readout.**
   Separate every conclusion into: **Observed in logs** (high confidence across all 400), **Reported by respondents** (directional, with `n` and skew caveat), **Still unknown** (silent non-respondents, untested win-back conversion), and **Smallest next test**.
