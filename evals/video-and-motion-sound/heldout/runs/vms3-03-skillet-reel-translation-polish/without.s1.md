# Audio Polish Brief — 20.0 s Cast-Iron Skillet Sear Reel

**Objective:** Translate a punchy studio-monitor mix into a clear, appetizing, scroll-safe phone mix that survives mono summing, tiny drivers, and Instagram Reels processing.

**Core Diagnosis:** Every failure traces to the same mismatch—choices that feel wide, heavy, and loud on full-range studio monitors (time/phase widening, deep sub-bass, an unanchored full-scale opener, sharp scrape transients, and aggressive limiting) actively break down on small mono phone speakers and trigger distortion and squashing once uploaded.

---

## Priority Overview

Issues are ordered by **viewer impact × fix order**. Finish **P1–P4** before **P5**, since fixing phase, rumble, spikes, and the opener frees the headroom that makes the final loudness pass clean and punchy.

| Priority | Issue | Core Cause | Primary Fix |
| :--- | :--- | :--- | :--- |
| **P1 (Critical)** | Hollow, thin butter sizzle on phones | 12 ms delay causes comb filtering; polarity-inverted reverb cancels in mono | Remove both effects; rebuild width cleanly or stay centered/tightly panned; verify in mono |
| **P2 (Critical)** | Voiceover drowned out by rumble & fan drone | Unusable sub-bass muddies/overdrives small drivers; continuous fan energy masks speech | Roll off sub-bass, gently reduce fan hum/noise, carve space and duck ambience under the voice |
| **P3 (Critical)** | Startling boom at `00:00.0` before visual hit | Unanchored full-scale sub hit scares scrolling viewers and eats first-second headroom | Cut the pre-action boom; ease in naturally and align a mid-focused cast-iron hit to the burner frame |
| **P4 (High)** | Painful 3–5 kHz metal spatula scrapes | Ear-sensitive band boosted by small phone speakers; spikes trip limiters | Dynamically duck only the spike moments + trim clip gain on worst scrapes |
| **P5 (High — Final Pass)** | Squashed, dull audio after upload (`-7.8 LUFS`, `+0.6 dBTP`) | Over-limiting crushed dynamics; platform normalization + AAC transcoding clips peaks above `0 dBTP` | Pull master loudness back to ~`-14 LUFS` with a `-1.0` to `-1.5 dBTP` ceiling and gentler limiting |

---

## Detailed Causes & Sound Direction

### P1 — Fix Mono Collapse on Sizzle & Ambience
* **Why it fails on phones:**
  * A **12 ms delay** between left and right creates **comb filtering** when a phone combines both channels into one speaker. The delayed copy cancels out the original in deep, evenly spaced frequency notches starting near 42 Hz and repeating every **~83 Hz** all the way across the spectrum—dozens of dropouts right through the crispy sizzle range. That produces the hollow, metallic, thin sound.
  * **Phase-inverted reverb** sends opposite polarity to left and right. On monitors it sounds wide and wrapping; summed to mono, equal-and-opposite energy **cancels toward silence**, stripping the room body away and leaving dry, brittle fizz.
  * Even dual-speaker phones suffer partial acoustic summing in mid and high-mid frequencies at arm's length.
* **Concrete direction:**
  * **Remove** the 12 ms stereo delay from butter sizzle and kitchen ambience completely.
  * **Remove** polarity/phase inversion from the reverb return.
  * Keep hero sizzling butter, key crackles, and voiceover **centered or very tightly panned**. Create gentle space with real level differences or very subtle, short kitchen ambience (tight small-room decay, rolled off on the extreme lows and highs) rather than timing or polarity tricks.
  * If genuine stereo texture is still wanted for headphones, rely only on naturally distinct left/right recordings or very modest, subtle decorrelation—never offset copies of the same mono sizzle track.
  * Toggle the entire mix to **mono** repeatedly while adjusting: aim for consistent brightness and fullness between stereo and mono, with phase correlation staying comfortably positive (never dipping negative).
* **Pass cue:** Flipping between stereo and mono barely changes the thickness or crispness of the butter sizzle.

### P2 — Remove Sub-Bass Rumble, Tame the Fan Drone & Unmask Voiceover
* **Why it fails on phones:**
  * Small phone drivers cannot cleanly reproduce deep sub-bass (below ~100–150 Hz). Sub rumble either vanishes or forces the tiny speaker to vibrate uncontrollably and trip the phone's built-in protection limiter, which **ducks the cook's voice** right alongside the bass.
  * A continuous **range-hood fan drone** fills both low-mid rumble and broadband rushing noise right inside the speech-clarity zone (~250 Hz–4 kHz), masking a relaxed, unprojected voiceover.
  * Continuous noise also holds compressors and limiters down across the entire 20-second clip, draining contrast and energy.
