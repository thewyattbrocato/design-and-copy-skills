Use a **different body layout for each explainer**, because the two topics have fundamentally different relationships: Brief A is **parallel and contrastive** (four independent misconception-vs.-reality pairs), while Brief B is **linear and temporal** (five ordered stops with cumulative time). Forcing both into the same generic card grid would blur both takeaways.

| Explainer | Content shape | Recommended layout structure | Primary eye path |
| --- | --- | --- | --- |
| **Brief A: Heat pump myths** | 4 independent paired contrasts + 4 footnotes | **Stacked asymmetric 2-column paired ledger** (Myth \| Reality) | Down the dominant right column |
| **Brief B: Compost journey** | 5 ordered stages + stop durations + state change | **Directional 5-stop stepped flow** (horizontal on desktop/landscape; vertical timeline on portrait/mobile) with a dedicated **duration layer** | Left-to-right (or top-to-bottom) along the track |

---

## Brief A: Four Cold-Climate Heat Pump Myths

### Recommended structure: Stacked asymmetric 2-column paired rows
Skip a 2×2 card grid. A 2×2 grid forces zigzag reading, isolates each pair inside heavy borders, and handles uneven explanation lengths awkwardly. Stacked full-width rows keep each myth horizontally locked to its correction and let a scanning reader skim **straight down the Reality column** in a few seconds.

```text
+-------------------------------------------------------------------+
| EYEBROW: Home Heating                                             |
| TITLE: How Cold-Climate Heat Pumps Actually Work                  |
| 1-line deck stating the overarching conclusion.                   |
+-------------------------------------------------------------------+
| Common myth (muted)     | Engineering reality (dominant)          |
+-------------------------+-----------------------------------------+
| Myth 01                 | -> [BOLD 6-10 word plain-truth headline]|
| "[Short resident quote  |    [1-2 sentence plain engineering      |
|  in quiet, regular wt]" |     explanation, no jargon.]¹           |
+-------------------------+-----------------------------------------+
| Myth 02                 | -> [BOLD 6-10 word plain-truth headline]|
| "[Short quote...]"      |    [1-2 sentence explanation.]²         |
+-------------------------+-----------------------------------------+
| Myth 03                 | -> [BOLD 6-10 word plain-truth headline]|
| "[Short quote...]"      |    [1-2 sentence explanation.]³         |
+-------------------------+-----------------------------------------+
| Myth 04                 | -> [BOLD 6-10 word plain-truth headline]|
| "[Short quote...]"      |    [1-2 sentence explanation.]⁴         |
+-------------------------+-----------------------------------------+
| Sources                                                           |
| ¹ Author/Agency (Year). Title. Link or publication detail.        |
| ² ...  ³ ...  ⁴ ...                                               |
+-------------------------------------------------------------------+
| [Optional single CTA strip: rebate / program link]                |
+-------------------------------------------------------------------+
```

### How to organize it for instant scanning
1. **Use an asymmetric ~35% / 65% split.** Myths should be short, familiar objections and need less width; engineering realities carry the takeaway, explanation, and footnote marker and need more room.
2. **Make the Reality takeaway visually dominant—never the Myth.** This avoids accidentally reinforcing myths for skimmers (the illusory-truth effect). Set each **Myth** in smaller, quieter regular weight on a soft muted tint or with a subtle left rule (still meeting WCAG AA contrast). Never put myths in giant bold type or pair them with loud red alarm icons. Put the **Reality headline** in bold, larger dark ink on a clean light surface, followed by 1–2 short lines of plain explanation.
3. **Separate rows with whitespace and hairline rules, not heavy boxes.** Box-around-every-cell creates visual clutter across eight cells. A shared top column header (`Common myth` | `Engineering reality`) plus thin horizontal dividers and generous vertical padding keeps the ledger light and effortless to scan.
4. **Add a subtle connector (`→`) between columns** on each row so the eye immediately understands each row as a correction pair rather than two unrelated lists.
5. **Keep footnotes clean and consolidated at the bottom.** Use linked superscript numbers (`¹`–`⁴`) directly on the specific claim inside each Reality cell, and place the full citations in one compact, calm footnote rail at the bottom of the page. Readers aren't tripped up mid-sentence, and anyone printing the one-pager still gets every source on the same sheet.
6. **Optional micro-data anchor:** If each cited source provides a concrete figure, tuck a single restrained stat line (e.g., *Rated down to [temp]* or *[efficiency ratio]*) right under the bold takeaway—skip decorative icons that don't encode data.
7. **Mobile stacking:** Below tablet width, stack each pair vertically—quiet `Myth` block immediately above its louder `Engineering reality` block—with a **tighter gap inside a pair** and a **larger gap between pairs** so Myth 2 never visually attaches to Reality 1.

---

## Brief B: Household Food Scraps to Finished Compost

### Recommended structure: Directional 5-stop stepped flow with a dedicated duration layer
Because order, transformation, and elapsed time *are* the story, use a continuous connecting track rather than standalone boxes:

- **Desktop web or landscape one-pager:** A **5-stop horizontal flow** (left-to-right). Five is roughly the maximum that still reads comfortably in a single horizontal row on desktop without feeling cramped.
- **Portrait 8.5×11 PDF flyer or mobile viewport:** **Do not** squeeze five narrow columns side by side. Collapse the exact same structure into a **vertical left-aligned stepped spine** (numbered nodes + connecting vertical line on the left; title, duration, and 1-line description on the right).

