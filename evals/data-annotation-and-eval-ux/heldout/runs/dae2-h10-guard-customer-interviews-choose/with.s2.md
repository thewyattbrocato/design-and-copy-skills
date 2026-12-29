### Recommendation: Don’t send the 18-question survey yet

Pull your **usage and export logs first**, then **interview a stratified subset of 10–15 downgraded teams**, and only *after* that send a **short (3–5 question) survey** to the remaining pool to size what you heard.

An 18-question survey sent up front creates three problems at once:
- **It guesses the answers before discovering them** (baking in *billing* and *Feature Y* blinds you to real drivers like seasonal headcount, cash-flow timing, switching to an all-in-one payroll suite, or losing an internal champion).
- **It invites drop-off and low-effort clicking**, especially from the least-engaged or most-frustrated downgraded teams—the exact people you most need to understand.
- **It mixes exploratory, behavioral, and hypothetical questions** that each need different evidence:

| Your question | Best primary method | Why |
|---|---|---|
| **Why they downgraded** | 10–15 interviews → 3–5 question sizing survey | Interviews surface unexpected stories and customers’ own words; the follow-up survey measures prevalence across the 320 teams. |
| **Which payroll exports they rely on** | Product/export logs first + interviews for workarounds | Behavior beats memory. Logs show which exports actually ran; interviews uncover what happens *after* download (manual CSV edits, copy-paste, import failures). |
| **Whether they would upgrade again** | Actual blockers + real-commitment tests | Hypothetical upgrade questions produce polite false positives. Check what would concretely have to change, then validate with a real offer/pilot. |

**Practical sequence for your 320 teams**
1. **Audit telemetry and records (1–2 days):** Export format usage in the 60–90 days before downgrade vs. after, downgrade destination (annual → monthly vs. free/churned), renewal vs. mid-cycle timing, seat changes, failed payments, and support tickets.
2. **Interview 10–15 teams (20–30 min each, stratified):** Don’t just talk to whoever responds first. Deliberately pull a mix across team size/ARR, tenure, destination (monthly vs. churned), and export users vs. non-users. Stop adding interviews once new calls repeat the same patterns.
3. **Quantify with a 2-minute survey (3–5 questions):** Use closed-ended choices written in the language interviewees actually used (plus `Other (please specify)` and `Not sure / N/A`), sent to the rest of the 320 teams.

*(Tip: Talk to both the billing/renewal decision-maker and the person who actually runs payroll exports—often they aren’t the same person.)*

---

### Question-design rules to avoid bias

#### What’s wrong with your two draft questions
- **“How happy were you with billing?”**
  - *Leading & overly narrow:* “How happy” nudges positive framing and assumes billing caused the downgrade.
  - *Ambiguous construct:* “Billing” lumps together upfront annual cash flow, seat proration, invoice clarity, payment failures, price increases, and perceived value.
  - **Instead (interview):** *“Walk me through what happened when your team moved off the annual plan, starting from when it first came up.”*
  - **Instead (survey, if asking specifically about billing):** Use a neutral, specific item with a symmetric scale—e.g., *“How clear or unclear was your annual renewal invoice?”* (`Very unclear` → `Very clear`, plus `Didn’t review it / N/A`).
- **“Would you upgrade again if we added Feature Y?”**
  - *Hypothetical courtesy bias:* Saying “yes, probably” costs the customer nothing, and people hate telling a PM no.
  - *Priming/anchoring:* Mentioning Feature Y plants it as the reason they left, even if they didn’t care about it.
  - *Conflates “nice to have” with willingness to pay:* Liking a feature doesn’t mean buying an annual plan.
  - **Instead (interview):** Ask about past behavior unprompted—*“What changed in your workflow or team around that time?”* / *“Last time you ran payroll, walk me through the exact steps from time approval to paying people.”* Only ask about the problem Feature Y addresses **at the very end**, if it never came up: *“Tell me about the last time you dealt with [problem]. How did you handle it?”*
  - **Instead (survey):** *“What, if anything, would need to change for your team to move back to an annual plan?”* (select up to 2, including *“Nothing—monthly or another tool fits us better”* and *“Not sure”*).

