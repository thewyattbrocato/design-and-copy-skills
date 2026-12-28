## Vertical Scroll Layout & Pacing Plan (5 Panels)

Built for a single-column **`390 × 844 px`** phone viewport (`~700–744 px` safe visible height with mobile browser chrome). Rather than stacking shrunken horizontal boxes down the screen, panels `1–4` use chunky vertical-friendly crops inside crisp inset borders (`20 px` side margins, `2 px` border) while tightening gaps accelerate mornings `2–4`, followed by a silent vertical pause and one full-bleed borderless reveal on morning `5`.

### 1. Proportions, Gutters & Total Scroll Rhythm

Total strip height: **`2796 px`** (`~3.3` phone screens). Top safe padding: **`24 px`**. Bottom exhale cushion: **`72 px`** (fading warm cream back to `#f7f5f0` page ground).

Every inter-panel gap splits cleanly into **blank gutter space** (perceived silence/time) plus a **snug caption block** attached `8 px` above the incoming panel (at least a `3:1` proximity ratio even at the tightest beat, so every caption clearly belongs to the panel below it).

| Beat | Blank gutter above | Caption block | Panel box (`W × H` at `390 px`) | Aspect | Margins & border | Pacing role |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1 — Morning 1** | `24 px` top pad | `48 px` | `350 × 350 px` | `1:1` | `20 px` inset · `2 px` closed | Hopeful baseline; establishes kitchen anchor and starter jar. |
| **2 — Morning 2** | **`64 px`** (`clamp(52px, 8svh, 76px)`) | `48 px` | `350 × 295 px` | `~6:5` | `20 px` inset · `2 px` closed | Slight vertical tighten; first quiet doubt. Ends at `y = 829 px` (fits opening viewport). |
| **3 — Morning 3** | **`36 px`** (`clamp(30px, 4.5svh, 44px)`) | `48 px` | `350 × 245 px` | `10:7` | `20 px` inset · `2 px` closed | Tightest height; accelerates frustration and crowds Nadia’s shoulders without dropping into a skinny ribbon. |
| **4 — Morning 4** | **`24 px`** (`clamp(20px, 3svh, 30px)`) | `48 px` | `350 × 300 px` | `~7:6` | `20 px` inset · `2 px` closed | Snaps straight out of Morning 3, then expands slightly to drop tempo to a quiet low point. |
| **5 — Morning 5** | **`520 px`** (`clamp(420px, 62svh, 600px)`) | `24 px` stamp only | **`390 × 650 px`** | **`3:5`** | **`0 px` full-bleed · no border** | Silent vertical pause breaking into the single structural climax of the strip. |

*Transition distance note:* All four cuts (`1→2`, `2→3`, `3→4`, `4→5`) are **scene-to-scene** leaps across ~24 hours. No extra transition panels are added; time bridges sit inside the anchors below.

---

### 2. Visual Continuity Cues Across the Five Mornings

Keep five anchors locked so the four consecutive morning jumps feel instantaneous and effortless to track:

1. **Consistent left-to-right axis:** Nadia stays on the **left facing right**; the oven/baking pan and loaf sit on the **right**. Even in a vertical scroll, keeping every panel oriented the same way lets readers compare posture and loaf height instantaneously.
2. **Locked horizontal loaf datum (Panels 1–4 → 5):** Place the oven rack/pan lip along the exact same horizontal line in Panels `1–4` so all four flat loaves register mentally as the same low disc. Anchor that **same rack lip low** in the bottom quarter of Panel `5` so the tall crown measures visibly against four mornings of failure.
3. **Recurring starter jar (object-state tracking):** Place the same glass jar with a rubber-band level line at the same counter-edge spot in Panels `1–4`, barely clearing the band with flat starter. Show the **same jar** again inside Panel `5` (edge of frame, outside the oven heat or on the counter edge beside the door) visibly bubbled and domed past the band—closing the cause-and-effect loop *after* the reveal pause, never spoiling it inside Gutter `4`.
4. **Time-bridge stamp & subtle progression:** Anchor `Morning 1` through `Morning 5` flush-left on the same `x = 20 px` rail. Keep backgrounds stripped to 2–3 calm tonal layers so small frames never clutter (no busy kitchen shelves or extra props).
5. **Abstraction calibration (masking):** Keep Nadia’s figure and face simplified and iconic (clean silhouette, expressive brows/shoulders, minimal line weight) so emotion reads instantly even in the `245 px` Panel `3`. Render the starter jar, rubber-band line, oven window frame, baking pan rim, and sourdough crust/ear concretely so the stubborn dough and baking payoff carry the visual focus.

### Emotional Staging (Caption-Free Read Test)

Covering every word should still show four flat defeats giving way to a triumphant rise:

