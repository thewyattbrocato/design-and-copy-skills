**No — drop the interactive pin-locator map and build a static sorted horizontal bar chart as your primary visual** (or a single two-panel static figure combining a muted choropleth map with a ranked bar chart if regional geography matters to the report narrative). *Assuming this graphic must work as a standalone static figure in the annual report PDF and appear alongside report prose on the web.*

For the detailed chart styling, scale construction, and map-projection execution, hand the build off to `chart-design` (not reviewed here).

### Why to reject the pin-locator proposal

Every feature your developer suggested solves a **place-finding** task, not a **statistical comparison** task:

| Proposed feature | Why it hurts a 2025 county rent-burden report |
| --- | --- |
| **Interactive pin-locator map** | Pins mark physical addresses; counties are administrative regions with statistical rates. Pan/zoom/hover chrome doesn't transfer to a static annual report and slows readers down on the web. |
| **Marker clustering** | Clusters group nearby counties under arbitrary count badges instead of showing rent-burden rates, hiding the exact comparisons the report exists to communicate. |
| **`"Use my location"` button** | Adds an unnecessary browser permission prompt (and denial friction) for a statewide comparison where no one is searching for the nearest branch. |
| **Sidebar list of county addresses** | County office addresses are irrelevant to household rent burden and displace the facts readers actually need (percentage, renter-household count, uncertainty flag). |

### What to build instead

- **Best single static visual — sorted horizontal bar chart (all 58 counties, ranked high to low):** Gives every county equal visual weight regardless of land area, lets readers read exact ranks immediately, and shares one common baseline for honest comparison.
- **When to use a static choropleth map instead (or alongside it):** A choropleth is valid here because the metric is a **rate** (percentage of renter households), never a raw count. Choose it only if regional clustering across California is the primary takeaway. On its own, a choropleth hides exact ranks and visually exaggerates large, sparsely populated rural counties while shrinking small-area, densely populated urban counties—the opposite of population weight.
- **Web fallback / parity:** Regardless of which static graphic you pick, pair it on the web page with a **complete semantic HTML `<table>`** of all 58 counties (plus brief alt text summarizing the takeaway and pointing to the table). A static image alone locks out screen-reader, keyboard, and data-extraction workflows.

### Key design details that matter

1. **If you build the sorted bar chart (recommended):**
   - Start bars at a **0% baseline** so bar lengths accurately reflect share differences.
   - Add a labeled vertical reference line for the **2025 California statewide rate**—and state explicitly that it is the statewide household-weighted rate, not a simple average of the 58 counties.
   - Keep labels direct and rounded only as precisely as the data supports (e.g., whole percentages or one decimal, not noisy false precision).
   - List all 58 counties in a single ranked column where page height allows so readers track one shared baseline.

2. **If you include a static choropleth map:**
   - Use an **equal-area or local projection** fitted to California (never unprojected lat/lon or distorted web Mercator).
   - Bin the rates into **roughly 5 rounded, readable classes** (avoid arbitrary decimals like `41.37%–48.62%`).
   - Use a **restrained, lightness-led, color-vision-safe sequential ramp** (light to dark within one hue or restrained two-hue progression—never a rainbow palette or red/green-only split) with crisp, subtle county borders so pale counties stay visible.
   - Reserve a separate neutral swatch if any county has missing or suppressed data; never color missing values as 0%.

3. **Flag noisy tiny-rural-county rates visually, not just in a footnote:**
   - Put the **renter-household count (denominator)** beside each county's percentage in the chart labels (if legible) and in the companion data table—plus the **margin of error** if your source publishes one.
   - Add a **non-color visual cue** keyed directly in the legend for flagged counties: muted fill, whisker/error bars, or a marker/asterisk next to the county name on bars; a light **hatch/stipple pattern** overlay on a choropleth.
   - Write a crisp footnote naming the exact stability rule (for example, `"Flagged counties have fewer than [N] renter households [or MOE above X pp]; small samples make year-over-year percentages volatile."`). Don't mix single-year and multi-year estimate windows without flagging it clearly.

4. **Context, print readiness, and accessibility:**
   - Title should state **what, where, and when** (share of renter households spending 30%+ of income on housing, California counties, 2025); subtitle or source note should state the dataset, definition, and vintage.
   - Export the static graphic as **vector (SVG/PDF)** for sharp annual-report printing and crisp web zoom, checking label and border contrast on the target page background.
   - Never rely on color alone to distinguish flagged counties from reliable ones—pair tone with text, symbol, or pattern.

- *Open tradeoff:* A 58-county single-column bar chart is tall in print, so decide early whether the report layout gives it a full page/column or splits into a choropleth-plus-ranked-bars composite figure.
- *Not tested:* No visual mockup, color-contrast check, or live keyboard/screen-reader verification on the companion HTML table was run in this recommendation pass.
