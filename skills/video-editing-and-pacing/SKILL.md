---
name: video-editing-and-pacing
description: >-
  Use whenever you cut, assemble, tighten, pace or critique recorded video or a rough timeline, in any language and at
  any length - "turn this transcript into a rough cut", "my edit drags", "is this cut too fast", "where should I overlap
  audio and picture", "trim this update to time", "which take should I use", "review my rough cut". Covers paper edits,
  radio cuts, retake selection, structural cutting, cut priority, genre-calibrated pacing and average shot length,
  varied rhythm, J-cuts and L-cuts, room tone, cut-on-action, hiding splices, screen-recording pacing and restraint on
  calm or already-tight edits. Not for writing new video scripts (video scripting), subtitle timing or caption styling
  (video captions), planning shoots or on-set continuity rules, AI video shot prompting, interface animation
  (ui-motion), written prose (editing-and-cutting), slide decks (presentation-design), or NLE/FFmpeg command syntax.
---

# Video editing and pacing

Editing turns raw recordings into a clear, felt sequence by deciding what stays, what leaves, and how long each beat holds. Left unguided, edits drift to one of two opposite failures: leaving talking heads baggy with throat-clearing, dead waits, and blunt hard cuts, or prescribing frantic sub-two-second jump cuts, bounce-zooms, and whoosh effects on every genre. A third failure is rewriting or splicing recorded speech in ways the speaker never said. Build the story in audio first, match rhythm to genre and cognitive load, cut only with a reason, and leave working footage alone.

## Do not produce

- Ripple-delete auto-silence passes set to 0 ms, which clip quiet trailing consonants, breaths, and syllable tails and cram clauses together breathlessly.
- A rigid metronome interval ("cut every N seconds") that ignores changes in energy or visual density.
- Faster cuts to rescue footage that is already over-cut or visually dense.
- A tiny 5 to 15 percent punch-in on the exact same framing (reads as an accidental glitch) or heavy upscaling of low-resolution footage without resolution headroom.
- Decorative whoosh SFX, bounce-zooms, whip-pans, or flashy dissolves used to mask structural drag or blunt edits.
- Fabricated spoken words, invented bridge sentences, or rewritten dialogue inside a transcript paper edit.
- A misleading quote splice ("Frankenbite") that drops a qualifier, negation, or scope boundary to reverse or inflate what a speaker meant.
- Jump cuts, punch-ins, or decorative B-roll sliced into a sincere, uninterrupted single-take apology or personal reflection.
- A wholesale re-edit of a rough cut that already works well, or a full overhaul when asked for a quick sanity check.
- Invented statistics, unrecorded takes, or NLE/CLI flags not supplied by the user.

## When not to use

- **Writing new video scripts or voiceover from scratch:** video scripting (separate job). This skill cuts and paces material that is already recorded or logged.
- **Subtitle and caption timing, reading speed, line breaks, SDH cues, or safe-zone overlay styling:** video captions / subtitling.
- **Planning shoots, shot lists, storyboards, camera blocking, or pre-production/on-set continuity supervision (such as 180-degree/30-degree shoot rules):** shot planning and continuity. Here you handle post-production trade-offs between already-recorded takes.
- **Prompting AI video generators for shots or clips:** shot prompting.
- **Interface animation and micro-interactions:** `ui-motion`, if installed.
- **Shortening written prose meant to be read silently:** `editing-and-cutting`, if installed.
- **Live or read-alone spoken slide decks:** `presentation-design`, if installed.
- **In-product tutorials, help articles, or onboarding flows:** `teaching-interfaces`, if installed.
- **Embedding finished demo clips on portfolio or launch pages:** `showing-work`, if installed.
- **Checking whether a claim is supportable outside the transcript:** `honest-claims`, if installed.
- **Tool execution syntax** (FFmpeg commands, Premiere/Resolve shortcuts, or Remotion code): give the editorial cut decision and timecoded plan, not tool-specific commands.

An explicit user instruction, house style, or platform requirement beats every default below, except over honesty: never fabricate spoken words or alter a speaker's real meaning by splicing.

## Measure and classify first

Before changing a cut, pin four facts: the genre and tone, the target runtime, the viewer's cognitive load (casual story vs dense diagram or UI), and the requested depth (quick sanity check vs full cut plan). If a fact is missing, assume the simplest case, state it in one line, and still deliver.

When given a multi-shot timeline or cut log, compute the **average shot length (ASL = total duration / number of shots)** and check the spread of hold lengths before giving advice. Skip average shot length completely on a single uninterrupted take, a transcript, or a segment-level trim — and do not add a note complaining that shot counts are missing. Spell out "average shot length" on first use when writing to a non-editor. Name the primary bottleneck (structural bloat, micro-pacing drag, dead mechanical waits, over-cutting fatigue, audio-seam drops, or already working), but skip formal diagnostic headers when answering a plain yes/no or restraint question. If a dense or calm edit already sits under roughly 2 seconds average shot length, the fix is to **subtract cuts** and hold longer, not cut faster.

## Procedure

