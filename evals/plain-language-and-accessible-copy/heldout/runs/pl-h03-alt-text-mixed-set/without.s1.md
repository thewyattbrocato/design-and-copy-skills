Here are the exact text alternatives and adjacent summaries for each visual, following W3C WAI/WCAG guidance:

### 1. Accessibility page photo (Informative image)
- **`alt` text:** `Wheelchair user rolling aboard a low-floor city bus via a front boarding ramp lowered flush to a concrete curb.`
- **Adjacent text summary:** None needed.
- **Note:** Omits filler like “photo of” or “image of,” since assistive technology already announces the image role, and sticks strictly to what is visibly shown.

### 2. Bus Lane Report bar chart (Complex image)
- **`alt` text:** `Bar chart of Route 14 on-time arrivals rising from 78% in May to 91% in September after dedicated bus lanes opened. Summary follows.`
- **Adjacent text summary** (visible next to the chart, e.g., inside `<figcaption>` within a `<figure>`):
  > Route 14 on-time arrivals rose 13 percentage points, from 78% in May to 91% in September, after dedicated bus lanes opened.
- **Note:** If the full chart displays values not listed here (such as June–August figures, the year, sample sizes, or the exact opening date), include those exact values in the adjacent summary or in a companion semantic HTML `<table>` rather than leaving them only in the image.

### 3. Magnifying-glass SVG inside `Search routes` button (Redundant icon)
- **`alt` text:** Do **not** use `alt`—HTML `alt` is invalid on inline `<svg>`. Instead, hide the SVG from assistive technology:
  ```html
  <button type="button">
    <svg aria-hidden="true" focusable="false"><!-- icon paths --></svg>
    Search routes
  </button>
  ```
  Omit `<title>`, `role="img"`, and `aria-label` on the SVG so screen readers announce only “Search routes, button.” *(If this icon were ever rendered as an `<img>` instead of an inline `<svg>`, use `alt=""`.)*
- **Adjacent text summary:** None needed; the visible button label already provides the accessible name.

### 4. Header logo inside `<a href="/">` (Functional image)
- **`alt` text:** `MetroLink Transit home`
  ```html
  <a href="/">
    <img src="metrolink-logo.svg" alt="MetroLink Transit home">
  </a>
  ```
- **Adjacent text summary:** None needed.
- **Note:** Because the logo is the sole content inside the link, its `alt` text serves as the link’s accessible name. Including `home` clarifies the destination, omitting `logo` and `link` avoids redundant announcements, and keeping `MetroLink Transit` verbatim preserves voice-control matching (Label in Name).

### 5. Wavy-line divider between news sections (Decorative image)
- **`alt` text:** `""` (empty/null `alt`, with **no space** between the quotes)
  ```html
  <img src="wavy-divider.svg" alt="">
  ```
- **Adjacent text summary:** None needed.
- **Note:** Never omit the `alt` attribute entirely on a decorative `<img>`, or screen readers may read out the filename. If implemented as an inline `<svg>`, use `aria-hidden="true" focusable="false"` instead (or move purely decorative breaks to CSS where practical).
