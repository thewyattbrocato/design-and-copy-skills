### Core Structural Concept: Compression Into Release

A horizontal 5-panel strip shows all four flat loaves side by side, leaking the fifth-morning payoff in peripheral vision. In a vertical phone scroll, **scroll distance becomes elapsed time** and **the bottom bezel acts as a curtain**.

The redesign uses **progressive compression** across Mornings 1–4—both panel height *and* vertical gutters tighten slightly as the days turn stubborn—followed by a quiet atmospheric pause, then a **full-bleed vertical breakout** on Morning 5 that physically mirrors oven spring.

---

### Master Canvas & Reference Baseline

- **Master canvas width (`W`):** `800px` (design/export at **`1600px` @2x** for sharp retina line art).
- **Target phone display:** `390px` CSS width (`scale = 0.4875`), assuming `~664–740 CSS px` usable browser height (`~1,360–1,520px` on master canvas) or `844 CSS px` full-screen app height (`~1,730px` on master canvas).
- **Page background:** Warm matte paper tone `#FBF8F3` behind Panels 1–4 so dark borders feel grounded without harsh pure-white glare.
- **Total strip length:** **`5,269px`** (`~2,569 CSS px` on a 390px phone ≈ **3.5–3.9 browser screens** / **~3.0 full-screen app heights**—a brisk 12–18 second read).

---

### 1. Panel Proportions & Rhythm

Panels 1–4 sit inside **`40px` (`0.05W`) side margins** (`720px` inner width) with a crisp **`4px` dark ink border (`#1F1B18`)**. Those side margins reinforce *containment* and *squatness*. Panel 5 drops both the margins and the enclosing top box.

| Stage / Panel | Master Size (`800px` W) | Ratio | Phone CSS (`390px` W) | Frame & Margins | Visual Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Top pad + title | `800 × 140px` | — | `390 × 68px` | Open paper | Compact title strip; keeps P1 above the fold |
| **M1 caption + lock** | `72px` + `24px` | — | `~47px` tall | Left rail (`x=40`) | Sets Day 1 stamp directly over P1 |
| **Panel 1 (Morning 1)** | `720 × 600px` | `6:5` (`0.75W`) | `351 × 293px` | `40px` sides, `4px` border | Establishes Nadia, jar, counter, oven, hopeful flat loaf |
| **Gutter 1 → 2** | `220` + `72` + `24` = **`316px`** | `0.395W` | `~154px` | Open paper | Clear "next morning" beat; holds M2 caption |
| **Panel 2 (Morning 2)** | `720 × 490px` | `~1.47:1` (`0.61W`) | `351 × 239px` | `40px` sides, `4px` border | Headroom drops; second flat loaf feels noticeably tighter |
| **Gutter 2 → 3** | `160` + `72` + `24` = **`256px`** | `0.32W` | `~125px` | Open paper | Subtle speed-up; P2+P3 briefly share one screen (`~573 CSS px`) |
| **Panel 3 (Morning 3)** | `720 × 430px` | `~1.67:1` (`0.54W`) | `351 × 210px` | `40px` sides, `4px` border | Flatter framing; routine turns stubborn |
| **Gutter 3 → 4** | `115` + `72` + `24` = **`211px`** | `0.26W` | `~103px` | Open paper | Tightest morning gap; P3+P4 echo on one screen (`~503 CSS px`) |
| **Panel 4 (Morning 4)** | `720 × 390px` | `~1.85:1` (`0.49W`) | `351 × 190px` | `40px` sides, `4px` border | Peak squatness—widest, lowest, coolest low point |
| **Gutter 4 → 5 (Silence)** | `468` + `72` + `180` = **`720px`** | `0.90W` | `~351px` | Full-width gradient wash | Overnight drumroll; `Morning 5` floats detached |
| **Panel 5 (Morning 5)** | `800 × 1,400px` | **`4:7` (`1.75W`)** | `390 × 683px` | **Full-bleed (`0px` sides), open top** | Towering loaf in glowing oven; fills ~1 settled screen |
| Closing line + safe pad | `36` + `72` + `112` = **`220px`** | `0.275W` | `~107px` | Warm tint fading to paper | Payoff line + thumb/gesture-bar clearance |

