## Vertical Scroll Layout & Pacing Plan — Nadia’s Five-Morning Sourdough Strip

**Target frame:** Single-column mobile scroll canvas, `390px` reference viewport width (`width: 100%; max-width: 480px`, scaling proportionally above `390px`). Total height: **`2,189px`** (~`2.6` screens on a `390 × 844px` phone).

Rather than stacking five shrunken horizontal boxes, this redesign compresses **panel height, side width, and gutter timing** across Mornings 1–4 to turn thumb-scrolling into mounting fatigue—then breaks containment entirely on Morning 5.

```text
  y =    0  ┌───────────────────────────────────┐  48px lead-in ("Morning 1")
            │  ┌─────────────────────────────┐  │
  y =   48  │  │  P1  350 × 280  (5:4)       │  │  Eye-level baseline
            │  │      [flat loaf #1]         │  │  Crisp 2px border
  y =  328  │  └─────────────────────────────┘  │
            │     caption + 96px gutter         │  Moderate pause
  y =  424  │  ┌─────────────────────────────┐  │
            │  │  P2  350 × 245  (10:7)      │  │  Slight downward angle
  y =  669  │  └─────────────────────────────┘  │
            │     caption + 76px gutter         │  Tightening
  y =  745  │  ┌─────────────────────────────┐  │
            │  │  P3  350 × 200  (7:4)       │  │  Flatter box echoes loaf
  y =  945  │  └─────────────────────────────┘  │
            │     caption + 64px gutter         │  Fastest compression
  y = 1009  │     ┌───────────────────────┐     │
            │     │  P4  300 × 195 (~3:2) │     │  Inset 45px margins;
  y = 1204  │     └───────────────────────┘     │  claustrophobic low point
            │     caption                       │
            │                                   │  280px silent void
            │         (cool → pale amber        │  (forces full thumb
            │          fade in last 80px)       │   scroll before reveal)
            │             Morning 5             │
  y = 1484  ├───────────────────────────────────┤
            │                                   │
            │   P5  390 × 585  (2:3)            │  FULL-BLEED, BORDERLESS
            │       Low-angle glowing oven      │  Spans edge to edge
            │       & tall rising dome          │  ~70% of viewport height
            │                                   │
  y = 2069  ├───────────────────────────────────┤
            │     120px warm-to-paper exhale    │  Optional whisper line
  y = 2189  └───────────────────────────────────┘
```

---

### 1. Panel Proportions, Borders & Emotional Staging

Every panel transition (`1→2`, `2→3`, `3→4`, `4→5`) is a **scene-to-scene leap** across consecutive mornings in the same kitchen. Varying frame geometry regulates perceived speed while shifting camera eye-height lets the arc read with all words covered.

| Panel | Size (`390px` ref) | Ratio | Side Margins | Border | Camera Eye-Height & Framing | Scale & Contour Grammar |
| --- | --- | --- | --- | --- | --- | --- |
| **P1 — Morning 1** | `350 × 280px` | `5:4` | `20px` | Crisp `2px` ink | Eye-level establishing shot across counter and oven window | Balanced horizon; generous headroom; calm flat horizontal line establishes the baseline loaf #1 |
| **P2 — Morning 2** | `350 × 245px` | `10:7` | `20px` | Crisp `2px` ink | Slightly elevated (`10–15°` looking down at the counter) | Subtle headroom trim; flat loaf #2 hugs the lower third; Nadia’s posture dips slightly |
| **P3 — Morning 3** | `350 × 200px` | `7:4` | `20px` | Crisp `2px` ink | High angle looking down across the loaf | Vertically squashed frame mimics the flat dough; slight diagonal counter tilt and hunched shoulders inject friction |
| **P4 — Morning 4** | `300 × 195px` | `~3:2` | `45px` inset | Heavy `2.5px` ink | Steep high angle, tight crop crowding loaf #4, jar, and slumped hand/face | Pinched side margins create claustrophobia; subject pressed low against the bottom border |
| **P5 — Morning 5** | `390 × 585px` | `2:3` | `0px` (full-bleed) | **None** | Low angle at oven-glass level, looking **up** at the domed loaf | Massive vertical headroom; rounded upward dome + soft steam arcs anchored by one steady oven-rack horizontal |

