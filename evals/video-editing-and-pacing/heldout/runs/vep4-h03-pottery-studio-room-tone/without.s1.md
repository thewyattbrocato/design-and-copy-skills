Every one of these glitches comes from hard-cutting the background noise floor along with the dialogue and picture. Without music or re-recording, the fix is to **separate your dialogue from continuous location ambiences** (room tone and shed noise harvested from pauses in your existing takes) and **split the audio and picture cuts**.

---

### 1. Checkerboard your tracks across the whole cut

Move off a single audio track into four tracks so each space can overlap independently:

```text
Time:    00:00       00:24–26       00:55               01:40            02:15
Picture: [ Wheel room (hands CU) -- ][ Kiln shed ------- ][ Wheel room ------ ]
DX A:    [ Mateo --- ]  [ ...spot+tail ]                  [ (mug set-down) -- ]
DX B:                                 [ breath + Mateo - ]
AMB A:   [=== Wheel room tone (hum + fan) ===\           /== Wheel room tone =]
AMB B:                              /== Propane + road ==\
```

- **DX A / DX B:** Mateo's voice and direct sync, broken by location.
- **AMB A (Wheel room bed):** Clean fluorescent ballast hum + ceiling fan noise pulled from pauses in `[00:00–00:55]` or `[01:40–02:15]`.
- **AMB B (Kiln shed bed):** Clean propane burner hiss + road rumble pulled from pauses in `[00:55–01:40]`.

---

### 2. Seam-by-seam fixes

#### `[00:24–00:26]` — The 2-second digital silence gap
Dropping from faint hum/fan to `-∞ dBFS` reads on headphones as an audio dropout.
- **Bridge the hole with AMB A:** Run the harvested wheel-room tone continuously underneath `[00:00–00:55]` at the exact same level as the noise floor behind Mateo's voice.
- **Loop cleanly around the hum:** If your clean room-tone snippet is shorter than 2 seconds, avoid hard butt-cuts between repeats. Overlap two copies slightly (around `100–250 ms`)—or pull two *different* pauses from the room so it doesn't cycle identically. Listen on headphones for any swelling or beating in the fluorescent hum; if you hear a brief volume bump at the overlap, switch that loop fade from **constant-power** to **linear** (or nudge the cut point by a few milliseconds).
- **Soften the dialogue cut edges:** Put short `20–80 ms` (1–2 frame) fades on the out-point at `00:24` and in-point at `00:26` so DX A melts into AMB A without clicking or trimming a consonant.
- **Picture pacing & texture:** Since the close-up already hides the cough, check whether the full 2 seconds still feels deliberate once the room tone is back—if it drags slightly, tighten it toward `1.0–1.5 s`. If the raw take contains any clean ceramic/hand-handling sound from another pause in that room, placing a soft touch of it here makes the close-up feel lived-in rather than frozen.

#### `[00:26–00:55]` — Clipped ending on `"iron spot"`
Cutting flush on the `'t'` removes the room's natural reflection, can introduce a tiny click, and gives the viewer zero beat to register the line before switching spaces.
- **Recover the natural tail:** First extend the right edge (out-handle) of that clip by `6–15 frames` (`0.25–0.6 s`) to grab the real acoustic decay after the `'t'`, then add a gentle `10–30 ms` fade-out *after* the release burst so you don't dull the consonant.
- **If the recording truly stops dead on the `'t'`:** Let the `'t'` ring into your continuous AMB A bed, and—only as a last resort—put a tiny, barely audible small-room reverb *just* on the final word (`~0.25–0.4 s` decay, very low wet mix, high-frequency damped) so it stops sounding gated. It should disappear into the room tone, never read as an effect.
- **Give the sentence a beat:** Let AMB A carry for roughly `0.5–1.0 s` after `"iron spot"` finishes (you can also let the incoming kiln shed begin creeping in under the tail of that beat).

