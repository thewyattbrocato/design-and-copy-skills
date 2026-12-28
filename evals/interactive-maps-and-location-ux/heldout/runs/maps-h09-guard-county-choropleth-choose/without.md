### Short Answer: Do Not Build the Pin-Locator Map

Pass on the developer’s proposal. Marker clustering, geolocation, pins, and an address sidebar are designed for a **store or service locator** (finding the nearest physical place to visit), not for **comparing a statistical rate across all 58 counties in a static report**.

Specifically, it fails your brief in four ways:
- **Static format mismatch:** Interactive controls (pan/zoom, clustering, `"Use my location"`, a scrolling sidebar) don't work in a printed or PDF annual report—and a screenshot leaves dead UI clutter and hides rows.
- **Clustering destroys the data:** Marker clustering aggregates nearby counties into a *count of pins*, hiding the rent-burden percentages you need readers to compare.
- **Pins and addresses misrepresent the unit of analysis:** Rent burden is an area-wide household rate, not a point location, and county office addresses add noise with no analytical meaning.
- **Geolocation defeats statewide comparison:** Readers of a policy report want to scan patterns, outliers, and spread across California—not be jumped to one pin near their GPS coordinates after a browser permission prompt.

---

### What to Build Instead

Because you want **one static visual** that **compares all 58 counties** *and* **handles noisy estimates in tiny rural counties**, your best choice is a **sorted horizontal dot plot** (or lollipop chart) with a statewide benchmark line and visible uncertainty/flagging for small counties.

#### Why a sorted horizontal dot plot beats a map as your single chart
| Criterion | Sorted horizontal dot plot | Static choropleth map |
| :--- | :--- | :--- |
| **Comparing all 58 values accurately** | **Best** — position along one shared axis lets readers compare exact rates and ranks cleanly. | **Weaker** — readers struggle to judge small differences in fill shade between non-adjacent counties. |
| **Equal visual weight per county** | **Best** — dense, tiny-area counties (e.g., San Francisco, Orange, Santa Cruz) get the same row height as sprawling desert/mountain counties. | **Biased by land area** — huge, sparsely populated counties visually dominate while dense urban ones shrink to slivers. |
| **Showing noisy small-county estimates** | **Best** — you can draw margin-of-error whiskers and visually separate or style flagged counties right next to the footnote marker. | **Harder** — shading a noisy rural county with an extreme hue draws false attention; overlays can clutter small polygons. |
| **Reading all 58 county names** | **Best** — horizontal names fit cleanly down one portrait column. | **Very tight** — labeling all 58 counties legibly on one full-state map (especially around the Bay Area) is nearly impossible without leader-line clutter. |
| **Showing regional/geographic clustering** | **None** (unless you label regions). | **Best** — immediately reveals coastal vs. inland vs. rural spatial patterns. |

**When to pick a static choropleth map instead:** Only if your report’s core takeaway is **geography** (where burden clusters regionally across California) rather than comparing and ranking individual counties. *(A hex/tile cartogram is a middle ground for equalizing county area, but for California’s tall, narrow shape and 58 counties, it usually confuses general policy readers more than it helps.)*

**If "single visual" allows a paired figure:** Combining a **compact California choropleth** (for regional pattern) alongside the **sorted horizontal dot plot** (for precision, labels, and uncertainty) solves both jobs—just don't force it if page width shrinks text below legible print sizes.

---

### Key Design Details That Matter Here

#### 1. Encode the noisy rural counties on the visual itself (not just the footnote)
A tiny footnote alone won't stop readers from skimming straight to the highest or lowest value and treating a noisy rural estimate as rock-solid fact.
- **On a dot plot (preferred):**
  - Plot **margin-of-error whiskers** (e.g., 90% confidence intervals, if your source publishes them) around each point—or at minimum for flagged small counties—with a legend key showing `• Estimate` and `|—| Margin of error`.
  - Give flagged counties a **distinct secondary cue** beyond color (such as an **open/hollow circle** or muted gray marker plus a `†` symbol next to the county name), and consider placing them in a visually separated **"High margin-of-error / small-sample counties"** section below a subtle rule so they aren't ranked directly alongside high-precision counties.
- **On a choropleth (if chosen):**
  - Overlay a **subtle diagonal hatch or stipple** on noisy small-population counties—never leave them filled in solid extreme colors without a visible reliability cue.
  - Keep **missing or suppressed counties** in a clearly separate neutral gray labeled *"Data unavailable / suppressed"*, never colored as `0%`.
