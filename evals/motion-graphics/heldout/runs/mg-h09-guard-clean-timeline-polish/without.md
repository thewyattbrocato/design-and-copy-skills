**Short verdict:** Push back on "jazz it up"—the brand instinct is right, and flashy motion would actively hurt an independent bookstore app. **But the stakeholder's gut is pointing at a real issue:** the teaser reads as plain not because it lacks effects, but because **~78% of the 14 seconds is dead static hold**, the micro-craft inside each transition is unspecified, and there are two small frame-math gaps in the sheet.

---

### 1. Frame-Math & Pacing Audit (30fps, 420f = 14.0s)

| Shot | Range | Active motion | Dwell / Drift | Clean static hold | Issues |
|---|---|---|---|---|---|
| 1. Cover card | f0–f90 (3.0s) | 14f rise (0.47s) | 8f drift (f82–f90) | **68f (2.27s)** | Sheet says "holds cleanly 76f" *and* "drift at f82"—those overlap by 8f (`14 + 76 = 90`, not `82`). Copy entrance is unspecified. |
| 2. Preorder UI | f90–f210 (4.0s) | 10f* + 16f arc + 4f press = 30f (1.00s) | 8f dwell (0.27s) | **82f (2.73s)** | **10f unaccounted for** (`16 + 8 + 4 + 82 = 110`, not `120`). Assuming f90–f100 is the post-cut upward deceleration settle, write it in explicitly. |
| 3. Map pin | f210–f330 (4.0s) | 18f expand (0.60s) | — | **102f (3.40s)** | Math checks out, but **3.4s completely frozen** on a 14s teaser feels stalled or buffered. |
| 4. End lockup | f330–f420 (3.0s) | 16f settle (0.53s) | — | **74f (2.47s)** | Math checks out. Poster at f360 is 14f past settle (crisp, zero blur). |

\*Assumes the missing 10f is the post-cut upward settle; if it's extra hold instead, static holds jump to 336f (80%).

- **Totals (current sheet):** `86f` active motion (2.87s / **20.5%**) + `8f` dwell (0.27s / **1.9%**) + **`326f` static holds (10.87s / 77.6%)**.
- For a calm, editorial teaser, quiet is good—frozen isn't. Most viewers finish reading 3–4 words in ~1.2–1.5s, so 2.3–3.4s holds make the piece feel closer to a slideshow than a product teaser.

---

### 2. What to Keep (Don't Let "Jazz It Up" Ruin These)

- **Locked `#F7F4EE` warm cream ground** — Reads like uncoated book paper, keeps cover art dominant, avoids generic SaaS flash.
- **Velocity-matched upward cut at f90** — Feels like real card/scroll physics instead of a slide transition.
- **Cursor choreography (`16f` arc, `8f` dwell, `4f` press)** — Natural, believable timing (`533ms` travel, `267ms` eye-pause, `133ms` click).
- **Pickup-badge-to-map match cut (`18f`)** — Your strongest storytelling move: it physically connects the digital preorder to a neighborhood pickup.
- **Muted readability + reduced-motion still + quiet end lockup** — Right accessibility and social-autoplay instincts.

**Explicitly skip:** bounce/overshoot springs, confetti/sparkles on "Reserved," camera zooms, gradient/blob backgrounds, glitch/whip cuts, and kinetic word-by-word slams. All of those would make Loomis Books look cheaper and less trustworthy.

---

### 3. What to Actually Change (Ranked)

1. **Trim the dead air—don't add noise.**
   - **Recommended (tighten to 10.5s / 315f):**
     - **f0–f60 (2.0s):** 14f rise → **38f clean hold** (1.27s) → 8f ease-in drift (f52–f60).
     - **f60–f156 (3.2s):** 10f post-cut ease-out settle (f60–f70) → 16f cursor arc → 7f dwell → 4f press → 10f badge morph + check draw → **49f hold** (1.63s).
     - **f156–f240 (2.8s):** 18f badge-to-map expand → 20f staggered detail settle (below) → **46f clean hold** (1.53s).
     - **f240–f315 (2.5s):** 16f settle to lockup → **59f quiet end hold** (1.97s).
     - Result: active motion + quiet secondary beats climb from ~21% to **~37%** (116f) while keeping every read comfortable and unhurried.
   - **If 14.0s (420f) is locked** (fixed ad slot or audio cue), don't leave 102f static on Shot 3—spend those ~3.5s on **one extra quiet narrative beat**: either a quick shelf/book-cover swap before clicking, or staggered store pickup details appearing in Shot 3 (address, pickup window, *"Held at the counter — no box"*).

