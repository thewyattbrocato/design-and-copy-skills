# Panel pacing, formats, and emotional staging

## Panel geometry, borders, and perceived time

In static sequences, **space is time**. Changing panel dimensions, border closure, and gutter width controls how fast a reader moves and where emotional weight lands.

- **Narrow or stacked panels** compress time and raise urgency (rapid beats, mounting frustration, tight countdown).
- **Wide horizontal panels** stretch time and invite the eye to linger (quiet waiting, broad reveal, exhale after tension).
- **Repeated near-identical quiet frames** create a deliberate silent pause before a turn.
- **Closed crisp borders** contain and ground a beat; **tight borders crowding a subject** build claustrophobia.
- **Borderless or full-bleed panels** break containment and feel timeless or expansive—reserve this break for the **single emotional climax or resolution** so it earns its impact.

## Adapting rhythm to delivery format

Never simply copy-paste identical boxes from one medium into another. Rebuild panel geometry around how the reader physically moves through the surface.

| Format | Reading mechanic | Pacing & framing rules | Common failure to avoid |
| --- | --- | --- | --- |
| **Horizontal strip** (3–5 panels) | Eye sweeps left to right across a shared baseline | Vary panel widths (for example narrower setup beats opening into a wider climax/payoff panel, or an asymmetric grid where the key beat commands extra width). Keep captions aligned consistently above or inside calm sky/wall space. | Four mechanically identical rectangles with uniform weight from start to finish |
| **Square (`1:1`) swipe carousel** (4–7 cards) | Thumb swipes one isolated square at a time | Each card must hold **one complete, legible beat** (never split a sentence awkwardly mid-thought with nothing visual happening), AND cards `1` through `N-1` need a deliberate **right-edge visual pull**—a continuing ground line, motion arc, cropped prop, color band, or gaze leading off the right edge—that signals continuation into the next card. Escalate framing scale or contrast on the turning-point/payoff card. | Identical centered clipart templates with zero edge continuity so readers drop after card 1 or 2 |
| **Vertical mobile scroll** (webtoon / phone story) | Thumb scrolls continuously downward in one column | Treat **vertical gutter height as silence and time**: keep gutters tighter during rapid escalation, then open a tall quiet vertical gap (white space or fading background gradient) right before a surprise or reveal. Place short captions sequentially along the downward spine so the eye never zig-zags side to side. Use a tall vertical or full-bleed panel for the payoff. | Stacking wide, squashed horizontal boxes vertically with uniform thin margins |

## Staging shifting power and emotion across cuts

A strong visual sequence communicates changing confidence, vulnerability, conflict, or warmth even if every word is erased. Step these visual levers deliberately from one panel to the next:

- **Camera eye-height:**
  - *Low angle looking up* gives a figure dominance, authority, or intimidation.
  - *High angle looking down* conveys vulnerability, overwhelm, or isolation.
  - *Level eye-height* signals parity, calm dialogue, or earned mutual respect.
  - Stepping eye-height across consecutive panels makes a shift in authority immediately felt.
- **Figure scale and frame position:**
  - A small figure tucked into the lower half or pinned tight against a border reads heavy, cornered, or overwhelmed.
  - Expanding the figure's scale or giving breathing room in the upper/open half reads as confidence, clarity, or release.
- **Line and contour grammar:**
  - *Horizontal bands and rounded contours* calm, stabilize, and welcome.
  - *Strong diagonals, tilted horizons, and sharp pointed angles* inject urgency, friction, or threat.
  - Shift from angled diagonals during conflict back to steady horizontals at resolution.
- **Dark/light massing and focal contrast:**
  - Group background elements into quiet mid-tones or dark masses so the single highest-contrast boundary sits right on the focal subject or key prop (a note, hand gesture, or door latch).
  - Never scatter equal high-contrast outlines across every background item.

## Self-contained HTML and inline SVG craft

When delivering an HTML/SVG strip or swipe-carousel preview:

- **Viewport fit:** Design the page to read cleanly at standard desktop preview (`1280x800`) without clipped panels, horizontal overflow, or squashed text. Use a clean quiet page ground (`#f6f4ef` or `#f8f8f6` as a starting point) with restrained dark ink and one or two purposeful accents tied to the story mood.
- **Explicit SVG geometry:** Give each panel or card its own `<svg viewBox="...">` (or one well-proportioned outer `<svg>` with explicit `<clipPath>` per panel) so bleeds, diagonals, and right-edge swipe pulls clip cleanly at panel borders.
- **Silhouette clarity:** Build characters and props from crisp layered geometric/path shapes (head, shoulders, clear gesture, distinct prop silhouette) rather than messy overlapping scribbles. Keep backgrounds to 2–4 simple tonal layers.
- **Caption and bubble hygiene:** Reserve dedicated quiet space (top/bottom caption bar or open upper sky/wall area) for text. Set legible system sans-serif text (`13px–16px` equivalent in final rendered pixels), wrap lines manually across `<tspan>` elements or HTML caption boxes so text never collides with art or escapes a frame border, and keep speech tails pointing cleanly toward speakers without crossing faces.
- **Carousel preview clarity:** When presenting a multi-card `1:1` swipe carousel in one static HTML showcase, keep every card strictly square (`aspect-ratio: 1 / 1`) with thin crisp gaps so a reviewer immediately sees the visual continuity pulling across card right edges into the next card's left edge.
