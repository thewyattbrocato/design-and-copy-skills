### Vertical Mobile Scroll Layout Plan (5 Panels)

Reference phone canvas: **390 × 844 px** (single-column scroll; scales cleanly across 360–430 px phones).  
Contained panel column (Panels 1–4): **342 px wide** (`24 px` outer side margins).  
Full-bleed payoff (Panel 5): **390 px wide** (`0 px` side margins).  
Total strip height: **2,317 px** (~2.75 phone screens).

```text
  x=24 px spine                  390 px viewport
  +-----------------------------------------------+
  |  (24 px top margin)                           |
  |  Morning 1 · Fed by the book.          (28px) |
  |   +---------------------------------------+   |
  |   |  P1  342×310 px (1.10:1)  1.5px rule  |   |  Cool gray-blue morning
  |   |      roomy setup · eye-level          |   |  flat loaf #1 on counter
  |   +---------------------------------------+   |
  |             56 px blank gutter                |  (1-day beat)
  |  Morning 2 · Moved it off the draft.   (28px) |
  |   +---------------------------------------+   |
  |   |  P2  342×270 px (1.27:1)  1.5px rule  |   |  Slightly tighter crop
  |   +---------------------------------------+   |
  |             36 px blank gutter                |  (faster repeat)
  |  Morning 3 · New flour, shorter rest.  (28px) |
  |   +---------------------------------------+   |
  |   |  P3  342×230 px (1.49:1)  1.5px rule  |   |  Noticeably compressed
  |   +---------------------------------------+   |
  |             20 px blank gutter                |  (grinding stack:
  |  Morning 4 · One more try.             (28px) |   P2+P3+P4 ≈ 835 px)
  |   +---------------------------------------+   |
  |   |  P4  342×195 px (1.75:1)  2.0px rule  |   |  Pinched slab · heavy lid
  |   +---------------------------------------+   |
  |                                               |
  |             210 px cool silence               |  No border · no panel
  |                                               |
  |                   Morning 5            (30px) |  Centered pause cue
  |                                               |
  |        ░░░░ 140 px cool→amber fade ░░░░       |  Pulls thumb into heat
  |                                               |
  +-----------------------------------------------+  Borderless full-bleed
  |                                               |  (top peeks at edge)
  |  P5  390×620 px (0.63:1 tall portrait)        |  Open amber steam
  |      0 px border · low-angle upward tilt      |  Tall golden loaf dome
  |      blistered crust + ear · Nadia in awe     |  glows edge to edge
  |                                               |
  +-----------------------------------------------+
  |  (64 px warm-to-paper bottom exhale)          |
  +-----------------------------------------------+
```

---

### Panel Proportions, Transitions & Staging

Panels 1–4 deliberately **flatten vertically** (`310 → 270 → 230 → 195 px`) so the frames physically echo four stubbornly flat loaves, never copying shrunken horizontal boxes down the screen.

