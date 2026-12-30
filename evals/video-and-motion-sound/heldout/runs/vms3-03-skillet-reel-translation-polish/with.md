Your Reel breaks on phones because it chases studio-monitor size with excessive loudness, phase-based stereo tricks, and uncontained low end — fix it by reclaiming headroom, rebuilding mono-safe kitchen depth, and clearing space for the voice instead of pushing levels higher.

**Layer budget for all 20.0 seconds (3 layers max, zero music):** **Voiceover** (lead and meaning), **Synced cooking action** (cast-iron contact, butter crackle, spatula), and **Natural kitchen space** (subtle room air and receding sizzle glue). Keep background music out completely — even a faint "warm pad" competes with casual speech and the natural rhythm of the sear.

---

### 1. Reclaim loudness headroom and stop Reels from crushing punch
*Covers: `-7.8 LUFS` integrated, `+0.6 dBTP` true peak, squashed post-upload playback.*

- **Cause:** At `-7.8 LUFS`, the mix runs roughly 6–7 dB hotter than typical social-feed playback targets. Squeezing average loudness that high flattens sharp cooking peaks (pan contact, crisp sizzle snaps, vocal consonants) against the ceiling. Instagram Reels turns hot masters back down anyway — and does not lift overly quiet tracks — leaving zero loudness advantage, just flat, fatigued audio. Worse, `+0.6 dBTP` sits above the safe digital ceiling, so when Reels re-encodes the file to lossy streaming audio, peaks reconstructed between samples clip, smear transients, and add grainy harshness.
- **Fix:**
  - Pull the full-program integrated target back to roughly **`-14` to `-15 LUFS`** with a **`-1.0` to `-1.5 dBTP`** true-peak ceiling (`-2.0 dBTP` if the sizzle and spatula stay dense and bright).
  - Ease off heavy master-level peak capping so sharp transients breathe again instead of smashing into a flat wall.
  - Because integrated loudness averages the entire 20.0 seconds (ignoring only silence), also check the **spoken-section loudness** separately so a quiet opening does not cause a sudden volume jump when the cook begins talking.
- **Listening outcome:** Slightly lower on raw export meters, yet noticeably punchier, cleaner, and more open than the crushed `-7.8 LUFS` file once Reels normalizes and transcodes it.

### 2. Cut the startled `00:00.0` bass boom and re-anchor weight to picture
*Covers: pre-contact boom startling scrollers, sub-only impact disappearing on phones, muted-first opening.*

- **Cause:** Firing a full-scale synthetic bass boom at `00:00.0` before the skillet hits the burner breaks both trust and physics: sound-on viewers recoil and swipe away, and the early sound detaches the iron pan from visual contact. Deep sub-bass booms also vanish or rattle on tiny phone drivers that drop off below roughly `150–200 Hz`.
- **Fix:**
  - Delete the frame-0 boom completely. Open into a very faint, living slice of natural kitchen room air (roughly `35–45 dB` below peak — never dead digital zero, which reads like a broken stream), giving a tiny `~100–250 ms` breath before the first focal cue.
  - Align the real skillet-on-grate contact attack within **`±1 frame`** (at 24–30 fps) of actual visual contact. If the cook lowers or slides the pan into frame first, let a quiet physical movement sound lead **`4–8 frames` (~150–300 ms)** into the settle frame.
  - Build cast-iron heaviness from **paired weight** rather than sub-only rumble: keep sub energy (`<100 Hz`) restrained, reinforce it with warm upper-bass/low-mid body (`150–400 Hz`), and cap it with a tight, dry metal-on-grate clunk and short damped settle (skip oversized hall reverb).
  - Verify **muted-first clarity**: since most Reels viewers start muted, the skillet contact, foaming butter, sear crust, and concise on-screen text must carry the entire story silently — sound-on adds tactile weight, not survival info.
- **Listening outcome:** Calm, inviting entry that keeps viewers watching; the pan sounds genuinely heavy on both studio monitors and a phone speaker.

### 3. Rebuild mono-safe stereo width for the butter sizzle and kitchen ambience
*Covers: `12 ms` Haas delay comb filtering, phase-inverted reverb collapse.*

- **Cause:** Both widening tricks rely on left and right channels disagreeing in time or polarity. On studio monitors in open air, that feels wide; when a phone speaker sums left and right to mono, the `12 ms` offset creates repeating frequency cancellations (roughly every `83 Hz` across the spectrum), carving hollow pipe-like holes straight through the butter sizzle. Meanwhile, mirror-opposite polarity reverb cancels against itself, leaving the sizzle thin, dry, and strangely detached.
- **Fix:**
  - Strip the **`12 ms` micro-delay** (any `5–30 ms` offset comb-filters in mono) and remove the **phase-inverted reverb** completely.
  - Anchor the **voiceover**, **skillet contact hit**, and **low-end weight** firmly in the center.
  - Rebuild mono-safe width for the butter and kitchen air using dry mono sources nudged gently off-center, genuinely separate performances/takes panned modestly left and right (never delayed copies of the same clip), and/or a subtle, natural, short-kitchen-sized room ambience whose left and right reflections are naturally distinct without polarity inversion.
  - Match **acoustic closeness to camera framing**: tight macro shots of butter hitting cast iron should sound dry, intimate, and granular; wider stove-height shots should soften close high-frequency fizz slightly and let natural kitchen room reflections open up. Carry ambience across cuts with short smooth crossfades rather than chopping and restarting it at every angle change.
