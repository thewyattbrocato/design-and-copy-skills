---
name: short-form-video-adaptation
description: >-
  Use when structuring, auditing, or rewriting 15-60 second vertical feed videos (9x16 portrait) or extracting and reframing standalone short clips from longer horizontal recordings (podcasts, interviews, webinars, product walkthroughs), in any words - "pull standalone clips from this podcast transcript", "why do viewers swipe off in two seconds", "adapt this widescreen demo to vertical", "fix this bloated 45-second draft", "reframe widescreen footage for mobile feeds", "make this clip work with sound off". Covers non-redundant 0-3 second visual/spoken/text openings, single-idea density, sound-off comprehension, honest long-to-short clipping and context repair, widescreen-to-vertical reframing, safe-zone framing budgets, payoff endings, and restraint for calm or ready clips. Not for campaign ideation (campaign-ideas), static headlines (headlines-and-leads), prose editing (editing-and-cutting), webpage clip embeds (showing-work), SRT/VTT subtitle timing, long-form video structure, or video CLI commands.
---

# Short-form video adaptation

Vertical feed clips succeed when a muted, thumb-scrolling viewer sees immediate visual proof in the first two seconds, gets one complete idea without hunting through UI chrome, and reaches the payoff before their thumb moves on. The default draft treats a 35-second vertical clip like a shrunken widescreen video: it opens on a logo fade or channel greeting, repeats the first spoken sentence verbatim in bottom-edge text covered by platform buttons, crams several tips into one rushed breath, crops widescreen hands or UI off the edges, or trims out a speaker's critical caveat to force a punchier hook.

## Do not produce

- Logo bumpers, static silent pauses, or greeting preambles ("Hi folks, welcome back to the channel", "In this clip I want to share...") in seconds 0-3.
- Opening on-screen hook text that duplicates the first spoken sentence word-for-word, or long multi-line text walls sitting in the bottom platform-description band or behind right-side action buttons.
- Multiple unrelated tips crammed into one 15-60 second clip when each point belongs in its own standalone short.
- Naive widescreen-to-vertical center crops that slice off hands, faces, speakers, or readable product proof, or letterboxed full desktop monitors shrunk into an unreadable strip.
- Mid-thought podcast or interview clips that open on orphaned pronouns ("And that's why it broke...") with no entry context.
- Dishonest splices that strip a speaker's critical caveat, condition, or disclaimer, fabricate words the speaker never said, or invent metrics, stats, or rage-bait hooks the footage does not prove.
- Loud clickbait banners ("STOP DOING THIS RIGHT NOW!"), rapid 1-second jump cuts, whoosh sound effects, synthetic voiceover, or gimmicky stalling loops ("stick around to the last second!") forced onto calm, aesthetic, process-led, or sincere footage.
- Sluggish verbal sign-offs ("subscribe, comment below, and check my profile link") or multi-second animated outro bumpers that trigger early swipe-offs.

## When to use

- Extracting and ranking standalone 20-55 second vertical clips from long-form transcripts (podcasts, webinars, Q&As, customer interviews).
- Adapting horizontal widescreen footage or desktop software walkthroughs into legible portrait vertical layouts without losing faces, hands, or readable UI proof.
- Auditing why vertical clips lose viewers in the first 2-3 seconds or fail with sound off.
- Tightening a bloated short-form draft down to one concrete idea with a clean payoff ending.
- Building a portrait vertical frame mockup or adaptation spec showing reframing and platform safe zones.

## When not to use

- High-level launch or content-series concepting before an angle or recording exists: `campaign-ideas`, if installed.
- Static written headlines, ad lines, or article leads: `headlines-and-leads`. Tightening written prose meant to be read silently: `editing-and-cutting`. Embedding demo clips on portfolio or launch pages: `showing-work`. UI animation curves: `ui-motion`. Spoken slide decks: `presentation-design`. All if installed.
- Cross-surface legal/claim audits or choice-architecture patterns: `honest-claims` and `fair-persuasion`, if installed (never fabricate claims or strip caveats here either).
- Timed-text `.srt`/`.vtt` reading-speed engineering, SDH accessibility cues, multi-minute long-form video packaging/retention audits, original full-length AV scripts, or FFmpeg/NLE command syntax.
- A narrow, word-capped question needs only the direct answer, not a full adaptation checklist.
- If a draft or plan already opens mid-action, holds one idea, reads muted inside safe zones, and ends cleanly on the payoff, say so up front and limit feedback to at most one to three brief pre-shoot checks.

## When facts are missing

Use only the facts, numbers, and spoken words supplied in the brief or transcript. If a clip needs a missing proof shot or figure, insert a visible bracketed placeholder (`[proof shot: ...]`) instead of inventing stats or dialogue. State platform assumptions in one short line when unspecified.

## Decisions, in order

Start at the decision the request touches.

