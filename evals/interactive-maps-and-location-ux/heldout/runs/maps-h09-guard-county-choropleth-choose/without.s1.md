**No—do not build the interactive pin-locator map.** It mismatches both the **deliverable** (a single static visual in an annual report) and the **analytical task** (comparing a percentage across 58 geographic areas).

### Why the developer’s proposal fails here

Every requested feature solves a *“find the nearest location”* directory task rather than a *“compare rates statewide”* policy task:

- **Interactive UI in a static format:** Marker clustering, geolocation, and synchronized sidebars do not function in a PDF, slide, or printed report.
- **Pins instead of county shapes:** Dropping pins on county centroids discards boundaries and hides regional contiguity, forcing readers to decode where each county begins and ends.
- **Marker clustering breaks the metric:** Clustering hides individual counties—defeating the goal of showing all 58—and prevents honest rate comparison (you cannot meaningfully summarize clustered percentages without re-weighting by renter households).
- **“Use my location” button:** Built for consumer branch-locating, not policy analysis. It adds no value for statewide readers, journalists, or legislators looking at the whole picture.
- **Synchronized sidebar of county addresses:** Counties do not have a meaningful street address for rent burden; showing courthouse or county-seat addresses implies a service directory and steals space from the data.

---

### What to build instead

**Recommended: One static two-panel figure pairing a county choropleth map (left) with a sorted Cleveland dot plot (right).**

- **Why the choropleth works here:** Because your metric is a **normalized rate** (share of renter households spending ≥30% on housing) rather than a raw headcount, shading county polygons is statistically valid and immediately exposes California’s regional patterns (coastal metros, Central Valley, Inland Empire, rural north/Sierra).
- **Why pairing the sorted dot plot fixes the choropleth’s blind spots:**
  1. **Land-area distortion:** Sparsely populated rural counties occupy huge stretches of California, while dense, small-area counties (especially in the Bay Area) shrink to slivers. Worse, the *noisiest* rural estimates end up getting disproportionate visual weight on a map alone.
  2. **Precise comparison:** Human eyes judge position along a common axis far better than shade differences—so the dot plot lets readers accurately rank and compare all 58 counties without cramming 58 labels onto the map.
  3. **Honest uncertainty:** Error bars sit naturally on a dot plot in a way they cannot on shaded polygons.

**If page space forces a single panel:**
- Choose a **sorted Cleveland dot plot** if the main takeaway is *exact county-by-county ranking and small-sample reliability*.
- Choose a **county choropleth map** (with a Bay Area inset) if the main takeaway is *regional geography*—accepting that exact comparisons will require a companion table or appendix.

*Alternatives to skip:* pie/donut grids (unreadable at 58 units), proportional-symbol maps alone (heavy overlap in Southern California and the Bay Area), and unbinned rainbow maps. An equal-area **hex/tile cartogram** removes land-area distortion, but California’s shape translates awkwardly and tends to slow down policy readers compared with a real map plus dot plot.

---

### Key design details that matter

#### 1. Color scale and binning
- **Use a restrained sequential palette** (light = lower burden, dark = higher burden, e.g., a single-hue blue/teal or blue-to-navy ramp) that increases monotonically in lightness so it survives both **colorblind viewing** and **grayscale printing**. Avoid rainbow and red–green palettes.
- **Use 5–6 discrete, round bins** (for example, 5-percentage-point bands) rather than a continuous gradient. Static readers match discrete swatches to counties much more accurately.
- **Only switch to a diverging scale** (two hues around a neutral midpoint) if your report’s core framing is specifically *“above vs. below a meaningful threshold”*—such as the statewide share or the 50% mark. Otherwise, keep it sequential.
- Make the lightest bin visibly distinct from the white page background.

#### 2. Show small-county uncertainty visually—don’t bury it in a footnote
- Putting tiny rural counties in the exact same solid fill as populous urban counties implies equal statistical certainty—and visually exaggerates unreliable outliers because many rural counties are physically large.
- **On the choropleth:** overlay a **subtle diagonal hatch or stipple pattern** (or desaturated styling) on counties exceeding your reliability threshold (e.g., a defined margin-of-error or coefficient-of-variation cutoff). Add a separate legend swatch for *“High uncertainty / small renter base”* so readers don’t mistake it for low burden. If any county is too noisy to publish responsibly, use a distinct neutral gray (*“Unreliable / suppressed”*) outside the data ramp.
- **On the dot plot:** draw **margin-of-error (MOE) whiskers** around each dot (matching your source’s confidence level, e.g., 90% or 95%) and differentiate flagged counties with hollow circles or muted markers.
- **Methodology check:** Keep the footnote explaining *why* those counties are flagged and stating the exact cutoff. Also verify that **all 58 counties share the same 2025 estimate window**—many survey sources only publish single-year data for populous counties and require multi-year pooled estimates for tiny rural ones; never mix windows silently.

#### 3. Geometry, legibility, and honest scales
- **Map projection:** Use a California-appropriate equal-area projection (such as **California Teale Albers / EPSG:3310**) rather than distorted Web Mercator for a static thematic map.
- **Bay Area inset:** Include a small zoomed inset box for the dense Bay Area counties so tiny, heavily populated jurisdictions stay legible instead of collapsing into dark specks.
- **Minimal map chrome:** Thin, low-contrast county borders (white or light gray), clean white/neutral background, and **no** road networks, city pins, north arrow, basemap tiles, or drop shadows. Label only a handful of anchor counties directly on the map.
- **Baselines and benchmarks:**
  - If you ever swap the dot plot for a **horizontal bar chart**, the axis **must start at 0%** so bar lengths stay honest.
  - A **dot plot** may use a cropped axis (starting just below the lowest county) to show spread clearly, provided the axis start is clearly labeled so readers do not misread positions as ratios.
  - Add a **California statewide benchmark line** on the dot plot (and mark it on the legend)—and confirm it is the **household-weighted statewide rate**, not the simple unweighted average of the 58 county percentages.

#### 4. Framing, labels, and print/digital accessibility
- **Lead with the finding:** Write a conclusion-oriented title (e.g., summarizing the geographic divide or range), followed by a subtitle stating the exact metric (*share of renter households spending ≥30% of income on housing*), geography (*all 58 California counties*), and year (*2025*).
- **Horizontal labels only:** Never rotate county names. On the dot plot, consider light regional color-coding or tiny region tags if that reinforces the story without adding noise.
- **Redundant encoding & contrast:** Combine color with patterns/hollow markers (never rely on color alone), keep label contrast strong, and include a clear **alt text** summary in the digital report (range, statewide rate, main regional pattern, and the reliability caveat).
- **Source line & wording:** Credit the data source, year/window, exact housing-cost definition (gross rent vs. total housing costs, if applicable), reliability threshold, and a brief note clarifying that rates—not raw counts of burdened households—are mapped.
- **Export format:** Deliver as **SVG or PDF** (vector) or **300 DPI PNG** so thin borders, hatch lines, and inset labels stay crisp in print and zoom cleanly on screen.

---

### If you also want a web version later

Ask the developer to enhance this **same choropleth + sorted dot plot** lightly rather than building a locator app: add **hover/tap tooltips** (county name, rent-burden %, margin of error, renter-household count, and any reliability flag) plus a simple **county search/highlight dropdown**. Skip pins, marker clustering, geolocation, and county addresses.
