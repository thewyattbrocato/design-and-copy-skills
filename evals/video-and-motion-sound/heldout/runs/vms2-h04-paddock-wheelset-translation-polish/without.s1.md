# Audio Polish Brief — Paddock Cycling Gravel Wheelset Launch Reel (28.0 s)

## Executive Summary
The mix was built to impress in a quiet, full-range edit bay, not on a phone speaker inside a normalized social feed. Every symptom traces back to five interacting problems: excessive loudness with true-peak clipping (`−8.6 LUFS` / `+0.4 dBTP`), uncleaned wind rumble and low-mid buildup masking the voiceover, phase-unstable stereo width collapsing in mono, piercing upper-mid energy on the freehub, and flattened contrast between the wheel hits and the music bed.

| Observed Symptom | Root Cause | Priority |
|---|---|---|
| Reel feels squashed, flatter, and smaller on Reels/Shorts; wheel hits lose snap | Bounce is ~5.4 dB hotter than typical feed playback and peaks above full scale (`+0.4 dBTP`). Platforms turn it down without restoring crushed transients, while lossy re-encoding smears hot peaks. | **P1** |
| Voiceover vanishes under thick low-mid drone and wind rumble on iPhone | Deep wind rumble wastes headroom and triggers pumping; synth bass overtones, guitar warmth, and lavalier chestiness pile up into one muddy band right under speech on a tiny speaker. | **P2** |
| Guitar pad and trail ambience vanish, sounding hollow and phasey in mono; bass feels hollow outside the bay | Heavy stereo widening and/or inverted phase cancels out when left and right channels fold to one speaker, and splitting the synth bass wide weakens its foundation. | **P3** |
| Freehub buzz sounds brittle and tiring on iPhone | Rapid metallic clicks concentrate energy in the ear’s most sensitive upper-mid/lower-treble zone, then get harsher from limiting distortion and social audio compression. | **P4** |
| Dry lavalier reads “on top” in studio monitors but drops out at arm’s length | Uncontrolled syllable swings and chesty weight sit fine in a silent room, but quieter word endings fall below the bed and ambient noise on a phone. | **P5** |

---

## Prioritized Fixes

### P1 — Restore Headroom, True-Peak Safety, and Wheel-Hit Snap
* **What went wrong:** Pushing a 28-second reel to **−8.6 LUFS integrated** crushes the gap between average bed volume and peak impact, shaving the leading edge off your wheel hits so they blend into the wall of sound. At **+0.4 dBTP**, inter-sample peaks are already clipping past digital full scale. YouTube Shorts normalizes hot mixes downward toward roughly **−14 LUFS** (and while Meta does not publish a single rigid LUFS spec for Reels, Instagram playback similarly pulls overly hot uploads down near feed level). Dropping your bounce by roughly **5 to 5.5 dB** removes the studio illusion of “loud = impressive” and leaves an already-squashed track sounding smaller and flatter than more dynamic videos beside it. Meanwhile, lossy platform re-encoding routinely pushes hot peaks even higher, adding gritty distortion that eats up transient crispness.
* **What to fix:**
  * Target roughly **−14 LUFS integrated** on the final export (a safe working band is **−15 to −13.5 LUFS**).
  * Cap true peaks at **−1.0 dBTP** — or **−1.5 dBTP** for extra safety through Instagram and YouTube transcoding. Never export above −1.0 dBTP.
  * Ease off heavy overall limiting so the music bed drops back slightly and the wheel hits regain physical punch and breathing room above the bed. A hit that jumps cleanly out of a controlled bed sounds bigger *after* platform normalization than a flat, maxed-out mix ever will.
  * Create brief, subtle dips in the sustained music bed right as each hero wheel hit lands so the strike feels crisp and weighty rather than competing continuously.
  * Keep the ending tail clean at exactly **28.0 seconds** — no hard cutoff on a hot tail or clipped reverb decay.
  * Export stereo at **48 kHz** with a high-bitrate (or lossless) upload audio track so platform compression is the only major lossy pass.

### P2 — Clear Wind Rumble and Carve Out the Low-Mid Drone
* **What went wrong:** An iPhone speaker barely reproduces deep sub-bass below roughly 150–200 Hz, so your studio’s dramatic bottom end disappears — and in its place, the speaker exaggerates the thick upper-bass/low-mid hump (~180–450 Hz). That is where leftover wind rumble harmonics, synth bass weight, guitar-pad warmth, and lavalier body fuse into a single muddy blanket that swallows the rider’s voice. Worse, inaudible sub-bass wind rumble eats massive headroom behind the scenes, making your final loudness control duck the whole mix whenever a gust hits.
* **What to fix:**
  * Strip unnecessary low-end rumble and sub-bass from every layer that does not need weight: voiceover, gravel spray, trail ambience, freehub buzz, and guitar pad.
  * Gently tame the boomy low-mid buildup (~180–450 Hz) on the synth bass, guitar pad, and trail ambience so they leave a clear hollow pocket where the speaking voice lives.
  * Pull wind rumble down on location audio before adjusting voice or music levels — remove the problem at the source rather than trying to overpower it with volume.
  * Keep the synth bass’s **deep weight disciplined**, and add just enough clean upper-bass definition (not muddy low-mid warmth) so the groove still reads on an iPhone speaker that can’t play sub notes.
  * Briefly dip the bed and trail ambience by a few dB under every spoken line so the rider reads effortlessly without turning the whole reel louder.

