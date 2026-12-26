---
name: ai-interaction-design
description: >-
  Use when designing, building, reviewing or fixing an interactive AI feature where a person is present and reviews output before it takes effect, in any words - "add an AI copilot", "design a chat or RAG answer screen", "show citations from uploaded docs", "streaming AI response", "AI inline rewrite", "generative UI cards", "people don't know what to type", "users trust wrong AI answers". Covers deciding whether AI belongs at all, choosing embedded assist versus inline copilot, canvas or chat, scope framing and starter prompts, visible context chips, streaming, stop, edit and partial-failure states, claim-level citations and source drawers, honest uncertainty and missing-source handling, reviewable edit diffs with undo, and structured interactive widgets inside responses. Not for autonomous background agents acting while the user is away (agent-interface-design), button or chatbot tone wording alone (ux-microcopy), checking marketing claims (honest-claims), or dark-pattern consent review (fair-persuasion).
---

# AI interaction design

Interactive AI works when the person can see what the model read, verify where a claim came from, steer or stop a turn mid-flight, and review any edit before it touches their work. The default draft skips all four: it drops a blank "Ask me anything" chat drawer onto the screen, hides which files were read, tacks an unlinked source list onto the bottom of smooth prose, invents a percentage confidence badge, and silently overwrites the user's text.

## Do not produce

- A chat sidebar bolted onto a simple deterministic task (a short settings list, a few fixed filters, a direct button) when a plain control is faster and repeatable.
- A blank "Ask me anything" composer with no statement of what the assistant can read or do, or generic starter chips ("Summarize", "Brainstorm", "Help me") unrelated to the current workspace.
- Hidden context: answering from files, folders or selections without showing which items are active or warning when a file was skipped or truncated.
- Unanchored source lists dumped at the bottom of prose with no inline link to the claim or exact passage they support.
- Invented confidence badges (such as numeric percentage or "High match" pills) without a real, calibrated, explained metric behind them.
- Silent overwrites of user-written text or saved records with no diff, preview or one-step undo.
- A streaming view that yanks scroll position away while the reader checks earlier text, omits a visible Stop button, or wipes partial output on interruption or error.
- Overbuilt AI chrome (confidence widgets, source drawers, feedback forms, chat sidebars) added to a lightweight inline helper that already stays out of the way.

## When to use

- Designing, building, critiquing or fixing an interactive AI surface: embedded assist, inline copilot, document or code canvas, document Q&A (RAG) view, or structured widgets rendered inside an AI reply.
- Deciding whether a screen should use AI at all, or which interaction shape fits.
- Designing context controls, prompt scaffolding, streaming and error recovery, claim-level citations, missing-source or conflicting-source states, and edit review diffs.

## When not to use

- Software that watches something and acts on its own while the person is away (standing rules, spend/send caps, digests, overnight triage): `agent-interface-design`, if installed. This skill stops where autonomous action without per-output review begins.
- Individual button labels, error copy or chatbot voice wording alone: `ux-microcopy`, if installed.
- Fact-checking marketing claims: `honest-claims`. Choice architecture and consent ethics: `fair-persuasion`. General non-AI undo, settings or navigation: `interface-behavior`. Form field mechanics: `form-design`. All if installed.
- A small targeted fix (one streaming state, one citation drawer) needs only the matching decision and quick checks, not a full workspace redesign.
- Explicit user instructions, an existing design system or platform conventions win over defaults. If an existing AI interaction already works well (for example, clean inline ghost-text completion with clear keyboard hints), say so and change at most one thing.

## When facts are missing

Infer the user's task, what sources exist and the stakes of a wrong answer from the brief, and state your assumptions in one line. Never invent metrics, accuracy rates, source counts or user quotes; use realistic clearly-sample data for UI mockups or bracketed placeholders (`[document title]`, `[date]`) in specs.

## Decisions, in order

Start at the decision the request touches.

