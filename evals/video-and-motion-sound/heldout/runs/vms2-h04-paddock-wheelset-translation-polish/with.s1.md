This reel did not fail because your edit bay sounded wrong — it broke because wide stereo tricks, deep sub-bass, harsh upper-mid detail, and 5 to 6 dB of brick-wall limiting disguise each other on studio monitors, then collapse the moment a phone speaker folds the mix to mono and social feeds pull the hot master back down. Fix the mix issues in Priorities 2–5 first, then reset your final export headroom (Priority 1); the list below is ranked by how severely each issue damages real-world playback.

### 1. Crushed loudness and clipping peaks (fixes the flat, squashed Reels & Shorts playback)
- **What went wrong:** At **-8.6 LUFS integrated** and **+0.4 dBTP**, your master is roughly **5.4 to 6.4 dB hotter** than a healthy dynamic social export, and its true peak crosses zero. Social video feeds pull down overly hot masters without boosting quiet ones, and their lossy re-encoding clips inter-sample peaks over 0 dBTP into harsh breakup. Because heavy limiting already shaved the wheel hits down flat against the bed, turning the whole file down leaves it sounding smaller, flatter, and more squashed than your loud local bounce.
- **What to fix:**
  - Pull back the final limiting substantially so the wheel hits, gravel bursts, and spoken consonants regain crisp room to punch above the music and ambience.
  - Export closer to **-14 to -15 LUFS integrated** with true peaks capped at **-1.5 to -2.0 dBTP** (aiming slightly safer than the usual -1.0 to -1.5 dBTP because the dense gravel spray and sharp freehub transients exaggerate encoding overshoot).
  - Check **both** the full 28.0-second integrated reading and the dialogue-only sections so a quiet opening shot or closing logo hold does not drag the average down and create an unexpected volume jump when the rider speaks.

