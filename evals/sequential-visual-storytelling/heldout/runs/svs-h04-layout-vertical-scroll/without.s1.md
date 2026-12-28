### Core Design Principle
**Horizontal rhythm can't be simply rotated 90°.** Stacking five equal wide panels puts 2–3 mornings on one phone screen at once, which flattens the buildup and spoils the tall loaf before Morning 4 finishes. Instead, use the phone's vertical axis as a physical metaphor: **compress and lock Mornings 1–4** to mimic flat, stuck repetition, **stretch silence** in the fourth gutter, and **break the frame full-bleed and tall** on Morning 5 so the loaf rises *with* the reader's scroll.

---

### 1. Canvas Spec & Panel Proportions

Author at **`800 px` wide** (standard vertical-strip width; renders ~`0.5×` on `390–430 px` phones). Accounting for browser/app chrome, assume **1 phone viewport height (`1 VH`) ≈ `1,500 px`** on the `800 px` canvas (test edge cases down to `1,350 px` and up to `1,680 px`).

* **Panels 1–4 (framed):** `736 px` wide (`32 px` left/right strip margins) with a crisp dark border (`2–3 px`).
* **Panel 5 (full-bleed):** `800 px` wide (side margins and borders disappear).
* **Horizontal safe zone:** keep text, faces, and focal details inside `x = 60–740 px`.

| Band | Strip `y` Range | Width × Height | Ratio / Frame | `VH` Share | Role |
|---|---|---|---|---|---|
| **Top header / entry pad** | `0 – 200` | `800 × 200 px` | Seamless bg | `0.13 VH` | Clears mobile chrome; title + `MORNING 1` stamp |
| **Panel 1 — Morning 1** | `200 – 700` | `736 × 500 px` | `1.47:1` bordered | `0.33 VH` | Establishes camera, starter jar, first flat loaf |
| **Gutter 1 → 2** | `700 – 900` | `800 × 200 px` | Flat cool bg | `0.13 VH` | P1 note + quick overnight blink + P2 stamp |
| **Panel 2 — Morning 2** | `900 – 1,400` | `736 × 500 px` | `1.47:1` bordered | `0.33 VH` | Pairs with P1 on Screen 1 to lock the pattern |
| **Gutter 2 → 3** | `1,400 – 1,650` | `800 × 250 px` | Slightly cooler | `0.17 VH` | P2 note + slight drag + P3 stamp |
| **Panel 3 — Morning 3** | `1,650 – 2,150` | `736 × 500 px` | `1.47:1` bordered | `0.33 VH` | Stubborn routine, rising fatigue |
| **Gutter 3 → 4** | `2,150 – 2,490` | `800 × 340 px` | Muted slate tint | `0.23 VH` | P3 note + heavier pause + P4 stamp |
| **Panel 4 — Morning 4** | `2,490 – 2,900` | `736 × 410 px` | `1.80:1` letterbox | `0.27 VH` | **Compressed height**—squashed ceiling, lowest point |
| **Gutter 4 → 5 (The Turn)** | `2,900 – 3,780` | `800 × 880 px` | Cool → warm fade | `0.59 VH` | P4 note + silent overnight thermal shift & anti-spoiler |
| **Panel 5 — Morning 5** | `3,780 – 5,220` | **`800 × 1,440 px`** | **`5:9` full-bleed** | **`0.96 VH`** | Hero vertical reveal inside the glowing oven |
| **Bottom exit pad** | `5,220 – 5,520` | `800 × 300 px` | Warm cream fade | `0.20 VH` | Clears bottom phone UI; lets the loaf linger |

**Total strip height:** **`5,520 px` (`~3.68 VH`)** — three to four relaxed thumb flicks.

