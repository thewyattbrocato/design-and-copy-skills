# Live demos, cutting to time, and audio-only spots

Load when preparing a live webinar or stage product demo, cutting an over-budget script without breaking the story, or writing an audio-only read.

## Inverted-pyramid live-demo flow

Avoid the chronological "setup tour" (login, menus, empty config, a long stretch of background, and the payoff rushed near the end). Structure interactive demos so the most important point lands first:

1. **Confirm two things upfront:** Verify (a) the audience's top objectives for the session, and (b) hard time constraints—specifically whether any decision-maker must leave early.
2. **Show a brief visible roadmap:** One concise slide or 3-item outline listing the sections in order so listeners know when their topic arrives.
3. **Payoff screen first (then summarize):** Open directly on the finished output (report, resolved queue, completed deploy) that matches their main goal. Explain what they are seeing in a few sentences and summarize.
4. **Fewest-clicks walkthrough (then summarize):** Show the shortest path that produces that outcome—skip optional menus, alternate routes, and admin setup unless asked. Summarize once finished.
5. **Deeper pass only on audience pull:** Go deeper only into capabilities the audience asks to explore, then run Q&A, and close with a final summary tied back to the roadmap and agreed objectives.
6. **Optional stay-or-leave gate:** Before a long technical deep dive or extended Q&A, summarize the core outcome and invite executives who already have what they need to drop off.

**Why to skip unrequested features:** an extra screen can only cost you. It spends time the main point needs, gives the software one more chance to break, and makes a simple product look like a lot to learn and pay for.

## Handling live questions and requests

- **Quick-answer vs. parking lot:** Answer crisp factual questions immediately in one or two sentences (or a plain yes/no plus a brief reason). When a question is deep, off-topic, scheduled for later, or confrontational, acknowledge it, write it on a **visible parking-lot list**, and ask permission to defer (`"Great question—I'll capture that on our list and come back to it in Q&A so we stay on track. Is that okay?"`). Always return and close every parked item before ending.
- **"Show me" requests:** Run a mini inverted pyramid—show the outcome screen first, then the shortest path, then check if that answered it.
- **"Can't show it" (or unbuilt) requests:** Never bluff or improvise a broken screen. State plainly what the product does and cannot show right now using an honest if-then check (`"If we confirm it handles X in our follow-up, would that cover what you need?"`).
- **"Run my exact example" requests:** Set zero-based expectations before trying an untested input live (`"I haven't staged this exact file yet, so if it hits an unexpected setup constraint we'll park it and send the result after—fair?"`).

## Live-demo resilience design

Live demos fail on network latency, expired tokens, cold caches, and dirty state. Build the safety net into the runbook before writing transitions:

1. **Triage live vs. pre-staged vs. recorded:** Keep local UI interactions or deterministic mock payloads live when safe; pre-stage seeded records before the session; use a pre-recorded backup clip for slow external webhooks, third-party OAuth round-trips, or heavy cloud builds.
2. **Independent checkpoints:** Structure a 5- to 8-minute demo into 3 or 4 self-contained stages so if stage 2 breaks, you can jump straight to stage 3's pre-seeded tab or branch without cascading failure.
3. **One-command reset:** Keep a single reset script, clean browser profile, or fallback workspace tab ready so you never manually delete test records in front of an audience.
4. **Offline fallback and recovery lines:** Queue a muted/captioned fallback video or static screenshot tab for every external-network step. Pair each risky step with one calm, non-apologetic bridge line (for example: `"Staging network is lagging here—let's switch to the pre-staged result from two minutes ago so you can see the full payload."`). Never improvise fake metrics or claim a broken step worked.

## Cutting an over-long draft cleanly

When a draft runs past the target clock—or a requester asks for six features plus founder history inside 60 seconds—cut in strict order rather than speeding up the narrator:

1. **Cut throat-clearing and intros:** Remove greetings, subscribe pleas, company founding stories, and agenda recaps.
2. **Cut secondary features and edge paths:** Keep one core user problem and the 2 or 3 steps that prove the payoff; move remaining features into a labeled **Cut / Follow-up Clip List** so the requester sees nothing was dropped silently.
3. **Replace spoken lists with visual glimpses:** Show three supported integrations on screen in a 2-second pan while saying `"Connects with your existing stack"` instead of naming seven tools aloud.
4. **Tighten ear syntax:** Split long sentences, replace formal transitions (`"Furthermore, it is worth noting that..."`) with direct verbs, and verify the new word count against the WPM budget.
5. **Mend the joins:** read what is left aloud from the top. Each line should follow from the one before (problem, so this step, so this result). Fold a stranded definition into the sentence that uses it, and restore a short connecting phrase wherever the cut left a list of fragments.

## Audio-only scripts (podcast reads, voiceovers)

When there is no screen or camera—such as a 30-second podcast host read or radio spot—omit the Visual / On-Screen column entirely. Focus on:

- **One concrete listener problem + one product truth** in the first sentence.
- **Spoken cadence:** Contractions, crisp numbers, zero parentheticals, and easy-to-say brand/URL phrasing (mark unconfirmed promo codes or vanity URLs with `[promo code]` / `[vanity URL]`).
- **Strict time check:** Roughly 65 to 75 spoken words for a 30-second spot, leaving room for natural breath and sign-off.
