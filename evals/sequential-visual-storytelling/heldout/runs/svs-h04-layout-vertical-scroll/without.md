### Core Concept: Compression → Slump → Warmth → Release

In a horizontal 5-panel strip, peripheral vision spoils the tall golden loaf before the reader finishes Morning 1. On a phone, the viewport acts as a curtain. This redesign keeps the **exact 5-panel structure** and turns **panel aspect ratio, side margins, and vertical gutters** into the pacing engine:

- **Mornings 1–3** progressively flatten inside boxed margins to mimic a repetitive pancake rut.
- **Morning 4** opens up vertically—*not* for the loaf, which stays flat, but for empty gray headroom that deepens the slump.
- **Gutter 4→5** holds cool silence, prevents any spoiler peek, and gradually pre-heats to amber.
- **Morning 5** drops the side borders and bursts **full-bleed** to fill the phone screen in a single uncropped hero frame.

---

### Canvas & Viewport Baseline

- **Master canvas:** `800 px` wide × `4,810 px` tall (`~2,345 CSS px` on a `390 px` phone; `scale = 0.4875×`).
- **Active phone viewport:** `~750 CSS px` usable reading height (accounting for phone/app chrome on a `390 × 844` device) ≈ **`1,540 px` master = `1.0` screen height**.
- **Total scroll length:** `~3.1` visible screen heights (~10–15 seconds of unhurried scrolling).
- **Borders & margins:**
  - Panels 1–4: `40 px` outer margins (`720 px` live panel width), crisp `3–4 px` warm charcoal border (`#2B2623`) on warm off-white paper (`#F5F3EE`).
  - Panel 5: `0 px` side margins (**full-bleed `800 px`**), no side or bottom border.

---

### Panel Proportions & Gutter Spec

| Element | Size (`W × H` px) | Ratio / Margins | % of Screen (`1,540 px`) | Vertical `y` Range | Pacing Role |
|---|---:|---|---:|---:|---|
| Top lead-in margin | `800 × 140` | Paper `#F5F3EE` | ~9% | `0–140` | Breathing room below phone chrome |
| **Panel 1 — Morning 1** | `720 × 450` | `16:10` · `40 px` sides | ~29% | `140–590` | Baseline establishing shot |
| Gutter 1→2 | `800 × 180` | Cool paper | ~12% | `590–770` | Crisp overnight beat |
| **Panel 2 — Morning 2** | `720 × 405` | `16:9` · `40 px` sides | ~26% | `770–1,175` | Slightly flatter; locks the pattern |
| Gutter 2→3 | `800 × 120` | Cool paper | ~8% | `1,175–1,295` | **Tightened gap** speeds up the rut |
| **Panel 3 — Morning 3** | `720 × 375` | `~19:10` · `40 px` sides | ~24% | `1,295–1,670` | Flattest, most compressed frame |
| Gutter 3→4 | `800 × 280` | Cool paper | ~18% | `1,670–1,950` | **Widened gap** slows the thumb |
| **Panel 4 — Morning 4** | `720 × 520` | `~7:5` · `40 px` sides | ~34% | `1,950–2,470` | Taller frame = heavier gray slump |
| Gutter 4→5 *(curtain)* | `800 × 840` | `#F5F3EE` → `#F7D794` | ~55% | `2,470–3,310` | **Spoiler lock + oven pre-heat** |
| **Panel 5 — Morning 5** | `800 × 1,360` | `10:17` · **full-bleed** | ~88% | `3,310–4,670` | Single-screen vertical explosion |
| Bottom release margin | `800 × 140` | Warm cream fade | ~9% | `4,670–4,810` | Lets full Panel 5 center cleanly |

**Why cap Panel 5 at `1,360 px` (~88% screen) instead of a 2-screen panorama?**
A loaf's rise reads through contrast between the **oven base and the top dome**. If Panel 5 exceeds one screen height, the reader scrolls past the dome before seeing the base (or vice versa) and never feels the whole vertical leap simultaneously. At `1,360 px`, the final viewport (`y: 3,270–4,810`) fits `40 px` of warm top glow + all of Panel 5 + `140 px` bottom buffer at once—and even on shorter phones (`375 × 667`, `~1,280 px` master height), only soft top steam clips.