**Why this breaks monotony:** Panels 1–4 compress both vertically (`280 → 245 → 200 → 195px`) and then horizontally (`350 → 300px`). Only **one** panel gets the full-bleed, borderless break, so Morning 5 earns maximum contrast (`+90px` wider and `3×` taller than Panel 4).

---

### 2. Vertical Gutter Spacing (Time & Scroll Rhythm)

Treat vertical white space as silence and elapsed time. Total gutter height below each framed panel covers the caption gap (`8px`), a single-line caption (`~20px`), **open pause space**, the next morning’s stamp (`14px`), and the stamp gap (`8px`).

| Zone | Height | Breakdown (top → bottom) | Pacing Role |
| --- | --- | --- | --- |
| Lead-in above **P1** | `48px` | `26px` air → `Morning 1` (`14px`) → `8px` | Clean entry with zero visual clutter |
| **P1 → P2** | `96px` | `8px` → P1 caption (`20px`) → **`46px` air** → `Morning 2` (`14px`) → `8px` | Measured morning-to-morning pause; establishes the pattern |
| **P2 → P3** | `76px` | `8px` → P2 caption (`20px`) → **`26px` air** → `Morning 3` (`14px`) → `8px` | Slightly quicker; repetition starts setting in |
| **P3 → P4** | `64px` | `8px` → P3 caption (`20px`) → **`14px` air** → `Morning 4` (`14px`) → `8px` | Tightest gap; thumb accelerates straight into rock bottom |
| **P4 → P5** | **`280px`** | `8px` → P4 caption (`20px`) → **`204px` silent void** (cool paper warming to pale amber in the final `80px`) → `Morning 5` (`14px`) → `34px` warm fade | Overnight reset; forces the reader to scroll through quiet space before the reveal enters |
| Below **P5** | `120px` | `32px` warm fade → optional whisper line (`20px`) → `68px` paper margin | Calm exhale so phone browser chrome never clips the oven base |

*(If a caption wraps to two lines on narrow phones, add `19px` to that gutter’s caption slot while keeping the open pause ratios intact.)*

---

### 3. Visual Continuity Cues & Abstraction Across Mornings

Because every cut jumps forward one day in the **same kitchen**, readers must immediately tell both *where they are* and *which morning they are reading* without needing prose to explain the jump.

* **Locked spatial spine (zero screen-direction flips):**
  * **Left zone:** Glass sourdough starter jar with a fixed **rubber band** baseline mark. Flat/inert at the band on Mornings 1–4; visibly bubbled and risen past the band on the foreground counter edge in Morning 5.
  * **Center vertical axis:** Align every loaf directly underneath the previous loaf down the center of the `390px` column. Scrolling turns the four flat horizontal disks into a steady visual drumbeat that breaks dramatically when the fifth loaf arches upward along the exact same spine.
  * **Right zone:** Nadia always stands/leans on the right facing left toward the jar and loaf (consistent eyeline and posture progression from hopeful lean → hand on hip → chin propped → forehead bowed → stepping back, looking upward).
* **Silent chronology counter (object state tracking):** Tucked softly into low-contrast background mid-tone on the side cooling rack, track **accumulating prior flat loaves** (`0` in P1 → `1` in P2 → `2` in P3 → `3` in P4 → `4` dimly receding in the lower/side cool shadow of P5). Readers can read the exact count of failed mornings even with the stamps hidden.
* **Persistent micro-props:** Keep the same kitchen towel, oven door handle, coffee mug placement, and subtle backsplash horizon locked across all five frames so only emotional state, dough height, light, and flour dusting evolve. Never drop or relocate props unannounced.
* **Lighting & restrained color progression:**
  * Paper ground: warm off-white (`#f6f4ef`), dark charcoal ink (`#232120`).
  * **Mornings 1–4:** Cool slate-gray morning wash that deepens slightly one step per panel (tired overcast progression). Restrict the single warm accent (muted amber/ochre) to tiny pilot-light or crust hints.
  * **Morning 5:** Full warm golden-amber oven glow radiating outward to meet the vertical fade in Gutter 4→5, turning the single highest-contrast edge in the entire strip onto the soaring domed loaf crust.