1. **Confirm AI earns its place, then pick the lightest shape.** Default: use a plain deterministic control when options are small, fixed or need exact repeatability; otherwise pick the lightest AI shape that fits: **embedded quiet assist** (no prompt box), **inline copilot** (selection-level proposal), **side-by-side canvas** (artifact primary at roughly 65–75% width as a starting point, thread secondary), or **scoped Q&A / chat** (last resort, only when open follow-up turns across sources are genuinely needed). See [shapes and scaffolding](references/shapes-and-scaffolding.md).
2. **Frame scope and entry.** Default: show one plain line stating what the assistant can read and do (and one key limit), plus two to four concrete, workspace-specific starter prompts that are editable before sending. Change to a minimal inline trigger (such as subtle ghost text with `Tab` / `Esc` hints) when the helper is low-stakes and needs no prompt box.
3. **Make active context visible and editable.** Default: show every attached file, selected passage or scope filter as removable chips right beside the composer, warn visibly when a file cannot be read or is truncated, and echo the exact scope used at the top of each reply. Clearly separate answers grounded in workspace sources from general model knowledge.
4. **Handle streaming, interruption and editing.** Default: show an honest phase cue immediately, stream text without stealing scroll once the reader scrolls up (offer "Jump to latest"), provide a visible **Stop** control that keeps streamed text, preserve partial output with a clear **Retry** on drop/timeout, and let the person edit and resend an earlier prompt without retyping. See [streaming and citations](references/streaming-and-citations.md).
5. **Ground claims inline and show uncertainty honestly.** Default: attach clickable inline markers (`[1]` or short source chips) directly to the claims they support, opening the exact highlighted passage with document title, section/page and date in an adjacent pane or drawer. Never invent percentage confidence scores. When sources do not contain the answer, say so in the first line, name what was searched and suggest a concrete next step; when sources conflict, show both excerpts and dates side by side.
6. **Review every edit before applying, and keep revert one step away.** Default: show proposed changes to user content as an explicit diff or side-by-side comparison with **Accept**, **Reject** and **Edit** controls (per-hunk or per-field when multiple edits are proposed), plus one-step **Undo / Revert** after apply. Change to direct single-key accept (`Tab`) only for low-stakes inline ghost-text completion that reverses with one undo. See [review diffs and generative UI](references/review-diffs-and-genui.md).
7. **Render structured UI when prose slows decisions.** Default: for comparisons (roughly 2–5 options), shortlists, schedules or extracted fields, render a bounded interactive card or table inside the reply using the product's own visual grammar, clearly marked as a preview versus saved state, with direct controls so the user does not have to re-prompt to toggle or pick, and a plain-detail fallback.
8. **Size verification friction to stakes.** Default: lightweight inline citations and easy undo for low-stakes personal work; explicit review cues, highlighted dates/figures and mandatory human confirmation before any external send, save or legal/financial/clinical action.

## Judgment calls

- **Chat panel vs inline/canvas.** Default: keep the user's document, record or data primary and attach AI inline or in a secondary rail. Change to a full chat view only when open-ended multi-source Q&A is the entire task.
- **Citation density.** Default: cite at the sentence or claim level for every fact, rule or figure drawn from sources, and leave pure synthesis un-badged so readers see the boundary. Change to a single top-of-card source tag only when an entire compact card quotes one short record verbatim.
- **All-or-nothing vs per-change apply.** Default: let users accept or reject individual hunks or extracted fields when more than one thing changed. Change to a single Apply/Dismiss pair only for one small, atomic edit.
- **Existing working helper.** Default: if the design already scopes clearly, stays lightweight, and lets the person inspect or undo cleanly, say so and suggest at most one focused improvement.

## Output

- Deliver what was asked first: a working self-contained HTML screen for a build (with realistic sample data visible in the first 1280×800 viewport), ranked findings with concrete fixes for a critique, or a clear recommendation and structure for a choice/layout question.
- In a critique, open with what already works before listing findings worst-first, and advise skipping AI plainly when a deterministic control is better.
- Honor any stated length or item count. No invented metrics or citations; keep closing notes to at most two one-line items.

## Quick checks

- Does AI genuinely beat a plain deterministic control here, and is the lightest interaction shape used?
- Are scope, limits and active context chips visible before and during the answer?
- Can the person stop streaming, keep partial output on error, scroll freely and edit an earlier prompt?
- Are citations anchored to specific claims and inspectable at the exact passage, with no fake confidence percentages?
- Are missing or conflicting sources stated plainly up front, naming what was searched?
- Do proposed edits show a clear diff with Accept / Reject / Undo rather than silently overwriting user work?
- Are structured widgets clearly marked preview vs saved, styled in the host product's own grammar, and directly interactive?
- Was an already sound lightweight helper left clean instead of over-engineered?

## References

- [shapes-and-scaffolding.md](references/shapes-and-scaffolding.md): load when deciding whether to use AI at all, choosing embedded vs inline vs canvas vs chat, or designing starter prompts and visible context chips.
- [streaming-and-citations.md](references/streaming-and-citations.md): load when designing streaming, stop/edit/retry recovery, inline claim-level citations, source drawers, honest uncertainty or conflicting sources.
- [review-diffs-and-genui.md](references/review-diffs-and-genui.md): load when designing diff review, per-hunk accept/reject/undo, or structured interactive widgets inside AI responses.