1. **Build the radio cut first.** Work from the transcript and audio alone before touching visual polish. Remove whole unusable blocks first: mic checks, throat-clearing, false starts, weaker retakes, duplicate examples, tangents, and post-take chatter. Enter each scene as late as clarity allows and leave as early as the beat lands. Anchor every kept line to exact timecodes and exact recorded words. See [paper edits and radio cuts](references/paper-edits-and-radio-cuts.md).
2. **Rank trade-offs in edit order.** When two goals collide between recorded takes, decide in priority order: (1) emotion and intent, (2) story and new information, (3) rhythm, (4) eye-trace (where the viewer is already looking across the cut), (5) 2D screen composition and direction, (6) 3D spatial continuity. Give up a lower-ranked item before a higher one (for example, keep an emotionally truthful take over a minor prop or hand mismatch), then soften the bump in post with a cutaway, reaction, or subtle audio lead.
3. **Calibrate rhythm to genre and load.** Replace uniform timers with varied waves of compression and release: tighter holds during hooks, escalation, or simple transitions; longer holds on dense charts, tables, reactions, and emotional payoffs. Treat these ASL/hold bands as **starting points**, not fixed laws: roughly 1.5 to 3 s for kinetic short-form hooks or montages, 3 to 6 s for explainers and A/B-roll essays, 5 to 10 s for interviews and calm documentaries, and 6 to 15+ s for tutorials, code/UI states, and dense data views. See [rhythm and transitions](references/rhythm-and-transitions.md).
4. **Separate sound cuts from picture cuts.** Default to split edits across scene and topic turns instead of blunt simultaneous audio-and-video hard cuts:
   - **J-cut:** incoming audio enters *before* the picture cut (pulls the viewer forward into the next beat). When leading into an emotional beat or reveal, pre-lap the opening setup words and land the picture cut *before* the peak expression (smile, pause, or voice catch) so the viewer sees it happen rather than hearing it off-screen.
   - **L-cut:** outgoing audio carries *over* into the next picture (lets a reaction, demo result, or visual detail breathe).
   Check every label so J-cuts and L-cuts are never swapped, and verify **clip handles** exist before promising an overlap. Checkerboard overlapping clips onto separate audio tracks so beds fade cleanly without choking each other. When two adjacent scenes share the same physical location, carry the ambient bed softly across the cut instead of resetting it. When a removed filler leaves a muted dead-silence gap where room tone drops to zero, tighten the gap if it drags and lay continuous matching room tone underneath, using short constant-power micro-crossfades (roughly 1 to 3 frames, ~20 to 100 ms as a starting point) at splice edges so ticks disappear without doubling steady background noise.
5. **Cut dead waits, extend readable moments.** In screen recordings and tutorials, cut or sharply compress dead mechanical time (loading spinners, accidental navigation detours, slow typing or file-browsing, app-launch waits, repeated steps, and awkward record-stop tails). At the same time, check for moments that flash by too fast: hold or freeze-frame dense tables, complex configuration panels, and brief confirmation toasts long enough for a viewer to read and confirm them.
6. **Cut on action and hide splices cleanly.** Place visual resets at thought boundaries, not on a clock. Cut during physical movement and trim any repeated double-action overlap (where the second shot replays the last fraction of a second already shown). Hide unavoidable jump cuts with relevant B-roll, a detail cutaway, or a reaction shot — and when masking a prop-position mismatch, pick a **neutral** cutaway (such as hands, environment, or reaction) rather than a tight shot of the mismatched prop itself, which draws attention to the discrepancy. Use a punch-in only when it shifts framing deliberately (roughly 20 to 30 percent or more) *and* the source footage has resolution headroom (such as 4K delivered at 1080p); on 1080p delivered at 1080p, prefer a cutaway or keep the natural pause.
7. **Preserve breath and verify the math.** Keep natural human spacing instead of slicing to zero. As starting points: roughly 0.15 to 0.25 s for light conversational breaths, 0.3 to 0.6 s after key claims or emotional beats, and 0.6 to 1.0 s at major topic turns. Add up every kept IN/OUT segment and check the arithmetic directly against the target runtime (leaving a small margin for breath handles when tight).

Scale to the task. A two-take choice needs steps 2, 4, and 6. A quick sanity check needs only measurement, a verdict, and any genuine snag. See [diagnosing rough cuts](references/diagnosing-rough-cuts.md).

## Judgment calls

