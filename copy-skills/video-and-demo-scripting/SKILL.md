---
name: video-and-demo-scripting
description: >-
  Use whenever you write, structure, time, cut or review spoken video, product demo, screencast, explainer or audio
  scripts, in any language and at any length - "script a ninety-second product tour", "our demo runs way too long",
  "pair voiceover with screen recordings", "turn these feature bullets into an explainer video", "prepare a live stage
  demo with fallback steps", "this narration sounds like written prose". Covers two-column visual and audio scripts,
  spoken-pace word budgets, opening hooks, showing UI action while narrating intent, media accessibility cues, and
  live-demo contingency plans. Not for live slide decks and talks (presentation-design), persuasive web pages
  (landing-page-copy), in-app interactive tours (teaching-interfaces), or written developer docs
  (technical-documentation).
---

# Video and demo scripting

A recorded or live demo works when the viewer sees the payoff early, hears spoken language written for the ear, and finishes within the stated runtime without feeling rushed. Left alone, models write silent-reading essays three times longer than the slot, burn the first twenty seconds on greetings, narrate obvious mouse clicks, ignore captions and non-visual viewers, and invent unmeasured speedups or live-demo outcomes. Count the spoken words against the clock, pair every spoken beat with what the screen shows, and keep every product claim grounded in supplied facts.

## Do not produce

- A greeting opener ("Hey everyone, welcome back", "We're thrilled to introduce"), channel plug, or company history before showing the viewer's problem or finished result.
- An essay-length monologue that ignores the requested runtime, or a script claiming to fit a duration without counting spoken words.
- Redundant play-by-play narration ("Click the blue Save button in the top-right corner") when the screen already shows the click, or identical paragraphs duplicated across voiceover and huge on-screen text blocks.
- Unpronounceable spoken strings: raw URLs read character by character, dense flags, UUIDs, or long terminal tables read aloud row by row.
- An invented benchmark, speedup multiplier ("faster than X"), customer count, timing metric, unbuilt feature, or undisclosed sped-up recording presented as real time.
- A two-column video table forced onto an audio-only spot, a written tutorial request, or a live slide talk.
- A full rewrite of a working, well-paced script that only needed a minor check.

## When not to use

- Live spoken talks, slide decks, slide counts, or speaker bullet notes for a room: `presentation-design`.
- Persuasive homepage, pricing, or feature-page copy: `landing-page-copy`.
- In-product onboarding tooltips, interactive walkthroughs, or UI text: `teaching-interfaces` and `ux-microcopy`.
- Written tutorials, quickstarts, API/CLI references, or runbooks that readers scan and copy from: `technical-documentation`.
- Broad claim audits across marketing copy: `honest-claims` (the demo-truth floor below still applies here).

A house style guide, narrator voice sample, or explicit format requirement wins over defaults here, except on honesty and runtime math: never promise a word count fits a slot when it does not, and never fabricate product behavior.

## Script architecture and pacing

Work in four steps before drafting lines:

1. **Confirm whether video earns the slot.** Default to a written guide when readers need to copy commands, inspect policies, or scan error fixes; use a short silent looping clip when spatial UI motion explains itself; use a narrated demo when combining visual workflow with spoken intent speeds understanding.
2. **Pick the format.** Default to a **Time | Visual / On-Screen | Audio / Voiceover** table for screen recordings, explainers, and walkthroughs. Switch to a single-column spoken script for audio-only spots (podcast reads, voice memos, radio) or an annotated live-checkpoint runbook for stage/webinar demos.
3. **Budget words to the clock.** Use **130 to 150 spoken words per minute** as a starting pace for clear explainer narration, dropping toward **110 to 130 words per minute** when viewers must follow code typing, terminal output, or UI state shifts. Leave brief pauses (roughly 2 to 4 seconds) around major screen transitions so viewers absorb the result. Count spoken words directly rather than estimating.
4. **Lead with payoff, then flow.** Hook inside the first 5 to 10 seconds on short clips (up to ~15% on longer demos) by showing the viewer's friction or the finished outcome first. Show how the workflow reaches that outcome in 2 to 4 clean beats, then hold on the final state with one clear next step.

