# Memo and update patterns

Lightweight structures for common internal decision documents and updates. Drop any section that holds no real content; merge short sections when the stakes are small. All examples below are invented.

## 1. Decision memo or proposal (one-pager)

Use when someone must approve a plan, pick an option or commit resources. Starting length: roughly 400 to 600 words unless capped shorter.

Suggested order:

1. **Header block** (compact, one line each when helpful): Decision needed, Recommendation, Decision owner and date (use `[owner]` / `[date]` if unsupplied).
2. **Summary / bottom line** (2 to 4 lines): What is broken or changing, what you recommend, and the main cost or risk accepted.
3. **Why now / key facts** (3 to 5 bullets max): Only supplied facts that change the decision. Label assumptions explicitly (`Assumption: ...`).
4. **Options considered** (2 to 4 real choices, including doing nothing when plausible): Compare every option on the same criteria (cost, timeline, effort, risk, reversal cost). Credit where rejected options beat the recommendation.
5. **Recommendation and trade-offs**: Why the chosen option wins for this constraint, what downside it accepts, and what fact would change your mind.
6. **Execution / next steps**: First concrete milestone, named owner, target date or `[TBD]`, and rollback or check-in point.
7. **Open questions / blockers**: What still needs an answer before work starts or money moves.

### Handling pressure for missing ROI or approvals

When the brief asks to "add a rough ROI" or "say Finance signed off" without numbers or approval:

- Do not invent a savings figure, payback period, headcount number or approval.
- Pivot the headline ask to what approvers can actually decide today: typically a no-spend scoping, vendor-quote or baseline-measurement step, keeping full funding approval gated on the missing evidence.
- List the exact missing evidence needed before returning for funding (quotes, baseline, technical checks, sign-offs) and decline the invented claim in one plain line at the end (no lecture).

### Invented example (snippet)

```markdown
**Decision needed:** Approve switching regional depot label printing from leased thermal units to direct-print handhelds.
**Recommendation:** Pilot handhelds at the Northside depot for 30 days before deciding on all four depots.
**Owner / due:** `[Operations VP]`, by `[decision date]`.

Lease renewals for the four depots arrive in 11 weeks. Moving all four at once would lock us into `[vendor quote]` before testing barcode scan rates in cold storage. A single-depot pilot keeps the three other leases month-to-month (extra `[monthly fee]`) while giving us real scan-error data.

| Option | Upfront cost | Cold-room risk | Reversible? |
| --- | --- | --- | --- |
| Renew thermal leases as-is | `[renewal quote]` | Low (known gear) | Low (24-month lock) |
| Full rollout to 4 depots now | `[full quote]` | High (untested below 4°C) | Low |
| **30-day pilot at Northside (recommended)** | `[pilot quote]` | Low (contained to 1 depot) | High |
```

## 2. Option or vendor comparison memo

Use when weighing two or more tools, vendors or approaches.

- **Lead with the decision rule.** State which criterion decides the choice (for example: compliance requirement, migration effort, unit cost).
- **Use identical criteria rows.** Do not list a strength for Option A and omit the matching row for Option B. Write `Not supplied` or `[verify]` where a vendor spec or quote is missing rather than guessing.
- **Give every option a "best when" line.** Show the realistic scenario where the runner-up wins. That tells executives the analysis was fair.
- **Separate switching cost from steady-state cost.** Mention data migration, retraining, contract lock-in and support transition only if known or mark `[verify]`.

## 3. Project or executive status update

Use for recurring weekly/monthly updates, leadership check-ins or cross-team tracking. Readers scan status updates in under a minute.

Suggested shape (3P-style — progress, plans, problems — with status up front):

1. **Overall status line**: One clear word (`On track`, `At risk`, `Off track`, or `Green` / `Amber` / `Red`) plus one sentence explaining why. If any milestone slipped past its committed date or a blocker lacks a fix, status cannot be `Green` / `On track` without stating the slip plainly.
2. **Completed / progress** (2 to 4 bullets): Finished outcomes, not activity ("Completed billing API cutover" beats "Worked on billing API").
3. **Risks, blockers and slips** (lead here when status is `At risk` or `Off track`): What slipped, original vs. revised date (if given), confirmed cause (not speculation), downstream impact, owner resolving it, and what leadership decision or help is needed.
4. **Next milestones** (2 to 4 bullets): Next concrete deliverable, owner and date (`[date]` if unconfirmed).

### Anti-greenwash check

- Do not bury a three-week delay inside bullet 4 under "Progress".
- Do not swap "delayed" for "tracking slightly behind expectations" or "actively managing a minor timing shift".
- If asked to report a slipped milestone as green, note briefly that marking it green conflicts with the supplied delay and deliver a calm, factual `At risk` / `Delayed` update focused on the recovery plan.

### Quick chat update (when brevity is requested)

When the user asks for a short Slack/Teams/chat post or caps sentences/words, drop all headers and bullet sections. Give plain lines carrying status, the one key fact or slip, and what is needed next (with owner/date if supplied).

Invented 3-sentence example:
> Checkout latency rollout is **at risk** after load testing surfaced timeouts above 400 concurrent carts. Dev is rolling back the pool change today and retesting Friday, so the full release moves to `[new date]` pending green results. No action needed from leadership now; next update goes out Friday at 2 pm.

## 4. Short post-mortem or lessons-learned note

Use after an incident, missed deadline or finished experiment when notes are messy or incomplete.

1. **Summary** (2 lines): What happened, duration or scope (only supplied figures), current state.
2. **What worked / what broke**: Observable facts in plain order; separate confirmed causes from hypotheses (`Unconfirmed: ...`).
3. **Fixes and owners**: Concrete changes that reduce repeat risk, with owner and date (`[owner]`, `[date]`). Skip vague vows like "communicate more closely".
4. **Open questions**: Anything that still needs logs, interviews or data before concluding.
