**Verdict: Don’t "jazz it up" with extra animation.** The shot sheet’s core structure already fits an independent bookstore preorder app—calm, legible, and free of gimmicks. Do not add bounce, whip pans, spinning covers, parallax clutter, or idle background wobble during holds.

*Assumptions:* 14.0 s total, 30 fps on ones (420 frames), muted-first web/social delivery, restrained editorial tone. Aspect ratio, target device, and whether sound exists aren’t specified.

---

### What already works (leave intact)
- **Locked `#F7F4EE` stage ground** across all frames prevents 1-frame white/black seam flashes and suits the bookstore brand.
- **Continuity spine:** The velocity-matched upward cut (`f90`) and geometric badge-to-map match cut (`f210`) tell a single visual story without crossfade mush.
- **Demo fundamentals:** Curved cursor arc (`16f`), pre-click hover dwell (`8f`), tactile press (`4f`), and muted-first copy carry the value proposition without audio.
- **Safety and end state:** Well below the 3-flashes/sec ceiling (no strobes or saturated red), generous end hold (`74f` / 2.47 s), and both a poster frame (`f360`) and reduced-motion still are already planned.

---

### Ranked findings and concrete fixes

#### 1. High — Fix the frame-math gaps and missing orientation dwell in Beats 1 & 2
- **Beat 1 overlap (`f0–f90`, 90f):** A `14f` rise plus `76f` hold fills all 90 frames, so starting upward drift at `f82` overlaps the hold by `8f`. Your true clean still hold is **`68f` (2.27 s)**—plenty for three words (`"Reserve local releases"`), just mislabeled. Fix the bookkeeping and make `f82–f90` an **accelerating ease-in** so velocity peaks right at `f90` (don’t drift linearly or ease to a stop).
- **Beat 2 missing `10f` (`f90–f210`, 120f):** `16 + 8 + 4 + 82 = 110f`, leaving **10 frames unaccounted for**. If those `10f` (`f90–f100`) are the preorder screen’s decelerating lead-in, the cursor starts moving the exact frame the screen lands—leaving **0f of orientation dwell** to read the UI.
  - **Fix (keeps `f90/f210/f330/f420` locked):** Spend `f90–f100` (`10f`) settling the screen, insert `22f` (`0.73 s`) of still orientation dwell before the cursor enters, and trim the post-click hold from `82f` to `60f` (`2.00 s`, still comfortable). See the ledger below.
  - *Alternative:* If `60f` feels quick in playback, shift `18f` from Beat 3’s long hold (moving cut `f210 → f228`, giving Beat 2 a `24f` dwell and `76f` result hold while Beat 3 drops from `102f` to `84f` hold).

#### 2. High — Lock unspecified curves, seam `f330`, and demo legibility
- **Differentiate timing and spacing instead of uniform ease-out:** Everything sits between `14f–18f` with unspecified or repeated ease-out curves. Give each role distinct weight:
  - *Card & screen (medium graphic):* crisp ease-out with fast entry and clean stop (no rubbery tail creeping the last 2px).
  - *Lead-out (`f82–f90`):* accelerating ease-in → *lead-in (`f90–f100`):* matching decelerating ease-out so momentum carries cleanly across the cut.
  - *Click & badge switch (micro signal):* press compresses to ~85–90% scale over `4f` (with optional subtle click ring) and swaps to `'Reserved — Pickup Tue'` in **1–3f** (or instant on release)—not a slow fade.
  - *Beat 3 morph (`f210–f228`):* keep `18f` ease-out, tightly aligned to the badge bounding box so it doesn’t pop sideways.
- **Specify the `f330` seam:** Right now Beat 3 holds flat and Beat 4 "settles." Make `f330` an explicit **intentional straight cut** snapped to the grid (no fade-to-cream dip between opaque layers).
- **Cursor and UI framing:** Enlarge the cursor **1.5×–2×** with a subtle shadow/ring, render/capture the preorder UI at **2× resolution**, and zoom smoothly into the active control with comfortable margin so `'Preorder'` and `'Reserved — Pickup Tue'` stay sharp on phones.