**Quick visual map:**
```text
┌──────────────────────────────┐  y=0
│  Morning 1.                  │
│  ┌────────────────────────┐  │  720×450 (16:10)  ─┐
│  │ jar  [flat]    6:15 AM │  │                    │
│  └────────────────────────┘  │                    │
│                              │  180 px gutter     │ Screen 1
│  Morning 2.                  │                    │ (1+2 full,
│  ┌────────────────────────┐  │  720×405 (16:9)    │  top of 3
│  │ jar  [flat]    6:15 AM │  │                    │  peeks)
│  └────────────────────────┘  │                    │
│  Morning 3.                  │  120 px gutter     │
│  ┌────────────────────────┐  │  720×375 (19:10)  ─┘
│  │ jar  [flat]    6:15 AM │  │
│  └────────────────────────┘  │
│                              │  280 px gutter (pace drops)
│  Morning 4.                  │
│  ┌────────────────────────┐  │  720×520 (7:5)
│  │   (heavy gray air)     │  │
│  │ jar  [flat]    6:15 AM │  │
│  └────────────────────────┘  │
│                              │  0–380 px cool paper (#F5F3EE)
│           ·  ·  ·            │  380–560 px quiet scroll-pull
│          Morning 5.          │  + centered Day 5 tag
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  560–840 px warm amber fade
├──────────────────────────────┤  y=3,310 (full-bleed, no sides)
│     steam + Nadia's face     │  top ~32% (top 160–200 px pure
│                              │            steam/glow headroom)
│     ┌──────────────────┐     │
│     │  TALL GOLDEN     │     │  middle ~40% (oven cavity +
│     │   BOULE + EAR    │     │               blistered dome)
│     └──────────────────┘     │
│   open oven door + base      │  bottom ~28% (scale anchor)
└──────────────────────────────┘  y=4,810 (140 px bottom buffer)
```

---

### Visual Continuity Cues Across the Five Mornings

Because a phone only shows 1–2 panels at once, readers cannot compare panels side-by-side without scrolling back. Lock **three vertical lanes** inside Panels 1–4 so scrolling feels like flipbook time-lapse:

1. **Left lane (`0–28%` width) — The starter jar datum:** Keep the jar identical in size and counter height across Panels 1–4, with a **fixed horizontal rubber band** on the glass. Show tiny, quiet evolution below/near the band (sluggish flat → sparse bubbles → stalled → creeping slightly upward with a subtle clue on Morning 4, such as Nadia wrapping it in a wool dish towel or moving it closer to the warm oven pilot light). That plants cause-and-effect without extra text.
2. **Center lane (`28–72%` width) — The loaf & tile ruler:** Place every flat loaf on the **exact same wooden board** aligned vertically against a repeating **subway-tile backsplash**. Use the bottom grout line as a silent ruler:
   - Mornings 1–4: Keep the flat loaf locked at **`~240 px` wide × `45–52 px` tall** (`~1:5` pancake), never clearing the bottom tile course—so Morning 4's taller frame emphasizes empty air *above* the failure.
   - Morning 5: Push in slightly so the boule spans **`~400–440 px` wide × `280–340 px` tall** (a believable `~4:3` oven-sprung dome with a blistered ear, not a cartoonish soufflé), surrounded by a tall glowing column of oven cavity and steam (`~540 px` of light Halo/space).
3. **Right lane (`72–100%` width) — Fixed clock & Nadia's body:** Keep the **wall clock locked at `6:15 AM`** (or identical hand position) across all five mornings to signal *consecutive mornings* wordlessly. Track fatigue strictly through posture and small accumulation details:
   - **Morning 1:** Neat bun, clean apron, upright curious lean.
   - **Morning 2:** Flour smudge on cheek, hand on hip, slightly flatter slice/tally `#2`.
   - **Morning 3:** Looser hair, +1 under-eye line, chin propped on fist, spatula abandoned in bowl.
   - **Morning 4:** Crooked clip, sleeves pulled over knuckles, head resting near folded arms, untouched mug. Put a small **diegetic counter** (`MON`–`FRI` tear-off calendar or masking-tape tally marks `I` → `IIII`) on the jar/wall so re-readers catch the streak visually.
