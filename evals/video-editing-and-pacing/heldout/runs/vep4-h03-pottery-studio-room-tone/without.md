Every issue you’re hearing comes down to the same root cause: **hard-cut noise floors and missing transition handles**, both of which jump out sharply on headphones. You can fix all of them non-destructively using only the audio already in your timeline.

### 1. First: Split your audio into 4 tracks
Editing on one flat track forces hard transitions. Separate before touching fades:
- **DX** — Mateo’s sync dialogue
- **AMB A** — Wheel-throwing room tone (harvested clean moments of ballast hum + ceiling fan)
- **AMB B** — Kiln shed tone (harvested clean moments of propane hiss + road rumble)
- **SFX / PFX** — Handling sounds (mug shifts, setting the fired mug down)

---

### 2. Seam-by-seam fixes

#### `[00:24–00:26]` — The 2-second silence gap (cough cut)
Dropping from steady fan/hum to `−∞ dBFS` creates an unmistakable “vacuum” on headphones.
- **Patch with continuous AMB A:** Find the longest clean pause (even 0.5–1.5 s, no breath or cloth rustle) in `[00:00–00:24]` or `[00:26–00:55]`—whichever was shot closest in mic position to `00:24`. Lay it across `[00:24–00:26]` overlapping both sides by ~200–400 ms, and run it underneath the gap rather than fading the whole mix out.
- **Watch for hum phasing:** If you have to loop a short slice to cover 2 seconds, use **equal-power crossfades** (100–300 ms) so the fan noise doesn’t dip ~3 dB at the midpoint. Because a fluorescent ballast hum is a steady pitched tone, nudge the splice offset by ear a few milliseconds if you hear a brief hollow cancel or swell. Avoid reversing room tone if the hum or fan blade rhythm becomes noticeable.
- **De-click the DX cut edges:** Put short **10–25 ms micro-fades** on the DX out-point before `00:24` and in-point after `00:26` (with continuous AMB A underneath) to remove any mid-waveform tick.
- **Check pacing:** With live room tone back, hold the full 2 seconds if his hands have subtle motion or visual intention; if it still feels stalled, trim the pause to **~0.8–1.4 s** on the hand shot while keeping AMB A unbroken. (Optionally tuck in a very quiet, natural stoneware/hand-shift sound harvested from elsewhere if his hands clearly move.)
- **Treat hum consistently, not clip-by-clip:** If the ballast buzz still distracts on headphones, apply a gentle narrow notch (3–6 dB cut, high Q at 60/120/180 Hz—or 50/100/150 Hz on 50 Hz mains) on the **entire wheel-throwing room/bus**, never on DX alone, or the noise floor will pump between words.

#### `[00:55]` — `"iron spot"` cutoff → hard AV cut → sliced breath → loud kiln shed
Four glitches stack on the exact same frame here. Unstack them in this order:
1. **Restore decay on `"iron spot"`:**
   - First, check the **raw source handle** past `00:55`. Recovering even **3–8 frames (120–330 ms)** of natural consonant release and room air fixes this cleanly.
   - If the source stops dead (or has noise right after `"t"`), keep the full `"t"` transient intact with only a tiny **5–15 ms fade-out** at the tail edge so it doesn’t click, and send *only the last ~50–150 ms of the `"t"`* via brief send automation into a **short, dull room reverb** (RT60 **~0.25–0.45 s**, 0–10 ms pre-delay, high-cut around 3–5 kHz). Blend it just loud enough that the room feels like it catches the `"t"`—never enough to hear an effect.
2. **Recover the sliced breath:**
   - Pull the **left (in-point) edge of the kiln-shed DX clip earlier** into its source handle by **150–400 ms (4–10 frames)** to bring back the whole inhale, with a **10–25 ms fade-in** in the ambience just before the breath begins.
   - If the handle genuinely lacks the breath, don’t paste a fake breath directly over an on-camera mouth; instead, soften the onset with a **15–30 ms fade-in** and let the breath/line begin *after* a short beat of kiln-shed ambience so it isn’t slammed onto frame 0 of the cut. (A borrowed clean breath from elsewhere in the shed clip works only if it sits *before* you cut to his face.)