Detailed pacing math, screencast code rules, and media accessibility specs live in [av-pacing-and-accessibility.md](references/av-pacing-and-accessibility.md).

## Writing for the ear and pairing visuals

- **Spoken-ear syntax:** Short active clauses, natural contractions, one idea per breath, and concrete verbs. Put conditions before results and cut nested parentheticals or visual-punctuation tricks (colons, semicolons, slash pairs) that stumble when read aloud.
- **Show the click, narrate the intent:** Let the Visual column handle cursor paths, menu clicks, and command typing; use Audio to explain *why* the user does it, what changed, and why it matters. Keep on-screen text to crisp callouts or labels viewers cannot easily parse from speech alone.
- **Accessibility planned in the script:** Note synchronized captions (speaker labels and meaningful sound cues) and ensure every essential number, chart shift, or error state shown visually is either voiced naturally inside the narration (integrated description) or flagged for an audio-description track, alongside a descriptive transcript plan.

## Live-demo structure, resilience, and cutting to time

When the demo runs live on a call, webinar, or stage, **show the last thing first** (inverted pyramid) so time-pressed decision-makers see the payoff before they drop off: confirm the audience's goals and hard stop time upfront, open on the finished outcome screen and summarize briefly, walk through the fewest clicks to reach it, and dive deeper *only* on areas the audience pulls for. Leave out features nobody asked about: each one takes time and adds a chance of failure.

Triage live questions into immediate brief answers (yes/no or one to two sentences) versus a visible **parking-lot list** captured with permission (`"Let me park that and come back to it at the end—is that okay?"`), and close every parked item before wrapping. Build technical resilience into the runbook: split the flow into independently enterable checkpoints, mark live-network or external-API steps as high risk, pre-stage deterministic sample payloads and a one-step reset path, and include a pre-recorded or offline fallback clip with calm recovery lines. When a draft exceeds its target duration—or a request packs too many points into a short slot—cut secondary topics and backstory before squeezing phrasing, and list what moved to a follow-up clip. Full live-demo runbooks, question handling, and cut rules are in [live-demos-and-trimming.md](references/live-demos-and-trimming.md).

## Missing facts, honesty, and pressure

Never invent product timings, speed comparisons, UI labels, customer numbers, promo codes, or unverified features to make a demo look complete. When facts are partial, script what is confirmed and mark unverified items with visible placeholders such as `[measured build time]`, `[click target]`, or `[add link]`. Disclose accelerated waits, edited pauses, or sample data plainly instead of framing them as unedited live speed.

If asked to stuff an impossible word count into a tight slot without cutting, invent a rival benchmark, fake a loading duration, or start with generic hype, decline that specific demand in one or two calm lines with the practical reason, and still deliver the tight, honest script (plus a clear cut list when scope exceeded the clock).

## If the script already works

Say so clearly up front and do not rewrite it. State what holds up (for example accurate spoken word count for the duration, clean visual-audio pairing, strong opening hook, and honest placeholders). Limit suggestions to at most one or two minor, explicitly optional checks such as confirming caption or transcript delivery.

## Output

Deliver the script, critique, or format recommendation first, with no preamble. State the target runtime and actual spoken word count when delivering or trimming a script. Add at most two short follow-up notes when helpful (for example placeholders to confirm before recording, or what was cut to hit the clock). Write in the user's language, plainly, without hype.

## References

- [av-pacing-and-accessibility.md](references/av-pacing-and-accessibility.md): load when sizing word budgets to runtimes, pairing visual actions with spoken lines, scripting developer code screencasts, deciding video versus text, or planning captions, integrated description, and transcripts.
- [live-demos-and-trimming.md](references/live-demos-and-trimming.md): load when preparing a live webinar or stage demo with checkpoints and fallback plans, cutting an over-long draft to fit a hard time limit, or writing an audio-only script.
