# Polish Brief: 20.0-Second Cast-Iron Skillet Reel

**Core diagnosis:** The mix was built for full-range studio monitors playing loud in stereo, where deep bass feels weighty, dense limiting sounds big, and wide stereo tricks feel immersive. Phones reverse all three assumptions: they play back **smaller, quieter, often summed to mono, with limited bass, boosted upper-mids, and lossy platform re-encoding**.

Execute the fixes **in the order below**—clearing the opening boom, phase issues, rumble, and harsh spikes first frees up the headroom and clarity needed so the final loudness pass stays light and punchy.

---

## Priority Overview

| Priority | Issue | Primary Failure on Phones | Fix Direction |
| :--- | :--- | :--- | :--- |
| **P1** | `00:00.0` full-scale bass boom | Startles viewers into muting/scrolling; slams limiters on frame 1; fights the visual | Remove pre-contact boom; fade in cleanly; time a restrained thud to pan contact |
| **P1** | 12 ms Haas delay + polarity-inverted reverb | Collapses to hollow, thin, phasey sizzle in mono | Remove both widening tricks; anchor sizzle in mono center; rebuild subtle natural width |
| **P2** | Sub-bass rumble & range-hood fan drone | Wastes headroom, triggers speaker/feed pumping, masks casual voiceover | Roll off deep lows, trim fan hum, duck kitchen bed beneath speech |
| **P2** | Piercing 3–5 kHz metal spatula scrapes | Painfully sharp at ear-canal peak sensitivity on phone speakers | Dip individual scrapes and soften 3–5 kHz dynamically while keeping higher crackle |
| **P3** | `-7.8 LUFS` / `+0.6 dBTP` + post-upload squash | Transcode clipping, ~6 dB feed turn-down, flat lifeless transients | Back off final limiting; restore natural peaks; export near `-14 LUFS` / `-1.0 to -1.5 dBTP` |

---

## P1 — Fix First: Structural Failures

### 1. Opening-Frame Bass Impact Boom (`00:00.0`)
- **Cause & why it fails:** A full-scale low-frequency hit on frame `00:00.0`—before the pan even touches the burner—creates three failures at once:
  1. It **breaks visual trust** (a loud slam with no physical cause on screen).
  2. It **triggers the scroll-past reflex** when viewers unmute mid-feed.
  3. It **forces the limiter (and phone/platform playback processing) to clamp down immediately**, squashing the crucial first second of the hook. On small speakers that cannot reproduce deep sub-bass, the boom also turns into an ugly thud or click rather than cinematic weight.
- **Concrete fix:**
  - **Delete the full-scale bass boom from `00:00.0`.**
  - Start frame `00:00.0` with a tiny **10–30 ms smooth micro-fade** (prevents any digital click without delaying the start) into natural, approachable kitchen air—or open right into the cook's first casual line or warm butter sizzle.
  - **Move the impact to the exact frame the pan hits the burner**, and replace the sub-boom with a realistic, controlled cast-iron settle/clink carrying modest **upper-bass warmth (~100–200 Hz)** instead of deep sub-bass. Keep it tucked comfortably below the voiceover level.
  - Add a **brief smooth taper across the final moments before `00:20.0`** so the Reel loops back to `00:00.0` seamlessly without a pop or hard restart.

### 2. Hollow, Thin Sizzle in Mono (12 ms Haas Delay & Phase-Inverted Reverb)
- **Cause & why it fails:**
  - A **12 ms copy-and-delay (Haas effect)** sounds wide in stereo, but when left and right combine into a mono phone speaker, identical peaks and troughs cancel repeatedly across the entire frequency range—creating evenly spaced **comb-filtering notches** starting around **42 Hz** and repeating every **~83 Hz** (42, 125, 208, 292 Hz, and straight up through the sizzle highs). That turns rich, crisp butter crackle into a hollow, metallic, tinny hiss.
  - **Phase-inverted reverb** means left and right are opposite polarity, so when summed to mono they **directly cancel each other out**, draining the room warmth and "air" right out of the track.
- **Concrete fix:**
  - **Remove the 12 ms delay completely** from the butter sizzle and kitchen ambience.
  - **Remove all polarity/phase inversion** from the reverb return so left and right reinforce rather than cancel in mono.
  - **Anchor the primary butter sizzle dead-center (mono)** as an intimate, full-bodied foreground texture. It should carry the entire skillet feel on a single phone speaker.
  - If you want gentle stereo width for headphone viewers **without risking mono collapse**:
    - Use a real stereo kitchen recording, **or** layer two slightly different, naturally occurring moments of sizzle softly left and right (real variation does not comb-filter like a delayed copy).
    - Keep reverb **very short, tight, and subtle** (like a real home kitchen), rolling off its low rumble and overly sharp highs so it adds closeness instead of wash.
  - **Golden rule:** Mix the sizzle and voiceover to sound rich in mono first; treat stereo width as a subtle headphone bonus, never the foundation.

