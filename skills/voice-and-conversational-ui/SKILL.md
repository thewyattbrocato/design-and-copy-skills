---
name: voice-and-conversational-ui
description: >-
  Use when designing, building, auditing, scripting or fixing a non-visual, linear spoken interface such as an automated phone menu, voice agent, smart-speaker skill or hands-free audio assistant. Covers ear-first prompt length and menu depth, turn-taking cues, barge-in policy, implicit versus explicit confirmation, disambiguating similar matches, three-step no-input and no-match recovery with human or visual fallback, and portable W3C SSML 1.1 speech markup. Not for screen-present AI chat or RAG panels (ai-interaction-design), recorded video narration or screencasts (video-and-demo-scripting), written UI buttons and web errors (ux-microcopy), or live slide talks (presentation-design).
---

# Voice and conversational UI

A spoken interface works when a listener can understand each turn on the first hearing, know what to say next without guessing, correct mistakes quickly, and never trigger an irreversible action by misrecognition. Default drafts treat speech like a printed webpage read aloud: they open with long intros, rattle off eight menu choices, trap callers in identical error loops, let users interrupt mandatory disclosures, execute costly actions without read-back, and send raw ISO dates, URLs, or alphanumeric codes straight to text-to-speech.

## Do not produce

- Long screen-style paragraphs, data tables, raw URLs, database IDs, or menus wider than roughly three to four concise spoken options read in one breath.
- Identical repeating error lines ("I didn't catch that. Please try again.") that loop without narrowing scope, offering concrete examples, or exiting to a fallback channel or person.
- Silent execution of financial, legal, deletion, external-send, or record-changing actions with no explicit yes/no confirmation and key-detail read-back.
- Barge-in left open on legally mandated disclosures, safety warnings, or irreversible authorization read-backs—or barge-in locked off on long greetings, menus, and routine information.
- Prompts that trail off with no natural cue signaling what the caller can say next, or prompts that read raw ISO dates, ungrouped codes, or ambiguous acronyms without speech formatting.
- Interactive voice-UI rules (turn-taking prompts, barge-in toggles, no-input recovery trees, or SSML dialogue graphs) bolted onto a visual web chat panel or a linear recorded video narration.
- Decorative filler, gimmicky persona banter, or bloated menus added to a crisp voice flow that already works.
- Internal skill identifiers, file paths, or "if installed" deferral boilerplate leaked into user-facing answers, or voice-testing disclaimers tacked onto non-voice or conceptual replies.

## When to use

- Designing, building, critiquing, laying out, or polishing automated phone lines, IVR call flows, voice agents, smart-speaker interactions, or hands-free automotive and assistive audio flows.
- Deciding menu depth, turn-taking cues, barge-in policy, confirmation depth, or visual/text fallback handoffs for an audio-only interaction.
- Structuring disambiguation across similar spoken matches and escalating recovery ladders for silence (no-input) versus misrecognition (no-match).
- Writing or auditing portable W3C SSML 1.1 speech markup for pauses, acronyms, dates, phone numbers, codes, and unusual proper nouns.

## When not to use

Stop before loading any reference file if the request belongs to an adjacent medium. Never print internal skill IDs, file paths, or "if installed" handoffs in your reply to the user—name the right discipline in plain English and still deliver concise, self-contained guidance suited to their actual task (without importing spoken-UI rules):

- **Screen-present AI assistants, document or spreadsheet Q&A chat panels, inline copilots:** focus on visible active document/dataset scope chips, inline claim- or row-level citations opening exact source passages, streaming with a Stop control that preserves partial output and pauses auto-scroll, clear starter prompts, structured table previews, and honest missing- or conflicting-source states.
- **One-way recorded video demos, screencasts, or pre-recorded audio spots:** there is no live listener turn, so drop turn-taking cues, barge-in toggles, and recovery trees. For video, use a two-column Visual / Audio script showing UI action while narrating intent; for one-way audio ads, use a single-column spoken script. Calibrate spoken words to the runtime (roughly 130–150 words per minute as a starting point, slower around dense UI), lead with an early hook, and include captions plus a transcript. Short ear-friendly phrasing and pronunciation notes for unusual names are the only overlap.
- **Written web UI buttons, banners, modals, or form errors:** handle as written screen copy, not speech.
- **Live slide talks, onboarding tours, general written readability, or scored critiques:** treat each in its own medium (for example, live talks need one idea per slide, concise speaker notes, and Q&A time—not menus or barge-in rules; visual onboarding tours need short skimmable highlights with Skip/Back—not spoken timeouts or SSML).
- A targeted polish on an otherwise sound voice flow needs only the specific flagged defects fixed—do not rewrite working turns or expand the menu.
- Explicit legal, regulatory, platform, or accessibility constraints win over defaults here.