- **Listening outcome:** Natural, appetizing kitchen width on headphones and monitors that folds cleanly into a full, solid, un-hollowed sizzle on a mono phone speaker.

### 4. Clear the cook's voiceover by cutting rumble and fan drone first
*Covers: aggressive sub-bass rumble, range-hood fan drone, drowned casual narration.*

- **Cause:** Raising the voice fader alone fails on small speakers in real rooms. Heavy sub-bass rumble forces tiny phone drivers to waste physical excursion on lows they cannot cleanly play, while steady range-hood fan drone piles into the exact low-mid warmth zone (`~180–400 Hz`) and speech-clarity band (`~1–4 kHz`) where casual dialogue lives. Natural drop-offs at the ends of spoken clauses disappear behind both layers.
- **Fix:**
  - **Subtract first:** Remove the aggressive sub-bass rumble and gently trim unnecessary energy below **`~70–85 Hz`** on speech and ambient layers.
  - **Tame the range-hood drone naturally:** Reduce the steady tonal hum just enough to stop masking speech — avoid over-cleaning, which drains real kitchen air and leaves a watery, metallic warble.
  - **Protect dynamic separation:** Set steady kitchen ambience and sizzle roughly **`15–20 dB` below foreground speech** (closer to `20 dB` down for effortless phone intelligibility). Use gentle, **voice-triggered carving** so the sizzle and fan keep fullness during pauses while dipping subtly around **`180–400 Hz`** (low-mid mud) and **`1–4 kHz`** (consonant clarity) *only while the cook is speaking*, paired with smooth **`3–6 dB` bed ducking** that lets the sizzle bloom back in during pauses longer than `~1.5–2 s` without pumping between syllables.
  - **Finish the casual voice cleanly:** Gently bring up quiet trailing word endings and smooth uneven syllables with light, transparent two-stage dynamic leveling so every phrase reads clearly over commute or kitchen noise without sounding squeezed. Smooth sharp `"s"` and `"t"` bursts around **`5–8 kHz`** instead of boosting upper brightness, since lossy Reels encoding exaggerates harsh sibilance.
  - Keep a **living floor** (never dead digital zero) during silent beats between phrases.
- **Listening outcome:** Effortless, intimate voiceover that sits naturally in front of the sear — legible at low phone volume in a noisy room while preserving the cook's relaxed tone.

### 5. Soften piercing `3–5 kHz` metal spatula scrapes
*Covers: harsh upper-mid scrape glare competing with speech.*

- **Cause:** Phone and laptop speakers naturally ring and exaggerate the upper midrange (`~2.5–5 kHz`). Raw metal-on-iron scrapes spike right inside `3–5 kHz`, sounding acceptably crisp on flat monitors at moderate level but stabbing painfully on phone speakers — and clashing directly with the upper edge of spoken consonants (`1–4 kHz`).
- **Fix:**
  - Preserve the real metallic grain (do not muffle the skillet into a dull thud), but smoothly round off sharp **`3–5 kHz` flare-ups** — ideally softening them only in the moments the scrape spikes so quiet scraping texture stays tactile and believable.
  - Keep the loudest scrapes tucked between spoken words rather than directly under a syllable, holding foreground focus to at most two competing elements at once (for instance, voice + subtle sizzle bed, or a clean focal scrape during a brief pause).
- **Listening outcome:** Crisp, authentic cast-iron scrape character that reads tactile and appetizing on a phone speaker without making listeners flinch or turn volume down.

### 6. Verify on a real phone and unlisted Reels upload before reposting
*Covers: catching regressions that studio monitors hide.*

1. **Two-pass masking check:** Watch once **muted** (confirm the visual sear arc and any text work silently), then listen once **picture-off** (spot edit clicks, room-tone jumps, buried word endings, or dead-zero gaps).
2. **Mono & low-volume phone test:** Fold the mix to mono, then play the exported file through an actual phone speaker at modest volume in a room with everyday background noise. Confirm full sizzle (zero hollowness), instant voice readability, weighty but non-startling pan arrival, and comfortable spatula scrapes.
3. **Level-matched comparison:** Compare the original export and revised export at *matched perceived loudness* so higher raw volume never tricks your ear into picking the flatter master.
4. **Head, tail, and private draft test:** Check clean frame-0 start, short smooth crossfades across all edits, and natural final sizzle/room decay finishing cleanly before `20.0 s` (avoiding a harsh click when Reels loops). Upload as a private/test draft first to hear Instagram's real normalization and lossy encoding before publishing publicly.