* **Abstraction calibration (masking):** Keep Nadia **simplified and iconic** (clean silhouette, expressive brows/shoulders, minimal line texture) so her fatigue and awe read instantly even in the pinched `300 × 195px` Panel 4. Render the **focal baking objects**—starter jar with rubber band, flat-vs-tall loaf silhouette, and oven window/rack—with firmer, more faithful shape detail so attention stays anchored on the physical test. Keep background cabinetry and tile to 2–3 muted tonal masses with no heavy outlines.

---

### 4. Caption Placement & Word-Picture Roles

Keep all text locked to the **single downward spine**—never bounce left/right or place floating text boxes inside tight artwork.

* **Morning stamps (`Morning 1` – `Morning 4`):** `11–12px` tracked uppercase or crisp semibold label, left-aligned directly with each panel’s left border edge (`8px` above the top rule). On **Morning 5**, **center** the stamp inside the lower edge of the `280px` silent gutter (`34px` above the full-bleed top edge) to signal the shift out of the boxed grid.
* **Beat captions (P1–P4 only):** Single crisp line (`14px` sans-serif, `1.35` line height), left-aligned with each panel’s left border edge, placed **`8px` beneath the panel** inside the top of the outgoing gutter. Placing text *below* each frame lets the art hit first (*See → Read → Scroll*) and protects the shorter frames (`200px` and `195px`) from text crowding.
* **Division of labor:** Let the **art** show the flat loaf, slumped posture, stubborn starter line, light shift, and growing stack of past loaves. Use **words** exclusively for internal mood, off-screen tweaks between mornings, or quiet dry tension—zero descriptions of visible baking actions.

*Illustrative interdependent drafts (no invented recipe metrics or schedule facts):*
* **Below P1:** `"First test. Let's see what it does."` *(expectation paired against flat loaf #1)*
* **Below P2:** `"Gave it a warmer spot overnight."` *(off-screen tweak paired against flat loaf #2)*
* **Below P3:** `"Changed the feeding timing. Maybe tomorrow."` *(invisible adjustment + fading patience)*
* **Below P4:** `"Starting to think it's not waking up."` *(internal defeat inside the tightest inset frame)*
* **Inside P5:** **None (picture-only climax).** Let the tall domed loaf inside the oven window land in total silence.
* **Optional whisper line below P5** (`32px` beneath the bleed inside the `120px` exhale buffer, centered, muted ink): `"Good morning."`

---

### 5. How the Fifth-Morning Reveal Lands (Scroll Choreography)

On a `390 × 844px` phone, the vertical coordinates stage the reveal across three natural thumb pauses:

1. **Hook (`y = 0–844px`):** Opens on Morning 1 (`48–328`), Morning 2 (`424–669`), and the upper half of Morning 3 (`745–844`). Readers immediately grasp the looping morning test and feel the rhythm tightening.
2. **Rock bottom & scroll hold (`y = 844–1688px`):** Panel 3 finishes compressing (`945`), pinched inset Panel 4 hits (`1009–1204`), and then **only empty cooling-to-warming gutter opens underneath (`1204–1484`)**. As Panel 4 glides toward the top edge, the final `80px` of gutter softly warms to pale amber before the top crest of the glowing oven arch/rising steam peeks into the bottom of the screen—creating pull without giving away the full height of the loaf.
3. **Full-screen payoff (`y = 1345–2189px`):** One gentle final flick lands the reader squarely on the full `585px` borderless oven reveal framed symmetrically (`139px` warm top clearance including `"Morning 5"` → `585px` Panel 5 → `120px` exhale buffer = `844px` exact). Four design breaks fire together—**border gone, width expands `+90px`, height triples, and cool downward geometry flips to warm upward dome**—holding the reader in place without a single word covering the loaf.

---

*Note: Pixel dimensions assume a `390 × 844px` reference phone; use percentage/aspect-ratio scaling on wider screens (`max-width: 480px`) and keep Panel 5’s `2:3` full-bleed ratio so it still lands inside one viewport without clipping the dome crest.*
*Production check: Test actual scroll speed on a physical phone and trim or widen only Gutter 4→5 (`240–300px`) if Panel 4 remains completely out of view before the amber fade begins.*