### P3 — Fix Stereo Width and Mono Phase Stability
* **What went wrong:** Sounds made “super wide” via phase flipping, heavy artificial widening, or extreme left/right timing offsets wrap dramatically around two angled studio monitors — then partially or totally cancel each other out on a single speaker, turning the guitar pad and trail ambience hollow, thin, and phasey. Running a **super-wide synth bass** divides your low-end power, destabilizes mono playback, wastes stereo headroom, and creates phase mismatch that phone speakers translate badly. Extremely wide gravel spray also smears energy away from the center action.
* **What to fix:**
  * **Center the low end in mono:** Keep the synth bass’s weight and the core thump of each wheel hit strictly centered. If you want a hint of width on the synth bass, keep only subtle upper texture wider while the fundamental stays rock-solid down the middle.
  * **Rebuild the guitar pad and trail ambience for mono survival:** Remove phase-inverting or overly aggressive widening. Use natural stereo balance and gentle, stable ambience so folding the whole mix to mono keeps the pad warm, full, and present — only slightly narrower, never hollow or disappearing.
  * **Frame the gravel spray tightly:** Narrow extreme left/right spray so it hugs the bike and frame cleanly, adds tactile movement around the rider, and holds its energy when played on a single speaker.

### P4 — Soften the Freehub’s Brittle Edge
* **What went wrong:** A freehub’s crisp metallic clicks sit dead center in the harsh upper-midrange/lower-treble sensitivity peak (~2–6 kHz) that small phone speakers exaggerate. Combined with inter-sample clipping distortion (`+0.4 dBTP`) and lossy social transcoding (which turns fast metallic transients gritty and splashy), “crisp” quickly becomes piercing and fatiguing.
* **What to fix:**
  * Lower the freehub’s level slightly whenever it overlaps speech — save its spotlight moments for brief pauses and hero wheel close-ups so it reads as a signature sound rather than constant static.
  * Smooth off the sharp, glassy metallic spike in the upper-mid/lower-treble bite zone while preserving the lower, tactile mechanical tick so the wheelset still feels precision-engineered.
  * Confirm the final mix stays well below clipping; clean headroom alone removes a surprising share of brittle harshness on repetitive metallic ticks.

### P5 — Polish the Dry Lavalier for Arm’s-Length Speech Clarity
* **What went wrong:** In a quiet studio, a dry chest lavalier sounds effortlessly present. On a phone at arm’s length in a normal room, uneven syllable swings let trailing words sink under the bed, while close-mic chest resonance adds warmth that turns muffled next to the music.
* **What to fix:**
  * Gently even out the voiceover’s loudness swings so quiet phrase endings and breaths stay steady and confident without sounding strained or raising background wind noise.
  * Trim muddy chestiness in the lower mids and lift subtle, natural articulation clarity in the speech-presence zone so consonants cut through at modest phone volume without sharp “S” sounds.
  * Resist adding large reverb or space to blend it — keep the voice dry, close, and anchored dead center. If it feels slightly pasted on after cleaning, use only a whisper of short, natural ambience so intelligibility always stays first.

---

## Recommended Fix Order & Pre-Upload Checks

Work through the polish in **mixing order**, not priority order, so you don’t chase targets twice:

1. Clean wind rumble, low-end clutter, and harsh freehub spikes first.
2. Collapse the whole mix to **mono** to center the bass, fix the hollow guitar pad and ambience, even out the voiceover, and set speech-over-bed balance.
3. Return to stereo, keep width moderate and natural, and carve micro-space for each wheel hit.
4. Set the final export balance to **~−14 LUFS integrated** and **−1.0 to −1.5 dBTP** true peak at **48 kHz** stereo (28.0 s exact).

**Before posting publicly, approve the actual exported file — not the edit timeline — across four quick checks:**
* **Quiet studio check:** Listen at low conversation volume. If the wheel hits vanish or the bass eats the voice when turned down, the balance is still too dense.
* **Mono fold-down check:** Confirm the guitar pad and trail ambience stay full and natural with no hollow swirl, and the bass retains solid weight.
* **Real iPhone speaker check:** Hold an iPhone vertically at arm’s length at ~50–60% volume in a room with normal background noise. Every spoken word should be effortless on the first listen, the low-mid drone should be gone, and the freehub should feel crisp without making you wince.
* **Private upload test:** Post privately to both Instagram Reels and YouTube Shorts, wait for full processing, and A/B the uploaded clips against your local export to confirm dynamics, snap, and clean peaks survive re-encoding.