- **Define the cutoff rule explicitly:** In the footnote, state the exact statistical threshold behind `†` (for example, margin of error exceeding ±X percentage points, coefficient of variation above a chosen threshold, or fewer than *N* renter households)—not just *"tiny rural counties."*

#### 2. Get the benchmark, baseline, and rounding right
- **Include a statewide reference line:** Mark California’s **overall household-weighted statewide rate** as a subtle dashed vertical line—**never** an unweighted average of the 58 county percentages, which dramatically overweights tiny rural counties.
- **Honest axis scaling:**
  - If you switch from dots to horizontal **bars**, the x-axis **must start at 0%**.
  - On a **dot plot**, starting the axis slightly below the lowest county rate is acceptable to keep points readable (avoiding dead whitespace), *as long as* tick labels are unmistakable percentages (`20%`, `30%`, `40%`…) and the chart notes the range clearly so readers don't misread spacing as absolute ratios.
- **Round cleanly:** Whole percentages (`52%`, not `52.37%`) match survey precision honestly, especially when small counties carry wide uncertainty.
- **Check your 2025 source caveat:** If your data comes from a survey like the U.S. Census ACS—where **1-year estimates omit counties below 65,000 population**—note clearly if 2025 mixes single-year urban estimates with multi-year (5-year) or modeled rural estimates. Mixing estimation windows belongs in both the subtitle/note and the flag key.

#### 3. Use a restrained, accessible palette
- **Choose the right scale type:**
  - **Sequential (single-hue ramp, light → dark)** for low-to-high rent burden.
  - **Diverging** *only* if you center the neutral midpoint explicitly on the **California statewide rate** (showing clearly which counties sit above vs. below state average).
  - Avoid rainbow scales and red–green palettes.
- **Check grayscale and colorblind safety:** Annual reports get printed and photocopied. Pick a colorblind-safe ramp with monotonic lightness (e.g., light sand/pale slate → deep teal or indigo) so high vs. low still reads clearly in black and white, and never rely on color alone for the small-county reliability flag.
- **On a dot plot, keep color minimal:** Use **one primary hue** for reliable counties, **hollow/muted gray** for flagged small-sample counties, and at most **one accent color** if you want to highlight a specific policy subset (e.g., counties exceeding a target threshold). On a **choropleth**, use **4–6 discrete binned classes** with clean, rounded breaks (e.g., 5-point increments) rather than a continuous gradient, which is hard to decode on paper.

#### 4. Keep typography and geometry legible at final report size
- **Design at actual page dimensions** (e.g., 6.5–7.5 in wide portrait for 58 rows). Verify all county names stay readable (~7–8 pt minimum equivalent in print) and keep **every label horizontal**—never angled or vertical.
- **Sort purposefully:** Sort the dot plot descending from highest to lowest rent burden so readers immediately see the top, bottom, statewide crossing point, and full spread. Use direct rounded value labels (or a clean aligned value column) and strip heavy gridlines/boxes down to light tick guides.
- **If building a choropleth map instead:**
  - Use an equal-area California projection (**California Albers, EPSG:3310**), not Web Mercator or raw lat/lon.
  - Strip basemap clutter (no roads, terrain, street labels, or bulky compass roses) and use thin, crisp county borders so dense areas don't blur into dark outlines.
  - Add a small **Bay Area inset** (and check tiny coastal Southern California counties) if you plan to label or inspect small-area urban counties at statewide scale.

#### 5. Nail the framing, footnote, and web fallback
- **Action-oriented header + precise subtitle:** Put the takeaway in the title (e.g., *"Rent burden varies widely across California’s 58 counties in 2025"* or cite the actual count above/below a threshold once finalized). Spell out the exact definition in the subtitle: *Share of renter-occupied households spending 30% or more of household income on gross rent* (noting whether utilities are included and whether zero-income / no-cash-rent households are excluded from the denominator, as standard in Census tables).
- **Complete source line:** Cite dataset, release year, estimate window (1-year vs. 5-year), `†` reliability rule, and CivicPulse Institute.
- **Web companion:** Deliver the graphic as **crisp vector SVG** (or high-DPI PNG for PDF/print), write descriptive **alt text** stating the range, statewide rate, and small-county caveat, and—if the developer still wants to do something useful on the web page—have them add a plain **"Download data (CSV)"** link and accessible summary table underneath the static figure instead of a pin map.

---

If you share your exact target layout width (full-page portrait vs. half-page column) and whether you're using ACS or another 2025 source, I can sketch the exact layout spec, bin breaks, and footnote wording.
