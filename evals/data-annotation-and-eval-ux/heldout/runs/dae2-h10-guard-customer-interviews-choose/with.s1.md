**Start with behavioral data and 10–15 interviews first—do not send the 18-question survey.**

A long survey sent before you understand the real drivers creates two big failures: it forces downgraded teams into guessed categories (you don't yet know which reasons even belong on the list), and it triggers severe **non-response bias**—mostly angry or unusually engaged teams finish 18 questions, while busy or indifferent ones ignore it. Worse, the two sample questions you mentioned produce noisy, misleading answers that can easily justify building the wrong roadmap.

---

### Recommended plan (3 steps)

| Goal | Best first source | Why |
| :--- | :--- | :--- |
| **Which payroll exports they rely on** | **Usage logs first**, validated in interviews | People forget or misreport routine habits. Pull 90–180 days of export events (format, frequency, last used) across all 320 accounts, then ask interviewees about downstream manual steps (e.g., "export CSV, reformat in Excel, upload to ADP"). |
| **Why they downgraded** | **10–15 semi-structured interviews** | Uncovers the real trigger, sequence of events, stakeholders involved, and exact wording customers use. |
| **How widespread each reason is** | **Short follow-up survey (4–6 questions)** to the remaining ~300 teams | Only *after* interviews surface real themes, use a <2-minute closed-ended survey solely to estimate prevalence—and keep it anchored in facts, not hypotheticals. |
| **Whether they'd upgrade again** | **Interviews + small live test**, not a survey yes/no | Don't ask people to predict future buying. Learn their current workaround, switching costs, and renewal triggers—then validate with a real offer (e.g., a migration pilot, quote request, or targeted reactivation test). |

**Practical interview recruiting notes:**
- **Talk to both roles when needed:** On a time-tracking app, the person running payroll exports is often *not* the admin/finance owner who switched the billing plan.
- **Stratify your sample:** Mix recently downgraded vs. older downgrades, small vs. larger teams, still-active monthly vs. fully churned, and low vs. high support-ticket accounts. Avoid recruiting only people who answer fast or accept product-credit incentives (a small, neutral thank-you gift card biases less toward teams that already plan to stay).
- **Stop at saturation:** Plan for 10–15 calls (roughly 5–6 per major segment), and keep going only if new calls keep uncovering genuinely new drivers or workflows.

---

### Practical question-design rules (to avoid bias)

1. **Ask about past behavior, never hypotheticals.**  
   People are polite and dramatically overstate future intent.  
   - *Avoid:* "Would you upgrade again if we added Feature Y?"  
   - *Ask instead:* "Walk me through your last payroll run from start to finish." / "What are you using today to handle [task]?" / "How much time or money does that workaround cost each pay period?"  
   - *Rule for Feature Y:* Don't mention it until the very end (if at all) so you see whether it comes up unprompted. If you do test demand, ask for a concrete commitment (e.g., joining a paid beta or reviewing a migration timeline), not a hypothetical "yes."

2. **Replace vague satisfaction ratings with specific, neutral prompts.**  
   - *Avoid:* "How happy were you with billing?" (It presupposes billing mattered, lumps together pricing, invoicing, payment UX, and renewal reminders, and gives you a number with no actionable cause.)  
   - *Ask instead:* "Take me back to when you first decided to change plans—what prompted that?" Or, in the follow-up survey, ask concrete items with neutral wording (e.g., *"How clearly did our renewal notice explain the upcoming annual charge?"*).

3. **Strip out leading framing and presuppositions.**  
   - *Avoid:* "What frustrated you about our payroll exports?"  
   - *Ask instead:* "How do you get time data from our app into payroll today?"

4. **Ask one thing at a time (no double-barreled questions).**  
   - *Avoid:* "How accurate and easy to use was the payroll export?"  
   - *Ask instead:* Split *accuracy* and *ease of use* into separate questions.

5. **Make survey options balanced, exhaustive, and unbiased.**  
   - Include mutually exclusive choices plus *"Other (please specify),"* *"None of the above,"* and *"Not sure / Doesn't apply."*
   - Randomize answer order for nominal lists (prevents primacy bias).
   - Use balanced scales (equal positive and negative points, a neutral midpoint, and clear verbal anchors rather than bare 1–5 numbers).

6. **Skip blunt "Why did you leave?" interrogation.**  
   Direct "why" questions invite polished, face-saving answers ("budget constraints"). Reconstruct the timeline instead: *"When did the switch come up? Who was involved? What else did you look at before changing?"*

7. **Protect attention and signal.**  
   In interviews, spend most of the time listening, embrace brief pauses, and ask to look at real artifacts (e.g., the columns in a CSV or spreadsheet) rather than trusting summaries. Keep your follow-up survey under 2 minutes (4–6 questions, max 1–2 optional open-text boxes).

---

### Honest analysis practices

- **Never extrapolate interview percentages to all 320 teams.**  
  With *n* = 12, "6 of 12 (50%)" is a directional pattern, not a population estimate. Report raw counts (*"6 of 12 interviewed teams mentioned X"*), and save percentage claims for your broader, closed-ended survey—with sample size and caveats attached.

- **Weight by business impact, not just account count.**  
  15% of downgraded teams might represent half your lost ARR. Cut both behavioral data and survey results by seats, plan value, tenure, and active monthly status vs. full churn.

- **Triangulate what people say with what they did.**  
  Cross-check stated reasons against logs. If several teams blame a missing payroll integration, check whether they ever opened the exports page or already export successfully. When words and behavior disagree, call out the gap rather than picking whichever fits your theory.

- **Report non-response and sampling bias explicitly.**  
  In your readout, state the full base (320), how many were invited, how many responded, and **how respondents differ from non-respondents** (e.g., seat count, tenure, support-ticket volume, still active on monthly vs. churned). If silent/churned teams are underrepresented, flag that plainly.

- **Guard against confirmation bias before you start.**  
  Write down your current hypotheses (especially about Feature Y) *before* the first call so you actively look for disconfirming evidence. Code from transcripts or timestamped notes rather than memory, pull exact verbatims, and have a teammate independently tag a subset of interviews to sanity-check your grouping. Always surface the strongest counterexample alongside your main takeaway.

- **Treat upgrade intent skeptically.**  
  Never plug "would upgrade again" answers into a revenue forecast. Label stated interest strictly as directional, and tie any roadmap bet to real behavioral proof first.

- **Separate evidence tiers in your final memo.**  
  Clearly label: (1) **observed facts** (billing & export telemetry), (2) **qualitative themes** (interviewed workflows and triggers), (3) **estimated prevalence** (survey results with response rates and limitations), and (4) **open unknowns**—plus the concrete decision this evidence *can* support versus what still needs an experiment.
