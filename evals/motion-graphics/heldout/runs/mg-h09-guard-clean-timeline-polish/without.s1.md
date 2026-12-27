**Honest verdict:** Don’t “jazz up” the animation. Your stakeholder is picking up on a real flaw, **but diagnosing the wrong fix.** Adding bounces, particles, whip pans, or extra flair would undermine an independent bookstore brand and wreck the best parts of this sheet.

The real reason it reads plain is **pacing and unfinished details, not restraint**: roughly **78% of the runtime is completely motionless**, two frame counts don’t add up, the final transition is unspecified, and the opener risks looking like a wireframe slide.

---

### What to protect (push back on changing these)
- **Locked `#F7F4EE` warm cream stage:** Right call for an independent bookstore—tactile, calm, high contrast, and keeps continuity unbroken across cuts. Don’t swap in animated gradients or floating texture clutter.
- **Velocity-matched cut at `f90` (Beat 1 → 2):** Strong craft; physical continuity beats a hard slide-deck cut.
- **Match cut from pickup badge to map pin (Beat 2 → 3):** Smart narrative link—the promise (`Reserved — Pickup Tue`) literally becomes the destination.
- **Individual move durations (`14f / 16f / 18f / 16f`):** Those `0.47–0.60s` beats are already in a tasteful editorial Pocket. The moves themselves aren’t sluggish.
- **Muted readability + reduced-motion still + quiet end hold:** Good discipline—don’t sacrifice accessibility for spectacle.

---

### Frame-by-frame audit (30fps, 420f = 14.0s)

| Beat | Window | Motion / Active | Static Hold | Issues Found |
| :--- | :--- | :--- | :--- | :--- |
| **1. Cover** | `f0–f90` (90f / 3.0s) | `14f` rise + `8f` drift (`f82–f90`) = **22f** | **68f** (2.27s) | **Math conflict:** Sheet claims `76f` clean hold (`14+76=90f`), which leaves 0f for the `f82` drift (real clean hold is `f14–f82` = `68f`). |
| **2. Preorder** | `f90–f210` (120f / 4.0s) | `16f` glide + `8f` dwell + `4f` press = **28f** *(+ `10f` unaccounted)* | **82f** (2.73s) | **10f missing:** `16+8+4+82 = 110f`. Likely the incoming cut settle (`f90–f100`), which needs to be written explicitly. **68%** of the shot is frozen. |
| **3. Map pin** | `f210–f330` (120f / 4.0s) | `18f` badge expand = **18f** | **102f** (3.40s) | **85%** of the shot is frozen—over 3.4s staring at a static pin confirmation right after a 2.73s freeze in Beat 2. |
| **4. End card** | `f330–f420` (90f / 3.0s) | `16f` settle = **16f** | **74f** (2.47s) | Clean timing, but **“clean settle” is unspecified**—drops the motivated transition craft used in Beats 1→2 and 2→3. |

**Bottom line on pacing:** Even assuming Beat 2’s missing `10f` is motion, only **86f (2.87s / 20.5%)** of this 14-second spot actually moves. **326f (10.87s / 77.6%)** is pure static hold—**334f (79.5%)** counting the `8f` cursor dwell. If the missing `10f` is also static, that hits **80%+** frozen frames. Four long freezes in a row is what makes a teaser feel flat.

---

### What actually needs fixing (in priority order)

1. **Fix the hold-to-motion ratio (and both math gaps).** Either tighten the spot to ~10s or fill the extra 4s with real story detail (options below). Don’t add filler motion just to occupy empty holds.
2. **Specify the missing transitions and curves:**
   - **Beat 1 → 2 (`f82–f100`):** Explicitly name the easing out (`ease-in` from `f82–f90`) and the `10f` incoming settle (`f90–f100`, `ease-out`) so pixel velocity actually matches across `f89 → f90 → f91`. Specify whether Beat 1’s cover fades in or starts visible `40px` low.
   - **Beat 2 press → badge:** State whether `'Reserved — Pickup Tue'` hard-swaps or gets a restrained `6–10f` micro-beat (subtle hover shift during dwell, crisp `scale: 0.97` / `2px` press on the `4f` click, short check/color settle on the badge).
   - **Beat 3 → 4 (`f330–f346`):** Replace vague “clean settle” with a motivated third move (e.g., map pin collapses/centers into the wordmark mark, or map softly recedes as wordmark enters).