* **Concrete direction:**
  * **Roll off unnecessary low end (high-pass filtering):**
    * Voiceover: gentle cut around **80–100 Hz** (cleans handling/room thump without thinning the voice).
    * Sizzle, ambience, and foley: roll off below **120–180 Hz** (higher on pure fizz tracks if they carry no useful body).
    * Master bus safety roll-off: gentle low-cut around **60–80 Hz** so stray sub rumble never steals headroom or pushes phone speakers into distortion.
  * **Tame the range-hood drone without hollowing the room:**
    * Lower or mute the hood mic/stem if recorded separately.
    * If baked into the production track, apply **moderate broadband noise reduction** (aim for **6–10 dB** reduction, not total removal—over-processing creates watery, artificial artifacts) plus **narrow dips** on steady electrical hum multiples (50/100/150 Hz or 60/120/180 Hz) and constant motor whine. Keep light, natural kitchen air so cuts do not feel dead.
  * **Give the casual voiceover clear priority:**
    * Smooth uneven speech phrasing with gentle leveling/compression so soft syllables stay audible on a phone in a noisy room.
    * Lightly dip the kitchen/sizzle bed by **2–4 dB** in the core speech band (~1–3 kHz) and trim muddy **200–400 Hz** buildup in the background.
    * Automatically **duck the sizzle and ambience by 3–6 dB** while the cook speaks (quick dip of ~15–30 ms, smooth recovery of ~200–350 ms) so the sizzle blooms back naturally during pauses between lines.
    * Aim for the voice to sit comfortably **6–10 dB** clearly above the continuous background bed during spoken phrases.
* **Pass cue:** Every word of the casual voiceover is effortless to follow at low-to-medium phone-speaker volume with background noise around you, while the skillet still sizzles appetizingly in the gaps.

### P3 — Redesign the `00:00.0` Opening Frame
* **Why it fails on phones:**
  * Viewers scrolling a feed often hit autoplay unexpectedly on earbuds or high volume. A **full-scale boom at `00:00.0` with no visual cause** triggers an immediate flinch, mute, or swipe-away in the first half-second.
  * Deep boom energy drains headroom right at the top of a 20-second clip, clamping the limiter down early and skewing overall perceived loudness—while barely reading as "heavy" on small phone speakers.
* **Concrete direction:**
  * **Delete the full-scale pre-action boom at `00:00.0`.**
  * Open gently across the first **100–300 ms** with a subtle, inviting natural cue—light kitchen room tone, a softly rising burner/flame whoosh, or the opening syllable of the hook—using at least a **10–30 ms anti-click fade-in** (longer if easing ambience in).
  * **Time the impact strictly to picture:** place the pan-contact sound on the exact frame the cast-iron skillet hits the burner grate.
  * Shape that contact sound to feel **heavy and metallic on a phone** rather than cinematic sub-bass: focus weight in the **90–140 Hz** upper-bass zone plus a crisp mid/high iron clink, sitting clearly under peak (roughly **-6 to -10 dB** below full scale) so it never rattles earbuds or overpowers the voiceover.
* **Pass cue:** Starting the Reel unexpectedly at normal-to-high volume on earbuds feels inviting and tactile—never startling—and the sound lands right as iron touches the grate.

### P4 — Tame Piercing 3–5 kHz Metal Spatula Scrapes
* **Why it fails on phones:**
  * Human hearing peaks sharply around **2.5–5 kHz**, and tiny phone speakers intentionally emphasize that upper-mid band to sound loud.
  * Raw metal-on-cast-iron scrapes concentrate narrow, ringing energy right at **3–5 kHz**, turning a crisp cooking cue into an ear-stabbing screech.
  * Even brief harsh spikes slam limiters, causing audible momentary dips across the rest of the mix.
* **Concrete direction:**
  * **Use targeted dynamic attenuation instead of dulling the whole track:** only pull down the **3–5 kHz** band when a scrape spikes above the normal sizzle level (typically **4–8 dB** of momentary reduction on the ringing spike). That leaves butter crackle open and bright between scrapes.
  * **Trim the worst moments directly:** lower clip gain by **3–6 dB** on individual jarring scrapes and gently soften just the sharpest initial attack edge. If a scrape is accidental and visually non-essential, trim or swap it for a cleaner slide.