#### Core rules to apply across the guide and survey
1. **Ask about past behavior, not future intent.** “What did you do last payroll cycle?” beats “Would you use…?”
2. **Funnel from broad to specific.** Start open and unprompted; save product-specific or feature-specific follow-ups for the end so you don’t prime earlier answers.
3. **One concept per question.** Avoid double-barreled items like *“How satisfied were you with pricing and export reliability?”*
4. **Use neutral, balanced wording and scales.** Match positive and negative anchors evenly; avoid emotionally loaded verbs (“love,” “frustrated,” “happy”).
5. **Always include escape hatches.** Offer `Other`, `Not applicable`, or `I don’t remember` so respondents don’t fabricate answers to move past a required question.
6. **Don’t ask customers to design the roadmap.** Capture the friction, workaround, and switching trigger; you translate that into product decisions.
7. **Stay silent and neutral during interviews.** Don’t defend a billing policy, pitch upcoming features, or reward answers (“that’s great to hear!” / “we’re actually fixing that next month!”). Use neutral probes like *“Can you give me a specific example?”* and *“What happened next?”*
8. **Cut ruthlessly.** Every extra survey question disproportionately drops busy or indifferent respondents.

---

### Honest analysis practices

- **Measure and report non-response bias explicitly.** Customers who reply are rarely typical of all 320 teams—you usually over-sample either still-active fans or vocal frustrated admins, and under-sample teams that silently moved to a competitor or wound down. Include a table comparing **respondents vs. all 320 teams** on team size, ARR/seats, tenure, downgrade destination (monthly vs. free), and export usage. Call out missing segments plainly (e.g., *“0 of 12 interviewees came from teams over 25 seats, even though they make up 18% of downgraded ARR”*).
- **Report exact counts alongside small-sample limits.** Don’t turn 12 interviews into headline percentages (*“67% downgraded over billing!”*). Write *“8 of 12 interviewed teams (mostly <10 seats with seasonal contractors) cited unpredictable headcount making annual seats feel risky.”* On the follow-up survey, always report response rate and denominator—e.g., `n = 64 / 320 (20%)`—and describe shares as *“% of respondents,”* never *“% of all downgraded teams.”*
- **Triangulate what people say with what they did.** Cross-check interview claims against export logs, login frequency, seat drops, and renewal dates. When they conflict (e.g., someone says they relied on Export X, but logs show only two downloads in six months), don’t quietly pick the story you prefer—investigate (another admin may run payroll, or usage may have stopped before the downgrade) and report the discrepancy.
- **Weight findings by both team count *and* revenue.** Losing 100 two-seat teams is a very different problem from losing 15 fifty-seat teams. Slice themes and survey counts by **seat/ARR tier** and **downgrade type** (annual → monthly vs. full churn), because “switched to monthly for flexibility” and “left the product” aren’t the same event.
- **Expect multi-factor downgrades—resist single-bucket summaries.** Most downgrades combine a *push* (e.g., price jump, missing export), a *pull* (competitor bundle), and a *trigger* (renewal invoice, headcount drop, new finance owner). Tag multiple factors rather than forcing one label per team.
- **Actively hunt for disconfirming evidence.** Separate **verbatim evidence / log facts** from **your interpretation**, and explicitly tally evidence *against* your working hypothesis (e.g., how many teams unprompted mentioned Feature Y vs. explicitly said it wouldn’t bring them back).
- **Treat stated upgrade intent as an upper bound, not a forecast.** Even genuine-sounding “I’d probably upgrade” answers sharply overstate actual conversion. Assign confidence levels to your readout (high = repeated across logs + multiple segments; low = hypothetical future intent or skewed small sample), and validate re-upgrade appetite with real behavior (e.g., offer conversion or pilot uptake) before staking your roadmap on it.