2. **Add tactile micro-craft inside the moves you already have.**
   Right now the sheet describes moving rectangles. Adding subtle physical weight is what separates "editorial and alive" from "wireframe":
   - **Shot 1 (card):** Soft warm shadow settling onto the paper ground as the card lands; clarify whether `'Reserve local releases'` is present at f0 (best for scroll-stop) or enters with a tiny 4–6f offset.
   - **Shot 2 (press → reserved):** Avoid a hard swap. Give the button a subtle compress/release during the 4f press (e.g., scale down slightly, crisp ink shift), then morph the pill width smoothly over ~10f while a small check stroke draws in.
   - **Shot 3 (map confirmation):** Don't expand straight into a dead static map. Stagger light neighborhood street lines fading/drawing in, drop the pin a few frames *after* the badge finishes expanding, and give it **one** slow, low-opacity ring pulse that settles completely—no looping beacon.
   - **Shot 4 (end settle):** Specify the actual mechanic behind *"clean settle."* Collapsing the map pin into the wordmark anchor or doing a soft vertical handoff ties the piece together far better than a generic crossfade.

3. **Check the poster frame and `prefers-reduced-motion` still.**
   - Technically, **f360 is well-timed** (14f after the f346 settle, so nothing is mid-move).
   - Strategically, it only shows `'Loomis Books — In your neighborhood'`—great for brand recall, weak for telling a first-time viewer *what the app does* before they press play (or if they only ever see the static reduced-motion still). Consider either keeping a small settled book/badge cue inside the end lockup, or picking a poster/reduced-motion still that pairs the preorder card/badge with the wordmark.

4. **Tighten the technical spec.**
   - **Fix the f90 velocity match mathematically:** Specify an ease-in ramp over f82–f90 and an ease-out settle over f90–f100 with matching instantaneous px/frame at f90—otherwise you'll get a visible speed kink right at the cut.
   - **Watch 30fps easing tails:** Unspecified "ease-out" over 14–18f can sub-pixel crawl and look slightly stepped at 30fps. Use a measured curve (e.g., `cubic-bezier(0.22, 1, 0.36, 1)`) and test the exported MP4 rather than trusting a 60fps preview.
   - **Prevent text stretching in Shot 3:** Fade `'Reserved — Pickup Tue'` out in the first ~4–6f of the badge expansion and fade map labels in once the container approaches final size.
   - **Check warm-cream contrast & type tone:** `#F7F4EE` drops contrast slightly faster than pure white, so keep body/secondary UI ink dark enough to hold up muted. Also note that `"plain sans"` on flat cream can read as a SaaS wireframe to stakeholders—if your brand supports it, a literary serif for `'Reserve local releases'` or warm charcoal ink (instead of cold neutral black/gray) adds bookstore warmth without adding motion.
   - **Optional if unmuted / looping:** One soft paper-slide / quiet tap sound adds huge tactile richness for unmuted viewers without touching the visuals; if auto-looping, add a brief soft fade on the end lockup's final 6–8f so it doesn't hard-cut back to Shot 1.

---

### What to Tell the Stakeholder

> "We want to keep the motion quiet so it feels like an independent bookstore, not a flashy app ad—so we're skipping bounces and extra effects. What *did* make it feel plain was holding still too long between beats (nearly 11 of 14 seconds) and flat transitions. We're tightening the pacing and adding small tactile details—paper shadow weight, a real button press and pill morph, and a gently settling map pin—so it feels calm *and* alive."
