**Do not build the interactive pin-locator map.** Decline all three locator features (marker clustering, `"Use my location"`, and the synchronized address sidebar) and build a **static California county choropleth map**—or, if exact county-to-county ranking matters more than geography, **sorted horizontal bars** (ideally a single composite figure pairing the choropleth with ranked bars)—backed by a **semantic HTML data table** in the web version of the report.

*Assumption:* This visual serves a print/PDF annual report (likely mirrored on the web) where readers are comparing county-level housing statistics rather than looking up physical county offices.

### Why the pin-locator proposal doesn't fit
- **Wrong medium:** You asked for a single static visual for an annual report. An interactive pan-and-zoom map breaks in PDFs, print layouts, slides, and screenshots.
- **Marker clustering destroys the metric:** Clustering replaces county values with counts of nearby pins (for example, `"12"`). Readers need to compare *rent-burden percentages*, not count how many county centroids sit near each other.
- **`"Use my location"` solves the wrong job:** Geolocation helps someone find the nearest open clinic or branch. It adds permission friction (and fails on load/in print) without helping compare all 58 counties statewide.
- **County addresses are irrelevant noise:** A synchronized sidebar of street addresses treats counties as physical destinations. Policy readers need each county's **name, rent-burdened share, renter-household count (or margin of error), and reliability flag**—not a county office address.
- **Pins distort geography and precision:** Centroid dots hide county footprints and imply pinpoint locations instead of county-wide rates.

### What to choose instead
For the statistical-charting craft itself, hand this off to **`chart-design`** (statistical/thematic mapping, not interactive locator UX; not loaded in this session). Choose among three static options based on your core takeaway:

| Option | Best when your headline sentence is… | Strength | Catch |
| --- | --- | --- | --- |
| **Static choropleth map** (default for geographic overview) | *"Rent burden clusters in specific regions of California."* | Fast spatial pattern reading across neighboring counties. | Physically large rural counties dominate visually; tiny urban counties shrink; hard to read exact ranks. |
| **Sorted horizontal bar chart** (or dot plot) | *"These counties have the highest and lowest rent burden."* | Exact comparison of all 58 counties, honest equal visual weight per county, easy room for counts/error bars. | Loses regional/spatial adjacency. |
| **Composite: choropleth + sorted bars** *(strongest if layout allows)* | Both *where* and *how high*. | Map gives geographic context; bars give accurate ranking and exact figures in one static plate. | Takes more page space and denser labeling. |

For the **web edition**, pair whichever visual you pick with a **plain, semantic HTML data table** containing every county's values so readers can scan, sort, copy, or read the full dataset without relying on the graphic.

### Key design details that matter here
- **Mapping rates is valid—keep it unambiguous:** A choropleth is appropriate *only* because you're mapping a **rate** (share of renter households paying 30%+ of income on housing), not raw counts of burdened households (which would mislead toward large-area counties). State the numerator/denominator, threshold (`30%+`), and year (`2025`) in the title/subtitle and legend.
- **Use a California/equal-area projection:** Use a local equal-area projection (for example, California Albers / NAD83) instead of Web Mercator so northern and southern county areas aren't distorted.
- **Restrained binning and color ramp:**
  - Group values into roughly **5 rounded, clearly labeled classes** (rather than a rainbow gradient or unrounded automated breaks).
  - Use a **lightness-led, color-vision-deficiency-safe sequential ramp** (light for lower share to dark for higher share—no rainbow and no red-vs-green). Keep county borders thin and crisp over a quiet neutral background so small adjacent counties stay legible.
- **Flag noisy tiny rural counties *in the visual*, not only in a footnote:** Footnotes are easily missed, and a solid dark fill on a geographically huge, sparsely populated county draws disproportionate attention.
  - Apply a **subtle hatch/stipple pattern or desaturated treatment** to counties below `[your sample-size or margin-of-error threshold]`, add that symbol to the legend, and explain the exact cutoff in the footnote.
  - Include **renter-household counts (and/or margins of error)** beside rates in the accompanying table—and as whiskers or annotations if you use bars—so readers see *why* those rates are noisy.
  - Check **data vintage consistency** in your methodology note (e.g., whether all 58 counties use the same estimate window, or if small counties rely on multi-year pooled estimates versus single-year estimates).
- **Protect tiny, high-population counties:** Small-area urban counties disappear easily beside huge rural polygons; consider a small zoomed inset or crisp direct callout for congested metro areas (for example, the Bay Area) if geographic reading matters.
- **Accessibility and static delivery:** Export as **vector SVG** (web) and **PDF/EPS** (print) so hatching, borders, and small labels stay sharp; write takeaway-focused `alt` text and caption; never rely on an image-only map or a bare container `aria-label` in place of the underlying HTML data table.

- **Open tradeoff:** If the report has space for only one narrow chart column and exact ranking of all 58 counties (plus noisy-county transparency) matters more than regional clusters, pick sorted horizontal bars over the choropleth.
- **Verification not run:** No static mockup was generated, and live screen-reader, color-contrast, and print-proofing checks have not been run.