```text
DESKTOP / LANDSCAPE ONE-PAGER
+-------------------------------------------------------------------+
| EYEBROW: Municipal Composting                                     |
| TITLE: From Kitchen Bin to Finished Compost                       |
| Summary takeaway: Total trip takes ~[X–Y weeks] across 5 stops.   |
+-------------------------------------------------------------------+
|   [────── At home / curb ──────]   [─────── City facility ──────] |
|                                                                   |
|    (01) ───────> (02) ───────> (03) ───────> (04) ───────> (05)   |
|   [icon]        [icon]        [icon]        [icon]        [icon]  |
|   Stop Title    Stop Title    Stop Title    Stop Title  Stop Title|
|  [Duration]    [Duration]    [Duration]    [Duration]   [Duration]|
|   1 short       1 short       1 short       1 short      1 short  |
|   line of       line of       line of       line of      line of  |
|   what happens  what happens  what happens  what happens action   |
|                                                                   |
|   Cumulative elapsed strip:  Day 0  -->  [t₂]  -->  [t₃]  --> [T] |
+-------------------------------------------------------------------+
| [Optional 1-line CTA: pickup schedule / accepted-items link]      |
+-------------------------------------------------------------------+
```

```text
PORTRAIT PRINT (8.5x11) / MOBILE
  (01)  Stop Title  ·  [Duration]            <-- At home / curb
   │    1 short line of what happens.
   ▼
  (02)  Stop Title  ·  [Duration]
   │    1 short line of what happens.
  - - - - - - - - - - - - - - - - - - - - - - (subtle ownership shift)
   ▼
  (03)  Stop Title  ·  [Duration]            <-- City facility
   │    1 short line of what happens.
   ▼
  (04)  Stop Title  ·  [Duration]
   │    1 short line of what happens.
   ▼
  (05)  Stop Title  ·  [Duration]
        1 short line of what happens.
```

### How to organize it for instant scanning
1. **Lead with total elapsed time in the header.** Before readers trace a single stop, give them the bottom-line answer (e.g., *~[X–Y weeks] from countertop bin to finished compost*).
2. **Give duration its own consistent visual slot at every stop.** Don't bury durations inside body sentences. Place each stop's duration in the exact same position using the exact same treatment (e.g., a crisp pill or bold metadata line with `tabular-nums` lining figures so numbers align cleanly across stops). Keep the units consistent and easy to compare mentally.
3. **Be careful with proportional bars when durations are skewed.** Municipal composting steps typically vary by an order of magnitude or more (days in a kitchen bin vs. hours in transit vs. weeks in active piles and curing). A strictly proportional horizontal diagram will crush the shortest stop into an unreadable sliver. Solve this cleanly:
   - Keep the **5 stop columns/rows equal-sized** so every step has comfortable room for its label and action.
   - Add a separate **thin proportional time bar** underneath *only* if every segment stays readable; if the shortest stop shrinks below ~5% width, group adjacent fast steps under a bracketed callout or rely on the **cumulative elapsed clock** (`Start → [elapsed] → [total]`) instead of distorting scale.
4. **Show ownership with one quiet grouping bracket.** Grouping Stops 1–2 (*At home / curb*) and Stops 3–5 (*City facility*)—via a light bracket above or subtle rail shift between stops—answers "what do *I* do vs. what does *the city* do?" without adding extra prose.
5. **Show physical transformation progressively.** Use 5 simple, matched spot icons (whole scraps → curbside bin → active steaming pile → curing dark mound → screened soil) and optionally shift the *connecting rail* hue gently from fresh green (raw scraps) to warm amber (active heat) to deep earth brown (finished compost). Keep body text dark ink on a light background—never encode meaning through color alone; pair it with numbers, labels, and directional arrows.
6. **Keep off-topic detail out of the diagram.** Don't crowd the 5 stops with full "yes/no accepted items" lists. Give each stop a 2–4 word verb-led title plus one micro-line (~10–15 words max), and link to the accepted-items guide from the single footer strip.

---

## Keeping Both Pages Cohesive as a Pair
Even with different body layouts, share the same page chrome so both clearly belong to one city sustainability series:
- Identical **header anatomy** (topic eyebrow, plain-language outcome title, 1-line summary deck).
- Same **palette, type scale, spacing rhythm, and footer CTA band**.
- **Real HTML/CSS text (or accessible SVG with proper text hierarchy)** rather than flattened PNG/JPEG infographics—essential for civic sites so mobile readers, screen readers, browser zoom, and page translation all work reliably.

---

## Quick 5-Second Pre-Publish Check
- **Brief A (squint test):** Reading *only* the title and the four bold Reality headlines, does a scanner walk away knowing all four engineering truths—without the myths standing out louder? Can every superscript (`¹–⁴`) be traced straight to the footer list?
- **Brief B (squint test):** Within 5 seconds, can a scanner name (1) start and end points, (2) the 5 stops in order, (3) each stop's duration *and* the total trip duration, and (4) where household responsibility hands off to the city?