---

## P2 — Fix Second: Clarity & Ear Comfort

### 3. Sub-Bass Rumble & Range-Hood Fan Drone Masking the Voiceover
- **Cause & why it fails:** Phone speakers physically roll off deep bass (most usable clarity starts well above the sub range), so you never hear the deep rumble as "weight"—yet it still **steals headroom, pushes your export limiter harder, inflates loudness measurements, and triggers speaker-protection ducking**. Meanwhile, the range-hood fan's hum and low-mid whir spill directly into the same range as the cook's lower vocal tone, making casual speech sound muddy and buried.
- **Concrete fix:**
  - **Roll off unneeded low end (high-pass filtering):**
    - **Voiceover:** Gently trim below **~80–100 Hz** to remove thumps/handling noise while keeping natural speaking warmth.
    - **Sizzle & kitchen ambience:** Roll off more firmly—around **100–150 Hz** on general kitchen beds, and up to **180–250 Hz** on pure butter-sizzle layers where no thud is needed.
    - **Overall mix:** Remove non-musical sub-rumble below **~30–40 Hz**. (If the pan needs audible "heft" on phones, lean on clean **120–250 Hz** warmth rather than deep sub-bass.)
  - **Reduce the range-hood fan drone gently:**
    - Target the steady tonal hum (typically **50/60 Hz and 100/120 Hz** harmonics) and any steady whir in the **~200–600 Hz** band with subtle reduction—just enough to clear the haze without creating robotic or underwater artifacts. Keep a trace of real room tone so the kitchen stays believable.
  - **Separate speech from background dynamically:**
    - Smoothly **dip (duck) the ambience and heavy sizzle bed by ~4–6 dB** whenever the cook speaks, letting it bloom gently back up during brief no-talk showcase moments.
    - Carve a light pocket in the **~250–500 Hz** low-mids of the kitchen bed while the voiceover is active so words stay crisp without forcing you to make the voice painfully loud.
  - **Keep the casual voiceover even:** Apply gentle volume leveling so quiet end-of-sentence words never drop under the skillet, and add at most a mild clarity lift around **~1.5–3 kHz**—staying **below** the harsh spatula zone.

### 4. Piercing Metal Spatula Scrapes (3–5 kHz)
- **Cause & why it fails:** Human ears are naturally most sensitive right around **2–5 kHz**, and phone speakers deliberately emphasize **~1–5 kHz** to make speech clear without bass. What sounded like "crisp stainless detail" on balanced studio monitors turns into a painful, icy screech held a foot from a viewer's face—especially when heavy limiting lifts soft moments closer to the peaks.
- **Concrete fix:**
  - **Start with manual clip-level dips on the worst moments:** In a 20-second Reel, there are only a handful of spatula-on-iron contacts. Dipping those sharp scrapes by **3–6 dB** (or softly rounding just the sharp initial attack) removes the pain far more naturally than dulling the entire clip.
  - **Soften 3–5 kHz dynamically:** Apply gentle level-triggered dipping centered on the exact screech frequency **only while the scrape spikes**. That lets the rest of the butter sizzle and voice stay lively.
  - **Use a light static dip (~2–4 dB) only if the whole pan rings harshly.** Keep the appealing, airy butter crackle **higher up (~6–10 kHz)** intact, checking that those top highs stay silky rather than fizzy after platform encoding.
  - **Assign clear high-end roles so layers stop colliding:**
    - Voiceover intelligibility: **~1.5–3 kHz**
    - Tamed metal scrape zone: **~3–5 kHz** (controlled)
    - Crispy butter sizzle shimmer: **~6–10 kHz** (gentle, clean)

---

## P3 — Fix Third: Transients, Headroom & Platform Translation

### 5. Over-Loud Export (`-7.8 LUFS` / `+0.6 dBTP`) & Post-Upload Squashing
- **Cause & why it fails:** Two compounding effects destroy your transient punch after posting:
  1. **Heavy pre-export limiting + platform turn-down:** Pushing the mix to **`-7.8 LUFS`** requires shaving off natural peak-to-average contrast (transients). On loud studio monitors, density feels "punchy." When Instagram turns a hot upload down to match typical feed loudness (commonly around **-14 LUFS**—a **~6 dB** drop; exact platform playback behavior varies by device and app version), the volume advantage disappears and only the flat, squashed texture remains.
  2. **True-peak clipping into lossy encoding:** At **`+0.6 dBTP`**, peaks already exceed digital full scale *between* digital samples. When Reels transcodes the audio to a lossy format (such as AAC) and a phone converts it to analog, those overshoots clip and smear into distortion—worst on sharp sizzle bursts and metal clinks. Any extra loudness/protection limiting in playback then ducks the whole track around the dense low end.