## When facts are missing

Infer caller stakes, acoustic setting (quiet room, noisy cab, shared space), and fallback channels from the brief. State an assumption in one short line only when it materially changes the recommendation (skip assumptions headers on tight per-item prompts or short capped explanations). Never invent fees, hold times, wait estimates, delivery windows, call-completion rates, recognition accuracy percentages, or TTS engine guarantees. Use visibly bracketed placeholders (`[amount]`, `[wait time]`, `[last four digits]`, `[callback number]`) in specs and dialogue flows where real facts are missing—never inside ready-to-paste SSML bodies or conceptual comparisons that do not need them. Add a brief note that live TTS/audio testing was not run only when delivering a production voice flow, script, or SSML snippet.

## Decisions, in order

Start at the decision the request touches.

1. **Confirm speech fits the content and respect auditory memory.** Speech is linear and temporary: listeners cannot skim, scan columns, or glance back. Default to front-loading the essential answer or routing intent first, capping each spoken menu at roughly three to four brief options as a starting point, and using progressive branching for wider catalogs. Whenever callers must compare rows, inspect settings, save a long address, or read a URL, send a concise text/SMS, email, or companion-screen link instead of reading it aloud. Consistency across channels means matching facts and outcomes, not reading visual text verbatim.
2. **End every prompt with a natural turn-taking cue.** With no visible buttons, callers need to hear clearly when it is their turn and what kinds of phrases work. Ask one short question at a time, name options plainly using everyday verbs or nouns callers naturally say, and keep spoken syntax crisp (short clauses, active voice, contractions where natural).
3. **Calibrate confirmation depth to risk and reversibility.** Match friction to consequences:
   - **No confirmation (or immediate action feedback)** for harmless, instantly reversible actions where the outcome itself is obvious (for example, skipping a media track or adjusting volume).
   - **Implicit echo** for low-risk slot captures, lookups, or easily undone settings (repeat the recognized key detail briefly inside the next line or result without asking a separate yes/no turn).
   - **Explicit yes/no confirmation with key-detail read-back** for payments, transfers, account edits, cancellations, external sends, or anything irreversible—always paired with a clean cancel or back-out path.
   See [turn-taking, barge-in and confirmation](references/turn-taking-bargein-and-confirmation.md).
4. **Set barge-in policy per turn.** Default: **allow barge-in** on greetings, recurring menus, help text, and multi-item readouts so returning callers move quickly without waiting. **Restrict or disable barge-in** only on legally mandated disclosures, safety warnings, or critical irreversible authorization read-backs where skipping content creates harm or invalidates consent. Never apply a blanket non-interruptible lock across an entire call.
5. **Disambiguate similar matches by likelihood and clarity.** When speech lookup returns multiple plausible items, default to naming the top two to three candidates ordered by recency, frequency, or context. Differentiate near-homophones or similar names using clear secondary cues (surname, location, recent activity, or ordinal choice), never raw database IDs. Ask one crisp choice question; if more than three remain, narrow with a single attribute question before listing.
6. **Separate no-input from no-match with a three-step recovery ladder.** Treat silence (timeout / background pause) differently from misrecognition (heard speech that did not parse). Never repeat the same error text back to back or abruptly drop the call:
   - **Step 1 (soft re-prompt):** Brief, blame-free prompt restating the core ask (or gently checking if the caller is still there for no-input).
   - **Step 2 (narrowed guidance):** Narrow the scope and give two concrete example utterances callers can say (or keypad fallback when DTMF exists).
   - **Step 3 (safe exit):** Offer a human handoff, callback, or fallback channel (SMS/app link) with clear expectations—and no invented wait times.
   See [disambiguation and error recovery](references/disambiguation-and-error-recovery.md).
