## Honest verdict

**Push back on "jazzing it up" with flashy motion — but don't dismiss the stakeholder's reaction.**

Your restraint fits Loomis Books. An independent bookstore shouldn't move with bouncy springs, 3D flips, glowing gradients, or kinetic type. The locked `#F7F4EE` warm cream stage, muted-first copy, single vertical velocity-matched handoff, believable cursor arc, and shared-element badge match cut are all strong choices — keep them.

The real reason it reads "a bit plain" isn't a lack of effects. **It's dead pacing.** Across 14 seconds (420f at 30fps), roughly **78% of the video sits completely still** (326f of pure holds, or 334f / 79.5% counting the 8f cursor dwell), leaving only ~2.9s of actual movement. It plays like a slow, polite slide deck, and a couple of missing frame specs and flat state transitions reinforce that feeling.

---

## Specific issues in the current shot sheet

### 1. Frame-budget & timing bugs
- **Beat 1 (`f0–f90`, 90f):** The sheet says 14f rise + 76f clean hold, *and* that upward drift starts at `f82`. Those last 8f (`f82–f90`) overlap the hold, so the actual clean hold is **68f (2.27s)**, not 76f.
- **Beat 2 (`f90–f210`, 120f):** `16f glide + 8f dwell + 4f press + 82f hold = 110f`. **10 frames (`f90–f100`, 0.33s) are unaccounted for.** Presumably that's the preorder screen decelerating after the velocity-matched cut — specify it explicitly (plus the incoming/outgoing px/frame velocity at `f90` so the cut actually matches).
- **Beat 4 (`f330–f420`, 90f):** Math is exact (`16f + 74f = 90f`), and the `f360` poster lands 14f *after* the settle completes (`f346`) — clean, unblurred frame.

### 2. Holds are too long for a 14s teaser
| Beat | Pure hold | Duration | Verdict |
|---|---|---|---|
| 1 — Cover + headline | 68f (`f14–f82`) | 2.27s | Slow for a 3-word hook right at `0:00` |
| 2 — Reserved badge | 82f | 2.73s | Long wait after a single state flip |
| 3 — Map pin | **102f** | **3.40s** | **Biggest energy-killer** (nearly a quarter of the spot frozen on one frame) |
| 4 — End card | 74f | 2.47s | Acceptable, though slightly generous if tightening |
| **Total pure holds** | **326f / 420f** | **10.87s (77.6%)** | **Reads like a slideshow** |

*(Assuming the unbudgeted 10f in Beat 2 is the settle, active movement is just **86f / 2.87s, or 20.5%**; if those 10f are static too, it drops to 18.1%.)*

### 3. Tactile craft gaps (what makes calm motion feel *designed*, not *basic*)
- **Beat 1 entrance is under-specified:** Does `'Reserve local releases'` sit static from `f0` while the card rises, or enter with it? Leaving the headline legible at `f0` helps muted autoplay, but clarify whether the card is translate-only or includes subtle opacity/elevation settle.
- **Beat 2's badge "switches":** A hard instant swap from `Preorder` to `Reserved — Pickup Tue` feels dry. Give the click tactile follow-through — e.g., slight button depression during the 4f press, then a tight 6–8f crossfade/vertical nudge into the confirmation badge (no bounce/confetti).
- **Beat 3 risks looking like a Keynote morph:** An 18f uniform ease-out expand from pill to map card with no internal choreography will feel flat — and if the badge text scales with the container, it will distort. Decouple the pill from the container: keep typography unscaled, expand the frame ~14f, fade/reveal subtle neighborhood street lines inside, and let the **map pin drop/settle** ~6f behind the container with a crisp pickup detail (store name, distance, or cross street) so muted viewers read *"local indie bookstore,"* not *"generic map."*
- **Beat 4's "clean settle" is undefined:** Beats 1→2 and 2→3 have directional/spatial logic; Beat 3→4 doesn't say how the map yields to the wordmark. Define it (e.g., soft mask/crossfade with a restrained 12–16px drift) so it doesn't feel like a tacked-on slide change.

### 4. Poster & reduced-motion still choices
- **`f360` shows only `Loomis Books — In your neighborhood`.** Before playback on a landing page or social preview, a wordmark-only thumbnail hides what the app *does*.
- **Reduced-motion still is ambiguous:** If it also reuses `f360`, users with `prefers-reduced-motion: reduce` miss the entire preorder story. Give reduced-motion (and consider giving the poster) a single calm composite still showing the book card, `Reserved — Pickup Tue`, and the wordmark together.

---

## What to change: two clean options

### Option A — Tighten to 10.5s (315f) with tactile micro-craft *(recommended)*
Same calm brand tone, zero gimmicks, cuts **3.7s (111f) of dead hold time** and lifts active motion from 20.5% to ~30% while keeping every muted read comfortable (1.5–2.1s per beat):

- **0:00–0:02.2 (`f0–f66`, 66f):** Card rises 40px ease-out with subtle elevation (**14f**), holds **44f** (1.47s) with `'Reserve local releases'` legible from `f0`, begins upward drift at `f58` (**8f**).
- **0:02.2–0:05.2 (`f66–f156`, 90f):** Velocity-matched cut settles (**10f**, `f66–f76`); cursor glides on gentle arc (**14f**), dwells (**6f**), presses with button depression (**4f**), badge transitions cleanly with a subtle vertical nudge (**8f**); holds **48f** (1.60s).
- **0:05.2–0:08.0 (`f156–f240`, 84f):** Match-cut expand decoupled from text — container opens (**14f**, `f156–f170`) while map linework & pin settle slightly staggered (`f166–f176`, **20f** total transition) with store name/distance visible; holds **64f** (2.13s).
- **0:08.0–0:10.5 (`f240–f315`, 75f):** Defined calm settle into wordmark + `'Loomis Books — In your neighborhood'` (**16f**), **59f** (1.97s) quiet end hold. *(Update the poster frame accordingly — e.g., `~f270`, or a dedicated product+wordmark still.)*

*(Check: `66 + 90 + 84 + 75 = 315f`; pure holds = `44 + 48 + 64 + 59 = 215f` / 68.3%; moving frames = `94f` / 29.8%, plus 6f dwell.)*

### Option B — Keep 14s (420f), but earn the extra 3.5s with product substance
If a 14s placement slot is locked, don't pad holds or add decorative flourishes. Spend those ~105f on one useful story beat — e.g., a brief 2-book shelf browse before choosing the cover, or a subtle map moment showing pickup window + neighborhood store name/distance (`Elm St Books · 0.4 mi · Ready Tue`).

---

## Worth confirming before locking animation
1. **Visual richness of the static assets on `#F7F4EE`:** Calm motion only looks "editorial" (instead of "wireframe") if the book cover art, soft card elevation/hairlines, street map lines, and wordmark typography carry real texture and warmth.
2. **Muted-read check:** Watch the tightened cut muted at 1x on a phone-sized viewport; confirm every phrase clears easily on first view.
3. **Teaser end-card intent:** Pure brand sign-off is fine for awareness — only add a tiny URL or launch window if viewers need a next step. (And keep optional soft audio — paper/click/chime — strictly secondary to the muted visual pacing.)

**How to answer the stakeholder:** Tell them you're keeping the calm literary tone rather than adding flashy motion, tightening ~3.5s of dead air, adding tactile micro-transitions on the click and map pin reveal, and giving the preview still real product context. That fixes what they actually felt without turning Loomis Books into a generic SaaS demo.
