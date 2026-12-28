## Why the Mix Fell Apart Outside the Edit Bay

This bounce was shaped for wide, full-range studio monitors and pushed way too hot (**-8.6 LUFS, +0.4 dBTP**). Once it hits a small phone speaker, mono playback, and social-media loudness leveling and compression, those choices flip against you: phase-widened layers vanish, deep rumble and low-mid buildup swallow the voiceover, metallic clicks turn fatiguing, and turning an already-flattened master down makes it feel *smaller* and *less punchy* than a more dynamic mix.

The good news: fixing these issues won't make the reel sound polite or quiet—it will make the wheelset launch feel **bigger, clearer, and punchier** in the real world.

| Symptom you heard | Root cause |
| :--- | :--- |
| **Squashed, flatter, smaller on Reels/Shorts; dead wheel hits** | Exported far too loud (**-8.6 LUFS**) with **+0.4 dBTP** overshoot. Platforms turn hot uploads down and re-encode them with lossy compression, leaving crushed peaks with no room to jump above the bed. |
| **Guitar pad & trail ambience vanish / sound hollow in mono** | Artificial stereo widening or left-right timing/polarity tricks cancel each other out when channels combine. |
| **Voiceover lost under low-mid drone & wind rumble on iPhone** | Tiny phone speakers can't play deep sub-bass, so unusable rumble and piled-up lower-midrange energy crowd out speech clarity. |
| **Brittle, tiring freehub buzz on phone** | Sharp metallic upper-mid/treble glare hits the exact region small speakers exaggerate—and lossy streaming codecs make it even glassier. |

---

## Prioritized Polish Brief (Work in This Order)

Complete these in sequence. Fixing balance, phase, and harshness *before* final loudness keeps you from fighting the final ceiling later.

