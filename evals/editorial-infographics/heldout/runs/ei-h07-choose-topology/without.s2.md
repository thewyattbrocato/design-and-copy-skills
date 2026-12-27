The two briefs solve different reading jobs, so they should **not** share a layout.

- **Brief A (4 myths + realities + footnotes)** is a **parallel lookup/comparison**: readers jump straight to the misconception they hold and scan sideways to verify it.
- **Brief B (5 sequential stops + durations)** is a **chronological transformation**: readers track one material moving through time and need to see *where the time actually goes*.

---

### Brief A: Cold-Climate Heat Pump Myths
**Recommended layout:** **Four horizontal split rows (a two-column paired matrix)** inside a single reading container (`~960–1120px` max width on web; portrait Letter/A4 for one-page print).

```text
┌────────────────────────────────────────────────────────────────┐
│ HEADLINE: Plain conclusion (truth-first), 1-line scope deck    │
├───────────────────────┬────────────────────────────────────────┤
│  What people hear     │  Engineering reality                   │
├───────────────────────┼────────────────────────────────────────┤
│ [tint] 01  Myth text  │  BOLD 6–10 WORD TAKEAWAY¹              │
│            (quieter)  │  1–2 short lines of plain engineering. │
├───────────────────────┼────────────────────────────────────────┤
│ [tint] 02  Myth text  │  BOLD 6–10 WORD TAKEAWAY²              │
│            (quieter)  │  1–2 short lines of plain engineering. │
├───────────────────────┼────────────────────────────────────────┤
│ [tint] 03  Myth text  │  BOLD 6–10 WORD TAKEAWAY³              │
│            (quieter)  │  1–2 short lines of plain engineering. │
├───────────────────────┼────────────────────────────────────────┤
│ [tint] 04  Myth text  │  BOLD 6–10 WORD TAKEAWAY⁴              │
│            (quieter)  │  1–2 short lines of plain engineering. │
├───────────────────────┴────────────────────────────────────────┤
│ Sources  ¹ ...   ² ...   ³ ...   ⁴ ...                         │
└────────────────────────────────────────────────────────────────┘
```

#### Why this beats alternatives
- **Vs. a 2×2 card grid:** Cards create two separate vertical scan paths and narrow text columns, making comparison harder and pushing readers to bounce diagonally. Horizontal rows let a reader scan down the left edge, stop at a familiar myth, and slide straight right.
- **Vs. accordions/tabs:** Hiding realities behind clicks breaks fast visual scanning and fails when residents print or screenshot the one-pager.

#### Top-to-bottom organization for instant scanning
1. **Truth-first header:** Put the core engineering takeaway in the headline, not a generic title like *"Heat Pump Myths."* Add a one-line deck explaining the scope (*four concerns, plain engineering facts, cited sources*).
2. **Quiet column labels above Row 1:** Use plain, non-condescending civic headers (`What people hear` / `Engineering reality`) so the pairing reads in a second without a legend.
3. **Asymmetric paired rows (`~35–40%` left / `~60–65%` right):**
   - **Order rows by resident skepticism/frequency** (e.g., sub-zero performance → electric bill/backup heat → noise/comfort → retrofit fit), numbered `01`–`04` as anchors.
   - **Make the reality visually louder than the myth.** Scanners retain the boldest, highest-contrast text they see. Set the myth on a softly tinted, lower-contrast cell in regular/medium weight with a plain quoted statement and a small text label (`MYTH`). Keep the reality on a crisp open background with stronger weight and higher contrast. Avoid red strikethroughs—they hurt legibility and feel defensive for a city site.
   - **Fixed 3-part anatomy in every right cell:**
     1. **Bold takeaway lead** (6–10 words stating the plain reality, ideally anchoring one concrete number from your cited source).
     2. **Short explanation** (1–2 lines, ~18–35 words, constrained to a comfortable ~55–65 character line measure).
     3. **Inline superscript citation** (`¹`–`⁴`) pinned directly to the claim it supports, jumping to the footer on web.
   - **Use proximity for grouping:** Tight horizontal gap or a clean subtle accent rule connecting Myth → Reality inside each row; noticeably larger vertical gap (or hairline rule) between rows so pairs never visually merge.
   - **Icons/visuals only where they clarify:** A single small numeric callout or mini temperature/efficiency graphic works if a number needs intuition; skip decorative icons that compete with the bold lead lines.
4. **Consolidated footnote band:** Place all four citations in one compact rule-separated footer (`¹`–`⁴`, readable size, full WCAG contrast—short title, organization, year, and clickable link on web or compact URL on print). This keeps rows uncluttered while preserving public-sector credibility. Add at most one quiet action link below (e.g., rebates or home-energy advisor) so it doesn't compete with the four takeaways.
5. **Responsive & print reflow:** Below `~700px`, stack each row into a tight vertical pair (`Myth` tinted block directly above `Reality` open block) with generous spacing before the next pair. On portrait US Letter/A4, four rows fit comfortably on one sheet.

---