*Check on P4 readability:* At `351 × 190 CSS px`, Panel 4 still matches a roomy horizontal comic frame—plenty of height for Nadia's slumped shoulders, the flat loaf, and the starter jar without cramming tiny details.

*Check on Panel 1 opening load:* Top pad (`140`) + M1 caption (`96`) + P1 (`600`) = **`836px` (`~408 CSS px`)**—so the entire first panel lands comfortably above the fold with inviting white space below, without spoiling Morning 2's flat loaf too loudly.

---

### 2. Vertical Scroll Map

```text
  x=0    x=40                  x=400 (loaf spine)          x=760  x=800
  |      |                         |                         |      |
  |      [TITLE]                                                    |  140px
  |      MORNING 1 / Fresh jar, high hopes.                         |   72px (+24 lock)
  |      +---------------------------------------------------+      |
  |      |  [jar]              [flat loaf]          (Nadia)  |      |  600px  (6:5, hopeful)
  |      |_____________________counter y=-110________________|      |
  |      +---------------------------------------------------+      |
  |                            ~220px air~                          |  316px total G1-2
  |      MORNING 2 / Warmer water. Still flat.                      |   (+72 cap, +24 lock)
  |      +---------------------------------------------------+      |
  |      |  [jar]              [flat loaf]          (Nadia)  |      |  490px  (headroom drops)
  |      +---------------------------------------------------+      |
  |                            ~160px air~                          |  256px total G2-3
  |      MORNING 3 / Same ratio, tighter watch.                     |   (+72 cap, +24 lock)
  |      +---------------------------------------------------+      |
  |      |  [jar]              [flat loaf]          (Nadia)  |      |  430px  (compressed)
  |      +---------------------------------------------------+      |
  |                            ~115px air~                          |  211px total G3-4
  |      MORNING 4 / One last try.                                  |   (+72 cap, +24 lock)
  |      +---------------------------------------------------+      |
  |      |  [jar]              [flat loaf]          (Nadia)  |      |  390px  (peak squash)
  |      +---------------------------------------------------+      |
  |                                                                 |
  |      :::::::::: cool taupe -> pre-dawn stillness :::::::::      |  468px  (no spoiler!)
  |                         MORNING 5                               |   72px  (centered, detached)
  |      ~~~~~~~~ warm amber glow + 2-3 steam wisps ~~~~~~~~~~      |  180px  (breaks 24px lock)
  |                                                                 |
  |  (steam rises past dissolved top edge - NO side borders)        |
  |  [full-bleed]           .----crown----.                         |
  |                        /   golden      \                        | 1400px  (4:7 vertical,
  |  [jar overflows]      |   oven spring   |     (Nadia grins)     |          ~1 phone screen)
  |                        \_______________/                        |
  |                       [oven rack / base]                        |
  |                                                                 |
  |                 Same jar. One more night.                       |  220px  (36+72+112 safe)
```

---

### 3. Vertical Gutter Spacing Rules

1. **Asymmetric proximity ratio (captions always own the panel below):**
   - Caption-to-panel lock gap stays fixed at **`24px` (`~12 CSS px`)** on Mornings 1–4.
   - Blank space *above* the next caption stays at least **`115px` (`~56 CSS px`)**—a **~4.8:1** minimum ratio even at the tightest gap (Gutter 3→4)—so the reader never confuses which panel a caption describes.