4. **Color temperature inversion:** Keep Mornings 1–4 in cool, desaturated pre-dawn slate-blues and muted grays (`~5800K–6500K` feel), with pale under-browned crusts. Drain Morning 4 to the lowest contrast and grayest value. Then **invert completely in Morning 5**: deep espresso outer shadows, saturated honey-gold/amber oven light (`~2700K–3200K`), luminous cream steam, and a glossy mahogany-caramel crust.

---

### Caption Placement & Mobile Typography

- **Scale for phone legibility:** On an `800 px` master, set primary captions at **`34–38 px`** (`~17–19 CSS px` on a `390 px` phone; hard floor `28 px` / `~14 CSS px`). Keep all text at least `40 px` (`~20 CSS px`) inside the canvas edges, including on full-bleed Panel 5.
- **Mornings 1–4 — Outside the top-left border:** Place each day marker `16–20 px` *above* the panel frame, flush-left with the `40 px` margin. Keeping text outside avoids stealing height from the already-compressed `375–450 px` panels and builds a dry "baker's log" cadence. Shorten the lines to mirror Nadia's thinning patience (e.g., `Morning 1. Flat.` → `Morning 2. Still flat.` → `Morning 3. Brick.` → `Morning 4.`).
- **Optional internal dialogue:** Limit to **one short line (`≤ 8–10 words`)** in the quiet upper-right wall space—never over Nadia's face or the loaf—creating a crisp top-left → center → right diagonal read. If the comic works silently, keep only the day captions.
- **Morning 5 — Break the caption system:** Do *not* pin a top-left label to the borderless hero image.
  - Float **`Morning 5.`** centered and small inside the `840 px` silence gutter (`~220–260 px` above Panel 5's top edge, warm charcoal `#2B2623` on `#FBF0D9` for `>12:1` contrast). The reader absorbs the day label *before* seeing any crust.
  - Keep the **crown and oven cavity completely text-free** (at most one tiny, quiet hand-lettered sound effect like *`crk…`* near the blistered ear).
  - If the strip has a closing kicker (*"Finally."* or similar), place it **centered below the hinged oven door** in the `140 px` bottom margin so the visual payoff always lands before the words.

---

### How the Fifth-Morning Reveal Lands (Scroll Choreography)

1. **Opening view (`y = 0–1,540`):** Mornings 1 and 2 appear in full, with the top two-thirds of Morning 3 peeking above the fold (cutting just above its flat loaf so the reader's very first thumb-flick confirms *"yup, flat again"*).
2. **Mid-scroll pause (`y ≈ 1,640–3,180`):** After accelerating through compressed Morning 3 and crossing the wider `280 px` gap, Morning 4 settles comfortably in the upper half of the screen. The viewport bottom shows **only cool, empty off-white paper**—Panel 5 still sits **`128 px` below the fold**, preventing any amber or crust spoiler.
3. **The silence & pre-heat (`y ≈ 2,470–3,310`):** Pure empty gutters longer than ~50% of a phone screen risk readers assuming the comic ended. Avoid that false stop by splitting the `840 px` gutter into three beats:
   - `0–380 px`: Cool quiet paper (`#F5F3EE`)—emotional exhale after Morning 4.
   - `380–560 px`: Subtle vertical pull cue (3 faint rising dots or a single delicate steam wisp) + centered **`Morning 5.`** floating solo.
   - `560–840 px`: Seamless warmth gradient (`#F5F3EE` → `#FBF0D9` → `#F7D794`) bleeding straight into Panel 5, mimicking heat slipping from an oven door.
4. **Top-down entry physics:** Because vertical scrolling brings the *top* of Panel 5 onto the screen first, choreograph the top **`160–200 px` purely as warm cream glow and rising steam** (protecting against accidental overshoot peeking on Morning 4). Below that, Nadia's astonished, smiling face enters first—hands lifted, eyes wide looking down—followed instantly by the blazing oven cavity and the tall golden boule anchored on the open hinged door.
5. **Final rest (`y = 3,270–4,810`):** Everything locks inside one unobstructed phone screen: Nadia's reaction, the towering loaf's base-to-ear height, the warm amber glow, and the quiet release margin below.

---

### Production & Export Note

If your publishing platform slices long strips into stacked tiles, **place slice cuts inside the solid cool paper of Gutter 2→3 or Gutter 3→4**, and keep **Gutter 4→5's amber gradient + Panel 5 together as one unbroken slice** whenever file limits allow, avoiding compression seams across the gradient and steam glow.