- **Concrete fix:**
  - **Back off final limiting substantially** once P1 and P2 are fixed. Let sharp, brief transients (pan settle, crisp butter pop, consonant clarity) breathe naturally instead of pressing every moment to the ceiling.
  - **Aim for `-14 LUFS integrated`** (a healthy window of **`-14 to -16 LUFS`** works well if you want extra dynamic snap) so your Reel lands comfortably near typical social-feed playback without heavy turn-down.
  - **Set a true-peak ceiling of `-1.0 dBTP` maximum—`-1.5 dBTP` preferred** for extra safety against lossy-transcode overshoots on bright, spiky sizzle sounds.
  - **Why this will sound *punchier* than `-7.8 LUFS`:** Once the feed matches overall loudness, a mix with intact peak contrast lets the pan settle, speech consonants, and butter crackle snap cleanly above the bed, whereas a brick-walled mix feels dull and pressed flat.

---

## 20.0-Second Sound Flow Guide

| Window | Sound Direction |
| :--- | :--- |
| **`00:00.0–00:00.3`** | Clean 10–30 ms micro-fade into light kitchen air (or gentle opening voice/sizzle). **No bass boom.** |
| **Pan-to-burner contact** | Controlled, realistic cast-iron clink with modest ~100–200 Hz warmth—never full-scale sub-bass. |
| **Voiceover moments** | Centered casual speech clearly on top; fan-reduced ambience and sizzle dipped **4–6 dB** underneath. |
| **Spatula contact moments** | Individual scrapes hand-dipped **3–6 dB** / dynamically softened around **3–5 kHz**; butter sparkle intact above ~6 kHz. |
| **No-talk sear beats** | Centered, mono-solid butter sizzle swells up smoothly for tactile payoff without pushing the limiter hard. |
| **`~00:19.5–00:20.0`** | Brief, smooth fade/taper on lingering room tone so the loop back to `00:00.0` feels effortless and click-free. |

---

## Target Export Summary

| Metric / Aspect | Current | Target Direction | What You Should Hear |
| :--- | :--- | :--- | :--- |
| **Integrated Loudness** | `-7.8 LUFS` | **`-14 LUFS`** (or `-14 to -16 LUFS`) | Matches feed volume cleanly with live, snappy peaks |
| **True Peak** | `+0.6 dBTP` | **`-1.0` to `-1.5 dBTP`** | Zero crackle or metallic smear after Reels re-encoding |
| **Opening (`00:00.0`)** | Full-scale bass boom | Smooth micro-fade; contact-synced clink | Inviting start; viewers unmute without flinching |
| **Stereo / Mono Sizzle** | 12 ms delay + inverted reverb | Center-anchored sizzle; phase-coherent room | Full, crisp crackle in mono; subtle width on headphones |
| **Low End & Fan** | Heavy sub rumble + drone | Cleaned lows; reduced hum; ducked bed | Clear, relaxed voiceover with zero speaker pumping |
| **Metal Spatula (3–5 kHz)** | Piercing spikes | Hand-dipped + dynamic softening at 3–5 kHz | Tactile kitchen realism with no ear fatigue |

---

## Final 4-Step Verification Check (Before Publishing)

1. **Mono fold-down check (quiet & moderate volume):** Listen in mono. The butter sizzle should keep its full, crisp body (never hollow or distant), every word of the voiceover should read effortlessly, and no ambience should vanish.
2. **Real phone speaker test:** Play on a phone at **30–50% volume** (casual scrolling) to confirm voice clarity, then at **80–90% volume** to catch any remaining spatula glare or speaker rattle. Do a brief headphone check to confirm the stereo field feels natural and intimate.
3. **Cold-start scroll test:** Pause, put the phone down, look away, and hit play from `00:00.0` at medium volume. If you flinch or reach for volume down, soften the opening further.
4. **Private round-trip upload test:** Post as a private/draft/test Reel first and compare the **live Reels playback** back-to-back with neighboring Reels in your feed and your local master. Confirm transients still snap, top-end sizzle has no fizzy distortion, and loudness sits right in pocket.