#### 3. Medium — Targeted craft polish (where "plain" actually lives)
Instead of adding gimmicks, tighten the two places that can genuinely feel flat:
- **Beat 3 hold (`102f` / 3.40 s) is the longest flat beat in the clip.** Give the map pin confirmation one quiet, physical **overlapping follow-through**—for example, the pin drops into place **3–4f after** the badge container finishes expanding (`2–4f` tight damped settle, soft contact shadow tightening on land)—then holds completely still. Add a concise **text label** (neighborhood or store/pickup window) inside the pin confirmation so it doesn’t rely on an icon alone.
- **2–4f stagger on secondary layers:** Offset the Beat 1 headline (`"Reserve local releases"`), Beat 1 card shadow tightening, and Beat 4 tagline (`"In your neighborhood"`) by **2–4 frames** behind the primary element so layers feel weighted rather than stamped in simultaneously.
- **Motion blur posture:** Keep blur **off or minimal (0°–90°)** on all UI text, cursor, and holds so small labels stay crisp. Light shutter blur (up to `180°`) is only worth enabling on the `f82–f100` velocity cut if playback shows stepping.

#### 4. Delivery & QA gaps to add before shipping
- **Pause/stop control:** At `14 s` (over ~5 s), any auto-playing web hero or loop needs a visible pause/stop control.
- **Frame 0 check:** Ensure `f0` isn’t blank `#F7F4EE` cream (start the card partially in frame/visible on frame 0 if a player flashes `f0` before loading the poster).
- **Poster choice (`f360`):** `f360` lands `14f` into the settled end hold with `60f` remaining—clean and safe. Just weigh whether the poster/reduced-motion still should show the **brand lockup (`f360`)** or a **product/book frame (Beat 1/2)** if cold viewers need to know what Loomis Books does before pressing play.
- **Post-export inspection:** Pre-wait for fonts/images before capturing `f0`, then inspect stills pulled from the **final rendered MP4/WebM** (not preview): `f0`, `f89/f90/f91`, `f209/f210/f211`, `f329/f330/f331`, mid-motion, mid-hold, poster `f360`, and last frame `f419`. Watch once muted at 1× to verify every line reads aloud comfortably.

---

### Revised beat & transition ledger (keeps `420f` / `14.0 s` intact)

| Beat & frames | Duration | Action & spacing | Clean still hold | Seam out / anchor |
|---|---|---|---|---|
| **1** (`f0–f90`) | `90f` (3.00s) | Card rises 40px (`f0–f14`, ease-out; headline staggered `2–3f`); `f82–f90` accelerating upward lead-out (ease-in) | **`68f`** (`f14–f82`, 2.27s) | Mid-curve velocity match (`-y`) on `#F7F4EE` |
| **2** (`f90–f210`) | `120f` (4.00s) | `10f` upward settle (`f90–f100`, ease-out) → `22f` dwell (`f100–f122`) → `16f` curved arc (1.5–2× cursor) → `8f` hover → `4f` press + `1–3f` badge snap | **`60f`** (`f150–f210`, 2.00s) | Geometric match cut on pickup badge |
| **3** (`f210–f330`) | `120f` (4.00s) | Badge expands to map confirmation (`18f`, ease-out); pin settles `3–4f` staggered with light contact shadow + short text label | **`~98f`** (3.27s)* | Explicit straight cut at `f330` (zero fade gap) |
| **4** (`f330–f420`) | `90f` (3.00s) | Wordmark + tagline resolve (`16f`, tagline staggered `3f`, crisp ease-out) | **`74f`** (`f346–f420`, 2.47s) | Quiet end hold; poster `f360` |

*\*Sum check: `14+68+8=90`, `10+22+16+8+4+60=120`, `18+4+98=120`, `16+74=90` → `420f` exact (note: trim Beat 3 to `~84f` hold if you test shifting `18f` into Beat 2).*

---

### Before touching anything else, ask the stakeholder one question
Text shot sheets always read plainer than rendered pixels. Ask **which of these actually felt "plain"** before re-animating:
1. **Art direction / texture** (flat cream + plain sans + placeholder cover art, rather than richer book photography, tactile paper shadow, or sharper typography)?
2. **Hold pacing** (specifically Beat 3’s `3.4 s` map hold dragging)?
3. **Lack of subtle audio** (a quiet page-rustle / soft click tone often supplies the "life" people wrongly ask motion to fake)?
4. **Target aspect ratio & placement** (e.g., a `9:16` social feed demands tighter framing/faster hook than a `16:9` homepage hero)?
