1. **Accessibility page photo**
   `alt="Wheelchair user rolling onto a low-floor city bus via its front boarding ramp lowered flush to a concrete curb"`

2. **Bus Lane Report page bar chart**
   - `alt="Bar chart: Route 14 on-time arrivals rose from 78% in May to 91% in September after dedicated bus lanes opened"`
   - **Adjacent text summary:** Route 14 on-time arrivals rose 13 percentage points, from 78% in May to 91% in September, after dedicated bus lanes opened.

3. **Magnifying-glass SVG icon inside the `Search routes` button**
   `alt=""`

4. **Header logo inside `<a href="/">`**
   `alt="MetroLink Transit home"`

5. **Horizontal wavy-line divider between news sections**
   `alt=""`

**Notes:**
- **Inline `<svg>` (items 3 and 5):** `alt=""` applies to `<img src="...svg">`. If the icon or divider is rendered as an inline `<svg>`, omit `alt` and put `aria-hidden="true"` on the `<svg>` so screen readers skip it.
- **Chart details (item 2):** If the full chart displays the year, exact bus-lane opening date, or bars for intervening months (June–August), add those exact values—`[year]`, `[opening date]`, and `[intervening monthly values]`—to the adjacent summary or a short data table rather than leaving them out.