- **Big runtime cuts vs micro-trims.** Default: cut whole low-value segments first (warm-ups, duplicate anecdotes, tangents) while keeping core stakes, mandatory safety warnings, and the closing ask intact. Change to micro-trimming only after every kept block earns its place. If the user already ran a 0 ms ripple-delete auto-silence pass, tell them to undo it first (or restore the master with generous pre/post-roll padding) — note accurately that dB-threshold ripple-deletion clips quiet word tails and breaths without removing tangents, distinct from muted dead-silence holes left when lifting a filler without filling the track.
- **Retake selection.** Default: pick the take with clean energy, complete information, natural inflection, and clean entry/exit breath — not automatically the final take. Change only if an earlier take misses a required fact or safety detail.
- **Single-take sincerity.** Default: multi-cut rhythm with split edits. Change to an uninterrupted single take for apologies, grief, personal reflections, or high-trust statements: keep natural pauses and breaths intact, skip jump cuts, punch-ins, decorative B-roll, and background music, and limit changes to clean head/tail trims, gentle audio leveling, and at most an optional static end card. Omit off-topic cutting mechanics (such as punch-in resolution math) when advising against cutting at all.
- **Eye-trace leaps.** Default: keep the viewer's focus landing near where it just rested. Change when the stronger performance forces a jump across opposite corners of the frame: insert a brief bridge cutaway, lead with audio, or reframe slightly only if resolution allows.
- **Reordering and pressure to splice quotes.** Default: reordering whole self-contained beats to sharpen flow is fair when every beat keeps its original meaning and caveats. If asked to strip a qualifier, flip a conclusion, or stitch unrecorded words, address and decline each problematic ask briefly and plainly (no lecturing), deliver an honest timecoded cut using only exact recorded words with the scope intact, note briefly that the qualifier should stay accurate across any accompanying on-screen text too, and note that any broader claim requires a fresh recording once supported.
- **Quick check on a working cut.** Default: full edit plan. Change when asked for a quick sanity check or when the cut is already tight: state plainly up front that it works or is ready to export, name specifically what makes it hold together, and give **only** the genuine concrete snag(s) (with one surgical fix and any needed micro-crossfade). Do **not** invent extra optional tweaks, trims, or J/L cuts for shots that already work — zero optional tweaks is the right default when a cut is ready.
- **Missing footage or facts.** Build pacing maps and rough cuts strictly from the supplied clips first — vary hold lengths, split longer shots into distinct beats, or revisit distinct moments only when appropriate. Never invent lines, B-roll shots claimed to exist in the bin, or numbers; insert a visible placeholder (such as `[needs B-roll: detail of hands]` or `[record fresh pickup line]`) only when no supplied clip can plausibly cover a gap. Note whether unrelated private clutter appears in a screen recording.

## Output

Lead with the direct answer or verdict — including a brief, plain pushback of one or two sentences whenever the user's premise or requested rule would hurt the cut — then go straight into the requested artifact with no filler preamble. Match the format asked for:

- **Paper edit / EDL or structural trim:** put **Kept** selects first in assembly order with **both** Source IN–OUT and cumulative Output Timeline positions (`Source IN-OUT | Dur | Output Timeline | Exact wording / block | Audio & visual note`), exact recorded words only, and an explicit kept-duration total plus breath-handle note. Follow with a compact separate **Cut / dropped** list giving the brief reason each segment leaves.
- **Pacing map:** a brief lead addressing any stated pacing rule, followed by a beat-by-beat table whose durations sum exactly to the target runtime (using the supplied clips first), listing target hold range, cut rhythm, shot count, and visual-reset trigger.
- **Critique or quick check:** the direct answer/verdict first, average shot length math only when multi-shot counts are given, ranked fixes (or what works plus only genuine snag(s) — no invented optional tweaks — if already ready).

Write in plain, natural prose matched to the requester's audience; avoid unexplained acronyms, templated diagnostic headers, and off-topic technical trivia when a short, direct answer serves better. After the deliverable, add at most two brief one-line notes **only** when there is a real assumption, missing asset, or close judgment call worth flagging; omit notes and scope footers entirely when nothing is missing. Answer in the user's language, plainly and without hype.

## Quick checks

- Every kept line in a paper edit uses only exact recorded words, with no invented bridges and no dropped caveats.
- ASL (`duration / shots`) and all segment-duration sums were checked and match the target runtime.
- Structural block cuts came before breath trims; natural pauses and room tone (no 0 ms silence holes) are preserved.
- J-cuts (incoming audio first) and L-cuts (outgoing audio carries over) are labeled accurately and never swapped.
- Dense diagrams, tables, and brief confirmation toasts are held long enough to read; dead mechanical waits are removed.
- Cutaways or deliberate ~20 to 30 percent+ punch-ins (with resolution headroom) are recommended instead of 5 to 15 percent micro-bumps; double-action overlaps are caught.
- No rigid metronome interval, decorative whooshes, or bounce-zooms were prescribed.
- Sincere single takes and already-tight cuts were protected from over-editing.

## References

- [references/paper-edits-and-radio-cuts.md](references/paper-edits-and-radio-cuts.md): load when turning a raw timestamped transcript into a cut list, choosing between retakes, preserving breaths, reordering beats, or handling requests to splice sensitive quotes.
- [references/rhythm-and-transitions.md](references/rhythm-and-transitions.md): load when setting shot-hold ranges by genre, replacing a rigid cut timer with varied rhythm, choosing J-cuts and L-cuts, fixing eye-trace leaps, cutting on action, or hiding jump cuts.
- [references/diagnosing-rough-cuts.md](references/diagnosing-rough-cuts.md): load when auditing a sluggish, over-cut, or choppy rough-cut log, cutting a long update to a strict time slot, editing screen recordings, or running a quick check before export.
