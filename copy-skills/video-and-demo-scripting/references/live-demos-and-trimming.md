# Live demos, cutting to time, and audio-only spots

Load when preparing a live webinar or stage product demo, cutting an over-budget script without breaking the story, or writing an audio-only read.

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

## Audio-only scripts (podcast reads, voiceovers)

When there is no screen or camera—such as a 30-second podcast host read or radio spot—omit the Visual / On-Screen column entirely. Focus on:

- **One concrete listener problem + one product truth** in the first sentence.
- **Spoken cadence:** Contractions, crisp numbers, zero parentheticals, and easy-to-say brand/URL phrasing (mark unconfirmed promo codes or vanity URLs with `[promo code]` / `[vanity URL]`).
- **Strict time check:** Roughly 65 to 75 spoken words for a 30-second spot, leaving room for natural breath and sign-off.
