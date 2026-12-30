Studio monitors forgive problems that phone playback magnifies: wide stereo spacing hides phase errors, full-range bass creates warmth that masks harsh upper mids, and loud local playback disguises over-limiting.

Below is a prioritized polish brief for your **20.0-second vertical Reel**, ordered by **working sequence** so each upstream fix clears phase errors, mud, and peak spikes before you set final loudness.

---

### Priority Matrix

| Priority | Issue | Severity | Why Fix in This Order | Target Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **P1** | 12 ms Haas delay & phase-inverted reverb | Critical | Cannot judge tone, balance, or sizzle level on a phone until mono holds together | Full, crisp butter sizzle that sounds virtually identical in stereo and mono |
| **P2** | Sub-bass rumble & range-hood fan drone | Critical | Removing unused low end and steady mud instantly recovers headroom and voice clarity | Casual voiceover stays effortless to follow; no hidden bass pumping |
| **P3** | `00:00.0` full-scale bass boom | Critical | Biggest scroll-away trigger and opening peak spike | Inviting opening ramp-in; grounded cast-iron thud synced to actual contact |
| **P4** | Piercing `3–5 kHz` metal spatula scrapes | High | Directly hits peak ear sensitivity and phone speaker emphasis | Tactile utensil realism with zero harshness or flinch |
| **P5** | `-7.8 LUFS` / `+0.6 dBTP` master & Reels squashing | Critical | Must be rebuilt *last* on the cleaned, headroom-recovered mix | Clean, punchy transients that survive upload transcoding and loudness matching |

---

### P1 — Fix Stereo-to-Mono Breakdown (12 ms Haas Delay & Inverted Reverb)

- **Why it fails:**
  - On spaced monitors, a `12 ms` delay between left and right tricks your ears into hearing extra width. When a phone sums left and right to **mono**, that delayed copy interferes with the dry signal and creates severe **comb filtering**: deep cancellation notches start at **41.7 Hz** and repeat every **83.3 Hz** (`41.7, 125, 208.3 Hz…`) — roughly **96 alternating peaks and hollow notches across 2–10 kHz**, right where butter sizzle lives.
  - A **phase-inverted (180°) reverb** cancels toward silence when summed to mono (`L + (-L) = 0`). Instead of lush kitchen space, mono playback strips the reverb tail away, leaving the sizzle dry, thin, and metallic.
- **Concrete fix:**
  - Remove the `12 ms` Haas delay from the sizzling butter and kitchen ambience completely.
  - Remove the polarity inversion from the reverb.
  - Anchor the core **butter sizzle dead center in mono** so its crisp crackle holds its full body on a single phone speaker.
  - If you still want gentle width on headphones, blend in a *small*, **in-phase** stereo room ambience or early-reflection texture—or pan genuinely *different* organic details slightly left and right (never delayed copies of the same sound). Keep overall stereo correlation strongly positive (well above `0`, ideally `+0.5` to `+1.0`).

---

### P2 — Remove Sub-Bass Rumble & Calm the Range-Hood Fan Drone

- **Why it fails:**
  - Most phone speakers roll off sharply below roughly **150–250 Hz**. Deep **sub-bass rumble** (`<80–100 Hz`) is mostly unheard on a phone, yet it still eats digital headroom, pushes limiters into pumping the whole mix, and makes tiny drivers buzz or rattle.
  - The **range-hood fan drone** is worse for clarity: its steady low hum harmonics and broadband rushing airflow (`~150–800 Hz`, plus hiss extending into `1–3 kHz`) sit squarely inside both the phone speaker's usable range *and* the cook's casual voiceover range. Stacked in mono, it buries speech.
- **Concrete fix:**
  - Apply clean **low-cut (high-pass) filtering** to clear unused low end: around `80–120 Hz` on the voiceover and kitchen ambience, up to `120–150 Hz` on the sizzle layer so it stays airy rather than muddy, and a gentle `60–80 Hz` safety low-cut on the final master if there is no intentional musical sub-bass.
  - Reduce the **fan drone naturally** with gentle steady-noise reduction (targeting both airflow hiss and any fixed motor-hum pitches). Aim for roughly **6–12 dB** of reduction—stop before the ambience turns watery or robotic.
  - Carve a broad, gentle **low-mid dip (`~180–500 Hz`)** in the ambience/fan layer to make room for the cook's natural chest tone.
  - Add smooth **automatic ducking** so the kitchen bed eases down **4–8 dB** whenever the cook speaks and breathes naturally back up during pauses. Smooth the voiceover dynamics lightly and add only a modest presence lift (`~1.5–3.5 kHz`) if consonants still need help cutting through.

---

### P3 — Replace the `00:00.0` Startling Boom & Sync the Pan Impact

- **Why it fails:**
  - Reels auto-play mid-scroll, often right after quiet clips or in quiet rooms. A full-scale boom on frame `00:00.0` acts like a jump-scare that triggers reflexive mute or swipe-away.
  - Visually, the impact arrives *before* the pan touches the burner, breaking realism.
  - Technically, a full-scale bass hit consumes headroom right as the clip begins—driving dynamics processing hard into the opening words—while phone speakers cannot reproduce deep sub-bass cleanly.