| Panel | Size (`W×H`), Ratio, `%` of 844 px vh | Border & Palette | Transition In | Camera, Scale & Contour Grammar | Word-Picture Role & Sample Spine Caption |
| --- | --- | --- | --- | --- | --- |
| **1** | **342 × 310 px** (`1.10:1`, `37% vh`) | `1.5 px` crisp dark slate; pale cool dawn blue-gray + soft cream wall | Opening beat | **Level eye-height**, wide kitchen setup. Nadia centered-right behind counter, rounded calm posture, crisp flat loaf #1 on left-center cutting board. Steady horizontals. | **Interdependent** — *“Morning 1 · Fed by the book.”* (Art shows calm optimism + flat disc; words set routine/baseline.) |
| **2** | **342 × 270 px** (`1.27:1`, `32% vh`) | `1.5 px` crisp border; slightly cooler gray-slate wall | **Scene-to-scene** (bridged by stamp + starter jar + counter baseline) | **Slightly higher angle (~10° down)**, modest zoom in. Headspace shrinks above Nadia. Small diagonal lean as she inspects flat loaf #2; eyebrows knitted. | **Interdependent** — *“Morning 2 · Moved it off the draft.”* (Words give the invisible tweak; art shows the unchanged pancake.) |
| **3** | **342 × 230 px** (`1.49:1`, `27% vh`) | `1.5 px` crisp border; cooler, flatter mid-gray contrast | **Scene-to-scene** (bridged by stamp + higher tape mark + tally) | **Clear high angle (~20° down)**, tighter counter crop. Top frame edge grazes Nadia's forehead. Diagonal forearm angle; sharp, flat shadow line beneath loaf #3. | **Interdependent** — *“Morning 3 · New flour, shorter rest.”* (Words supply unseen effort; art compresses her against the counter.) |
| **4** | **342 × 195 px** (`1.75:1`, `23% vh`) | **`2.0 px` heaviest border**; muted cold blue-gray, dark counter mass | **Scene-to-scene** (bridged by stamp + lowest gaze + 4th mark) | **Overhead / heavy low ceiling.** Tight close-up band: flat loaf #4 mirrors Nadia's chin and folded arms resting flat along the counter edge. Minimal sky/wall left. | **Interdependent** — *“Morning 4 · One more try.”* (Words carry near-surrender stakes without naming the flat loaf.) |
| **5** | **390 × 620 px** (`0.63:1` portrait, `73% vh` / `~89%` of a `700 px` mobile browser viewport) | **Borderless full-bleed (`0 px`)**; deep warm hearth darks framing blazing amber-gold loaf glow | **Scene-to-scene** (bridged by centered `Morning 5` cue + cool-to-warm fade + identical oven/jar silhouette) | **Low angle looking upward** from beneath the oven shelf / cracked oven door. Tall curved loaf silhouette fills upper-center two-thirds with rising steam & blistered ear; Nadia enters smaller along the lower-right foreground edge, head tipped back in open rounded awe. | **Picture-only** — zero body caption inside or under the frame. Only the standalone `Morning 5` stamp precedes it in the gutter. |

---

### Vertical Gutter Spacing & Scroll Timing

| Gap | Blank / Visual Height | Attached Header | Total Border-to-Border | Perceived Time & Pacing Effect |
| --- | --- | --- | --- | --- |
| Above Panel 1 | `24 px` top margin | `28 px` (`Morning 1`) | `52 px` | Clean entry breathing room above the scroll spine. |
| **P1 → P2** | **`56 px` pure blank** | `28 px` (`Morning 2`) | `84 px` | Normal one-morning beat; distinct reset between hope and doubt. |
| **P2 → P3** | **`36 px` pure blank** | `28 px` (`Morning 3`) | `64 px` | Mild acceleration; frustration begins telescoping the week. |
| **P3 → P4** | **`20 px` pure blank** | `28 px` (`Morning 4`) | `48 px` | Tightest compression—no relief. Together, **P2 header → P4 bottom totals `835 px`**, filling nearly one entire `844 px` screen with three stacked flat defeats. |
| **P4 → P5** | **`210 px` cool blank** + **`30 px` `Morning 5` cue** + **`140 px` cool-to-amber fade** | *(none inside Panel 5)* | **`380 px` (`45% vh`)** | Forces a deliberate silent thumb flick after the claustrophobic stack. The cool-to-warm gradient replaces abrupt shock with a rising sensory cue before the reveal hits. |
| Below Panel 5 | `64 px` warm-to-paper fade | — | `64 px` | Lets the eye rest on the tall loaf before the page ends. |

> Treat the `380 px` break as pure gutter, never a 6th panel: no border, no illustration, no horizontal rule dividing the white space.

---

### Visual Continuity Cues Across All Five Mornings

Keep **screen direction and spatial anchors locked** so four scene-to-scene jumps read as consecutive mornings in one real kitchen without extra narration:

1. **Counter baseline & left-to-right layout (Panels 1–4):** Loaf sits consistently left-center on the same scarred wooden board; Nadia stands/sits consistently center-right facing left toward the loaf; the **oven door sits low on the far left edge** in Panels 1–4, primed to take over the full frame in Panel 5.
2. **Sourdough starter jar (masking + concrete progression):** Keep Nadia simplified (clean iconic face, posture, single-color apron, zero noisy pattern texture) while drawing the **glass starter jar** accurately in the back-left corner of Panels 1–4 with a bright accent rubber band marking the baseline fill:
   - *Morning 1:* flat, low level, barely a speck.
   - *Morning 2:* slight domed skin, 2–3 tiny pinprick bubbles.
   - *Morning 3:* creeping halfway past the rubber band, faint webbing—foreshadowing activity even while loaf #3 stays flat.
   - *Morning 4:* nearly doubling? Keep it ambiguously higher and lacy—quiet payoff clue for sharp readers re-scrolling after Panel 5, and visible resting empty/low in the corner of Panel 5's deep foreground shadow.
