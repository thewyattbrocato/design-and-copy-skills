### Clear Recommendation

**Interview a smaller set of downgraded customers first — and check your behavioral data before you talk to them.** Do not start with an 18-question satisfaction survey.

An 18-question survey fails all three of your goals right now:
* **You don't yet know the answer space.** Writing closed-ended options before hearing customers in their own words forces them into your guesses and misses drivers you didn't anticipate.
* **Length drives non-response bias.** Eighteen questions on downgraded teams (who already have lower motivation to help you) mostly capture the angriest or most engaged minority.
* **Both example questions produce misleading signal.** *"How happy were you with billing?"* measures vague sentiment rather than the downgrade trigger. *"Would you upgrade again if we added Feature Y?"* invites hypothetical, polite "yes" answers that cost respondents nothing.

#### Recommended sequence for your 320 teams
1. **Pull product and billing logs first.** For all 320 teams, check which payroll exports were actually generated in the last 90 days, downgrade timing relative to renewal, seat count changes, payment failures, and support tickets. Usage logs answer *"which exports they rely on"* more reliably than memory across the entire cohort.
2. **Run 10–15 short (15–20 min) interviews** stratified across key segments — for example, recent vs. older downgrades, larger vs. smaller teams, still-active vs. nearly-churned teams, and users of different export formats. Stop once themes repeat, or add a few more if a specific segment behaves differently.
3. **Send a 3–5 question survey to the remaining teams *only* after interviews** — to estimate how common the specific reasons you uncovered are across the broader 320. Skip survey questions about export usage if your logs already cover it.

---

### Practical Question-Design Rules to Avoid Bias

* **Anchor on past behavior, not hypotheticals or future intent.** People are unreliable at predicting what they'll buy, especially for free in a survey.
* **Don't anchor on your roadmap.** Never mention Feature Y until *after* the customer explains their downgrade unprompted. Otherwise you hand them an easy story to agree with.
* **Ask about concrete events and recent timeframes.** General impressions ("usually", "overall", "happy with") trigger recall bias and halo effects. Point to a specific moment (their last payroll run, their renewal notice).
* **Keep wording neutral and non-leading.** Avoid implying a problem (*"How frustrating was…"*) or a desired answer (*"Would you prefer…"*).
* **One idea per question.** Don't bundle price, invoicing, and support into a single rating.
* **Use open "what/how" prompts over accusatory "why" questions.** *"What changed?"* gets fuller timelines than *"Why did you downgrade?"*, which can make people defensive or oversimplify.
* **Earn your multiple-choice options.** Only build closed-ended survey options from interview themes, keep them mutually exclusive, and always include *"Something else (please describe)"* or *"I'm not sure / wasn't my decision."*

#### Rewriting your questions

| Avoid | Ask instead | What it actually reveals |
| --- | --- | --- |
| *"How happy were you with billing?"* | *"Walk me through your last billing or renewal notice — was anything surprising, confusing, or hard to get approved?"* | Specific friction (surprise auto-renewal, PO/invoice issues, approval hurdles) instead of a vague score. |
| *"Would you upgrade again if we added Feature Y?"* | *"What changed in the 30 days before you moved off the annual plan?"* Then later: *"How are you handling [problem Y] right now? What does that workaround cost you?"* | Actual trigger first; whether problem Y is painful enough to pay to solve, without leading them to say yes. |
| *(For payroll exports)* *"Which payroll exports are most important to you?"* | *"Think of your last payroll run. Which export file did you pull, and what did you do with it afterward?"* | Which formats are genuinely in their workflow (direct upload vs. manual cleanup in Excel vs. sent to an accountant). |
| *(For re-upgrade intent)* *"How likely are you to upgrade again?"* | *"Since downgrading, have you considered moving back to annual or switching tools? What held you back or moved you forward?"* | Real behavior and objections; validate actual willingness to upgrade with a live offer (e.g., an annual re-upgrade offer or pilot with a deadline), not a survey promise. |

---

### Honest Analysis Practices

* **Triangulate self-report with logs.** Compare what customers *say* against what they *did* — export counts, active seats before downgrade, failed card events, and whether they moved to monthly or stopped logging in. Flag contradictions plainly instead of picking whichever story sounds better.
* **Audit and disclose non-response bias.** Compare the teams who interviewed or answered against the full 320 on observable fields (team size, tenure, activity level, export type, downgrade timing). If active monthly users responded at 4× the rate of gone-quiet teams, say so prominently — your sample skews toward the happiest downgraders.
* **Don't extrapolate small counts as population facts.** *"8 of 12 interviewees mentioned price"* is a pattern worth testing, not *"67% of downgraded teams left over price."* Even on a survey of 320, report raw counts alongside percentages (`n/N`) and avoid false precision (don't report `41.7%` from 24 responses).
* **Separate *deciding triggers* from *secondary gripes*.** A team might complain about an export tweak or Feature Y once asked, even though they actually downgraded because they laid off five people or froze annual spend. Tag each case with its **primary trigger** separately from **nice-to-have complaints**.
* **Explicitly track non-product causes.** Seasonality, cash-flow shifts from annual to monthly, headcount drops, or losing the internal champion often drive downgrades even when the product works well. Including an *"external / non-product"* bucket stops you from building features to solve budget cuts.
* **Treat stated re-upgrade intent as a ceiling, not a forecast.** Courtesy bias and optimism inflate "yes, I'd probably upgrade" responses. Keep "might upgrade" separated from actual commitments (e.g., accepting an annual offer, opting into a paid beta, or requesting a quote).
* **Look for timing clusters and cohort effects.** Check whether the 320 downgrades spiked around a specific renewal batch, price change, billing email tweak, or end-of-quarter budget cycle before treating them as steady-state churn.
* **Decide your thresholds before looking at results.** Write down what evidence would justify building Feature Y vs. fixing billing/renewal UX vs. offering flexible terms vs. leaving the product alone. Keep verbatim quotes, include disconfirming examples, and allow an *"unclear / insufficient evidence"* category rather than forcing every team into a neat roadmap narrative.