### 1. Fix Stereo Phase & Mono Collapse *(Highest Priority)*
* **What went wrong:** The super-wide synth bass and widened guitar pad/trail ambience rely on left-right contrast that tricks wide studio monitors into feeling huge, but cancels out or turns hollow whenever playback folds toward mono (single speakers, one earbud, noisy rooms, or arm's-length phone listening).
* **What to fix:**
  * **Center the synth bass foundation.** Keep all low-end weight and core tone locked dead center. If you want stereo width on the bass, confine it only to a subtle upper-harmonic texture—and make sure the bass stays full and steady when summed to mono.
  * **Pull back artificial widening on the guitar pad and trail ambience.** Back off widening tricks, polarity flips, or tiny left-right delays until both layers stay warm, solid, and recognizable in mono. If you still want width in stereo, build it with naturally distinct left/right textures or gentle panning rather than phase effects.
  * **Anchor key storytelling elements dead center:** the rider's voiceover, the core punch of every wheel hit, and the main focal crunch of the gravel.

### 2. Clear Out Sub Rumble & Low-Mid Masking *(Highest Priority)*
* **What went wrong:** On studio monitors, deep wind rumble and wide synth bass sit "below" the voiceover in clean physical space. On an iPhone speaker, deep lows turn into driver strain and a thick lower-mid drone that swallows the dry lavalier completely.
* **What to fix:**
  * **Strip out dead sub-bass and wind buffeting.** Clean the bottom end off everything that doesn't carry deliberate weight: wind/trail ambience, guitar pad, freehub, gravel spray, and gently off the bottom of the voiceover. Keep just enough airy breeze to sell "outdoors" without any low-end rumble pushing the phone speaker.
  * **Reshape the synth bass for small speakers.** Trim excess deep rumble and tame the muddy lower-mid fullness where it sits directly underneath the voice. Keep a tight, controlled upper-bass edge so the bass still reads as confident on a phone without turning into a drone.
  * **Carve a moving pocket for speech.** Rather than permanently hollowing out the music and ambience, have the synth bass, guitar pad, and wind/trail bed dip subtly whenever the rider speaks, then glide back up in the gaps between lines.

### 3. Stabilize the Dry Lavalier Voiceover *(High Priority)*
* **What went wrong:** A dry lavalier can sound fine sitting alone over wide monitors, but un-even syllable swings cause quieter word endings to disappear instantly on a phone at arm's length once competing beds pile up.
* **What to fix:**
  * **Even out delivery from word to word.** Smooth the gap between loud stressed words and soft trailing endings with gentle level control and light manual phrase rides so every syllable reads effortlessly at low volume.
  * **Clean up tone before pushing volume.** Gently reduce any boxy/chesty buildup from mic placement, and smooth sharp "s" and "t" edges so they don't turn spiky after platform compression.
  * **Keep it close and upfront.** Preserve natural warmth with a gentle clarity lift so it slices cleanly through the bed—avoid washing it in wide reverb or echo, which blurs intelligibility on phones.

### 4. Tame Freehub Fatigue & Restore Wheel-Hit Snap *(High Priority)*
* **What went wrong:** The metallic freehub buzz sits continuously in the ear's most sensitive bite zone, becoming tiring on bright phone drivers and extra edgy after lossy encoding. Meanwhile, a dense, constant gravel/music bed steals the headroom wheel hits need to feel explosive.
* **What to fix:**
  * **Round off the freehub glare.** Soften only the sharpest upper-mid/treble bite so the freehub sounds crisp, tactile, and mechanical instead of glassy or piercing. Keep it slightly rougher and brighter in brief hero solo moments (like a coasting reveal), then pull its level and brightness back whenever the voiceover is talking.
  * **Edit the gravel spray for dynamics, not constant wall-of-sound.** Trim excess sub thump and hissy top fizz on the gravel. Let it surge dynamically into cuts and wheel landings, then drop down cleanly underneath narration so it feels dramatic instead of noisy.
  * **Give wheel hits room to land.** Right before and during each major wheel impact, briefly dip the competing synth bass, pad, and ambience. That quick contrast—combined with tighter low-end punch and clear attack—is what makes a wheel hit *snap* on a tiny speaker.

### 5. Reset Export Loudness & Peak Headroom *(Final Pass)*
* **What went wrong:** Pushing the final bounce to **-8.6 LUFS** shaved off your natural transient snap, and **+0.4 dBTP** means inter-sample peaks are already exceeding digital full scale before upload. When YouTube Shorts and Instagram Reels normalize loud audio down (targeting around **-14 LUFS** on YouTube, with similar loudness management on Instagram) and re-encode to lossy streaming formats, those clipped peaks splatter and the flat, over-controlled bed feels *weaker* than a livelier mix.
* **What to fix:**
  * **Ease off final loudness pushing** so peaks can breathe naturally again instead of hitting a flat ceiling.
  * **Aim around -14 LUFS integrated** (roughly -14 to -13 LUFS is the practical sweet spot for both Shorts and Reels). Let the quiet setup moments sit genuinely quieter than the hero wheelset hits—over 28 seconds, that contrast makes the drop feel much bigger once normalized.
  * **Hold a strict true-peak ceiling of -1.0 to -1.5 dBTP.** Because gravel spray and metallic freehub clicks generate tiny fast spikes that overshoot during lossy encoding, **-1.5 dBTP** is the safest ceiling for clean, un-crushed playback after upload.

---

## Re-Export Target Summary

* **Integrated Loudness:** Roughly **-14 LUFS** (avoid pushing hotter than about -13 LUFS).
* **True-Peak Ceiling:** No hotter than **-1.0 dBTP** (**-1.5 dBTP** preferred for busy gravel/freehub transients).
* **Overall Balance:** Clear dynamic breathing room between voiceover sections, build-ups, and wheel-hit accents—no flat wall of sound across all 28 seconds.

---

## Quick Sign-Off Check Before Publishing

1. **Mono check:** Listen summed to mono—the guitar pad and trail ambience should remain present and natural (never hollow or disappearing), and the synth bass should hold firm weight.
2. **Phone-at-arm's-length check:** Play the bounce straight through an iPhone speaker at moderate and low volume. Every voiceover word should stay legible, wind rumble should be unnoticeable, and the freehub buzz should feel exciting—not tiring—by second 28.
3. **Hit contrast check:** Watch with the sound at low volume; wheel hits should visibly pop *above* the bed rather than blending into it.
4. **Post-upload check:** Post as unlisted/private on **both** YouTube Shorts and Instagram Reels and listen on a phone *after* processing finishes. Confirm no new sibilance fizz, glassy freehub harshness, or squashed wheel hits appear.
