**Don't "jazz up" the animation.** The structure already works well for an independent bookstore teaser — adding bounce, whip pans, floating accents, or decorative wipes would fight the calm editorial tone and hurt legibility. Fix two small frame-math gaps, tighten Beat 3's long hold, differentiate the easing slightly by physical weight, and fill a few missing delivery/QA specs instead.

*(Assuming muted-first web/social delivery at 30 fps on ones; aspect ratio, viewing device, and audio plan weren't specified.)*

---

### What already works (keep as-is)

- **Locked `#F7F4EE` stage ground** across every frame prevents 1-frame white/black seam flashes.
- **Exact integer 30 fps grid** (`f0`, `f90`, `f210`, `f330`, `f420`), summing cleanly to `420f` (14.0 s) with zero fractional cut times.
- **Velocity-matched upward cut at `f90`** (`f82–f90` continuing upward into Beat 2) and **match cut at `f210`** (pickup badge → map pin) avoid stop-and-fade slideshow cuts.
- **Cursor mechanics** in Beat 2 hit the right baselines: curved arc (`16f`), pre-click dwell (`8f`, inside 4–10f), and tactile press (`4f`, inside 3–5f).
- **Safety and silent-first posture:** no strobing or red flashes (well under the 3 flashes/sec limit), no idle background wobble during holds, text readable muted, a static reduced-motion still, and a well-placed **`f360` poster** (`14f` into the settled Beat 4 hold).

---

### Ranked findings and concrete fixes

1. **High — Fix two frame-math errors and rebalance holds (`Beat 1–3`)**
   - **Beat 1 (`f0–f90`, 90f):** `14f rise + 76f hold = 90f` double-counts the exit drift. Because upward drift starts at `f82`, the **actual clean still hold is `68f` (`f14–f82`, 2.27 s)** followed by an **`8f` lead-out (`f82–f90`)** — still plenty of time to read *"Reserve local releases"*, just fix the sheet.
   - **Beat 2 (`f90–f210`, 120f):** `16 + 8 + 4 + 82 = 110f` leaves **`10f` (0.33 s) unaccounted for**. If those `10f` are the incoming upward deceleration (`f90–f100`), the cursor takes off immediately with **zero orientation dwell** for viewers to register the preorder screen (aim for ~0.8–1.5 s / `24–45f` before pointer movement).
   - **Beat 3 (`f210–f330`, 120f):** `18 + 102 = 120f` is valid math, but **`102f` (3.40 s) is the longest hold in the teaser** (~24% of the runtime) on a single map pin with no stated copy. Combined with the other holds, ~78% of the clip (`326/420f`, assuming Beat 2's missing `10f` is its incoming settle) is static.
   - **Fix:** Shift one cut (`f210 → f234`, total stays `420f`) to give Beat 2 a real `24f` (0.8 s) orientation dwell and trim Beat 3's hold to `78f` (2.60 s) — and add concise static info on Beat 3 (neighborhood store name / pickup day) so the hold earns its keep. See the compact table below.

2. **High — Add missing delivery and product-demo specs**
   - **Pause/stop control:** Because this self-playing clip exceeds ~5 s (14 s total), pair the web embed with a visible pause/stop control alongside the static reduced-motion fallback.
   - **Mobile readability in Beat 2:** Specify an **enlarged cursor (1.5×–2×)** with subtle shadow/ring and **zoomed framing with comfortable margin** around *Preorder* and the badge, sourced at **2×/4K** so UI text stays sharp.
   - **Seam definitions:** Confirm the **bounding box and screen anchor match tightly** across `f209 → f210 → f211` (badge → map container), and state explicitly how Beat 3 exits to Beat 4 at `f330` (an **intentional straight cut** snapped to the grid is cleanest — if crossfading, keep Beat 3 at 100% underneath so combined opacity never dips). Align the wordmark near where the map pin rested for eye-trace continuity.
   - **Opening frame safety:** Confirm `f0` has the book cover card and *"Reserve local releases"* already visible/opaque (40px low, not faded from 0%) so the video never opens on a blank cream frame.

3. **Medium — Differentiate curve profiles by weight (instead of uniform "ease-out")**
   - Beats 1–4 currently sit in a narrow `14–18f` band with generic ease-out. Keep the **same restraint**, but vary spacing by role so the clip feels tactile instead of uniform:
     - **Card rise (`f0–f14`, medium graphic):** Strong ease-out with optional tiny contact-shadow tightening on landing.
     - **Click + badge switch (`f148–f152`):** Show a visible hover state during the `8f` dwell, press compression to ~85–90% over `4f` (optional subtle expanding ring), and snap the badge to *'Reserved — Pickup Tue'* in **`1–3f`** — never a slow fade.
     - **Map expansion & pin (`18f`):** Use a brisker expansion curve for the surface morph; if there's one subtle "lively" moment worth adding without clutter, let the **pin drop with brief gravity acceleration and a tight `2–3f` damped settle** (zero rubbery bounce).
     - **Wordmark settle (`16f`):** Calm, linear-tail-trimmed editorial settle — no overshoot.
   - **Motion blur & cadence:** Keep **motion blur off (`0°`)** on UI screens, cursor text, and holds so small type stays crisp; apply light blur only on the brief `f82–f100` vertical velocity-match sweep if it visibly steps at 30 fps. **30 fps on ones** is the right baseline (only step up to 60 fps if the cursor arc or sweep looks juddery on phone tests).

4. **Low — Confirm poster trade-off and post-export QA**
   - **`f360` poster** is cleanly settled (`14f` into Beat 4's end hold). If the teaser runs cold in social feeds, consider whether Beat 2's confirmed preorder state communicates what the app *does* faster than the wordmark alone.
   - **Verify the actual exported MP4/WebM** (not preview): wait for deterministic font/image loads before `f0`; extract stills at `f0`, `f360`, `f419` (final resting frame — note `f0–f419` is 420 zero-indexed frames, with `f420` as exclusive end), cut boundaries `f89/90/91`, `f209/210/211`, `f329/330/331` (or `f233/234/235` if shifted), mid-motion, and mid-hold; and watch once muted at 1× reading every line aloud.

---

### Optional rebalanced frame ledger (same 14.0 s / 420f, zero extra gimmicks)

| Beat & time (frames) | Action & timing | Clean hold | Seam out | Muted read |
|---|---|---|---|---|
| **1.** `0:00–0:03` (`f0–f90`, 90f) | Card + copy visible at `f0`; card rises 40px (`14f` ease-out); drift up starts `f82` (`8f` `-y`) | **`68f`** (2.27 s) | Velocity-matched `-y` at `f90` | *Reserve local releases* |
| **2.** `0:03–0:07.8` (`f90–f234`, 144f) | `10f` `-y` settle (`f90–f100`) → `24f` orientation dwell (`f100–f124`) → `16f` cursor arc (`f124–f140`) → `8f` hover (`f140–f148`) → `4f` press + `1–3f` snap (`f148–f152`) | **`82f`** (2.73 s) | Match cut on badge anchor at `f234` | *Preorder* → *Reserved — Pickup Tue* |
| **3.** `0:07.8–0:11` (`f234–f330`, 96f) | Badge expands into map pin card (`18f` brisk morph; pin lands with tight `2–3f` settle) | **`78f`** (2.60 s) | Intentional straight cut at `f330` | Pin confirmation + store/pickup label |
| **4.** `0:11–0:14` (`f330–f420`, 90f) | Wordmark + tagline settle (`16f` calm, no overshoot); poster `f360` untouched | **`74f`** (2.47 s) | Quiet end hold (`f419` final) | *Loomis Books — In your neighborhood* |

---

### Before changing anything further

"It feels a bit plain" is ambiguous when reviewing a text shot sheet. Ask the stakeholder which one actually felt lacking:
1. **Art direction / visual craft** (book cover photography, typography hierarchy, paper texture/depth on `#F7F4EE`, color contrast) — usually the real culprit, not animation.
2. **Hold pacing** (especially the 3.4 s Beat 3 hold or overall calm pace — better fixed by trimming the clip to ~11.5–12 s than adding filler motion).
3. **Sound design** (subtle page/click audio for unmuted plays, while keeping muted complete).
4. **Target aspect ratio / placement** (e.g., vertical 9:16 social feed vs. desktop hero loop, which also affects zoom margins and loop pacing).