3. **Replace the hard cut with a J-cut (sound leads picture):**
   - Bring **AMB B** in **1.0–2.0 s before `00:55`**, starting low (around **−15 to −18 dB** below its steady shed level) and swelling smoothly on an equal-power curve so it reaches full presence right around `00:55`—*without* letting the hiss swallow the `"t"` in `"iron spot"`. If it’s crowded, leave **0.3–0.6 s of breathing room** after `"iron spot"` before the shed shot and breath begin.
   - Extend **AMB A** slightly past the picture cut (**0.4–0.8 s fade-out**) so the two spaces overlap instead of hitting a wall.
4. **Control the kiln shed’s harshness:**
   - Add a **high-pass filter around 70–90 Hz (12 dB/oct)** to trim low road rumble that eats headphone headroom without thinning the shed.
   - Keep **AMB B** restrained relative to Mateo’s voice (typically **12–20 dB below dialogue** on headphones; continuous broadband hiss feels far louder in ears than in a room). If hiss masks speech clarity, dip **1.5–3 dB around 2–5 kHz** on AMB B (static or lightly dynamic EQ keyed to DX).

#### `[01:40]` — Kiln shed → “hollow” return to wheel-throwing room
After 45 seconds of loud broadband hiss, an instant drop makes indoor fan/hum and boxy mids pop out aggressively.
- **L-cut AMB B across the picture cut:** Don’t stop the kiln shed at `01:40`. Carry **AMB B** **1.5–2.5 s into the indoor shot** on a smooth logarithmic/equal-power fade-out.
  - *Extra polish:* Automate a gentle **low-pass filter** closing down slightly on AMB B as it fades (e.g., sweeping down toward **1.5–3 kHz** over 1–2 seconds). That mimics stepping away through a doorway so outdoor hiss recedes physically instead of sounding like a fader pull.
- **Pre-lap AMB A slightly before `01:40`:** Fade **AMB A** back up over the last **0.5–1.5 s** of the kiln-shed shot so both room beds overlap briefly and prevent a noise-floor cliff.
- **Use the fired mug setdown as your anchor:** The physical ceramic-on-worktable clink/thud right after `01:40` is the best natural reset button you have. Let the receding kiln hiss dip clearly underneath it so the listener’s ear locks onto the intimate indoor contact sound.
- **Fix the “hollow” contrast, not by making the room loud:** Compare AMB A’s level and EQ at `01:40–02:15` against `00:00–00:55` to make sure they actually match. If the indoor tone genuinely sounds tubby/boxy right after the shed, try a **gentle 1–2 dB cut around 250–500 Hz** on the wheel-throwing room bus—and resist boosting AMB A to compete with the shed. Let the **1.5–2.5 s overlap** give your ears time to re-adapt.
- **Don’t forget `02:15`:** Give the very end a clean **0.5–1.5 s fade-out** on AMB A (after the mug settles) so you don’t re-create the `00:55` cliff at the finish.

---

### 3. Overlap layout at the two location cuts

```text
               [00:55: Room -> Shed]                [01:40: Shed -> Room]
PIC:   ==== Wheel Room ===|=== Kiln Shed ====  ==== Kiln Shed ===|=== Wheel Room ====
DX:    ..."iron spot"[t+tail]  [breath]"..."   ..."line"            (mug setdown SFX)
AMB A: ========================\________                          /===================
AMB B:               __________/============   ===================\___________ (LPF)
                       ^1–2 s    ^0.4–0.8 s            ^0.5–1.5 s   ^1.5–2.5 s
                    swell in      tail out             pre-lap      fade + roll-off
```

---

### 4. Headphone QC checklist before locking
1. **Match Mateo’s voice first, ambience second:** Level his spoken dialogue consistently across `00:00–00:55` and `01:40–02:15` vs. `00:55–01:40`, *then* set AMB A and AMB B relative to the voice. A surprising number of “jarring room cuts” are actually dialogue-level jumps disguised as ambience jumps.
2. **Check stereo width:** On headphones, jumping from a wide outdoor stereo mic to a tight mono indoor mic feels like your head snapping shut. Center Mateo’s DX strictly in mono, and narrow the kiln-shed AMB B width slightly if it wraps much wider than AMB A.
3. **Run an eyes-closed loop pass:** Loop `00:22–00:28`, `00:52–00:58`, and `01:37–01:44` with the preview monitor hidden. If each seam feels smooth and physically believable with eyes closed, it will vanish once picture is back on.
4. **Always crossfade uncorrelated ambience with equal-power fades**, and keep micro-fades (10–25 ms) only on DX clip edges where there’s a cut.
