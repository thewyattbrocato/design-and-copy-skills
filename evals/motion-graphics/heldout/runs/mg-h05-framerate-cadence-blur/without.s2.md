| Setting | **(A) Wholesale Portal Walkthrough (25 s)** | **(B) Hand-Illustrated Botanical Vignette (12 s, Instagram)** |
|---|---|---|
| **Frame rate** | **60 fps** *(30 fps fallback)* | **24 fps** *(30 fps if ad spec locks 30)* |
| **Cadence** | **Ones** (60 unique frames/s) + deliberate holds | **Twos** (12 drawings/s), selective **ones** for quick pops |
| **Motion blur** | **None on UI/text/tables** *(optional light blur on fast cursor only)* | **None digitally** — hand-drawn smear frames / dry-brush arcs only |

---

### (A) Wholesale Ordering Portal Walkthrough (25 s)

- **Frame rate — 60 fps:** Cursor sweeps, dropdown reveals, and scrolling across small tabular pricing digits look noticeably choppy at 24 fps and mildly stepped at 30 fps. Most buyer screens run at 60 Hz (or 120 Hz), so 60 fps aligns 1:1 with the display for smooth tracking without pulldown judder.
  - *Trade-off:* Twice as many frames to render (1,500 vs. 750) and slightly larger files, though flat UI compresses efficiently so file size grows far less than 2×. If a placement or legacy embed caps you at 30 fps, exporting 60 fps down to 30 fps is clean (every other frame drops evenly), whereas going 24→30 creates uneven stutter.
- **Cadence — Ones:** UI software is mechanical and continuous. Stepping a cursor or filter animation on twos makes the portal look sluggish or like a lagging screen capture—the opposite of what you want wholesale buyers to feel about a tool they'll order from weekly.
  - *Trade-off:* Continuous 60 fps motion can feel rushed if nothing pauses. Pair **ones during movement** with generous static holds whenever a filtered view or price column needs to be read.
- **Motion blur — None on UI/text/tables:** Optical or 180° shutter blur turns hairline table borders and small numbers (like `$14.50` vs. `$18.75`) into smeared gray bands whenever the screen scrolls or rows reflow. Screen-recorded and vector UI naturally has zero shutter blur, so adding it looks muddy rather than cinematic.
  - *Optional exception:* If the cursor whips rapidly across the whole viewport, a very subtle directional blur (or ~90°–120° shutter) strictly on the **cursor layer**—never the underlying table—softens teleport-like gaps while keeping every digit razor-sharp.
  - *Trade-off:* With no blur, overly fast scrolls or camera zooms will strobe slightly. Solve that with pacing and easing (shorter travels, gentle eases, and snapping cleanly between sections) rather than smearing text.

---

### (B) Hand-Illustrated Botanical Vignette (12 s, Instagram)

- **Frame rate — 24 fps:** Cinema's standard frame rate supports the warm, handcrafted feel of botanical ink/gouache art and keeps the piece from feeling sterile or "digital corporate."
  - *Trade-off & Instagram caveat:* Instagram accepts 24 fps on Reels/Feed, though some paid-ad specs or scheduling tools still expect or re-encode to **30 fps**. Forcing 24 fps into a 30 fps container creates subtle uneven stutter (every fourth frame repeats). If your upload path enforces 30 fps, build natively at **30 fps on twos** (15 drawings/s) instead of relying on 24→30 conversion.
- **Cadence — Twos (12 drawings/s), with selective ones:** Twos is the classic sweet spot for hand-drawn animation. It gives botanical growth, roasting color shifts, and subtle line boil an organic, living-print charm while halving the artwork workload (**144 unique drawings** over 12 s instead of 288 on ones; at 30 fps on twos, 180 drawings).
  - *Trade-off:* Twos breaks down on two things:
    1. **Fast accents** (a cherry snapping off a stem, a bean popping during first crack, a sudden curl of steam) look sparse on twos—switch those brief 4–10 frame beats to **ones**.
    2. **Slow continuous camera drifts** stutter when locked to twos over fine ink lines—keep the composition locked off like a framed illustration, or run any subtle background zoom on ones.
  - Keep any ambient **line boil** on twos or threes (8–12 Hz); boiling on ones buzzes nervously like static.
- **Motion blur — None digitally (hand-drawn smears only):** Automated shutter blur or pixel-motion filters turn crisp ink outlines, stippling, and watercolor edges into soft mush, breaking the hand-made illusion. Instagram's lossy H.264/H.265 compression already softens high-frequency texture, so post-process blur makes fine detail fall apart even faster into blocky artifacts.
  - *Trade-off:* Fast spins or tumbling beans without blur can strobe if left plain. Bridge only those fast beats with 1–2 **drawn smear frames**, tapered brush arcs, or speed lines in the same pen/brush weight—they preserve the medium and hold up cleanly under social compression. *(For the same reason, keep animated paper grain subtle rather than heavy.)*

---

**Bottom line:** Each piece fails if it borrows the other's defaults—24 fps on twos with smears would make the wholesale portal feel laggy and broken, while 60 fps on ones with smooth digital blur would strip the botanical roast illustration of its tactile, handmade character.
