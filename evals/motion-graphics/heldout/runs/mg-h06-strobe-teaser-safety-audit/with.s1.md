### Safety & usability audit

**Assumptions for timing references:** 30 fps timeline (`450` frames total, `f0–f449`), muted-first web hero delivery (16:9 desktop with center-safe mobile crop), and dark dusk/studio palette.

| Severity | Pitch element | Failure & standard violated | User / brand impact |
|---|---|---|---|
| **Critical (Safety)** | Full-screen black↔bright-red strobe at 5 flashes/s for 4 s | **Exceeds the 3 flashes/s ceiling** (WCAG 2.3.1; ITU-R BT.1702). 5 flashes/s = 20 full flash cycles (40 state flips, 0.1 s / 3 f per half-cycle at 30 fps) — **67% over** the limit. **Saturated red** carries heightened photosensitive-seizure risk, and a **full-screen** hero far exceeds the small safe-area flash threshold. | Acute photosensitive-seizure, migraine, and discomfort risk. Undermines a safety product’s core promise. Verify current WCAG 2.3.1 / ITU-R BT.1702 thresholds before broadcast or high-compliance release. |
| **Critical (Compounding)** | Infinite auto-loop with no pause button (15 s runtime) | Violates **WCAG 2.2.2 (Pause, Stop, Hide)**, which requires a visible pause/stop/hide control for auto-playing motion over **~5 s**. Loop infinitely re-triggers the 4 s strobe every 15 s with no escape short of closing the tab. | Repeated hazard exposure; vestibular irritation; steals peripheral attention from navigation/CTAs; wastes mobile CPU and battery. No `prefers-reduced-motion: reduce` fallback is specified. |
| **High (Usability & A11y)** | `'280 lumens. USB-C. Ships May 4.'` delivered **only** in voiceover | Breaks **muted-first delivery** (browsers and homepage users default to silent autoplay) and fails **WCAG 1.2.2 / 1.2.1** (missing captions and transcript when speech carries meaning). | 100% of product specs and launch timing vanish for muted visitors, Deaf/hard-of-hearing users, and noisy environments. The electronic bassline also plays silently, turning the opening 4 s into an unmotivated flash sequence. |
| **High (Conversion & UX)** | Solid black opening frame for 0.8 s | Leaves **frame 0** and default poster/thumbnail completely blank (`24` dead frames at 30 fps; `19.2` fractional frames at 24 fps). Wastes 5.3% of runtime and resets the loop back to a black void. | Reads as a broken player, unloaded hero, or blank social share card during buffering and first paint, driving immediate bounces. |
| **Medium (Production)** | Missing frame grid, end hold, scrim spec, and fallback deliverables | No fps lock, transition vectors, contrast plates, end-hold duration, poster export, or post-export QA on the encoded MP4/WebM. | Risks fractional-frame 1-frame gaps/flashes at cuts, clipped mobile text, truncated final frame, and preview-vs-export surprises. |

*(Do not keep any portion of the black/red strobe even at reduced speed if it alternates high-luminance full-screen states. Replace the **mechanism** of energy, not just its frequency.)*

---

### Energetic, safe replacement plan (15.00 s | 30 fps | `f0–f449`)

**How it stays energetic without strobes:**
- Replace luminance flipping with **directional beam sweeps, velocity-matched forward tracking, crisp weight-varied motion, a tight 3-shot bass-synced montage at 1 cut/s** (3× below the 3/s limit, matched dark luminance), and **0.4–0.5 s stillness beats** right before major surges.
- Confine Vesper’s **red** to the small physical optic/accent rule—never full-bleed flashes.
- Lock a persistent solid dark charcoal stage ground (`#0D0F12`) beneath every frame (`f0–f449`) so zero frames dip to transparent or blank black.
- **Cadence & blur:** **30 fps on ones**. **180° shutter baseline** (1/60 s) only on fast road sweeps (`Beat 2`, `Beat 4`); **0° / blur off** on typography and close-up hardware holds so edges stay razor sharp.
- **Audio sync (optional unmuted bonus):** Align cuts at `f72`, `f258`, `f288`, `f318`, `f348` and the cable click at `f197` right on (or 1 f ahead of) electronic bassline transients—while the entire story works muted.

#### Shot sheet

