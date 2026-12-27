1. **Accessibility page bus photo**  
   `alt="Low-floor city bus with its front boarding ramp lowered flush to a concrete curb as a wheelchair user rolls aboard"`

2. **Bus Lane Report bar chart**  
   `alt="Bar chart: Route 14 on-time arrivals rose from 78% in May to 91% in September after dedicated bus lanes opened"`  
   Adjacent text summary: Route 14 on-time arrivals rose from 78% in May to 91% in September (up 13 percentage points) after dedicated bus lanes opened.

3. **Magnifying-glass SVG icon inside the `Search routes` button**  
   `alt=""` (when embedded with `<img>`)

4. **Header logo inside `<a href="/">`**  
   `alt="MetroLink Transit home"`

5. **Wavy-line divider between news sections**  
   `alt=""`

**Notes**
- For item 2, if the full chart also displays intermediate months (for example, June–August), a year, or exact trip counts, add those supplied values to the adjacent summary or a short data table.
- For item 3, `alt` does not apply to inline `<svg>` markup—if the icon is inline rather than an `<img>`, use `aria-hidden="true"` on the `<svg>` so screen readers skip it and read only `Search routes`.
