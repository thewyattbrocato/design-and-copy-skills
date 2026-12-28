### Verdict

**Add none of the four layers.** Ship the approved 14.0-second export as finished.

---

### Critique Against the Finished Mix

The core problem in the note is the benchmark, not the mix. A distributor’s sizzle reel has to win attention inside a noisy trade room or pitch deck with hype and velocity. A site-opening vignette for an independent art-book publisher does the opposite job: it signals permanence, physical craft, and editorial confidence. Reaching for the standard trailer toolkit—riser → sub-drop → whoosh → sparkle chord—is the fastest way to make Grafton Press sound like a generic template instead of a press with its own point of view.

The mix also isn’t lacking loudness or weight. At **-14.2 LUFS integrated** and **-1.2 dBTP true peak**, it already sits at standard web-streaming loudness with safe headroom for lossy web encoding, and its **mono fold-down is clean**. Piling dense, full-range layers into a loudness-limited 14-second spot doesn’t make it feel bigger—it reduces dynamic contrast and pushes the monogram’s impact *down* relative to everything surrounding it.

| Requested layer | Why it works against the finished vignette |
| --- | --- |
| **Swelling riser (`00.0–04.0`)** | Contradicts the physics on screen. A single cream sheet drifting flat onto dark slate is gravitational settling, not anticipation for an explosion. A 4.0-second upward swell injects synthetic suspense, turns a quiet landing into a countdown, and masks the soft tactile paper-air brush that sells the weight of archival stock. |
| **Big cinema sub-drop (`04.0`)** | Breaks both material truth and playback reality. A blind-debossed serif monogram pressed into paper belongs to a low-mid mechanical press thump and faint wood-table decay—not a blockbuster boom. A synthetic sub-drop muddies the existing decay, eats peak headroom against the `-1.2 dBTP` ceiling, puts mono integrity at risk if widened, and largely vanishes or distorts on the laptop and phone speakers where most launch visitors will hear it. |
| **Airy whoosh (`09.5`)** | Fights the picture’s deliberate cue. The small colophon date stamps in *silently* inside open negative space. A whoosh is a motion-graphics reflex meant for fast movement across a frame; slapping rushing air onto a tiny stationary date steals attention away from the monogram press, interrupts the settling cadence, and undermines the stillness of ink on paper. |
| **Sparkly chime chord ring-out (`09.5–14.0`)** | Breaks genre and erases the best part of the ending. The final 4.5 seconds hold steady in open negative space while the room air fades gently over `12.8–14.0`—that silence is the sonic equivalent of generous page margins in an art book. A sparkly chime chord borrows from app-onboarding alerts and stock logo stings: it tells the viewer how to feel instead of trusting the mark, and adds brittle fatigue if visitors encounter the vignette repeatedly. |

One watch-out on the current export itself (without changing the sound design): because `-14.2 LUFS` is a full web target on a piece with long quiet passages, **verify how loud the room floor and paper brush actually feel at normal listening volume**. Restraint only works if the quiet sections still feel genuinely quiet in context—not pushed forward simply to chase a number.

---

### How to Respond to Your Head of Partnerships

**Posture:** Validate the commercial instinct, reframe the comparison, hold the creative line without sounding precious, and protect Friday’s launch window.

- **Agree with the goal, not the recipe:** Wanting Grafton Press to stand confidently beside larger distributors is completely valid.
- **Avoid hiding behind loudness numbers:** Lead with brand job, physical story, and real-world listener experience (phone/laptop playback and visual restraint). Technical specs belong in internal QA, not as a brush-off.
- **Remove the side-by-side distortion:** A calm mark always feels small immediately after a loud reel; it needs to be judged on the actual launch page.
- **Separate Friday’s launch from future sales needs:** Don’t patch a finished homepage vignette under launch-week pressure. If Partnerships actually needs a higher-energy piece for distributor pitches later, make that a separate post-launch brief rather than compromising the house mark.

#### Draft Reply

> Totally get where you’re coming from—especially seeing this right after the distributors’ reels, we want Grafton Press to carry real presence alongside them.
>
> That said, I’d strongly recommend shipping the approved cut as is on Friday rather than adding those four cues. Distributor sizzle reels are built to fight for attention in a crowded pitch room, so they lean heavily on risers, sub-drops, whooshes, and chime tails. On our own site, that same toolkit works against what makes an independent art-book publisher feel expensive: the cream sheet settling, the tactile press deboss, the silent colophon stamp, and the open quiet at the end are what make the mark feel physical and distinct rather than like a generic motion template. Practically, a big sub-drop also tends to disappear or turn muddy on laptop and phone speakers, while flattening the punch of the monogram press.
>
> Before making any call, let’s watch the approved cut on the staging site page on everyday speakers—stripped of the back-to-back comparison with a sizzle reel, the pacing and weight hold up very differently. And if Partnerships needs a higher-energy asset specifically for distributor meetings or trade pitches down the line, let’s scope that as a separate post-launch piece so we keep both assets fit for purpose and keep Friday’s launch clean.

---

### Pre-Export / Pre-Ship Verification Check

Run this once on the **final web-delivery file** (not just the master or project preview) before locking Friday’s build:

- [ ] **Runtime & sync lock:** Exact `14.0s` duration; paper-air brush hits sheet contact inside `00.0–04.0`; the single press thump lands squarely on the monogram deboss at `04.0`; nothing sounds on the silent colophon stamp at `09.5`.
- [ ] **Boundaries & final fade:** Clean start at `00.0` (no pop, click, or cut-off attack); room air fades smoothly over the final `1.2s` (`12.8–14.0`) to clean silence with no abrupt cutoff or extra padded tail past `14.0`.
- [ ] **Post-encode loudness & peak check:** The final encoded web file still measures close to `-14.2 LUFS` integrated and stays safely at or below `-1.2 dBTP` true peak with no new overshoots introduced by delivery compression.
- [ ] **Normal-volume realism check:** Played at everyday comfortable volume (not cranked in a quiet room), the room floor reads genuinely soft and natural—never heavy or hissy—while the paper brush and wood-table decay remain clear.
- [ ] **Real-device & mono check:** Spot-check on phone speaker, laptop speaker, earbuds, and closed headphones; confirm the encoded delivery file still folds cleanly to mono with zero hollowing or sudden loss on the press thump.
- [ ] **In-page launch behavior:** Preview embedded on the actual staging page from a cold load—confirm expected mute/unmute behavior, clean first frame with no stutter, and no awkward jump or clip if the player ever replays or loops.
- [ ] **Version lock:** Confirm the exact approved, verified filename—not an alternate review export—is the one uploaded and signed off for Friday’s launch slot.