| Beat (time / frames) | Focal action | Timing & spacing (weight) | Clean still hold | Seam out | On-screen text (muted read) |
|---|---|---|---|---|---|
| **1. Lit Cold Open & Beam Surge**<br>`0.00–2.40 s` \| `f0–f71` (`72 f`) | Opens immediately on a crisp dusk close-up of Vesper on a matte helmet (small steady optic halo, wet-road bokeh). Optic wakes brightly, then camera pushes in as a single diagonal light streak sweeps right (`+x`). | Optic rise: `f0–f3` (`3 f`, instant electronic snap). Push-in + sweep: `f18–f71` (`54 f`, accelerates into peak-velocity lead-out `f66–f71`). | `f3–f18` (**`0.50 s`**) crisp silhouette/brand opening before surge. | `f72` — mid-curve velocity-matched cut (`+x` / `+scale`). | `VESPER` *(visible cleanly at `f0` — no fade-in blank).* |
| **2. Night Ride & Lumens**<br>`2.40–5.60 s` \| `f72–f167` (`96 f`) | Tracking shot carries rightward momentum alongside a rider on dark wet pavement; beam illuminates road ahead. Left third settles under a dark contrast scrim while background motion calms slightly. | Road settle: `f72–f95` (`24 f`, ease-out, 180° blur). Title lockup: `f84–f97` (`14 f`, medium-weight ease-out, 0° blur, zero wobble). | `f98–f159` (**`2.07 s`**) fully still, high-contrast title hold. | `f160–f167` (`8 f`) camera pushes inward (`+scale`) onto the circular lens bezel. | `280 LUMENS.` *(center-left grid, dark scrim).* |
| **3. Macro Port & USB-C**<br>`5.60–8.60 s` \| `f168–f257` (`90 f`) | Match cut from the glowing bezel into a studio 3/4 macro rotation exposing the USB-C port; cable slides cleanly home and a tiny indicator LED lights steadily. | Hardware turn: `f168–f188` (`21 f`, heavy ease-out + tight `3 f` damped settle). Cable seat: `f184–f197` (`14 f`, straight rail, steep ease-in to crisp `1 f` contact snap). Indicator: `f197–f199` (`3 f` snap). Title: `f196–f207` (`12 f` ease-out). | `f208–f257` (**`1.67 s`**) clean hold; final `0.40 s` calm tension beat before hard cut. | `f258` — intentional frame-exact hard cut (zero fade gap). | `USB-C.`<br>`Rechargeable` *(2–3 f offset below).* |
| **4. Bass-Synced Action Montage**<br>`8.60–11.60 s` \| `f258–f347` (`90 f`)<br>• **4A** `f258–f287` (`30 f`)<br>• **4B** `f288–f317` (`30 f`)<br>• **4C** `f318–f347` (`30 f`) | Three dark-matched kinetic cuts at **1.00 cut/s** (no luminance swings, zero red washes):<br>• 4A: Clipping helmet light onto mount (`+y` snap).<br>• 4B: Low-angle wet cornering spray (`+x` sweep).<br>• 4C: Overhead twilight road showing crisp steady tail beacon centered in frame. | Tight `180°` blur on 4B road motion; 0° on 4A crisp snap and 4C hold. Every cut lands right on integer frame / bass transient. | Final `f336–f347` (**`0.40 s`**) stillness on centered beacon to amplify reveal contrast. | `f348` — intentional hard cut from centered beacon to studio lockup. | *(Text-free action beat so eye tracks motion cleanly without chasing labels.)* |
| **5. Hero Lockup & Launch Hold**<br>`11.60–15.00 s` \| `f348–f449` (`102 f`) | Studio-lit Vesper product hero with subtle static radial halo and thin static red accent underline beneath the ship date. No idle bobbing, pulsing, or floating behind text. | Product settle: `f348–f360` (`13 f`, heavy ease-out, zero bounce). Headline lockup: `f354–f367` (`14 f`, medium ease-out, 0° blur). | `f368–f449` (**`2.73 s`**) fully opaque, settled end hold. | **Stops cleanly on `f449`** (no infinite auto-loop). | `VESPER`<br>`280 lumens. USB-C.`<br>`Ships May 4.` |

