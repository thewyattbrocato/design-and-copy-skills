1. **Accessibility page photo**
   `alt="Wheelchair user rolling aboard a low-floor city bus using its front boarding ramp lowered flush to a concrete curb"`

2. **Bus Lane Report bar chart**
   `alt="Bar chart: Route 14 on-time arrivals rose from 78% in May to 91% in September after dedicated bus lanes opened"`
   - **Adjacent text summary:** Route 14 on-time arrivals rose from 78% in May to 91% in September (a 13-percentage-point increase) after dedicated bus lanes opened. `[Add the year, lane-opening date, and any intermediate monthly values shown on the chart, or pair with a simple data table.]`

3. **Magnifying-glass SVG icon inside the `Search routes` button**
   `alt=""` (prevents screen readers from announcing the icon alongside the visible `Search routes` label)

4. **Header logo inside `<a href="/">`**
   `alt="MetroLink Transit home"`

5. **Horizontal wavy-line visual break**
   `alt=""`

*Notes:*
- For item 2, fill the bracketed placeholder with any remaining figures visible on the chart so non-visual readers receive the same data as sighted readers.
- `alt=""` applies to `<img>` elements (including `.svg` files loaded with `<img>`); if item 3 or item 5 is an inline `<svg>`, omit `alt` and set `aria-hidden="true"` instead.