| Panel | Camera eye-height | Nadia’s scale & frame position | Contours & line energy | Light / color massing | Loaf & jar read |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Level | Medium, balanced left half; leaning forward, open brow. | Steady horizontals, mild rounded shapes. | Cool-neutral dawn shaft; soft flour whites & muted slate. | Flat puck flush with pan lip; starter flat at band. |
| **2** | Slightly above pan | Slightly closer crop; tilted head, hand hovering. | First slight arm/neck diagonal against flat rack line. | Same cool dawn, fractionally cooler gray wall. | Second flat puck; tiny condensation/flat top on jar. |
| **3** | Mild high angle | Shoulders and frame top crowd Nadia tight left-to-center. | Sharp diagonals (slumped wrists, bent elbows, furrowed brow). | Tighter darker mid-tone kitchen wall behind Nadia. | Third flat puck, stark outline against muted background. |
| **4** | High angle looking down | **Small Nadia** tucked low-left under heavy empty upper wall. | Rounded slumped shoulders, hands flat/still; exhausted horizontal stillness. | Desaturated, flattest cool slate morning light. | Fourth lonely flat disc; tiny visual density. |
| **5** | **Low angle looking up** | Warmly lit face & open shoulders low-left, looking **up** at the oven door (or caught in glass reflection). | Soaring rounded dome erupting upward; steady horizontal rack returns underneath. | **Warm golden oven-lamp amber** radiating outward across dark oven interior; single highest-contrast edge on the blistered crust crown. | Tall cracked, golden-eared loaf dominating upper-middle frame; jar active past band. |

---

### 3. Caption Placement & Word-Picture Division

- **Downward spine only:** Place all stamps and captions outside the art box on a single left-aligned rail (`x = 20 px`, `max-width: 310 px` / `~34 ch`, `15 px` sans-serif, `line-height: 1.35`, `8 px` below caption to panel top border). Never bounce captions between top, bottom, and inside-panel bubbles across consecutive frames.
- **No redundant narration:** Give **drawings** visible action, flat vs. tall loaves, starter level, posture, and light shift. Give **words** invisible expectation, smell/off-screen hope, rising frustration, and stakes. Words land right *before* the panel so the drawing delivers the punchline.
- **Morning 5 is wordless inside the art:** Drop the body caption entirely so the tall golden dome lands as a pure picture-only beat. Keep only the whisper-quiet `Morning 5` stamp in muted warm ink aligned at `x = 20 px`, `8 px` above Panel `5`’s full-bleed top edge, completing the 24-hour bridge without cluttering the frame.

Suggested interdependent captions (drop-in replacements if the original horizontal strip’s lines merely narrate the flat loaves):

- **Morning 1:** `Morning 1` — *"The recipe promised a dome."*
- **Morning 2:** `Morning 2` — *"Swore it smelled livelier last night."*
- **Morning 3:** `Morning 3` — *"Starting to take this personally."*
- **Morning 4:** `Morning 4` — *"One last try before I call it."*
- **Morning 5:** `Morning 5` — *(no body caption — wordless visual payoff)*

---

### 4. How the Fifth-Morning Reveal Lands

Three scroll positions control timing so the payoff cannot spoil early:

1. **Opening load (`y = 0`):** Shows Morning `1` (`350 × 350`), the calm `64 px` pause, and Morning `2` (`350 × 295`, ending at `y = 829 px`), with just the start of the tightened Gutter `2` pulling the thumb downward.
2. **Stall & silence (`y ≈ 1172`):** After briskly rolling past compressed Mornings `2→3→4`, Morning `4` lands in the upper half of the screen (`y = 58..358`). The remaining **`486 px`** of viewport below it is pure empty paper—Gutter `4` runs `520 px` (`#f7f5f0` plain paper for the top `350 px`, fading via subtle linear gradient across the bottom `170 px` into `#f6e8cf` warm oven-cream). **Zero edge of the loaf or `Morning 5` stamp peeks above the fold.** Only calm silence precedes the next thumb flick.
3. **Full-screen payoff (`y ≈ 2038`):** One deliberate scroll brings the `Morning 5` stamp to screen `y = 12..36` and locks the entire **`390 × 650 px`** full-bleed borderless frame cleanly inside screen `y = 36..686`. Both the soaring crust crown and Nadia’s awestruck upward gaze sit together in **one uninterrupted viewport**—even on phones with ~`120–140 px` of browser chrome visible (`~700–724 px` `svh`).
4. **Build safety:** Preload Panel `5` (`loading="eager"`, `decoding="sync"`) so scrolling through the `520 px` blank pause never flashes a gray placeholder or half-loaded image right at the climax. Set `overflow-x: clip` on the scroll wrapper so the `100vw` full-bleed frame never creates horizontal wobble.

---

*Notes:*
1. Sample captions above assume the original strip doesn’t include fixed clock times or specific recipe tweaks; if it does, slot those exact phrases into the `Morning 1–4` caption rail verbatim and keep only redundant loaf-description words out.
2. On wider tablets/desktop previews, cap the scroll container at `max-width: 440 px` centered on `#f7f5f0` so Panels `1–4` retain their inset margins and Panel `5` stays edge-to-edge inside the reading column without stretching past `3:5`.