**Frame-sum check:** `72 + 96 + 90 + 90 + 102 = 450 frames = 15.00 s` at `30 fps`.

#### Transition & direction ledger

| Seam (frame) | Outgoing action & vector | Cut type | Incoming action & vector | Visual anchor / ground |
|---|---|---|---|---|
| `1 → 2` (`f72`) | Beam sweeps right & pushes in (`+x`, `+scale`) | Mid-curve velocity match | Commuter tracks right (`+x`), decelerating | Persistent `#0D0F12` ground; horizon line |
| `2 → 3` (`f168`) | Camera pushes into lens bezel (`+scale`) | Geometric match cut | Lens bezel rotates to reveal USB-C side | Centered circle anchor; `#0D0F12` |
| `3 → 4A` (`f258`) | Steady cable-seated hold | Intentional hard cut | Hands snap light into mount | Centered product axis; `#0D0F12` |
| `4A → 4B` (`f288`) | Mount clicks downward (`+y`) | Intentional hard cut (1.0 s) | Cornering sweep (`+x`) | Matched low-key dusk luminance |
| `4B → 4C` (`f318`) | Rider tracks rightward (`+x`) | Intentional hard cut (1.0 s) | Overhead rider beacon centered | Matched dusk luminance; beacon dot |
| `4C → 5` (`f348`) | `0.40 s` centered beacon stillness | Intentional hard cut | Hero lockup resolves in place | Centered beacon → product lens; `#0D0F12` |

*(Keep Beat 2–5 typography locked on consistent left/center-safe margins so the eye never hunts across corners between beats.)*

---

### Web playback, accessibility & deliverable spec

- **Playback & loop rule:** Auto-play **once, muted** on load, and **stop cleanly on `f449`** with a visible **Replay** button (eliminating infinite looping). Keep a visible **Pause/Play**, **Mute/Unmute**, and **Captions** control at all times (WCAG 2.2.2 — required because runtime > 5 s). If stakeholders insist on looping, limit to a brief calm loop with mandatory pause/stop controls and zero jump to black.
- **Reduced-motion fallback:** When `prefers-reduced-motion: reduce` is active, skip auto-play entirely and display a high-res static hero still (`poster.webp` modeled on `f449`: product + `VESPER — 280 lumens. USB-C. Ships May 4.`) with an optional manual **Play** button.
- **Muted-first, captions & DOM text:** Burned-in on-screen titles carry 100% of the headline muted. Ship synchronized **WebVTT captions** and a **plain-text transcript** whenever voiceover runs. Mirror the core headline (`280 lumens. USB-C. Ships May 4.`) and primary CTA in real HTML DOM copy over/beside the hero so screen readers and search crawlers never rely solely on video pixels.
- **Poster / thumbnail exports:** Export **both** a crisp product-led `f0` frame inside the MP4 (never black) and a standalone `poster.webp` (`f449` lockup) for slow-load posters and social link previews.

### Pre-render & post-export QA gate

1. **Pre-render:** Confirm integer-frame boundaries (`0, 72, 168, 258, 288, 318, 348, 450` at 30 fps), persistent `#0D0F12` ground layer spanning `f0–f449`, all fonts/assets loaded before capturing `f0`, and `2.73 s` fully settled end hold.
2. **Post-export (inspect the encoded MP4/WebM, never preview alone):** Extract frame-exact stills via `ffmpeg` at:
   - `f0` and `poster.webp` (sharp product, loaded font, zero blank flash).
   - Every seam boundary (`cut - 1`, `cut`, `cut + 1` at `f72, f168, f258, f288, f318, f348` — verify zero 1-frame gaps or unintended opacity dips).
   - Mid-motion (`f85`, `f295`) for clean blur without clipping, mid-hold (`f125`, `f230`, `f400`) for contrast scrim legibility inside mobile center-safe margins, and final frame `f449`.
3. **Final sanity & safety checks:** Watch once **muted at 1×** reading every title aloud inside its still hold (confirm zero rushing), and run an automated photosensitive-flash check (e.g., PEAT / Harding FPA) across the encoded master before publishing.

*Note: Only the aspect ratio(s) (e.g., whether a separate 9:16 vertical social cut is needed) and whether voiceover is staying alongside the muted titles remain to confirm with the agency before they re-board.*
