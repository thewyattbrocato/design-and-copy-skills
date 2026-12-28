**No—skip the interactive pin-locator map.** Build a **static choropleth map of California's 58 counties paired with an accessible HTML data table** (or switch to a **sorted horizontal bar chart** if exact county ranks matter more than geography), and drop all marker-clustering, geolocation, and address-sidebar chrome.

*Assumption: This single visual will appear in a static report format (PDF/print or embedded web article) comparing county-level survey estimates across California, where margins of error or small-denominator flags are available.*

*(Scope note: Pin-locator UX covers finding physical places and proximity. Statistical regional maps fall under `chart-design` for detailed styling—noted here as a handoff; I did not have access to read that skill in this session.)*

---

### Why the pin-locator proposal is the wrong tool

Each piece of your developer's suggestion actively works against a housing-rate comparison:

- **Marker clustering hides the data.** Grouping nearby counties into count badges (e.g., "12 counties") erases the rent-burden percentages and breaks statewide comparison.
- **Counties aren't street-level pins or addresses.** Rent burden is a rate spread across entire county boundaries and populations. Dropping pins at centroids and listing "county addresses" implies physical visit/navigation precision that doesn't match the data.
- **`"Use my location"` adds friction without helping.** Report readers are comparing California as a whole, not locating the nearest county office. A browser geolocation prompt is irrelevant to a static annual report (and creates an unnecessary privacy/permission hurdle on the web).
- **A synchronized address sidebar fights a single static visual.** Split-view locator panels, pan/zoom gestures, and hover-dependent popovers don't work in print/PDF exports and pull attention away from the actual comparison.

---

### What to choose instead

Pick **one** primary static form based on the headline question you want readers to answer:

| Reader's primary question | Choose | Why |
| --- | --- | --- |
| **Where** is rent burden concentrated across California? *(regional pattern: coast vs. inland vs. Northern CA/Sierra)* | **Static choropleth map** + companion HTML table | Shows spatial clusters at a glance. Valid here **because the metric is a rate (%)**, not a raw household count. |
| **Which** counties rank highest/lowest, and by how much? *(exact comparison)* | **Sorted horizontal bar chart** + companion HTML table | People compare bar lengths far more accurately than color shades, and tiny-area urban counties aren't dwarfed by huge rural ones. |

**Recommendation:** Use the **static choropleth map** if California's regional pattern is the lead story; flip to **sorted horizontal bars** if readers mainly need exact rankings, tight differences, or equal legibility for small-area counties (like San Francisco) next to sprawling ones (like San Bernardino). Do not use a pin map either way.

---

### Key design details that matter here

#### 1. If you build the static choropleth map
- **Map rates, never raw totals.** Your 30%+ rent-burden share is well suited for a choropleth; raw counts of burdened households would mainly mirror population and exaggerate large low-density counties.
- **Use an equal-area / local California projection.** Use a statewide equal-area projection (such as California Albers, `EPSG:3310`) rather than Web Mercator so county area ratios stay visually honest.
- **Bin into roughly 5 rounded classes.** Use ~5 clean, rounded percentage buckets tailored to your actual 2025 distribution (e.g., `[<X%]`, `[X–Y%]`, etc.)—avoid jagged decimal breaks.
- **Use a restrained, lightness-led, color-vision-safe ramp.** Stick to a single-hue (or muted sequential) ramp from light (lower share) to dark (higher share) so it reads clearly for color-vision-deficient readers **and** in grayscale print. Avoid rainbow palettes and red-vs-green alone. Keep county borders crisp and subtle so the lightest class stays distinct from the page background.
- **Account for tiny-area urban counties.** High-population, small-footprint counties (e.g., Bay Area counties) are hard to spot at statewide scale; add a clean **Bay Area inset** if space permits, or rely on the companion table/bars for exact inspection.
- **Label the framing clearly.** Title with what/where/when (`Share of Renter Households Spending 30%+ of Income on Housing, California Counties, 2025`), show the legend units (`%`), and cite the data source and estimate vintage (noting whether smaller counties use pooled multi-year estimates).

#### 2. If you build sorted horizontal bars instead
- **Sort descending and anchor at 0%.** A zero baseline keeps bar lengths strictly proportional.
- **Set county labels horizontally on the left** (never rotated) and direct-label exact rounded percentages at the ends of the bars.
- **Add a household-weighted statewide reference line** labeled clearly as the California overall share (not the unweighted average of 58 counties).
- **Fit 58 bars cleanly** on a full portrait report page—or across two balanced columns sharing the exact same `0–max` scale—so labels stay legible without cramping.

#### 3. Flag noisy tiny rural counties directly on the visual (not just in a footnote)
- A footnote alone is easy to miss: a tiny rural county shaded in the darkest color looks just as authoritative as Los Angeles County.
- **Add a non-color visual cue** on counties below a stated reliability threshold (for example, renter-household count below `[N]` or margin of error / coefficient of variation above `[threshold]`): subtle **diagonal hatching**, a muted dashed border, or an asterisk (`*`) / hollow bar—defined in both the **legend** and the **footnote**.
- **Separate "noisy" from "missing/suppressed."** Use a distinct neutral swatch if any county has no reportable 2025 estimate.
- **Pair percentages with precision context.** Show renter-household counts (`n = [X]`) and/or margins of error right beside the rates in the companion table (or as error bars/inline counts on a bar chart) so readers can weigh uncertainty immediately.

#### 4. Non-map parity and accessibility (required for the web version)
- **Provide a complete semantic HTML data table** right beneath (or directly linked from) the static visual containing all 58 counties: county name, rent-burden share (`%`), renter-household count (`n`), margin of error (if available), reliability flag, and region/source note.
- **Don't rely on `alt` text alone or color alone.** Summarize the headline takeaway in concise alt text and point to the table below; encode reliability flags with pattern/symbol/text, not hue alone.
- **Treat interactivity as optional polish only.** Skip locator chrome completely. On the web, if you want a lightweight enhancement over a static SVG, accessible hover/focus tooltips showing the exact value and margin of error are fine—provided every fact already lives in the HTML table and nothing depends on hovering or dragging.

---

- **Open tradeoff:** Choropleth highlights California's geographic pattern best, while sorted horizontal bars make exact county-by-county ranking and small urban/noisy rural comparisons far clearer—confirm which story leads the report before committing.
- **Not yet verified:** Live keyboard, screen-reader, color-vision-simulation, and grayscale-print checks have not been run and should be performed on the finished graphic and HTML table before publication.
