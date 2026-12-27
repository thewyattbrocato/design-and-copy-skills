**Bottom line:** Reject this spec as written and ask for a complete rework. It trades brand fit and customer UX for loud, dated After Effects clichés, blocks repeat buyers from ordering coffee, and relies on an unsupported metric.

---

### Ranked Critique

#### 1. Critical — 4-second unskippable mobile app splash
* **The problem:** A mobile ordering app is a high-intent utility used by repeat customers who are often rushing or standing in line. Forcing a 4-second unskippable splash on every launch adds pure friction, slows time-to-order, and trains users to dread opening the app.
* **Platform friction:** Both Apple's Human Interface Guidelines and Android's Splash Screen API advise against artificial launch delays. Splash screens should show instantaneously while the app *actually* loads, then hand straight off to the UI. (Adding raster/video glow assets can also bloat app size and genuinely slow startup.)
* **Fix:** Zero artificial delay. Show the static logo on the matching background color during real load only, optionally run a crisp `≤ 400–600 ms` settle/crossfade into the ordering screen on cold start, and skip straight to the menu on warm resumes. Put playful motion *after* intent is captured—e.g., on the order-confirmed screen or pull-to-refresh.

#### 2. Critical — Unsubstantiated "boosts brand recall by 35%" claim
* **The problem:** A flat, unqualified "35% boost in brand recall" with no baseline, source, audience, channel, or timeframe is a red flag. Long pre-rolls and forced app waits typically increase abandonment and negative sentiment—if viewers swipe away before 5.5 seconds, recall of the wordmark is zero.
* **Fix:** Ask the contractor for the exact study, methodology, and baseline behind that number. Treat it as unverified sales copy until proven, and measure impact yourself (see testing notes below).

#### 3. High — 5.5-second pre-roll duration
* **The problem:** On social feeds (Reels, TikTok, Shorts, paid ads), 5.5 seconds is far past the initial drop-off window; even on YouTube, a long front-loaded logo bumper feels dated and pushes viewers to skip before the actual content starts.
* **Fix:** Cut the primary video stinger to **1.2–2.0 seconds** (and default to placing it as an *end card* or after a hook on social/ads rather than before frame 1). Only produce a slightly longer cut (~2.5–3.0 s) for captive environments like event screens, trade shows, or a website hero.

#### 4. High — Neon cyan glow trail & off-brand tone
* **The problem:** Neon cyan glow reads gaming, energy drink, crypto, or synthwave—unless neon cyan is already an intentional, established Roastwell brand color. For most specialty coffee roasteries (which trade on warmth, craft, origin, and restraint), a glowing cyan streak clashes with packaging, café interiors, and roast photography. Glow effects also look dated, band badly under social video compression, and collapse if the logo has to run flat, monochrome, or small.
* **Fix:** Cut the glow trail completely. Use Roastwell's actual brand palette, and **require a monochrome test**: the animation should still read cleanly in flat black on cream or cream on dark roast/charcoal with zero lighting FX.

#### 5. High — Stacked gimmicks (heavy elastic bounce + 720° spin)
* **The problem:** Dropping + heavy elastic bounce + glow trail + two full rotations stacks four competing tricks into one logo reveal. Elastic bounce feels rubbery and cartoonish (coffee beans are dense and crisp, not rubber balls), and a 720° spin blurs the mark's silhouette into noise rather than making it recognizable.
* **Fix:** Commit to **one** grounded, brand-appropriate motion idea—e.g., a crisp weighted settle, subtle quarter-turn pivot (`≤ 90°`), gentle rise/reveal, or quiet ink-stamp/press feel. Use taut, damped easing (fast start, smooth settle, little to no overshoot—never multi-bounce elastic).