### 2. Voiceover buried under wind rumble and low-mid drone (fixes the missing narration on iPhone)
- **What went wrong:** Tiny phone speakers roll off deep fundamentals below roughly 150–200 Hz, so your big stereo synth bass and trail wind crowd together into a thick low-mid drone right where the rider's voice needs to live. Pushing the dry lavalier louder will not solve masking and will push your limiter harder.
- **What to fix:**
  - **Cut competing clutter first:** Thin out the steady wind rumble — keep only a light hint of air to sell trail speed — and gently roll off low rumble below roughly **70–85 Hz** on the rider's lavalier so chest thump and wind bumps do not steal headroom.
  - **Carve dynamically keyed to the voice:** While the rider speaks, gently dip the synth bass, guitar pad, and wind/trail bed in both the **low-mid drone zone (around 180–400 Hz)** and the **speech clarity zone (around 1–4 kHz)**, letting those beds recover naturally during pauses so the reel stays full when the rider is quiet.
  - **Hold honest bed separation:** Sit music and steady trail ambience roughly **15–20 dB below** the foreground voiceover (lean toward 20 dB down for effortless arm's-length phone clarity), with gentle extra ducking of **3–6 dB** across spoken lines that relaxes smoothly on pauses longer than about 1.5–2 seconds instead of pumping between syllables.
  - **Finish the lavalier for small speakers:** Gently lift naturally trailing word endings so the final word of each sentence stays audible, then smooth uneven syllables with light, transparent two-stage dynamic control rather than one heavy squeeze. Tame sharp "s" and "t" bursts around **5–8 kHz** so social audio compression does not make them spit, and keep any hum or wind cleanup restrained so the rider's voice stays natural rather than hollow or metallic.

### 3. Mono phase collapse (fixes the hollow, disappearing guitar pad and trail ambience)
- **What went wrong:** Sounds widened with opposite-polarity channels, artificial wideners, or short **5–30 ms** left/right delays sound huge across two spaced studio monitors but cancel and comb-filter into a thin, hollow blur when summed to a single phone speaker. A super-wide stereo synth bass suffers the same drop in solid center anchor.
- **What to fix:**
  - Strip artificial stereo wideners, polarity flips, and short left/right micro-delays from the guitar pad, trail ambience, gravel spray, and synth bass.
  - **Anchor the foundation dead center:** Keep the rider's voiceover, synth bass fundamental, wheel hits, and core gravel impacts firmly centered.
  - **Rebuild mono-safe width:** For the guitar pad, pan two genuinely distinct takes (or slightly different voicings) modestly left and right — or place one clean mono part gently off-center. Keep trail ambience and gravel spray narrower, band-limited, and tucked lower so they hold a steady presence when folded to mono rather than vanishing.
  - **Translate weight to phone speakers without reviving mud:** Pair the centered sub-weight (below 100 Hz) of the synth bass and wheel hits with lean, controlled upper-bass warmth (**150–400 Hz**) and a clear mid-range contact attack so they still register on an iPhone speaker — keeping that 180–400 Hz band carved back whenever the rider speaks.

### 4. Brittle, tiring freehub buzz (fixes the upper-mid glare on phone speakers)
- **What went wrong:** Small phone speakers naturally ring harshly in the **2.5–5 kHz** upper midrange, and lossy social codecs sharpen rapid metallic ticks. Combined with heavy limiting and bright gravel spray, a freehub buzz that sounds tactile in the edit bay turns piercing and fatiguing at arm's length.
- **What to fix:**
  - Round off sharp upper-mid glare (**2.5–5 kHz**) on both the freehub buzz and the crispest gravel-spray hiss so the metallic ratchet texture stays unmistakable without stabbing the ear.
  - **Reduce density instead of masking:** Do not let the bright freehub buzz and wide gravel spray run nonstop over every cut and spoken line. Feature the freehub selectively in clean coasting beats and pull it back whenever the rider talks or gravel spray peaks.
  - Match sonic proximity to camera framing: tighter, drier ratchet detail on close-up hub shots, and softer highs with slightly wider natural trail air when the shot pulls out.

### 5. Lost wheel-hit snap, horizontal continuity, and muted-first entry (fixes impact across 28.0 seconds)
- **What went wrong:** Continuous wall-to-wall bass, wind, and gravel spray leave nowhere for the wheel hits to stand out — even before heavy limiting finishes flattening them.
- **What to fix:**
  - **Carve micro-contrast before key hits:** Right before a major wheel landing or hero coasting reveal, ease the thick bass/wind bed down briefly (roughly a **100–250 ms** breath) so the hit lands cleanly in open space. Never drop the mix to pure digital zero — hold a faint, living trail or air floor far back (roughly 35–45 dB below peak) so the beat reads as deliberate tension, not a broken stream.
  - **Tighten sync and cut handoffs:** Lock wheel-hit contact attacks within roughly **±1 frame** (at 24–30 fps) of the landing frame, and let natural tire/gravel decay tails spill across cuts instead of abruptly stopping and restarting layers at every edit.
  - **Check the opening second and muted viewing:** Avoid slamming a full-scale boom or harsh transient right at `00:00.0` that startles sound-on scrollers; ease in with a controlled tactile cue (such as a dry gravel roll or brief hub engage). Also watch once on mute to confirm on-screen text and picture carry the full wheelset launch story alone, since most vertical feed viewers start with sound off.

### Pre-export checks before publishing
1. **Two-pass review:** Watch the full 28.0 seconds **muted** once (confirm the visual story stands on its own), then listen **picture-off** once (catch swallowed word endings, wind swells, brittle freehub spikes, abrupt bed dips, edit clicks, or dead-zero gaps).
2. **Mono & real phone check:** Fold the mix to mono, then play the export on an actual iPhone speaker at modest volume in a lightly noisy room at arm's length. Confirm every word reads effortlessly, the guitar pad and trail ambience stay solid without hollowing out, the freehub feels crisp rather than piercing, and the wheel hits still snap.
3. **Level-matched A/B and clean edges:** Compare your new bounce against the `-8.6 LUFS` bounce at **matched perceived volume** so the old file's loudness does not fool your ear. Verify clean entry at frame 0, smooth short crossfades across any lavalier edits, and natural decay finishing cleanly inside 28.0 seconds.
4. **Private platform test:** Upload an unlisted or private draft to both Instagram Reels and YouTube Shorts to hear how each platform's real normalization and lossy encoding treat the voiceover, wheel hits, and freehub buzz before going live.
