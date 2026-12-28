# Delivery, loudness, and QA

Load this reference when a task involves web, social, or broadcast loudness, vocal finishing dynamics, muddy phone-speaker playback, mono fold-down collapse, muted-first social reels, or pre-export technical verification. Do **not** paste these specs into creative spotting or music-posture answers where delivery was not asked.

## Loudness, dynamics, and codec headroom

Modern platforms measure integrated loudness via ITU-R BS.1770 (LUFS / LKFS) and cap inter-sample peaks (dBTP) to prevent distortion during AAC/Opus re-encoding. Treat these as **starting points**; a written client or broadcaster spec always wins:

| Delivery target | Integrated loudness | Max true peak | Key platform behavior |
| --- | --- | --- | --- |
| **Web video & social feeds** (YouTube, Reels/Shorts, web players) | Roughly `-14` to `-15` LUFS (up to `-16` LUFS for calm minimalist pieces) | `-1.0` to `-1.5` dBTP (`-2.0` dBTP if dense/bright) | Most video feeds turn down hot masters (`-10 LUFS`) but do **not** turn up quiet files; mixing hot crushes dynamics so the normalized result sounds flatter and thinner than a dynamic `-14` LUFS master |
| **Spoken-word / podcast streams** | Roughly `-16` LUFS stereo / `-19` LUFS mono | `-1.0` dBTP | Natural conversational dynamics over long listening |
| **EU broadcast (EBU R128)** | `-23.0` LUFS (±0.5 LU) | `-1.0` dBTP | Strict compliance; manage loudness range (LRA) |
| **US broadcast (ATSC A/85)** | `-24.0` LKFS (±2 LU, dialogue-gated) | `-2.0` dBTP | Dialogue sets the anchor; strict peak compliance |

**Important measurement nuance:** Integrated LUFS is measured across the **entire program** (with BS.1770 silence gating). Long quiet intros or silent end holds pull the full-file integrated number lower than the spoken middle section — check both the dialogue-only loudness and full-program integrated reading so a calm opening does not trigger an unexpected volume jump when speech starts.

## Vocal finishing for noisy rooms and small speakers

When narration vanishes on a phone speaker in a noisy room, simply raising the voice fader fails. Fix consistency and clarity before level:

- **Phrase-ending level riding:** Spoken sentences naturally trail off at the end of clauses. Gently bring up quiet word endings and stabilize uneven syllables before applying light, transparent two-stage dynamic control so every word stays legible above ambient kitchen/commute noise without sounding squashed.
- **Dynamic low-mid & presence clearance:** Carve competing beds (cellos, warm pads, steady appliance hum) dynamically around `180–400 Hz` (vocal mud/warmth zone) and `1–4 kHz` (consonant intelligibility) keyed to the voice, while keeping low-frequency rumble below ~70–85 Hz gently trimmed on speech.
- **Codec-aware sibilance control:** Lossy social audio codecs (AAC/Opus) exaggerate harsh "s" and "t" bursts around `5–8 kHz`. Tame sharp sibilance smoothly rather than boosting upper treble to chase brightness.
- **Natural noise cleanup:** Keep broadband hum/fan reduction restrained and subtle so you remove distracting tonal drone without stripping natural room air or introducing metallic warble.

## Mono-safe stereo repair and small-speaker translation

Phone and laptop speakers frequently sum stereo to mono and drop fundamental bass below roughly `150–200 Hz`:

- **Fix mono phase cancellation at the source:** Wide stereo shakers, room beds, or pads that vanish or turn hollow in mono usually suffer from opposite-polarity channels, stereo-widener phase tricks, or short `5–30 ms` Haas micro-delays that comb-filter when summed. Remove artificial wideners and micro-delays; rebuild mono-safe width by panning two genuinely distinct performances/takes modestly left and right, panning a dry mono source gently off-center, or using band-limited, decorrelated natural room ambience tucked low. Keep speech, bass weight, and primary sync hits firmly centered.
- **Translate low weight onto tiny speakers:** Pair deep sub-weight (`<100 Hz`) with warm upper-bass/low-mid harmonics (`150–400 Hz`) plus a crisp mid-high transient so impacts and warm instruments still register on a phone without booming on monitors.
- **Avoid upper-mid speaker glare (`2.5–5 kHz`):** Small speakers ring harshly in the upper midrange; round off piercing clicks and bright metallic transients.

## Muted-first social delivery

- **Zero audio-only facts:** On feeds where 70–80%+ of viewers start muted, visuals and concise on-screen text must communicate the complete product story silently. Sound-on layers reward unmuted viewers with tactile weight, spatial depth, and rhythmic polish.
- **Respect the first second:** Never slam a full-scale transient or loud boom at `00:00.0` that startles sound-on scrollers; open with a controlled, inviting tactile entry that builds naturally.
- **Autoplay audio safety:** Any embedded web player that auto-plays sound past roughly 3 seconds needs a clear pause, stop, or mute control.

## Pre-export QA and real-world verification

Run these concrete checks before signing off a final deliverable:

1. **Two-pass masking check:** Watch once muted (verify visual story and silent clarity), then listen once picture-off (catch edit clicks, room-tone jumps, buried syllables, abrupt bed dips, or dead-zero gaps).
2. **Mono & low-volume small-speaker check:** Sum to mono and play back on an actual phone speaker at modest volume in a lightly noisy room — verify voice intelligibility, shaker/ambience stability, and absence of harsh resonance.
3. **Level-matched A/B & unlisted platform check:** Compare revisions at matched perceived loudness (so louder never fools the ear into sounding better), and upload an unlisted/private draft to the target social platform to hear real platform normalization and lossy transcoding before publishing.
4. **Heads, tails, and edit seams:** Verify clean frame-0 start, smooth short equal-power crossfades across any dialogue or room-tone splices, safe true-peak headroom (`-1.0` to `-1.5` dBTP), and natural reverb/chord decay finishing cleanly before the final frame (avoiding abrupt loop clicks).