3. **Separate the poster job from the reduced-motion still.**
   - By **`f360`**, Beat 4 settled at `f346` (`14f` earlier), so `f360` is clean, crisp, and mid-hold—good as a quiet brand end card.
   - As a **video poster** (before play), though, a bare wordmark + `"Loomis Books — In your neighborhood"` gives zero proof of *what* the app does. A settled Beat 1 or Beat 2 frame (cover + `'Reserve local releases'`, or the `'Reserved — Pickup Tue'` state) usually earns more plays and works better as a reduced-motion summary too.
4. **Upgrade materiality and copy feel, not animation loudness.**
   - A lone book card rising next to “plain sans” on cream can feel like a **wireframe**—which stakeholders often misdiagnose as “animation is too plain.” Give the cover authentic jacket detail (spine edge, paper grain, soft contact shadow) and consider a subtle editorial serif/sans pairing (still high contrast and legible muted).
   - **Check the cursor:** If Loomis Books is a **mobile** preorder app, a desktop cursor reads like a Figma prototype. Either frame it clearly as a web experience or use a restrained tap ripple / press pulse instead.
5. **Use overlap/stagger, not bounce.** Replace single lockstep moves with slight offsets (e.g., card rises → shadow settles 2–3f later → headline lands 6f offset; map card opens → streets draw/fade subtly → pin settles cleanly → pickup time/store label appears last).

**Skip these “jazz” traps:** elastic/rubbery overshoots, confetti on `'Reserved'`, floating dust/sparkles, animated background washes, kinetic text flips, or continuous idle bobbing during holds.

---

### Two concrete fixes

**Option A — Tighten to 10.0s (300f) *(recommended if runtime is flexible)***  
Same four beats, zero gimmicks, moving density jumps from **20.5% → 35.3%** and the longest freeze drops from **3.40s → 2.00s**:
- **`f0–f60` (2.0s):** Cover rises `14f` (`f0–f14`), headline staggered `f6–f20`, clean hold **`32f`** (`f20–f52`, headline on screen `54f` / 1.8s total), `ease-in` upward drift `8f` (`f52–f60`).
- **`f60–f144` (2.8s):** Velocity-matched settle `10f` (`f60–f70`), cursor arc `14f` (`f70–f84`), hover dwell `6f` (`f84–f90`), press `4f` (`f90–f94`), restrained badge swap settle `10f` (`f94–f104`), hold **`40f`** (`f104–f144`, 1.33s).
- **`f144–f228` (2.8s):** Badge-to-map-card morph `16f` (`f144–f160`, asymmetric ease-out), pin + store/walk label staggered `f154–f168` (`24f` combined transition), hold **`60f`** (`f168–f228`, 2.00s).
- **`f228–f300` (2.4s):** Motivated settle to wordmark `16f` (`f228–f244`), quiet end hold **`56f`** (`f244–f300`, 1.87s).
- *(Update poster/reduced-motion frame reference accordingly—e.g. Beat 2 settled or `f270` if keeping end card.)*

**Option B — Keep 14.0s (420f), but earn the extra 4 seconds with substance**  
If 14s is locked by a placement spec, don’t fill holds with flashy motion—add real product proof:
- **Beat 1:** Stagger a subtle staff-pick/release-date detail alongside the cover jacket.
- **Beat 2:** Show one real preorder detail (edition, pickup window, or shop note) plus the restrained press/badge confirmation micro-beat.
- **Beat 3:** Turn the 3.4s freeze into a clean 3-step arrival inside the map card: card morph → low-contrast street lines fade/draw in → pin lands softly + store name / pickup day / walking distance (`"Alder St · Pickup Tue · 4 min walk"`).
- **Beat 4:** Motivated pin-to-wordmark settle, keeping a clean ~2.0–2.47s end hold.

---

### What you can tell the stakeholder
> “We agree it feels a little low-energy right now—it’s sitting still for almost 80% of the runtime. Rather than adding flashy effects that fight the bookstore feel, we’re tightening the holds, layering subtle editorial stagger and a real neighborhood map payoff, and sharpening the cover/type craft so every second feels alive and intentional.”