```text
  0 px ┌──────────────────────────────────┐
       │        title + MORNING 1         │  200 px
       │  ┌────────────────────────────┐  │
       │  │   Panel 1 (flat loaf)      │  │  500 px  ┐
       │  └────────────────────────────┘  │          │
       │  note  ·  98 px air  · MORNING 2 │  200 px  ├─ Screen 1 (~1,454 px)
       │  ┌────────────────────────────┐  │          │  Pairs Mornings 1 & 2
       │  │   Panel 2 (flat loaf)      │  │  500 px  ┘
       │  └────────────────────────────┘  │
       │  note · 148 px air  · MORNING 3  │  250 px
       │  ┌────────────────────────────┐  │
       │  │   Panel 3 (flat loaf)      │  │  500 px  ┐
       │  └────────────────────────────┘  │          │
       │  note · 238 px air  · MORNING 4  │  340 px  ├─ Low-point pair (~1,352 px)
       │  ┌────────────────────────────┐  │          │  P4 squashed 18% shorter
       │  │  Panel 4 (flattest/slump)  │  │  410 px  ┘
       │  └────────────────────────────┘  │
       │  note                            │
       │     ░░░░░░░░░░░░░░░░░░░░░░░░     │  880 px  (826 px pure gradient air:
       │     ▒▒▒▒▒▒ cool → amber ▒▒▒▒     │           slate → parchment → honey)
3780px │     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓     │
       │            MORNING 5             │  0–220   (no top border; melts in)
       │         ~ ~ steam ~ ~            │  220–420 (non-spoiler buffer)
       │       [ Nadia's reaction ]       │  420–680
       │                                  │           1,440 px full-bleed
       │       ╔════════════════╗         │           (0.96 VH hero poster)
       │       ║  TALL OVEN     ║         │  680–1260
       │       ║     LOAF       ║         │
       │       ╚════════════════╝         │
       │     open oven door / warm glow   │ 1260–1440
5220px └──────────────────────────────────┘
       │        300 px cream tail         │
5520px └──────────────────────────────────┘
```

*Why crop Panel 4 at `410 px` instead of matching `500 px`?* Keep the **bottom countertop edge fixed** and drop only the **top frame edge** down `90 px`. The loaf stays aligned to the exact same visual baseline while the ceiling physically presses down on Nadia's slump—making the fourth failure feel claustrophobic before the frame opens up.

---

### 2. Vertical Gutter Spacing & Pacing

Uniform gutters kill momentum. Here, **pure blank air** (excluding caption text height) accelerates unevenly across the first four mornings and then stretches sharply before the reveal:

*Overhead math per inter-panel gap:* each panel's lower note uses `18 px` top gap + `36 px` single-line height (`54 px`), and the next panel's stamp uses `32 px` line height + `16 px` bottom gap (`48 px`). Total caption overhead = **`102 px`**.

| Transition | Border-to-Border | Caption Overhead | Pure Empty Air | Ratio / Feel |
|---|---|---|---|---|
| **G1 → 2** | `200 px` | `102 px` | **`98 px`** | `1.0×` — crisp, brisk "same again" beat |
| **G2 → 3** | `250 px` | `102 px` | **`148 px`** | `1.5×` — subtle drag as optimism fades |
| **G3 → 4** | `340 px` | `102 px` | **`238 px`** | `2.4×` — heavy sigh into the lowest morning |
| **G4 → 5** | `880 px` | `54 px` (P4 note only) | **`826 px`** | **`8.4×` — silent overnight turn (no extra panel needed)** |

* **Preventing the "broken image load" reflex:** `826 px` of flat white looks like a loading glitch on mobile. Fill Gutter `4 → 5` with a continuous **vertical gradient wash** from cool slate-gray (`#D8DCE0`) through parchment (`#EFECE6`) to pale amber (`#F7E3C6`), plus 2–3 barely visible rising dust/steam motes near the bottom `200 px` so the eye instinctively keeps scrolling.
* **No silent extra panel:** the empty gradient gutter itself supplies the overnight pause without breaking the 5-panel structure.

---

### 3. Visual Continuity Cues Across the Five Mornings

Give fast mobile scrollers **macro visual anchors** they can read at a glance without pinching to zoom:

