# Diagnosing rough cuts

Load this when auditing a sluggish, over-cut, or choppy timeline log, cutting a long update down to a strict time slot, pacing a screen recording, or running a quick sanity check before export.

## Measure before prescribing

1. **Compute average shot length (ASL):** `total duration in seconds / number of shots` on multi-shot timelines; skip it for a single uninterrupted shot, transcript, or segment-level breakdown (and do not add a note about missing shot counts).
2. **Inspect the spread:** note the shortest and longest holds. Are dense graphics trapped in 1 to 2 second slots? Is every shot stamped to the same length?
3. **Check the failure mode:** match what the timeline shows to the actual cause below before suggesting changes.

| What you see | Likely cause | Fix first |
| --- | --- | --- |
| ASL < ~2 s on technical, dense, or calm footage; viewers feel fatigued | Over-cutting fatigue / cognitive overload | Subtract cuts; hold dense visuals and charts much longer (~6 to 15+ s); remove bounce-zooms and decorative SFX; restore breaths |
| Long total runtime; repetitive or off-topic middle | Structural bloat | Cut whole blocks (warm-ups, tangents, duplicate examples) before touching pauses |
| Good structure, but feels slow between beats | Micro-pacing drag | Enter late, leave early; tighten overly long dead air; add J/L split edits |
| Screen tutorial drags on spinners, yet viewers miss what happened | Unfiltered mechanical waits paired with rushed proof | Cut dead waits; hold or freeze-frame dense tables and brief toasts so they are readable |
| Every shot is ~3 to 4 s regardless of content | Metronome monotony | Vary hold lengths by cognitive load and energy (compress in escalation, expand on proof and payoff) |
| Abrupt silence "black hole" where a filler word was deleted | Missing room tone at splice | Lay continuous room tone or ambient bed underneath plus a short crossfade; cover visual jump with a cutaway |
| Action appears to happen twice across a cut | Double-action overlap | Trim the repeated fraction of a second from the outgoing or incoming shot so the motion cuts cleanly through |
| Same-angle clip jumps slightly (5 to 15% scale) | Undersized punch-in | Replace with a cutaway, keep the pause, or move to a deliberate ~20 to 30%+ punch-in only if source resolution allows |

## Cutting a long update to a strict slot

When an edit runs well over its target (for example, 30 to 50 percent too long):

1. **Undo mechanical pause crushing.** If someone ran a 0 ms ripple-delete auto-silence pass, restore the master (or add generous pre/post-roll padding) first: dB-threshold deletion clips quiet trailing consonants, breaths, and syllable tails without removing tangents or repetition.
2. **Protect must-keep beats.** Lock the core update, mandatory safety or compliance warnings, essential numbers, and the closing decision or ask.
3. **Drop whole blocks next.** Cut warm-up chatter and setup checks, off-topic side stories, and redundant second examples that make the same point. Park secondary examples in written follow-up notes if stakeholders still need them.
4. **Verify the arithmetic.** Sum the kept blocks in seconds and confirm the total is at or under the cap, ideally with a small buffer (5 to 15 s on a multi-minute piece) for a brief clean greeting and natural pauses.
5. **Trim inside surviving blocks only if still over.** Never shave every segment evenly when one whole segment can leave cleanly.

## Pacing screen recordings and walkthroughs

Separate every segment into **dead mechanical time** vs **comprehension-critical proof**:

- **Cut or sharply compress:** browser or app launches, loading spinners, accidental detours into wrong menus, slow scrolling past unrelated files, sluggish typing or typos, repeated instructions, and awkward tails while stopping the recorder.
- **Keep or extend (hold / freeze-frame):** multi-column tables, filter criteria, settings states, and brief confirmation toasts that flash for under a second or two. Give viewers enough time to scan the result and confirm what changed.
- **Bridge cleanly:** use a straight cut with a brief voiceover bridge (or a gentle speed ramp only if the motion stays legible) instead of whooshes or decorative zoom-bounces.
- **Flag stray clutter:** if the cut reveals unrelated personal folders, notifications, or private tabs, note it briefly as a privacy/clutter trim or blur check.

## Quick checks and single-take restraint

- **When a cut is already working:** lead with a clear verdict that it is ready (or nearly ready) to export. Name the specific choices doing the work (for example, mid-action opening, varied holds matched to load, clean J/L cuts, preserved breath, continuous ambience). Report any genuine concrete snag (such as a double-action overlap) with one surgical fix and any needed micro-crossfade, then **stop** — do not invent extra optional tweaks, trims, or J/L cuts for shots that already work. Zero optional tweaks is the right default when a cut is ready.
- **When asked to keep a review light:** give one verdict line and at most three changes ranked by impact. Do not reorganize a timeline that is already clear.
- **When footage is a sincere single take** (apology, personal statement, sensitive news): resist adding jump cuts, timer-based punch-ins, decorative B-roll, transition SFX, or background music. Holding the unbroken frame and natural pauses signals honesty; suggest only clean head/tail trims, gentle audio leveling, and at most a quiet static end card for practical details, and leave out unrelated cutting rules such as punch-in resolution math.
