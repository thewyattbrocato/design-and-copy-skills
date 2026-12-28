Without music, **continuous room tone and overlapping cuts (J-cuts/L-cuts) are the glue.** Headphones expose three things instantly: absolute digital silence (`-∞ dBFS`), clipped transients/zero-crossing clicks, and sudden shifts in noise floor or frequency spectrum.

### Recommended Track Layout & Overlap Map

Split your audio into dedicated lanes instead of letting every clip carry its own abruptly cut background:

- **V1 (Picture):** Keep clean straight cuts between locations (avoid cross-dissolves between two totally different spaces unless you want a dreamy time-jump feel).
- **A1 (Dialogue / Sync):** Mateo's voice and direct handling sounds (micro-faded 10–30 ms at every clip boundary).
- **A2 (Wheel-room tone):** Clean harvested ballast hum + ceiling fan bed, running continuously under `00:00–00:55` and `01:40–02:15`.
- **A3 (Kiln-shed ambience):** Clean harvested propane burner hiss + road rumble.
- **A4 (Patch / FX return):** Optional tiny indoor room-reverb send (only for the clipped `'t'` tail at `00:55`) and any borrowed breath.

```text
Time:      00:24  00:26                00:53   00:55   00:56         01:39  01:40    01:42
V1 (Pic):  [==== wheel room ====]      [==== wheel ===][======== kiln shed ========][=== wheel ===]
A1 (Sync): [room]==gap==[room...]      [..."iron spot"][(breath)+line...   line...][...mug set...]
A2 (Room): [========= continuous wheel room bed =========>\                         /<== room bed=]
A3 (Shed):                                  /<== shed hiss/rumble ===...=== shed ==\
```

---

### 1. `[00:24–00:26]` Fix the 2-Second Cough Gap (Digital Silence)

Dropping from steady fan noise and hum to digital black reads on headphones like a mute switch or gear glitch.

- **Harvest and tile clean wheel-room tone on A2:** Grab the cleanest quiet stretch of ballast hum + ceiling fan noise between lines anywhere in `[00:00–00:24]`, `[00:26–00:55]`, or `[01:40–02:15]`.
  - If you only have a short slice (say 0.5–1 s), alternate two different slices and join them with **150–400 ms Constant Power crossfades** rather than repeating one identical loop.
  - **Watch the fluorescent hum:** It has steady tonal harmonics (usually 120 Hz in 60 Hz countries, 100 Hz in 50 Hz countries). Crossfade carefully and check in mono so overlapping slices don't cancel out or "wobble." Avoid reversing tonal hum slices; check headphones for any rhythmic fan "whoosh" cycle.
- **Protect the speech edges on A1:** Put a **10–30 ms fade-out** right before `00:24` and **fade-in** right after `00:26` on the dialogue clips so zero-crossing pops vanish while A2 plays unbroken underneath.
- **Match channel width:** Make sure the room tone patch matches the exact mono/stereo routing and panning of the dialogue recording so the stereo space doesn't collapse or jump sideways for two seconds.
- **Re-check the pause length (picture seam):** Once filled with live room tone, a full 2.0 s silent hold on his hands may still feel slightly sluggish (or it may feel reflective—judge by feel). If it drags, tighten the close-up down to ~0.8–1.2 s, cutting only where his hands stay steady enough to avoid a jump cut.

---

### 2. `[00:55]` Fix the Wheel Room → Kiln Shed Seam

Four glitches are stacked on the same frame here: a hard-truncated `'t'`, a simultaneous audio/video hard cut, a huge jump in hiss/rumble, and a clipped inhale.

- **Restore the missing decay on `"iron spot"`:**
  1. **Check the source handle first:** Pull the audio tail of the `[00:26–00:55]` clip right by 4–12 frames (150–500 ms). If natural `'t'` release and room decay exist in the raw clip, extend it and crossfade into A2.
  2. **If the recording genuinely ends on the `'t'`:** Add a **5–20 ms micro-fade** to stop any digital click, then automate a quick send on *just the final word/consonant* to a **very subtle, short room reverb** (small/medium damped room, ~0.4–0.8 s decay, low highs, very quiet wet level—just enough to simulate the missing room reflection, not an obvious echo). Let it decay naturally into the continuous wheel-room tone bed (A2) running past `00:55`.
- **Save the sliced breath before Mateo's shed line:**
  1. **Extend the incoming clip's audio handle left** on A1 to reveal the full inhale plus ~40–100 ms of pre-roll.
  2. **If the recording started mid-breath:** A half-sliced inhale always sounds glitchy on headphones. Either trim cleanly *past* the mangled breath stub with a 20–40 ms fade-in right into the first consonant (covered by the shed bed on A3), **or** slip in a matching breath borrowed from elsewhere in the shed recording at natural level if the pause needs that physical lift.