- **Concrete fix:**
  - **Delete** the full-scale bass impact boom at `00:00.0`.
  - Open with a short, inviting **80–200 ms fade-in** into soft room tone or a quiet, natural cue (such as a light burner click/whoosh or the cook's relaxed breath before speaking) so viewers ease in rather than flinch.
  - Trigger the skillet impact on the **exact visual frame** where iron meets the grate. Build its weight where phone speakers can actually carry it: upper-bass/low-mid cast-iron thud (**150–300 Hz**) plus a brief metallic contact ring (**600–1200 Hz**), rather than deep sub-bass (`<80 Hz`).
  - Keep that pan-drop peak controlled well beneath the master ceiling (roughly **-6 to -4 dBTP** in context) so it feels tactile and heavy without startling the listener.

---

### P4 — Tame Piercing `3–5 kHz` Metal Spatula Scrapes

- **Why it fails:**
  - Human hearing is physically most sensitive around **3–4 kHz**, and tiny phone speakers strongly emphasize the **2–5 kHz** band without deep bass to balance it out. What reads as "crisp kitchen realism" on studio monitors turns painfully shrill on a phone and stabs directly over spoken words.
- **Concrete fix:**
  - Do **not** darken the entire mix permanently—that will dull the butter sizzle and voiceover. Instead, apply **momentary/dynamic attenuation** focused at **3–5 kHz** (roughly **4–8 dB** of pullback as needed) *only when the metal spatula scrapes the iron*.
  - Gently soften the sharpest instantaneous scrape clicks so transients feel natural rather than needle-like.
  - Keep the appetizing higher **sizzle sparkle** (roughly **6–12 kHz**, airy and smooth) and light pan-touch body (**200–400 Hz**) intact so the food still sounds vivid and mouthwatering.

---

### P5 — Rebuild Loudness, True-Peak Headroom & Upload Delivery

- **Why it fails (and why Reels sounds squashed):**
  - At **-7.8 LUFS integrated**, your master is **6.2 dB hotter** than the **-14 LUFS** range that Reels feed playback typically normalizes toward (Meta does not publish a strict official LUFS spec, but platform testing consistently centers around `-14 LUFS`). Reaching `-7.8 LUFS` already forced your limiter to flatten transient punch before you ever uploaded. When playback turns that over-compressed track down to match surrounding content, it loses punch and sounds smaller and flatter than a cleaner, more dynamic mix at `-14 LUFS`.
  - At **+0.6 dBTP**, your export is **1.6 to 2.1 dB over** safe delivery headroom. A positive true-peak reading happens *between* discrete digital samples during playback reconstruction—even if a standard peak meter looks fine at `0.0 dBFS`. When Instagram transcodes your upload to lossy audio (AAC), those inter-sample overs clip, smear transients, and add subtle grit that turns into obvious squashing and harshness on phone speakers.
- **Concrete fix:**
  - After completing P1–P4, back off heavy master limiting so transients breathe again.
  - Target **-14 LUFS integrated** (working window roughly **-14 to -13 LUFS**). Keep the 20-second **loudness range** naturally steady (around **4–8 LU**) so casual speech remains readable in noisy environments without turning the clip into a flat brick.
  - Set a strict **true-peak ceiling of -1.0 dBTP** (prefer **-1.5 dBTP** for extra margin against lossy AAC peak overshoot).
  - Export the upload master with **high-bitrate stereo AAC-LC (192–320 kbps, 48 kHz)** to minimize compounding compression loss when Reels re-encodes down to lower streaming bitrate.

---

### Target 20.0-Second Sound Arc

- **`00:00.0 – 00:00.25`:** Clean, gentle fade-in on natural kitchen air—no boom, no click.
- **Pan-to-burner contact frame:** Grounded iron thud (`150–300 Hz` body + brief `600–1200 Hz` ring), controlled peak, zero sub-bass slam.
- **Body (sear & casual voiceover):** Center-anchored crisp butter sizzle, quieted fan bed gently ducked `4–8 dB` under speech, dynamic `3–5 kHz` smoothing strictly on spatula scrapes.
- **`00:19.7 – 00:20.0` (loop handoff):** Gentle natural decay or brief `50–150 ms` fade-out so the Reel loops smoothly back to `00:00.0` without an abrupt cut or transient pop.

---

### Final Phone-First Acceptance Checklist

1. **Mono toggle check:** Switch the finished mix back and forth between stereo and mono—the butter sizzle must stay full, centered, and tonally stable with no hollow thinning or sudden volume drop.
2. **Bare phone speaker test:** Play on a phone at **40–50% volume**, held at arm's length in a slightly noisy room. Confirm every word of the casual voiceover is effortless to catch and spatula scrapes never make you wince.
3. **Headphones sanity check:** Confirm no watery noise-reduction artifacts, no audible ducking "pumping," and realistic cast-iron weight without muddiness.
4. **Meter check:** Verify final export reads around **-14 LUFS integrated** and **≤ -1.0 dBTP** (ideally `-1.5 dBTP`).
5. **Private upload test:** Post as a private/test Reel and A/B the uploaded playback directly against your local master at matched volume to confirm transient snap and clarity survived platform transcoding.