1. **Test genre fit and honesty before touching the hook.** Default: check whether the footage is calm/aesthetic/sincere (where quiet visual momentum beats text hype) or whether a requested cut strips a speaker's condition or caveat. Never manufacture a false hook or remove a qualifying disclaimer; explain briefly why misleading clips erode trust and deliver an honest high-contrast alternative grounded strictly in the real material (or advise recording a fresh short take when no honest standalone clip exists).
2. **Enforce single-idea density and realistic runtime math.** Default: one vertical short holds **one** concrete claim, contrast, demonstration, or turn in roughly 15-60 seconds (about 40-150 spoken words as a starting range, subtracting time for visual beats or silent proof). When a draft packs several separate points into one slot, commit to the strongest single angle and split the remaining points into separate shorts.
3. **Build the non-redundant 0-3 second scroll-stop triad (and pass the sound-off test).** Default: combine three distinct jobs in the first 2-3 seconds—(a) an immediate frame-1 visual action, contrast, or visible proof paired with its natural diegetic sound cue when one exists (never a logo splash or dead pause), (b) a natural, vivid spoken opening line with instant stakes (never clipped into a stiff fragment), and (c) a short complementary on-screen hook (roughly 3-6 words) that frames the premise without repeating the spoken sentence verbatim. Mentally mute the clip: a scroller must grasp what is happening and see visual intent within 2-3 seconds with sound off. See [hooks, framing and endings](references/hooks-framing-and-endings.md).
4. **Select standalone long-form spans and repair entry context honestly.** Default: when mining a podcast, interview, or webinar transcript, rank 20-55 second spans that carry a complete premise, concrete turn or proof, and clean landing line without needing earlier minutes; explicitly skip inside jokes, meandering tangents, and generic sales praise. When a strong span begins mid-thought ("And that's why..."), repair context by trimming to the first self-contained sentence, keeping a brief 1-line interviewer prompt, or adding a concise visual setup card—never by fabricating unrecorded words. See [long-to-short clipping](references/long-to-short-clipping.md).
5. **Reframe widescreen footage deliberately and protect the vertical safe zone.** Default: diagnose what a naive center crop destroys (cut-off hands, empty table between two speakers, unreadable multi-column desktop UI, corner webcam bubbles colliding with feed chrome) and pick one explicit reframing layout: **active-speaker punch-in/switch**, **split-stack** (speaker in one band, zoomed readable proof in the other), **tight zoomed pan/crop** on one UI state change at a time, or **native vertical re-shoot**. Keep faces, visual proof, and hook text inside cross-platform safe margins—as a starting budget on a portrait 1080×1920 canvas, clear roughly the top 15%, bottom 35%, left 10%, and right 20% so platform headers, action icons, captions, and progress bars never cover vital detail.
6. **Land squarely on the payoff and cut outro bloat.** Default: cut verbal sign-offs ("thanks for watching, follow for more") and animated logo bumpers. End directly on the final proof frame or payoff line (~0.3-0.5s settle for brisk spoken clips; ~1.5-3s reveal hold with continuous ambient audio for calm, tactile, or process clips)—or use a natural, unforced visual/spoken loop back to frame 1 only when the phrasing or motion genuinely connects.

## Judgment calls

- **Calm/process footage vs spoken hook template.** Default: use the visual + spoken + 3-6 word text triad for talking-head, explainer, demo, and interview shorts. Change when the clip is quiet, tactile, aesthetic, or non-narrated: skip loud banners, synthetic voiceover, and rapid jump cuts; lead immediately on the crispest physical motion in frame 1 inside safe zones, bridge any gentle cuts with smooth ambient-audio crossfades, and hold calmly (~1.5-3s) on the finished reveal.
- **Trimming a speaker's caveat vs keeping it.** Default: keep every qualifying condition that changes whether a claim is true, and turn the real boundary itself into the contrast hook. Change to recommending a fresh 25-35 second recording when the raw transcript cannot stay both concise and accurate without distorting meaning.
- **Natural loop vs clean hard payoff.** Default: end cleanly on the sharpest proof beat or final line—especially for B2B, customer stories, and instructional clips where gimmicky loops feel forced. Change to a seamless loop only when the closing visual or sentence organically completes frame 1.
- **Already-working short-form plan.** Default: if a submitted plan already opens mid-action, holds one idea, reads muted inside safe margins, and lands cleanly, affirm what works up front and stop after at most one to three optional pre-shoot checks.

## Output

- Deliver the concrete adaptation, ranked clips, critique, or mockup first with zero filler preamble.
- For visual portrait HTML frame mockups rendered on a desktop viewport (such as 1280×800), place vertical phone frames cleanly side by side at legible scale with clearly marked safe-zone overlays, high-contrast labels, and zero overlap. Keep annotation callouts strictly in outer gutters with short, non-crossing leader lines that never cover interior badges or UI counters; when showing a "before" failure state, render the depicted crop, text collision, or icon occlusion literally inside the obscured zone rather than placing it safely clear.
- For transcript extractions, list ranked candidates with exact timecodes, why each stands alone (plus why weaker sections were cut), entry-context fixes, non-redundant visual hooks, and widescreen-to-vertical reframing notes.
- Strictly honor any stated word count or sentence limit with zero headings or unrequested checklists.

## Quick checks

- Does frame 1 open on immediate visual action or proof with zero logo splash, dead pause, or greeting warm-up?
- Do the opening visual, spoken line, and 3-6 word on-screen hook do complementary jobs rather than duplicating each other, and does the clip make sense with sound off?
- Does the short focus on one concrete idea fitting a realistic 15-60 second word budget, with extra points split into separate shorts?
- Were all faces, hands, zoomed UI proofs, and hook labels placed inside cross-platform vertical safe margins away from top, bottom, and right-edge platform chrome?
- Did every transcript clip keep exact facts and caveats intact without orphaned opening pronouns or fabricated lines?
- Does the clip end cleanly on the payoff without a slow sign-off or outro bumper, and were calm or already-solid plans left free of forced hype?

## References

- [long-to-short-clipping.md](references/long-to-short-clipping.md): load when mining standalone clips from long-form transcripts, repairing mid-thought openings, enforcing honest non-distorting edits, or choosing a widescreen-to-vertical reframing layout for interviews and software demos.
- [hooks-framing-and-endings.md](references/hooks-framing-and-endings.md): load when designing or diagnosing 0-3 second vertical openings, running the sound-off comprehension test, mapping cross-platform vertical safe-zone budgets, planning clean endings vs loops, or applying restraint to calm and sincere clips.