- **Unlink audio and video with a J-cut (ambience pre-lap):**
  - Fade the kiln-shed bed (A3: clean propane hiss + road rumble) in starting around **`00:52.5–00:54`** (1–2.5 s *before* the picture cut at `00:55`) using a **slow S-curve / logarithmic fade-in** rather than a steep linear ramp.
  - Keep A3 tucked quiet enough that `"iron spot"` stays crisp (high-frequency burner hiss easily masks a `'t'`), then ramp A3 up to full shed level right *after* the `'t'` decay as the picture cuts at `00:55` (and right ahead of Mateo's breath).
  - *Optional subtle polish:* Start the pre-lap slightly darker (gentle automated low-pass filter, e.g. softening above 4–5 kHz) and open it to full bandwidth at `00:55`. Keep it barely perceptible—it simulates approaching the shed instead of slapping a switch.
- **Tame headphone fatigue from hiss and road rumble:**
  - Add a gentle **high-pass filter (HPF)** around **70–100 Hz (12 dB/oct)** on the shed tracks (slightly higher on the A3 ambience bed if needed) to clear heavy sub-bass road rumble without thinning Mateo's voice.
  - Compare dialogue loudness across both rooms and match Mateo's voice first (not the background noise). Keep the shed *feeling* louder and livelier than the indoor studio, just trim any harsh hiss spike (a wide 2–4 dB dip around 3–6 kHz or subtle high-shelf cut on A3 keeps headphones comfortable).
- **Picture seam at `00:55`:** If Mateo lowers or turns the mug slightly near the end of `[00:26–00:55]`, cut to the shed on that motion (or let the audio pre-lap finish settling for a beat before cutting straight into action in the shed). Avoid cutting mid-freeze on a dead frame.

---

### 3. `[01:40]` Fix the Kiln Shed → Wheel Room Seam ("Hollow & Abrupt")

After 45 seconds of broadband burner hiss and road rumble, your ears recalibrate to that dense spectrum. Cutting hard to a quiet indoor room triggers **auditory masking recoil**—isolated midrange hum and wall reflections suddenly sound thin, boxy, and empty.

- **L-cut the shed ambience into the wheel room:**
  - Let clean shed hiss + road rumble on A3 bleed **1.0–2.5 s past `01:40`** underneath the incoming wheel-room shot, pulling out with a **smooth logarithmic/S-curve fade-out**.
  - Pull down the **high frequencies slightly faster** than the low rumble during that tail-out (subtle automated low-pass filter sweeping gently down as it fades). Lower frequencies naturally carry past doorways/walls while hiss disappears first, which makes the transition feel like stepping back inside rather than dragging a fader down.
- **J-cut the wheel-room bed in *under* the fading shed:**
  - Start fading A2 (the *same* harvested room tone used in `[00:00–00:55]`) gently up around **`01:39`**—overlapping A2 and A3 for ~1.5–3 seconds with zero dead dip between them.
  - *Psych-level trick:* Start the incoming wheel-room tone just **1–2 dB warmer/fuller** for the first ~2–3 seconds and imperceptibly ride it back down to normal level so the room doesn't feel like it dropped off a cliff.
- **Anchor the transition on the fired mug setting down (`01:40+`):**
  - The physical **ceramic-on-wood thud/clink** resets the listener's brain to indoor scale. Time your A3 fade-out so the shed hiss finishes vanishing right around (or just before) the mug touches the table, letting that clean tactile sound step forward in the quiet room.
- **Check why `[01:40–02:15]` specifically feels hollow vs. `[00:00–00:55]`:**
  - A/B the two wheel-room sections directly (skipping the kiln shed). If `[01:40–02:15]` was shot wider or closer to a hard wall, it will carry extra boxy midrange reflections. A gentle **wide EQ dip of 1–2 dB around 400–600 Hz** softens that hollowness without changing the voice character.
  - If the **fluorescent ballast hum** feels stark and buzzy right after the shed drops out, apply a **very narrow notch/bell cut** (only 2–4 dB down—don't try to erase it) at its fundamental (120 Hz or 100 Hz) so the room still reads naturally as ceiling-fan air without a hollow drone ringing in headphones.
- **Picture seam at `01:40`:** Cut out of the shed on a calm visual beat (end of a breath or movement settling) and enter the wheel room **on action**—right as Mateo's hand brings the fired mug toward the table—so visual motion carries attention while the acoustic space resets.

---

### 4. Final Headphone-Focused Pass (`00:00–02:15`)

- **Check the ending (`02:13–02:15`):** Put a gentle 1–2 s fade-out on the wheel-room bed at the very end so the piece doesn't stop on another hard digital edge.
- **Check mono compatibility once:** Toggle the master bus to mono briefly and play across `00:24–00:26`, `00:55`, and `01:40`. If any looped room tone turns thin or phasy, nudge the loop offset or crossfade length.
- **Match voice loudness + catch peaks:** Level-match Mateo's speech between rooms with clip gain before processing, and place a gentle limiter (`-1.0 dBTP` ceiling) on the master so `'t'` transients and the mug-on-table impact never poke uncomfortably in headphones.
- **Listen blind at low volume:** Give your ears a 2-minute break, lower your headphone volume to quiet/conversational, and listen straight through with your eyes closed. Low volume exposes abrupt silence drops, clipped consonants, and harsh noise-floor jumps immediately.
