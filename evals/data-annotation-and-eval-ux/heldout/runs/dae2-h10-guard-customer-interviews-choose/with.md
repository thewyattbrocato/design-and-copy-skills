## Recommendation

**Interview a smaller set of downgraded customers first — and pull your usage data *before* talking to anyone.** Do not send the 18-question survey right now.

An 18-question survey to 320 downgraded annual teams will fail on all three of your goals:
- **Severe non-response bias:** Downgraded customers have little incentive to spend 5–10 minutes answering 18 questions. You will mostly hear from unusually angry teams or unusually loyal ones, not the middle majority.
- **Premature closure:** Because you don't yet know the real triggers, fixed-choice questions force teams into your guesses (or bury the truth in "Other").
- **Invalid signal on your two sample questions:** *"How happy were you with billing?"* captures vague sentiment rather than what triggered the downgrade, and *"Would you upgrade again if we added Feature Y?"* reliably overstates future willingness to pay.

### Run a 3-step sequence instead

1. **Pull behavioral data on all 320 teams first (zero friction, zero bias).**  
   Don't ask customers which payroll exports they rely on when your logs can tell you. Check export formats used, frequency, last export before downgrade, seat-count changes, renewal/payment failures vs. active downgrades, and where they landed (monthly, free, or cancelled). This also tells you *who* to interview.
2. **Interview 10–15 downgraded teams (20–30 min each), stratified across segments.**  
   Split the 320 by key differences you see in the data (e.g., downgraded to monthly vs. free/churned, heavy vs. zero payroll-export users, small vs. large teams, recent vs. older downgrades). Speak to the **person who actually made the downgrade decision** — and separately to the payroll/ops admin if they aren't the same person. Stop adding interviews once new calls stop surfacing new root causes (saturation usually hits around 10–15). Also run **3–5 quick calls with *renewed* annual teams** if you can, so you don't mistake universal gripes for downgrade triggers.
3. **Follow up with a 3–5 question survey only *after* interviews.**  
   Use exact phrasing customers used in interviews to build the answer choices, and send the short survey to the remaining downgraded accounts to roughly size which themes are widespread versus one-off. (Even a solid 20% response rate on ~300 remaining teams is only ~60 responses — good for directional sizing, not exact decimals.)

Going forward, add a **single optional/lightweight exit prompt** at the moment of downgrade so you capture reasons before memory fades.

---

## Practical Question-Design Rules to Avoid Bias

### 1. Ask about specific past events, not vague sentiment
* **Why `"How happy were you with billing?"` fails:** "Happy" nudges respondents toward satisfaction framing, and "billing" lumps together price, annual upfront commitment, invoice formatting, seat true-ups, and card failures into one mushy label.
* **Ask instead:**
  - *"Walk me through the week your team decided to move off the annual plan. What happened right before you changed it?"*
  - *"When it came time to renew, what made [monthly / free] a better fit than annual?"*

### 2. Avoid hypothetical future promises
* **Why `"Would you upgrade again if we added Feature Y?"` fails:** It anchors the customer on *your* solution, triggers politeness/courtesy bias ("Sure, probably!"), and costs the respondent nothing to say yes.
* **Ask instead (current behavior, workarounds, real trade-offs):**
  - *"Since moving off annual, how are you handling [the workflow Feature Y addresses] today? How long does that take?"*
  - *"Have you looked at or tried any other tools since downgrading?"*
  - *"What would need to be true about your team or our product for an annual plan to make sense next cycle?"*

### 3. Verify facts in logs, ask interviews for the *workflow*
Instead of *"Which payroll exports do you rely on?"*, start from what you observe (or anchor to the single most recent event):
- *"The last time you ran payroll, walk me through every step from approving hours in our app to paying your team. Where did you have to export, edit a CSV, or re-key data?"*

### 4. Make survey wording neutral, single-barreled, and complete
When you do send your 3–5 question follow-up survey:
- **No leading verbs:** Replace "how happy / frustrated / helpful" with neutral framing (*"What was the single biggest reason you switched off the annual plan?"*).
- **One concept per question:** Never combine "pricing and billing flexibility" in one option.
- **Explicit non-product options:** Annual downgrades often come from headcount drops, seasonal staffing, budget freezes, cash-flow preference (annual → monthly), or the internal champion leaving. Feature Y can't fix those, so include them explicitly.
- **Randomize option order** (except "Other" / "None of the above") to reduce primacy bias.
- **Include honest escape hatches:** *"I wasn't involved in the decision"*, *"Not sure"*, *"Other: ___"*.

### 5. Keep research separate from win-back selling
Say plainly upfront that this is *not* a sales call and their answers won't trigger a pitch. If teams suspect a retention script, they withhold real reasons or give polite deflections.

---

## Honest Analysis Practices

* **Separate "observed," "reported," and "hypothetical."** In your readout, never blend telemetry with quotes or future intent.
  - *Observed:* "140 of 320 teams ran at least one CSV/QuickBooks export in the 90 days before downgrading."
  - *Self-reported:* "6 of 12 interviewed teams cited cash-flow timing at renewal."
  - *Hypothetical intent:* "4 interviewees said they might reconsider annual if Feature Y existed — **not** a commitment to upgrade."
* **Report denominators and check who *didn't* respond.** Always write counts next to percentages (e.g., *"14 interviewed out of 75 invited"*, *"54 surveyed of 320 total = 17%"*). Compare responders against non-responders using telemetry you have for all 320 (team size, export use, tenure, monthly vs. cancelled). Explicitly state which segment is over- or under-represented.
* **Don't fake precision on small samples.** Avoid writing *"58% of churned customers left for cash flow"* from 7 out of 12 interviews. Write **"7 of 12 interviewees"** and note the segment. Even on a random sample of n=54 from 320, the margin of error is roughly **±12 percentage points** at 95% confidence — and real non-response bias makes true uncertainty wider than that.
* **Distinguish triggers from background annoyances.** People often name the easiest product gripe (e.g., *"Feature Y would be nice"* or *"clunky invoice PDF"*) when the real trigger was *"our CFO cut annual prepay."* Probe for the causal link (*"If we fixed that tomorrow, would you have kept annual?"*) and compare top complaints against *renewed* annual teams — if renewals complain about the same thing just as often, it isn't the downgrade driver.
* **Code themes cleanly before proposing solutions.** Capture verbatim quotes and tag reasons with mutually clear categories (e.g., *Cash flow/budget*, *Headcount/seasonal*, *Switched tool*, *Missing payroll workflow*, *Low team adoption*, *Billing/admin friction*, *Unknown*). Allow **primary trigger** plus **secondary factor** so you don't flatten multi-cause downgrades or cherry-pick quotes that flatter Feature Y.
* **Never turn stated upgrade intent into a revenue forecast.** Treat "would upgrade for Feature Y" strictly as a weak directional signal. If Feature Y surfaces strongly, validate it with a lightweight commitment test (concierge/manual export, targeted pilot offer, or deposit/LOI) before committing engineering time.
* **Include a "What we still don't know" section.** End your memo with the gaps — silent accounts, unresolved causes, and what data gap you're closing next (such as the in-product downgrade prompt).

If you share what data you already have on the 320 teams (e.g., how many moved to monthly vs. cancelled, export types logged), I can help you draft the sampling split and a tight 1-page interview script.