2. **Tightening cadence builds impatience:** `220px → 160px → 115px` clear gap across Mornings 1–4 compresses both *time* and *thumb travel*, making the flat loaves stack closer together in the reader's short-term memory (`P2+P3` and `P3+P4` briefly share the viewport).
3. **Avoid the "broken image" trap in Gutter 4→5:**
   - **`720px` (`~351 CSS px`)** hits the sweet spot for mobile browsers: long enough that pausing on Panel 4 never spoils the crust, short enough not to feel like the comic ended.
   - **Native app caveat:** If shipping inside a full-bleed app viewer without browser chrome (`844 CSS px` tall), extend Gutter 4→5 to **`920–1,040px`** so the crown stays fully below the fold even if a reader parks Panel 4 near the top bezel.
   - **Never leave Gutter 4→5 flat blank white.** Transition the strip background vertically from cool overcast paper (`#EAE6DF`) → quiet pre-dawn (`#E3DFD8`) → faint warm bakery glow (`#F7E3BE` → `#FBF2DF`) entering Panel 5's top edge, anchored by 2–3 tiny faint rising bubbles/flour motes so the thumb knows to keep moving.

---

### 4. Visual Continuity Cues Across Mornings 1–5

Because the reader scrolls straight down a single column, **horizontal X-alignment turns into a vertical flipbook spine**.

- **Locked counter baseline (`110px` up from the bottom edge of P1–P4):**
  - Pinning the counter edge at `y = -110px` from the bottom means the **bottom horizon never jumps** as you scroll, while the *top border physically lowers* toward Nadia's head and the loaf each morning (`490 → 380 → 320 → 280px` of headroom).
  - On Panel 5, drop the oven rack/hearth base near the lower `~26–29%` (`~360–400px` from bottom), suddenly liberating **`~1,000px` of vertical headroom** for the rise.
- **Three locked vertical columns across every panel:**
  1. **Left rail (`x = 110–210px`) — The starter jar subplot:** Keep the jar in the exact same column in every panel.
     - M1: Neat rubber band near bottom, lazy flat line.
     - M2: New tape note / shifted spot, faint bubbles.
     - M3: Slight condensation, rubber band unchanged.
     - M4 *(planted clue)*: Dough nudging *1–2 mm* above the band—reward for attentive readers and re-reads.
     - M5 *(payoff)*: Frothy, doubled dome pushing against the lid on the left edge.
  2. **Center spine (`x = 400px`) — Loaf & oven window:** Center every flat loaf and the rectangular oven glass behind it on `x = 400px`. Keep one **constant-scale marker** beside the loaf (e.g., a squat ceramic ramekin or bench scraper). In M1–M4, no loaf clears the scraper/ramekin height; in M5, the golden oven-spring crust rockets high above that exact marker *inside* the glowing oven window.
  3. **Right rail (`x = 520–680px`) — Nadia & elapsed-time props:** Repeat Nadia's placement while subtly shifting hair/mug/notes (neat ponytail + teal mug → looser bun → pencil in hair + taped ratio notes piling behind her → bedhead clip + oversized mug → leaning close to the glowing oven glass with warm rim light on her face and hands hovering near oven mitts).
- **Color-temperature withholding (the biggest single payoff lever):**
  - **M1:** Crisp hopeful pale morning blue (`#DCE6EC`), warm accent limited to Nadia's mug.
  - **M2:** Flatter overcast gray-blue (`#D4DCE0`).
  - **M3:** Duller slate-beige (`#CECFC9`), lower contrast on the loaf.
  - **M4:** Coolest, most desaturated taupe-gray (`#C2C1BC`)—emotional rock bottom, holding just one tiny warm ember (oven pilot light or countertop lamp).
  - **M5:** Full saturation release—warm amber oven light (`#F2A23A`), caramelized honey crust (`#C96F1F`), bright steam (`#FFF8E7`), diagonal morning sunbeam. Withholding warm amber across M1–M4 makes Morning 5 feel brighter without changing line weight.

---

### 5. Caption Placement & Typography