3. **Subtle cumulative loaf tally:** Keep a small **chalkboard hash mark, sticky-note row, or stacked flat parchment sheets** behind the counter (1 → 2 → 3 → 4 flat marks), or show the prior morning's cooled flat edge pushed slightly further up the back rack. Avoid crowding small frames—three tiny hash marks/sheets max as quiet background tone.
4. **Window light & color temperature arc:** Keep morning angle constant (cool flat directional shaft from upper-right) across Mornings 1–4, stepping slightly grayer and lower-contrast by Morning 4 so cold monotony peaks right before the sudden **warm amber backlight** pouring *out* of the oven from the left/center in Panel 5.
5. **Consistent clothing & prop state:** Same apron and hair silhouette across all five mornings (maybe one smudge of flour gained by Morning 2 and carried through Morning 5, never randomly vanishing); same bench scraper/lame resting right of the board.

---

### Caption Placement & Word-Picture Rules

- **Strict single downward spine:** Align every `Morning 1`–`Morning 4` header left at **`x = 24 px`** (flush with each panel's left border) inside a dedicated `28 px` exterior band sitting `8 px` above the top frame rule. Never place speech bubbles left and right across the frame or stack text inside Panel 4 (`195 px`), where interior copy would crush Nadia's posture.
- **Typography & contrast:** `14 px` clean sans-serif, `20 px` line-height, medium-weight `Morning X` stamp + regular-weight note in dark slate ink (`≥ 4.5:1` contrast against the `#F7F6F3` / `#F3F4F6` page ground). Cap each caption at **one line (4–7 words)** so nothing wraps into two rows and breaks the vertical gutter rhythm.
- **No redundant narration:**
  - *Cut:* *"Morning 2 · Still flat as a pancake."* / *"Morning 5 · It finally rose tall in the oven!"* (Art already shows flat vs. tall.)
  - *Keep:* brief invisible inputs—method tweaks, stubbornness, or stakes (*"Morning 2 · Moved it off the draft."*, *"Morning 4 · One more try."*)—paired with silence on the reveal.

---

### How the Fifth-Morning Reveal Lands

1. **No early spoiler on scroll:** When Panel 4 rests in the upper half of an `844 px` screen (bottom border at `y = 1,253 px`), the reader sees only quiet cool paper (`210 px`), the solitary `Morning 5` stamp, and the soft edge of warm amber fade—not the loaf crown crowding the bottom of Morning 4.
2. **Progressive bottom-edge entry:** As the reader flicks past `Morning 5`, the **upper third of Panel 5** enters first: dark oven interior ceiling, curling warm golden steam, and the upper rim of glowing amber light. Continuing the flick unveils the tall blistered **oven-spring dome and crisp ear** emerging out of the heat, anchored beneath it by Nadia's silhouette tipped back in awe.
3. **Full-frame payoff break:** Stopping with Panel 5 centered fills `~73%` of a raw `844 px` screen (`~89%` of a browser-framed `700 px` viewport), framed above by the warm `140 px` glow fade and below by the `64 px` bottom exhale. Because **every prior panel had crisp borders, cool flat color, side margins, and shrinking height**, dropping all four constraints simultaneously—**0 px borders, 390 px edge-to-edge width, tall `0.63:1` portrait proportion, and warm golden backlight**—triggers instant emotional release.
4. **Cover-the-captions test:** With all text hidden, the reader still reads: *four progressively flatter, colder, boxed-in mornings → long quiet pause → warmth → one soaring, unboxed vertical rise.*

---

*Notes:*
1. *Browser-bar viewport check:* Confirm the live strip inside a ~`700 px` safe visible height (typical mobile browser chrome) and on compact `667 px` screens—if `620 px` feels tight with bottom tabs on `667 px`, trim Panel 5 to `560–580 px` (keeping `0.67:1` tall portrait and `≥ 1.8×` taller than Panel 4's `195 px`) so the full loaf crown plus Nadia's reaction still fit in one resting glance.
2. *Sample captions & unverified facts:* The `Morning 1`–`Morning 4` note lines above illustrate interdependent word-picture pairing without inventing specific times, dough percentages, or temperatures; swap in your original strip's exact lines provided none duplicate what the drawing already shows.