* **Pass cue:** The spatula still unmistakably sounds like real metal on cast iron, but you can listen comfortably on earbuds and bare phone speakers without wincing.

### P5 — Reset Export Loudness, True Peak & Transient Punch (Final Pass)
* **Why it fails after posting to Reels:**
  * **Two stacked causes** create the squashed, lifeless post-upload result:
    1. **Over-limiting (`-7.8 LUFS` integrated):** That is **~6.2 dB hotter** than the common ~`-14 LUFS` social/streaming delivery benchmark. Packing a 20-second voice-and-transient clip that tightly requires heavy limiting that flattens natural contrast between soft room tone, voice, and crisp sizzle snaps. Once Reels applies loudness adjustment and delivery processing, there is no transient "pop" left—it simply sounds quieter *and* flatter than a more dynamic mix.
    2. **True-peak overshoot (`+0.6 dBTP`):** Standard peak meters only measure individual digital samples; **true peak** accounts for reconstructed wave peaks occurring *between* samples during playback and lossy re-encoding. Reels re-encodes uploads into lossy audio (such as AAC), which commonly pushes peaks another **0.5–1.5 dB higher**. Starting at `+0.6 dBTP` guarantees clipping and distortion during encoding and phone playback, blurring crisp crackles, iron hits, and voice consonants into dull, smeared mush.
* **Concrete direction:**
  * **Back off master limiting and loudness maximization** so transients (pan clink, butter pops, crisp consonants) keep visible and audible breathing room instead of hitting a flat wall.
  * **Target ~`-14 LUFS` integrated** across the 20.0-second export. Check the clip by ear: it should sound cohesive and steady without ever sounding pinned, breathless, or pumped. *(Note: platforms do not publish a single guaranteed loudness target, so treating `-14 LUFS` as your anchor balances strong mobile loudness with clean dynamics.)*
  * **Enforce a true-peak ceiling of `-1.0 dBTP`**—or **`-1.5 dBTP`** for extra safety margin against lossy AAC reconstruction overshoot.
  * Rely on clean P1–P4 cleanup rather than pushing the final limiter harder: with sub rumble, harsh scrapes, and the `00:00.0` boom removed, the final mix will naturally read louder, clearer, and punchier *even at a lower measured LUFS*.
* **Pass cue:** After uploading, the Reels playback keeps nearly the same crisp transient snap, sizzle sparkle, and forward voice clarity as your local export—no crunchy distortion on bright crackles, no dull pumping.

---

## Target Delivery Spec (20.0 s Reel)

| Parameter | Current | Target Starting Point |
| :--- | :--- | :--- |
| Integrated loudness | `-7.8 LUFS` | **`-14.0 LUFS`** (±0.5 LU) |
| True-peak ceiling | `+0.6 dBTP` | **`-1.0` to `-1.5 dBTP`** |
| Opening frame (`00:00.0`) | Full-scale pre-action boom | Gentle fade-in (10–30 ms+); mid-focused hit synced to burner contact |
| Low-end safety roll-off | Uncontrolled sub rumble | **60–80 Hz** gentle master cut; **120–180 Hz** on sizzle/ambience; **80–100 Hz** on voice |
| Stereo / mono stability | 12 ms delay + inverted reverb | Zero Haas/polarity inversion; positive correlation; full mono weight |
| Voiceover vs. kitchen bed | Masked by drone/rumble | **6–10 dB** clear voice margin; **3–6 dB** gentle ducking on bed while speaking |
| Spatula scrapes (3–5 kHz) | Uncontrolled piercing spikes | Dynamically tamed **4–8 dB** only during scrape peaks |

---

## Pre-Publish Phone QA Checklist

1. **Mono fold-down check:** Play the entire 20.0 s mix in mono—butter sizzle stays rich, warm, and present with no hollow phase shift.
2. **Startle check (`00:00.0`):** Hit play cold on earbuds/headphones at comfortable music volume—no flinch or reflex grab for the volume button; pan hit lands cleanly on picture.
3. **Bare phone speaker test:** Play directly out of a phone speaker at both **quiet** and **loud** levels, ideally in a lightly noisy room—every casual voiceover word stays clear, iron hits sound solid, and spatula scrapes do not pierce.
4. **Local vs. lossy encoding check:** Audition a lossy AAC export alongside your uncompressed master—check crisp butter pops and speech consonants for fizz, smear, or added peak clipping before posting.
5. **Test post check:** Upload privately/unlisted first and compare against the local file at matched loudness; confirm transient snap and sizzle texture survive Reels processing.
