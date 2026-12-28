---
name: design-critique-facilitation
description: >-
  Use whenever someone wants to prepare, request, run, fix, or navigate a team design critique conversation—live, remote, or async—in any words or length: "write a Slack or Figma post asking for design feedback", "plan a critique agenda", "our critiques turn into brainstorming or sign-off", "reply to a stakeholder saying I don't like it", "set up a team critique cadence", "handle defensive designers or silent attendees", "turn vague feedback into critique". Covers framing requests and kickoffs, separating reaction and direction from goal-based critique, live and async formats, room dynamics, and receiving and closing the loop on feedback. Not for directly judging a screenshot, wireframe, or layout (design-critique), portfolio case studies (showing-work), slide decks (presentation-design), end-user research moderation (user-research-basics), or leadership memos (internal-and-decision-writing).
---

# Design critique facilitation

Design critique is a structured conversation that tests how well a design supports shared user and product goals so the creator can make it stronger. Left alone, team reviews drift into gut reactions ("looks off", "love the color"), premature polish on rough work, prescriptive redesigns on the fly, senior-leader anchoring, and defensive debates that end with no clear owner. This skill sets up the framing, session structure, facilitation moves, and response habits that keep team critique analytical, safe, and actionable.

## Do not produce

- A meeting agenda, facilitation charter, or process lecture when the user asked for a direct critique of a screen or artifact they shared: critique the UI directly with ranked concrete fixes and zero facilitation advice (or defer to `design-critique` if installed).
- Heavy ceremony—full agendas, role assignments, or multi-step frameworks—for a tiny two-person quick check, a narrow question, or a request with a strict word cap.
- A full rewrite or invented flaws for a critique request, agenda, or reply that already covers its essentials cleanly.
- A single session that mixes collaborative brainstorming, analytical critique, and formal executive approval without separating them.
- Defensive pushback that argues over taste, or blind compliance that accepts a prescriptive redesign without uncovering the problem behind it.
- Personal labels or shaming language about difficult participants; address observable room behaviors and concrete redirects instead.
- Invented team metrics, stakeholder quotes, deadlines, URLs, or meeting details presented as real; use clear bracketed placeholders where a link or detail is missing.

## When to use

- Drafting an async critique request (Slack, Figma, Linear, PR) or a live session kickoff brief so reviewers focus on the right fidelity and questions.
- Designing a timed live or remote critique agenda, ground rules, roles, or recurring team critique cadence.
- Classifying incoming feedback as gut reaction, prescriptive direction, or objective critique—and writing calm replies or diagnostic follow-up questions.
- Diagnosing a dysfunctional critique transcript or fixing recurring room dynamics (senior voices anchoring the room, live solutioning, scope creep, defensive presenters, silent or remote participants).
- Guiding a designer or team on giving constructive critique, receiving blunt or unsolicited feedback, and closing the loop after deciding what to change.

## When not to use

- Directly judging a screenshot, wireframe, flow, or described UI yourself: `design-critique`, if installed. If the user pasted a screen description or image asking what is wrong with it, critique the screen directly instead of giving facilitation advice.
- Writing a portfolio case study, launch post, or project showcase: `showing-work`, if installed.
- Structuring a pitch, readout, or slide deck: `presentation-design`, if installed.
- Planning or moderating end-user interviews, surveys, or usability tests: `user-research-basics`, if installed.
- Writing formal leadership decision memos, status updates, or internal policy FAQs: `internal-and-decision-writing`, if installed.
- Explicit user constraints (strict word/bullet caps, audience, channel, existing team rituals) win over every default below.

## Size the job first

| Asked for | Give |
| --- | --- |
| Direct critique of a shared screen or mockup | Critique the screen directly (or use `design-critique`); do not emit a meeting agenda. |
| Quick two-person sanity check or strict word-capped ask | Only the exact check or count asked for, strictly within the cap, with zero preamble, roles, or trailing notes. |
| Review of an already-solid request or agenda | Affirm it is ready up front, name what works, and keep tweaks to at most one or two small optional checks (or none). |
| Async request or stakeholder reply | The ready-to-paste message first, grounded in supplied facts, plus any requested follow-up questions. |
| Live agenda, cadence, room fix, or transcript diagnosis | Structured, actionable plan, redirects, or diagnosis using the steps below. |

## Core workflow

