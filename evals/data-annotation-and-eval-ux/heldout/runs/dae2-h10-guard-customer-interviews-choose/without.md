**Interview a smaller set of downgraded customers first—after pulling your existing usage logs—and do not send the 18-question survey.**

Sending an 18-question survey before you understand the real drivers creates three problems at once:
1. **Severe fatigue and self-selection bias:** Churned or downgraded teams rarely finish an 18-question survey, so responses skew heavily toward the angriest or most engaged users.
2. **Baked-in assumptions:** Until you hear how customers describe the downgrade in their own words, closed-ended options just measure your team's guesses.
3. **Both sample questions collect weak, biased data:**
   - *"How happy were you with billing?"* conflates pricing, payment friction, invoice clarity, and renewal surprises into an unactionable mood score.
   - *"Would you upgrade again if we added Feature Y?"* triggers **hypothetical and courtesy bias**—saying "yes" costs nothing, so customers routinely overstate willingness to pay.

---

### Recommended Sequence

1. **Start with behavioral data (all 320 teams).**
   Before contacting anyone, pull objective logs: which payroll exports each team actually ran (and how often), seat changes, tenure, plan value, renewal vs. downgrade timing, payment failures, and support tickets. Behavioral logs answer *"which payroll exports do they rely on?"* far more accurately than memory, and let you stratify your outreach.
2. **Interview 12–20 downgraded customers.**
   Aim for the person who triggered or approved the downgrade—not just an end user. Sample across meaningful segments (e.g., team size, tenure, high vs. low export usage, recent vs. older downgrades), aiming for ~5–8 per distinct segment and stopping when new interviews stop surfacing new reasons (saturation). Keep calls to 20–30 minutes and focus on walking through the actual downgrade event.
3. **Optional: Send a 3–5 question survey to the remaining teams.**
   Build closed-ended options directly from the themes surfaced in interviews, plus an `"Other"` text field and non-product options (budget, headcount, cash flow). Use this to size **how common** each theme is. Note: out of ~300 remaining teams, a 15–25% response rate gives ~45–75 responses—enough for directional prioritization, not fine-grained subgroup cuts.

*(For "would they upgrade again?", pair research with a real **commitment test** later—e.g., offering a targeted cohort a concrete re-upgrade option, pilot, or invoice-ready proposal—rather than relying on verbal "yes" answers.)*

---

### Practical Question-Design Rules to Avoid Bias

| Weak question | Problem | Better alternative |
| --- | --- | --- |
| *"How happy were you with billing?"* | Vague, sentiment-based, double-barreled (price vs. UX vs. renewal notice) | *"Walk me through what happened when your last annual renewal came up. What made you switch off the annual plan?"* |
| *"Would you upgrade again if we added Feature Y?"* | Hypothetical, leading, anchors on your roadmap, invites polite agreement | *"What, if anything, would need to be true for your team to move back to annual? What did you change after downgrading?"* (Test Feature Y via behavior/commitment later, not intent.) |
| *"Which payroll exports do you rely on?"* | Relies on fuzzy recall; mixes "nice to have" with "mission critical" | *"Walk me through your last payroll run: which file did you export, did you edit it afterward, and what did you upload it into?"* (Cross-check against download logs.) |
| *"How satisfied were you with export speed and formatting?"* | Double-barreled; merges two separate failure modes | Split into two questions, or ask what step in the last export caused friction. |

Key rules to enforce across both interviews and surveys:
- **Anchor to the last concrete event.** Ask about *"the week you downgraded"* or *"your last payroll run,"* not general opinions or *"usually."*
- **Ask about past behavior, never hypothetical future payment.** What they actually did (switched tools, built a spreadsheet workaround, froze seats, waited for renewal) beats what they predict they'd do.
- **Avoid presupposing dissatisfaction.** Teams frequently leave annual plans for non-product reasons—cash flow timing, seasonal headcount, budget freezes, or restructuring—while staying happy with the app.
- **Delay pitching your roadmap.** Never lead with Feature Y. Let customers surface missing capabilities unprompted first; only ask about a specific concept at the very end—and probe the underlying workflow problem before naming the solution.
- **Make survey choices neutral, mutually exclusive, and exhaustive.** Include non-product reasons, `"Other (please specify)"`, and `"Not sure / Doesn't apply"`. Randomize choice order to avoid primacy bias.
- **In interviews, stay quiet and don't defend.** Avoid explaining why pricing, billing, or exports work the way they do. Use neutral probes: *"What happened next?"*, *"Who else was involved in that decision?"*, *"What did you try before downgrading?"*
- **Separate the decision-maker from the daily user.** A finance owner can explain annual vs. monthly economics; a payroll admin can explain export workarounds. Ask which role you're speaking with and don't treat one perspective as the whole account.

---

### Honest Analysis Practices

- **Expose non-response bias upfront.** Compare respondents against all 320 downgraded teams on ARR, seat count, tenure, export usage, and time since downgrade. Always report `n` and response rate, and state which segments are missing (e.g., silent accounts that may have already mentally checked out).
- **Don't turn interview counts into population percentages.** Report *"7 of 16 interviewees cited cash flow timing,"* not *"44% of downgraded teams downgraded for cash flow."* Interviews explain *why* and *how*; logs and the short follow-up survey estimate *how often* (with rough uncertainty ranges when `n` is small).
- **Triangulate stated reasons with observed behavior.** Compare what teams claim against what logs show. If someone says *"we rely on Export X"* but only ran it once six months ago—or says *"we never used the annual features"* while hitting them weekly—flag the gap instead of smoothing it over.
- **Treat verbal upgrade intent as a ceiling, not a forecast.** Separate polite interest (*"maybe next quarter"*) from concrete commitment signals (agreeing to a re-upgrade call with the budget owner, testing a real offer, putting a trigger date on the calendar).
- **Separate triggers from root causes.** Tag verbatim notes into distinct fields: what prompted the downgrade *that week* (e.g., surprise renewal email) vs. the underlying reason (e.g., annual commitment felt too rigid for fluctuating headcount). Have a second person independently code a subset of transcripts to reduce confirmation bias.
- **Weight by revenue and seat impact—not just team count.** Forty 2-seat teams downgrading tells a very different business story than eight 100-seat teams, and export reliance often clusters sharply by company size or payroll provider.
- **Set decision criteria before reading the data, and report counter-evidence.** Define up front what findings would justify building Feature Y vs. offering quarterly/installment billing vs. improving renewal reminders. Explicitly include disconfirming cases and messy splits—if two distinct segments downgraded for completely different reasons, don't force them into one headline narrative.