1. **Locked Counter Horizon → Perspective Break**
   * **Panels 1–4:** Lock the camera straight-on/slight 3/4 eye-level with the countertop plane at **`~62%` down** from the baseline-equivalent frame height (i.e. `~190 px` up from the bottom border in all four panels, keeping the loaf's base `(x, y)` locked).
   * **Panel 5:** Break the lock completely—push straight into a **slightly low-angle view of the open oven cavity** so the loaf looks monumental.
2. **Fixed Scale Benchmark & Loaf Profile**
   * Keep the **same ceramic mug or oven-rack bar** directly beside the baking surface in all 5 frames. Across Mornings 1–4, the wide, pale, disc-like loaves sit *below* the mug's rim (Morning 4 slightly wider and flatter, slumped like an exhausted puddle). On Morning 5, the exact same mug/rack line sits in frame—now eclipsed by a blistered mahogany boule roughly **3× taller**.
3. **The Starter Jar Arc (Left-Third Anchor)**
   * Place the glass jar with a rubber band in the same left-side counter spot across Mornings 1–4:
     * **M1:** Flat surface right at the band; tidy glass, optimistic lid askew.
     * **M2:** Tiny pinprick bubbles; band moved down slightly.
     * **M3:** Dried flour ring around the neck, crusted spoon leaning against it, tiny sticky note (`1:2:2?`).
     * **M4:** Grayish separation line / zero lift below a tired marker line, flour smudges multiplying.
     * **M5:** Visible at the **foreground edge** of the oven frame—foam webbed with big bubbles pushing up the jar lid.
4. **Proving *Consecutive Mornings* (Not Same-Day Batches)**
   * **Changing shirts under the same apron:** Swap Nadia's top every morning (e.g., sage tee → striped sleep shirt → faded hoodie → rumpled sweatshirt → crisp rolled-sleeve shirt) while the **same apron picks up one more flour handprint/dust smudge each day**.
   * **Physical backlog:** Stack previous mornings' wrapped/sliced flat loaves subtly on a back counter tray (0 → 1 → 2 → 3 flat discs visible in the corner)—an instant, text-free day counter.
   * **Posture & fatigue:** Upright, hopeful two-handed mug grip (M1) → looser bun, lower shoulders (M2–M3) → chin propped on countertop, eye-level with the flat loaf (M4) → jolted upright, oven mitts frozen mid-air (M5).
   * **Secondary flavor detail:** Stove clock creeping slightly later (`6:42`, `6:48`, `6:55`, `7:04` — draw digits `≥24 px` tall on the `800 px` canvas, or drop text digits altogether if they shrink below legibility).
5. **Palette & Value Ramp**
   * **M1–M3:** Cool pre-dawn blue-gray kitchen (`#C7D0D8` wall tone), flat overhead light, pale blonde crusts.
   * **M4:** Lowest contrast in the strip—murky slate wash, weak hood light, zero warm specular highlights.
   * **G4→5:** Smooth slate → parchment → warm honey wash.
   * **M5:** High-contrast **amber-gold oven backlight** (`#F4A236`–`#FFD89A`), warm morning shafts angled across the oven lip, deep caramelized crust. *(Check in grayscale: the flat-midtone → high-contrast backlit jump should carry the turn even without color.)*

---

### 4. Caption Placement & Mobile Reading Flow

Use a **three-tier system** tailored to vertical eye tracking (`stamp → image → short note`), treating each morning as one tight visual card separated by wide gutters.

| Element | Panels 1–4 Placement | Panel 5 Placement | Size (`800 px` canvas) | Constraint |
|---|---|---|---|---|
| **Morning Stamp** (`MORNING 1`–`4`) | **Outside**, `16 px` above top border, left-aligned to `x = 32 px` | **Inside** top melt zone (`local y = 130 px`), **centered, unboxed**, lighter tracking in warm charcoal | `28–30 px` uppercase (`~14–15 px` rendered) | Frees cramped interiors; acts as chapter rhythm |
| **Test Log / Thought** (e.g., `"Too cold? Moved by router."`) | **Outside**, `18 px` below bottom border, left-aligned to `x = 32 px` (max 1 line) | **Omitted** (pure silence) or single whisper word (`"Oh."`) below the oven door lip (`local y = 1,310 px`) | `26–28 px` regular (`~13–14 px` rendered) | **6–8 words max**; reader sees flat loaf *before* dry reaction |
| **Micro SFX** (optional) | Tiny flat horizontal letters beside loaf/spoon (*tink*, *thud*) | Delicate warm *crck…* / rising heat wisps curving *upward* beside steam | Subtle / secondary | Never cross Nadia's face or the bread's ear/crown |

* **Why captions live outside Panels 1–4:** Internal speech bubbles cover bread/jar clues inside a `500 px` / `410 px` frame and break visual rhyme. External `stamp → frame → note` cards keep every morning identical and crisp, so breaking that box structure on Morning 5 feels unmistakable.
* **Thumb & chrome clearance:** Avoid parking text along the extreme left/right `60 px` margins (thumb drag zones) or right up against the very top/bottom `100 px` edges of the resting canvas.
* **Note on P4's caption:** Use a terse 2–3 word sigh (`"Last try."`)—or drop it entirely—so the reader glides straight into the `826 px` warm gradient pause.

---

### 5. Fifth-Morning Reveal Choreography

Mapped to the reader's thumb drag, with exact **anti-spoiler math**:

* **Anti-spoiler check:** When Morning 4's stamp sits near the top of the phone (`y = 2,442 px`), the bottom edge of a standard `1,500 px` viewport lands at `y = 3,942 px` (only `162 px` into Panel 5). Even on an extra-tall `1,680 px` phone, the bottom lands at `y = 4,122 px` (`342 px` into Panel 5). Keeping the **top `420 px` of Panel 5** (`y = 3,780–4,200 px`) free of the loaf guarantees **zero premature reveal** on every common phone height until Morning 4 scrolls completely off-screen.

**Beat-by-beat inside Panel 5 (`local y = 0–1,440 px`):**

1. **`local y = 0–220 px` — Borderless Entry & Stamp:** No horizontal black line slams down; the amber gutter melts straight into sunlit kitchen plaster/steam, greeting the eye with a quiet, unboxed `MORNING 5`.
2. **`local y = 220–420 px` — Steam Anticipation:** Pale curling ribbons of steam and diagonal golden rim-light travel upward—confirming heat and lift before any crust peeks into view.
3. **`local y = 420–680 px` — Reaction Before Object:** Nadia's face enters *above* the loaf—eyebrows raised, oven-mitted hands paused mid-reach, lit from below by oven glow. Showing her awe first compels the final short thumb pull to see what stunned her.
4. **`local y = 680–1,260 px` — The Vertical Payoff (`580 px` tall):** Full-bleed golden oven cavity framing the towering, cracked-ear domed boule rising *past* the familiar rack/mug line. Vertical steam trails and upward-flaring oven walls mirror the upward rise, while side borders vanish so the scene feels wider and bigger than Mornings 1–4.
5. **`local y = 1,260–1,440 px` + `300 px` tail — The Settle:** Open pull-down oven door silhouette + glowing kitchen floor reflection + cream fade-out beneath. Because Panel 5 is `1,440 px` tall (`0.96 VH`) and the core action sits inside `local y = 220–1,260 px` (`1,040 px`), the entire moment lands cleanly as one poster frame even on compact phones without scroll ping-pong.

---

### Quick Production & Export Checklist
* **Tile slicing:** If your publishing platform splits tall strips (e.g., `1,280 px` max slice height), place slice boundaries strictly inside open gutters or the non-spoiler steam zone—never across captions, Nadia's face, or the loaf dome.
* **Thumb-scroll test:** Export a single low-res `390 px` PNG/HTML preview and scroll it one-handed on a real phone (short and tall screen ratios) to verify: (a) M1+M2 read as a pair at launch, (b) M4 clears the top before the loaf crown enters, (c) P4's caption + M5's steam read crisply without pinch-zooming.
* **Grayscale pass:** Toggle grayscale before finalizing color to confirm M1–M4 stay muted/flat and M5 still pops on light-vs-dark contrast alone.