#### `[00:55]` — Hard cut into loud propane shed + sliced breath
Three shocks are hitting simultaneously: a flush picture/audio cut, a sudden jump in broadband noise, and a chopped inhale.
- **Fix the sliced breath first:** Pull the left edge (head handle) of DX B earlier to restore the full inhale. If the camera/recorder started too late and that breath truly isn't there, either:
  1. Steal a clean, natural breath from elsewhere in Mateo's outdoor shed take (matching mic distance and level) and crossfade it gently before his first word, or
  2. Trim *past* the broken inhale fragment cleanly to just before the first consonant/phoneme with a `1–2 frame` fade-in sitting on top of AMB B. A clean start always sounds better than a half-inhale.
- **Build a J-cut (sound leads picture):** Bring **AMB B** (kiln ambience only—no voice yet) in **`0.5–1.5 s` before `00:55`**. Fade it up smoothly underneath the tail of the wheel room so the ear anticipates the move outdoors before the eyes cut.
- **Let the visual settle before he speaks:** Keep the picture cut on a finished beat of the raw mugs, let the shed ambience establish for `~0.3–1.0 s` after `00:55`, and then let Mateo's restored breath and line enter.
- **Overlap and soften the indoor tail:** Extend **AMB A** roughly `0.3–0.8 s` *past* `00:55`, fading it down underneath AMB B instead of chopping the hum dead on the edit frame.
- **Tame the headphone shock without flattening contrast:** Outside *should* sound bigger than the quiet room, just not painfully loud. Pull the overall kiln-shed clip gain down a few dB if needed to sit comfortably after the wheel room, and test a gentle high-pass filter (`~60–90 Hz`) on AMB B (and carefully on DX B if road rumble isn't eating Mateo's warmth) so the sub-bass rumble doesn't hit like a thud in headphones.

#### `[01:40–02:15]` — Returning to the hollow-sounding wheel room
After 45 seconds of broadband propane hiss and road rumble, your ears adapt upward. Cutting straight back to faint narrowband hum/fan creates an "ear-pop" vacuum that makes the exact same room sound artificially thin and hollow.
- **Build an L-cut (audio trails picture):** Hold **AMB B** past the `01:40` visual cut and taper it out smoothly over **`0.5–2.0 s`** as Mateo sets the fired mug down on the worktable.
- **Pre-lap AMB A:** Begin fading **AMB A** back up slightly *before* `01:40` (or right across the visual cut as AMB B ramps down) using constant-power fades on both tracks. That brief overlap mimics stepping inside and letting the door close behind you.
- **Subtle low-pass taper (optional):** On the overhanging L-cut tail of AMB B *only*, automate a gentle, slow low-pass roll-off as the volume drops so the sharp propane hiss recedes first—keeping it restrained so it doesn't sound underwater or stylized.
- **Anchor the ear on the mug set-down:** If the sync audio of the fired stoneware meeting the worktable is clean, time the end of the AMB B fade-out so the shed finishes receding right before or into that crisp tactile *set-down*. Giving the ear a real indoor transient immediately cancels the hollow feeling without needing music.
- **Verify level/EQ parity with `[00:00–00:55]`:** Double-check that `[01:40–02:15]` didn't end up with different noise reduction, an aggressive high-pass filter, or a missing/lower AMB A track compared to the opening—missing low-mids from the fan is a common second cause of a returning room sounding hollowed out.

---

### 3. Processing & final headphone check

- **Process dialogue and room tone together:** Route `DX A + AMB A` through a shared Wheel-Room bus (and `DX B + AMB B` through a Kiln-Shed bus). Any notch EQ for the fluorescent ballast hum (`60/120 Hz` or `50/100 Hz` harmonics) or light noise reduction must hit *both* the voice and its room tone equally—otherwise the background tone and level will pump in and out around Mateo's words at `00:24–00:26` and `01:40`.
- **Match fade type to the sound:**
  - **Constant-power crossfades** between different spaces (`AMB A` ↔ `AMB B`), so there's no volume dip in the middle of the handoff.
  - **Short linear fades** on bare dialogue edges and—if constant-power causes a slight swell—on loops of the steady ballast hum.
- **Do an eyes-closed pass:** Play the full `02:15` once on headphones with your eyes closed at normal listening volume. Any leftover seam your eyes were forgiving will jump straight out. Then do one quick sanity check on regular speakers at low volume to confirm the wheel-room hum doesn't vanish completely while the propane hiss still feels restrained.