Avoid boxed captions *inside* tight panels (they eat 20–25% of Panel 3 and Panel 4's height) and avoid shrunk newspaper-strip font sizes.

- **Sizing (800px master → 390px phone):**
  - Morning stamp (kicker): **`28px`** master (`~13.7 CSS px`), uppercase/small-caps, tracked slightly, medium weight, slate/muted tone matching the day's temperature.
  - Short story line (max ~40–48 chars / 5–9 words): **`34px`** master (`~16.6 CSS px`), crisp regular/hand-lettered face, high-contrast ink (`#1F1B18` on `#FBF8F3`, well above WCAG AAA contrast).
  - Closing payoff line (below P5): **`36px`** master (`~17.6 CSS px`), warm dark espresso ink (`#2B1C11`).
- **Mornings 1–4 placement:**
  - Unboxed text floating cleanly in the gutter, **flush-left at `x = 40px`** (matching the panel border and guiding the eye along a single left-to-right sweep: *Morning stamp → starter jar → flat loaf → Nadia*).
  - Keep any in-panel dialogue ultra-minimal (e.g., a tiny `...` or sigh on M4 only).
- **Morning 5 breaks the pattern twice:**
  - **`Morning 5`** detaches from the `24px` lock, centers itself (`x = 400px`) inside Gutter 4→5, and floats **`180px` above Panel 5's top edge** in warm sepia ink (`#5C3B1E`).
  - **No caption sits over or right above the loaf crown.** The top dome gets 100% open air.
  - **Closing caption** (e.g., *"Same starter. Just needed one more night."*) lands **`36px` below Panel 5**, centered above the `112px` bottom safe area. If the original strip had a spoken word from Nadia, tuck one small, warm whisper-bubble (`"Oh."` / `"Finally."`) beside her in the lower-right corner—never crossing the center loaf spine.

---

### 6. How the Fifth-Morning Reveal Lands (Scroll Choreography)

1. **The false stop (Panel 4 settled mid-screen):** Reader sees the flattest, coolest, tightest box (`390px` tall). Below it sits only cool gray-cream fading quietly downward—zero crust visible.
2. **The overnight pull (Gutter 4→5):** Scrolling through the `720px` atmospheric wash, the reader meets the isolated, centered **`Morning 5`** stamp, expects *another* squat locked box, and instead catches faint warm light rising from the bottom bezel plus 2–3 barely visible wisps of steam/flour motes.
3. **The curtain lifts (top ~30% of Panel 5 enters):** First to clear the bottom edge of the phone is **steam and open sunlit space**, breaking cleanly past where a hard black top border *used* to sit, followed immediately by the blistered dark ear and crown of the dome—full-bleed edge to edge (`800px`). Because there is no squat ceiling, the brain instantly registers height.
4. **The loaf literally rises under the thumb (middle ~40%):** Finishing the swipe reveals vertical caramelized side walls, glowing oven spring, bright amber light bouncing off the glass, and the once-towering bench scraper/ramekin dwarfed beside it.
5. **The poster landing (full Panel 5 settles):** At `800 × 1,400px` (`~683 CSS px` tall), the entire towering loaf, overflowing starter jar, and Nadia's stunned smile land **together in one single settled screen**—never split across two disconnected scroll frames—with the closing caption resting cleanly beneath inside the bottom safe zone.

---

### Production & Publishing Notes

- **Live HTML vs. baked raster captions:** On a web page/blog, render captions and the `G4→5` gradient as live HTML/CSS between image slices (razor-sharp zoom, screen-reader accessible, flexible wrapping on 360px screens). If publishing flat raster images (Webtoon/Tapas/newsletter), bake at `1600px` width (@2x) and write morning-by-morning alt text.
- **Platform slice-height limits:** If slicing into chunks (e.g., Webtoon's `1280px` max slice height), cut strictly across **blank gutters or flat-color gradient sections**—never across captions, Panel 4, or Panel 5's dome/face.
- **Avoid scroll-jacking:** Do not force CSS scroll-snap or artificial delays on Gutter 4→5; natural thumb inertia makes the reveal feel physically earned.
- **Optional subtle web flourish (not required for static reading):** Light CSS/SVG parallax drift on just the 2–3 rising steam curls entering Panel 5 works cleanly as progressive enhancement while keeping the exported image strip 100% self-sufficient.