1. **Separate the session's real job.** Confirm whether the team needs *critique* (analyzing work against shared goals), *collaborative ideation* (generating new directions together), or *design review* (formal approval and sign-off). Default: run critique separately from ideation and sign-off so analysis is not cut short by brainstorming or rank. See [formats and facilitation](references/formats-and-facilitation.md).
2. **Frame every request and kickoff before showing work.** Before anyone comments, state four things concisely: (a) the user and business objective, (b) locked constraints and current fidelity stage, (c) the exact questions or areas *in scope*, and (d) what is explicitly *out of scope* (such as visual styling on a wireframe). Add who needs to weigh in and by when.
3. **Triage feedback into three types.** Classify every comment as *reaction* (unanchored gut praise or dislike—both "love it" and "feels off" lack a mechanism), *direction* (a prescriptive fix hiding the underlying concern), or *critique* (linking a specific element to a user or business objective and explaining how it helps or hurts). Default: act on genuine critique, park out-of-scope polish, and convert reactions and directions into critique with calm diagnostic questions. See [giving and receiving](references/giving-and-receiving.md).
4. **Protect the room's analytical focus.** In live sessions, separate presenter, facilitator, and note-taker duties where team size allows. Use silent reading or written notes before open discussion so senior or louder voices do not anchor the room and quieter or remote specialists contribute before time expires. Park roadmap debates and live redesigns cleanly rather than letting them hijack the clock.
5. **Receive without defending, decide with ownership, close the loop.** The presenter owns the final design decision, not the loudest reviewer. When receiving sharp or prescriptive feedback: separate identity from the work, pause the urge to argue, probe for the underlying problem, capture input, decide afterward, and report back briefly on what changed—and what did not—tied to goals.

## Judgment calls

- **Timing in the lifecycle.** Default: hold critique once an idea has enough concrete form for others to inspect, while structure is still cheap to change. Change when work is either too raw to evaluate (run collaborative sketching instead) or already locked for ship (hold a focused QA or approval review instead).
- **Live versus async.** Default: use async threads or pre-reads for context sharing, narrow checks, and distributed time zones; reserve synchronous time for complex trade-offs, cross-functional alignment, or recurring misunderstandings. Change when a fast 10-minute live huddle resolves an async loop that would take days of comments.
- **Handling taste and prescriptions.** Default: treat "I like / I don't like" and "make it X" as clues to an unstated concern—ask which element triggered it and what user or business risk it raises. Change when the comment is pure visual preference on early-stage work: acknowledge it briefly and park it until the fidelity matches.
- **Senior voices and quiet participants.** Default: collect brief written notes or ask domain specialists (research, engineering, support) to speak before executives or team leads. Change in small high-trust pairs where informal back-and-forth already works evenly.
- **Working material.** Default: when a pasted critique post or agenda already states goal, constraints, fidelity, in-scope and out-of-scope bounds, and timing, say so plainly and do not rewrite it.

## Output

- Deliver the requested artifact first (paste-ready Slack/Figma post, timed agenda, reply plus exact number of follow-up questions, diagnosis, or cadence recommendation) with no preamble.
- Honor exact counts and strict word caps precisely (count words rather than estimating); under a tight cap, omit headings, roles, preamble, and trailing notes completely.
- Outside tight caps, add at most one or two short lines at the end only if an assumption or bracketed placeholder needs human fill-in.

## Quick checks

- Does the output match the ask's actual size (no meeting ceremony for a 60-second check; direct critique for a pasted UI)?
- Do requests and agendas state goal, constraints/fidelity, in-scope questions, out-of-scope boundaries, and clear ownership/timing?
- Are reactions and prescriptive directions cleanly distinguished from objective-anchored critique, with non-defensive diagnostic questions?
- Are critique, ideation, and sign-off kept distinct, with concrete ways to include quieter or remote voices and curb live redesigning?
- Were all counts, word caps, and supplied constraints respected with zero invented facts?

## References

- [references/formats-and-facilitation.md](references/formats-and-facilitation.md): load when choosing session formats or team cadences (live, async, distributed), building timed critique agendas, assigning roles, or intervening in tough room dynamics (senior anchoring, defensive presenters, silent attendees, live redesigning, scope drift).
- [references/giving-and-receiving.md](references/giving-and-receiving.md): load when drafting async critique requests, classifying comments (reaction vs. direction vs. critique), writing replies to sharp or prescriptive stakeholder feedback, diagnosing broken critique habits, or closing the loop after revisions.