7. **Format speech with portable W3C SSML 1.1.** Keep the core markup valid against W3C SSML 1.1 (`<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="...">`). Use `<break>` sparingly for natural grouping and note-taking pauses; `<sub alias="...">` for spoken word substitutions, abbreviations, or acronym expansions; `<say-as interpret-as="...">` for dates, numbers, phones, currencies, or spelled characters (flagging that exact `interpret-as` tokens vary across TTS engines and must be checked on the target processor); `<phoneme alphabet="ipa" ph="...">` only for brand or domain terms TTS mispronounces; and conservative `<prosody>` without dramatic pitch swings. Format codes and phone numbers in small grouped chunks so listeners can write them down, and keep vendor-only extensions separated from the portable core snippet. See [SSML and speech output](references/ssml-and-speech-output.md).
8. **Respect acoustic privacy and channel fallbacks.** In hands-free or shared-room contexts, avoid announcing sensitive account numbers, private messages, or health details before confirming it is safe or offering a private screen view. When sending a reference code or long note to a companion phone, tell the caller clearly what was sent without duplicating the full text aloud.

## Judgment calls

- **Menu options versus open intent capture.** Default: offer roughly three to four brief choices for narrow, predictable tasks or stressed first-time callers. Change to an open question ("How can I help?") only when intent understanding is reliable and backed by a crisp narrowing fallback on no-match.
- **Implicit echo versus explicit confirmation.** Default: use implicit echo whenever an error is cheap, obvious, and easy to reverse. Change to explicit yes/no with exact read-back the moment money, legal consent, safety, external sends, or hard-to-reverse records are involved.
- **Barge-in during high-stakes read-backs.** Default: disable barge-in during legally mandated disclosures and the critical authorization sentence itself; allow barge-in everywhere else so the call stays brisk. Change only when a jurisdiction explicitly allows shortened repeat notices after verified consent.
- **Already-working voice flow.** Default: affirm the working fundamentals plainly up front, fix only the genuine defects (such as raw unformatted speech tokens or missing recovery examples), and decline requests to bloat menus or add filler banter.

## Output

- Lead with what was asked: a self-contained HTML specification board for a build (inline CSS/SVG, system fonts, no external requests, calm light palette unless dark mode is requested, static-first semantic HTML so nothing renders blank without JavaScript; at a fixed viewport such as 1280×800, prioritize zero clipping and clean breathing room over extra unrequested panels like full code blocks), a harm-ranked critique opening with what works (irreversible/legal/dead-end failures ahead of polish), a crisp per-item decision for a choice task, a structured spoken dialogue tree for a layout task, clean turns plus portable SSML 1.1 for a write task, or minimal targeted edits for a polish task.
- Respect every stated word, sentence, or format cap strictly: omit redundant summary tables, wrapper headers, and boilerplate disclaimers on concise prompts. Never leak internal skill names or paths. Do not invent facts, fees, accuracy claims, or wait times.
- When delivering a production call flow, voice script, or SSML snippet, optionally close with one or two short lines (such as target-TTS token verification and that live audio testing was not run); omit closing caveats on brief explanations, tight choice prompts, and non-voice critiques.

## Quick checks

- Does speech actually fit the task, or should part or all of it move to a visual screen, chat panel, or text message?
- Are prompts brief, front-loaded, and capped at roughly three to four spoken choices per menu, with zero raw URLs or dense tables read aloud?
- Does every prompt end with a clear, natural cue for what the caller can say next?
- Does confirmation depth match risk (none / implicit echo / explicit yes-no with exact read-back), and is barge-in gated only on required disclosures and critical read-backs?
- Are similar matches ranked with distinguishing cues, and do no-input and no-match each follow a distinct three-step non-repeating ladder to human or visual fallback?
- Is SSML 1.1 well-formed, portable, free of unflagged vendor-only tags, and formatted so codes, dates, acronyms, and phone numbers are easy to hear and write down?
- Are missing facts bracketed cleanly, and was an already-solid flow left lean instead of bloated?

## References

Load only the specific reference file the current task touches; skip all three on out-of-scope or brief conceptual questions.

- [turn-taking-bargein-and-confirmation.md](references/turn-taking-bargein-and-confirmation.md): load when sizing spoken menus, drafting turn-end cues, building a barge-in policy matrix, calibrating confirmation depth to risk, or handling shared-space audio privacy.
- [disambiguation-and-error-recovery.md](references/disambiguation-and-error-recovery.md): load when designing candidate ordering for ambiguous or similar-sounding matches, writing separate no-input and no-match three-step recovery ladders, or planning human and visual fallbacks.
- [ssml-and-speech-output.md](references/ssml-and-speech-output.md): load when writing, auditing, or sanitizing W3C SSML 1.1 markup, handling dates, acronyms, phone numbers, codes, URLs, or IPA pronunciations, or isolating vendor-only extensions.