#### 6. Medium — Simultaneous icon + wordmark motion
* **The problem:** Running the icon's spin and drop at the exact same moment the wordmark fades up splits attention and hurts legibility. Viewers watch the loudest moving object (the spinning bean) and miss reading **Roastwell** while it's low-contrast mid-fade.
* **Fix:** Stage the sequence with clear hierarchy and a brief stagger:
  1. **Mark leads (`0.0–0.5s`):** Bean icon lands and settles cleanly into its final spot.
  2. **Wordmark follows (`0.3–0.85s`):** Slight overlap as the icon finishes settling; wordmark enters cleanly (short masked slide + opacity, or crisp fade) without spinning or bouncing.
  3. **Still hold (`0.85–1.8s`):** Complete lockup sits completely still long enough to read comfortably.

#### 7. Medium — Missing accessibility & technical constraints
* **Missing from the spec:** No reduced-motion fallback, no lightweight vector format spec, no small-size check, and no silent-first video plan (most feeds autoplay muted).
* **Fix:** Require a `prefers-reduced-motion` / OS Reduce Motion fallback (static lockup or brief `≤ 250 ms` crossfade, zero spin/bounce), lightweight vector output (Lottie/Rive or clean CSS/native) for web/app, and clean alpha exports for video.

---

### Before vs. After Spec

| Dimension | Contractor Proposal | Revised Spec to Request |
| :--- | :--- | :--- |
| **Video pre-roll** | 5.5 s front-loaded bumper | **1.2–2.0 s** stinger (prefer end-card or post-hook; optional ~2.5–3.0 s hero cut only for captive screens) |
| **Mobile app splash** | 4.0 s unskippable splash on launch | **0 ms artificial delay**; static launch mark during real load, optional `≤ 400–600 ms` settle into UI; instant on warm resume |
| **Icon motion** | Heavy elastic bounce + 720° spin | **One restrained gesture** (weighted drop/settle or `≤ 90°` turn), damped easing, max 0–5% single overshoot |
| **Effects / palette** | Neon cyan glow trail | **No glow trail.** Actual Roastwell palette; must work identically in flat monochrome |
| **Choreography** | Icon and wordmark animate simultaneously | **Staged:** icon settles first → wordmark reveals slightly after → **≥ 0.7 s still hold** |
| **Accessibility** | Not specified | Reduced-motion fallback (static or simple fade); no rapid flashes or spinning motion |
| **Audio (video)** | Not specified | Silent-first legibility; optional subtle tactile cue (e.g., muted pour/roast/cup settle), not synth lasers |
| **Deliverables** | Two oversized versions | Modular kit: social stinger/end-card (alpha + dark/light), optional hero cut, lightweight app/web loader (`Lottie`/`Rive`), static monochrome/color lockups |

---

### What to Send Back to the Contractor

1. **Challenge the metric:** *"Can you share the source, sample, and baseline for the 35% brand recall claim?"*
2. **Anchor to brand and utility:** Send Roastwell's brand palette, typography, and packaging examples so the motion feels like it belongs to the same roastery. Confirm the motion must pass a flat black-and-white test before adding any brand color accents.
3. **Cut the splash delay:** Require an instant static launch + optional micro-transition tied strictly to real loading, and suggest putting any extra delight on an *order confirmation* moment instead of blocking launch.
4. **Replace presets with boards:** Before final animation, ask for **2–3 rough timing/style frames** (start, mid-transition, final lockup) plus a 2-second greyscale animatic—cheap to revise before rendering polished assets.
5. **Test for real instead of guessing:**
   * **Video:** Compare 3-second retention on a post with the intro vs. the same post starting on the coffee hook + end-card stinger.
   * **App:** Track cold-start time-to-interactive and launch-to-menu abandonment (they shouldn't worsen after adding the launch transition).
   * **Perception:** Show the greyscale animatic without context to 5–10 customers and ask what kind of brand it feels like; if they say "tech," "gaming," or "energy drink," keep stripping it back.

*(Note: This critique assumes Roastwell follows a classic specialty coffee positioning. If you're intentionally building a neon/cyber/retro-arcade coffee brand and cyan is already your core accent color, you can keep the hue—but the glow trail, 720° spin, elastic bounce, 5.5 s duration, 4 s unskippable splash, and unverified 35% claim should still be cut.)*