### Brief B: Food Scraps to Finished Municipal Compost
**Recommended layout:** **A dual-layer connected timeline**—a **proportional duration bar** up top paired with **five equal-width connected stops** below (horizontal left-to-right flow on wide desktop / landscape print; **vertical connected spine** on mobile / portrait print).

```text
┌────────────────────────────────────────────────────────────────┐
│ HEADLINE: Outcome + total time ("[X–Y] weeks, scrap to soil")  │
│ [1][2][        3: Active composting        ][    4: Curing  ][5]│  ← true time scale
├────────────────────────────────────────────────────────────────┤
│  YOU            │            CITY / FACILITY                   │
│  (1)───────────▶(2)───────────▶(3)───────────▶(4)───────────▶(5)
│  [duration]     [duration]     [duration]     [duration]     [duration]
│  Stop title     Stop title     Stop title     Stop title     Stop title
│  1–2 short      1–2 short      1–2 short      1–2 short      1–2 short
│  lines.         lines.         lines.         lines.         lines.
├────────────────────────────────────────────────────────────────┤
│ Return cue (parks / resident pickup) + timing/seasonality note │
└────────────────────────────────────────────────────────────────┘
```

#### Why this beats alternatives
- **Vs. five equal cards alone:** A countertop bin held for a few days and a curing pile sitting for weeks look identical if you only draw five equal boxes—readers miss where time actually goes.
- **Vs. a purely proportional timeline:** Scaling the actual content boxes to duration crushes a short pickup/transfer stop into an unreadable sliver.
- **Vs. a winding S-curve / zigzag ("board game") path:** Reversing reading direction forces eye ping-pong, breaks simple left-to-right/top-to-bottom accessibility order, and adds noise to a short 5-step sequence.

*(Practical cutoff: a horizontal 5-column strip works cleanly on desktop `≥ 1024px` only if each stop stays crisp at ~20–25 words or fewer. If your city needs fuller explanations—or if the primary export is a portrait PDF—default straight to a **vertical connected spine** across all sizes.)*

#### Top-to-bottom organization for instant scanning
1. **Outcome + total-time header:** Lead with the whole journey in one line (e.g., *"From kitchen scraps to finished compost in `[X–Y]` weeks"*). A 2-second scanner gets the headline answer before touching the diagram.
2. **Proportional duration ribbon (summary bar):** A single slim stacked bar divided into 5 labeled segments sized proportionally to each stop's share of the total cycle (use midpoints when a stop is a range, paired with exact range labels). Match each segment to its stop below using **both** step number (`1`–`5`) and a subtle 5-step organic tone ramp (so color is never the sole carrier).
3. **One subtle ownership bracket:** Draw a light visual divider between **Your home** (e.g., Stop 1) and **City / processing facility** (Stops 2–5) so residents instantly see where their job ends and the municipality's takes over.
4. **Five connected stops on a single continuous spine:** Connect the numbered nodes (`1`–`5`) with an unbroken track line and directional chevrons—never floating isolated cards. Give every stop the **exact same vertical slot order** so the eye reads across (or down) effortlessly:
   - **Node + state icon:** Small visual showing the *material transforming* step by step (raw peels → cart/truck → steaming pile/tunnel → screened dark loam → finished soil).
   - **Consistent duration badge:** Bold callout using `tabular-nums` and consistent units (don't mix vague phrases like *"a little while"* with *"14 days"*). Placing it in the same row/slot on every stop lets a scanner read just the five durations straight across.
   - **2–4 word stop title:** Clear physical stage name (e.g., *Countertop bin*, *Curbside collection*, *Active composting*, *Curing & screening*, *Ready to use*).
   - **1–2 short lines of description:** Plain physical action + one concrete detail if relevant (turning, temperature, testing, screening).
5. **Loop-closure & caveat footer:** One brief line under Stop 5 explaining where the finished compost goes (e.g., parks, community gardens, resident pickup), a link to accepted items, and a small footnote noting seasonal/facility factors that shift durations.

---

### Side-by-Side Summary

| Decision | Brief A (Heat Pump Myths) | Brief B (Compost Journey) |
| :--- | :--- | :--- |
| **Core reading job** | Parallel lookup & myth correction | Sequential transformation over time |
| **Primary structure** | 4 horizontal split rows (2 columns) | Proportional time bar + 5 connected stops |
| **Dominant scan axis** | Down left column to match myth, right to read truth | Across total-time bar, then left→right (or top→down) along spine |
| **Visual emphasis rule** | Truth **louder** than myth (contrast, weight, width) | Equal space for legibility; **bar above** carries true time scale |
| **Key metadata slot** | Superscript `¹`–`⁴` linked to compact bottom footnote band | Fixed-position duration badge (`tabular-nums`, unified units) |
| **Mobile / portrait PDF** | Each row stacks Myth immediately above Reality | Reflows to a single vertical connected spine |
| **Trap to avoid** | 2×2 card grid, bold/red myths, hidden accordions | Equal-only boxes, S-curve zigzag, unlabeled time mismatch |

If you'd like to drop in the draft text for the 4 myths and 5 compost stops (plus exact durations/sources), I can map them directly into tight scannable slots and verify line lengths for both web and one-page print.
