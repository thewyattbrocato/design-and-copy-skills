# Requesting, giving, and receiving critique

Load this reference when drafting an async critique request, classifying feedback types, replying to sharp or prescriptive stakeholder comments, diagnosing recurring bad habits, or closing the loop after revisions.

## The four-part framing block (async posts and live kickoffs)

Never drop a link with "thoughts?"—an unframed prompt invites gut reactions, off-stage visual nitpicks, and scope creep. Every async request (Slack, Figma, Linear, PR) should state:

1. **Goal:** Who the user is, what problem this solves, and the product or business outcome it supports.
2. **Constraints and fidelity:** Locked technical, layout, policy, or timeline constraints plus current stage (rough sketch, mid-fidelity flow, near-final polish).
3. **In-scope questions:** Two or three focused questions tied to the decisions still open right now.
4. **Out of scope:** Explicit boundaries reviewers should skip at this stage (for example, final colors, icons, or copy polish on a structural flow).
5. **Logistics:** Who is being asked to weigh in (by role or name), where to leave comments, the deadline, and when the presenter will synthesize and respond.

### Example shape (invented scenario)
> **Async critique needed by [Day, Time]** — Mid-fi flow for neighborhood library book holds (`[Figma link]`)
> - **Goal:** Let patrons see pickup wait times before reserving a copy so fewer holds get abandoned.
> - **Constraints:** Must fit inside the existing catalog detail drawer; branch inventory refreshes once an hour.
> - **Focus on:** (1) Whether the branch queue estimate is clear before tapping Reserve; (2) how multi-branch selection behaves on narrow screens.
> - **Out of scope:** Final typography, icon weight, and confirmation email copy.
> - **Reviewers:** Engineering (feasibility of queue states) and Content (label clarity). Leave comments directly on Frame 2–4; I'll review everything after the deadline and share next steps tomorrow morning.

## Three feedback types: reaction, direction, critique

Recognizing what kind of comment arrived tells you immediately how to respond:

| Type | What it sounds like | Why it falls short (or works) | Best next move |
| --- | --- | --- | --- |
| **Reaction** | "Love this!", "Feels cluttered", "Not a fan of the dark header." | Expresses gut feeling without pointing to a mechanism or goal—neither positive nor negative reactions tell the designer what to keep or change. | Ask *which specific element* drove the impression and *how* it affects the user or goal. Park pure visual taste if fidelity is early. |
| **Direction** | "Turn this into a dropdown", "Copy [competitor]'s nav", "Add a toggle here." | Prescribes a solution while hiding the problem it tries to solve, cutting off better alternatives. | Do not comply blindly or argue the UI control; ask what problem or user failure the suggested pattern is trying to prevent. |
| **Critique** | "First-time buyers may miss the return window because it sits below the fold after the shipping selector, which could increase support tickets." | Connects a concrete element to a shared objective or evidence and explains *why* it works or fails. | Capture, verify against constraints and other evidence, and weigh directly in the next iteration. |

## Writing strong critique (giving feedback)

A useful critique comment carries three observable parts:
1. **Specific element:** Point to the exact screen, step, label, or interaction.
2. **Shared lens or goal:** Anchor it to a user task, constraint, principle, or known evidence—not personal taste.
3. **Why / impact:** Explain *how* that element helps or hurts the goal so the designer can explore fixes.

Also note what already works well and why, so strong decisions survive the next revision. Check your timing before speaking: avoid selfish agenda-pushing, untimely structural overhauls on frozen work, incomplete drive-by remarks ("this doesn't work"), or pure preference disguised as a rule.

## Diagnostic questions that turn reaction and direction into critique

When replying to a stakeholder or peer who left a gut reaction or prescriptive command, stay calm and curious. Pick 2–3 probes matched to their comment:

- **Pinpoint the element:** "Which specific part of the screen stood out as hard to scan or misaligned?"
- **Uncover the underlying problem behind a prescription:** "What gap or risk would [suggested pattern] solve that the current layout misses?"
- **Connect to user or business objective:** "How do you see that affecting [primary user task / key goal]?"
- **Check assumptions and constraints:** "Are there edge cases or workflow steps you're picturing that aren't reflected in the current constraints?"
- **Clarify fidelity and timing:** "Are we aligned on the overall flow first, or is there a visual concern that would block moving forward?"

## Four-step protocol for receiving sharp or unsolicited feedback

1. **Separate identity from the work:** Criticism of an artifact is not a verdict on your competence; the goal is a stronger outcome, not winning a debate.
2. **Pause initial defensiveness:** Resist replying immediately to justify every decision. A short breath or waiting an hour turns a territorial reply into a productive inquiry.
3. **Inspect source, type, and timing:** Classify the note (reaction, direction, or critique), note the sender's functional lens and context (what they might not know about constraints), and check whether the comment matches the current fidelity stage.
4. **Probe, decide, and close the loop:** Ask targeted questions for ambiguous or prescriptive notes; prioritize goal- and evidence-backed critique; park premature polish cleanly. Explain your rationale calmly without lecturing—and remember that you decide what to adopt.

## Closing the loop after revisions

Unanswered feedback breeds cynicism and causes reviewers to escalate louder next time. After updating a design, send a short follow-up in the original thread or next session covering:
- **What changed and why:** Link each major update to the user or product goal it now serves better.
- **What stayed the same and why:** For prominent suggestions you consciously did not adopt, acknowledge the input and state the objective or constraint behind keeping the alternative—factual, never defensive.
- **What is still open:** Note any parked items, unresolved questions, or the next checkpoint.

## Common critique-breaking habits (for transcript diagnosis)

When diagnosing why a team's critiques fail, look for concrete, fixable patterns rather than blaming personalities:
- **No shared foundation:** The room lacks agreed goals, user tasks, or constraints, so every comment defaults to personal taste.
- **Unframed kickoff:** Dropping a screen with "what do you think?" triggers random reactions and premature polish.
- **Reacting without "why":** Both empty praise and blunt dislike waste time unless unpacked into observable mechanics.
- **Prescribing instead of diagnosing:** Jumping straight to UI solutions hides the real user problem and hijacks the presenter's ownership.
- **Mixing review modes:** Trying to brainstorm, critique, and grant executive sign-off in one slot stalls all three.
- **Defensive presenting:** Treating every observation as an attack stops reviewers from speaking honestly next time.
- **Silent-in-room, loud-in-async:** Unclear turn-taking or senior anchoring pushes key engineering/research risks into late post-meeting surprises.
- **No wrap-up or ownership:** Ending mid-thread with no summary leaves everyone unsure who decides and what happens next.
