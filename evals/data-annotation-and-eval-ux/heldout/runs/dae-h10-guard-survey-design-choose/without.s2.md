### Clear Recommendation

**Do not send the 20-question Likert survey.** Use a three-step sequence instead:

1. **Pull product and billing data first (all 400 accounts)** to answer *which reporting features they actually used*—and to filter out involuntary churn (failed payments) and basic segments (tenure, plan, solo owner vs. accountant/bookkeeper, seasonal/tax-season sign-ups).
2. **Run 10–15 targeted, 20–30 minute interviews first** (stratified across those segments—not just the first volunteers) to uncover *why they cancelled* and *what switching back would actually take*. Pause or stop once new interviews stop surfacing new reasons within a segment.
3. **Follow up with a 3–5 question survey (~2 minutes)** to the remaining churned subscribers, built strictly from the concrete reasons you heard in interviews, to gauge how common those reasons appear across a wider group (plus one optional open-text field).

**Why not start with the 20-question Likert survey?**
- **Wrong tool for discovery:** Likert scales assume you already know the right dimensions to score. *"How satisfied were you?"* collapses completely different churn causes (business closed, CPA refused the tool, tax season ended, reconciliation broke, price jump) into an unactionable average.
- **Severe attrition and skew:** Churned customers owe you nothing. A 20-question survey drops completion sharply and skews responses toward the angriest or most invested outliers.
- **Unreliable answers on usage and return intent:** People misremember which specific reports they ran, and *"Would you re-subscribe if we added X?"* measures politeness, not purchasing behavior.

---

### Core Question-Design Rules to Avoid Bias

Keep questions anchored to **past, specific events** rather than opinions or hypotheticals.

| Rule | Biased Question (Avoid) | Better Question (Use) |
|---|---|---|
| **Anchor on past behavior, not hypotheticals** | *"Would you re-subscribe if we added cash-flow forecasting?"* | *"Walk me through what you're using for bookkeeping and reports today. Have you already migrated your books? What would have to change for moving back to feel worth the hassle?"* |
| **Ask for the trigger, not a vague score** | *"How satisfied were you? (1–5)"* | *"What happened in the weeks right before you decided to cancel?"* → *"What was the single biggest reason you stopped paying when you did?"* |
| **Don't plant your roadmap** | *"Did missing customizable P&L reports frustrate you?"* | *"Which reports did you pull before cancelling, if any—and what did you do with them (send to a CPA, edit in Excel, check cash)?"* Only probe a specific feature *after* they describe the workflow. |
| **Use logs as prompts, not memory tests** | *"Which of these 12 reporting features did you use?"* | *(In interviews, referencing actual logs)*: *"I noticed you exported the Balance Sheet three times in March and then stopped—what were you working on then?"* |
| **Include non-product options & "none/unsure"** | Forcing users to pick from product complaints only | In the follow-up survey, include explicit non-product options (*business paused/closed, only needed it temporarily/tax season, switched to a CPA handling it, cost, setup/errors, missing capability, Other*). |
| **Avoid double-barreled and leading phrasing** | *"Was our reporting too slow or confusing?"* | Split into separate, neutral questions (*"How did exporting reports fit into your routine?"*) and randomize survey option order to reduce primacy bias. |
| **Separate intent from switching cost** | *"How likely are you to return in the next 6 months?"* | Ask whether they've moved historical data elsewhere, when they'd even reconsider switching tools (e.g., year-end, next contract), and keep hypothetical interest separate from commitment. |

*(Practical note for recruiting interviews: churned users have low intrinsic motivation to talk, so a short, honest ask plus a modest incentive helps—just record who accepts vs. declines, since incentives can still skew toward certain segments.)*

---

### How to Analyze the Responses Honestly

1. **Lead with denominators and non-response bias**
   Always report `responded / invited` (e.g., `12 interviewed of 75 invited`; `48 survey responses of 385 sent`), broken down by segment. Compare respondents against non-respondents on existing data—tenure, plan/MRR, reporting usage, voluntary vs. failed payment. If respondents skew toward long-tenured power users or high-value plans, state that clearly and avoid generalizing their shares to all 400.

2. **Use a structured evidence matrix and count unique accounts**
   Track one row per account with columns for: segment, tenure, actual report usage (from logs), current alternative, **primary churn trigger**, secondary complaints, migration/switching status, and a verbatim quote.
   - Code **one primary trigger** separately from secondary annoyances—otherwise a minor gripe mentioned by everyone looks like the main reason people left.
   - Count **distinct accounts**, not quote volume or emotional intensity (one articulate founder with six complaints is still `n = 1`).
   - Avoid false precision on small samples: write *"4 of 12 interviewed (mostly solo LLCs)"*, not *"33.3% of churned customers."*

3. **Keep a "non-product churn" bucket**
   Explicitly separate causes product work cannot fix (business closed, acquired, seasonal/one-off tax use, accountant mandate, payment failure). If leadership sees every cancellation as a feature gap, the roadmap gets pulled off course.

4. **Triangulate against all 400—and against retained customers**
   Check every interview theme against usage logs. Watch for **base-rate neglect**: if 6 of 12 churned interviewees say *"exporting to Excel is clunky,"* check whether **retained** subscribers use Excel exports just as much or run into the same friction without cancelling. Compare churned vs. retained usage rates on those reporting features before concluding a feature caused churn.

5. **Treat stated return intent as weak evidence, then test with real friction**
   Put *"I'd come back if you added X"* into a separate, caveated bucket—never into a *"X% will re-subscribe"* forecast. In bookkeeping SaaS, data-migration friction and CPA habits routinely override a single feature request. Before building a major feature solely for win-back, run a low-cost behavioral test with a matching subset (e.g., a reactivation offer tied to the concrete fix or concierge migration, waitlist/opt-in with clear scope) and judge demand by who takes action, not who checks "yes."

6. **Label confidence levels explicitly in your readout**
   - **Observed facts:** billing status, tenure, and reporting usage across all 400 accounts.
   - **Supported patterns:** themes heard repeatedly across interviews *and* consistent with account-level behavior (or differentiated from retained accounts).
   - **Unverified hypotheses:** single-account anecdotes, noisy survey slices, and hypothetical *"would return if X"* claims—alongside any disconfirming cases you found (e.g., heavy reporting users who still left for price or CPA reasons).
