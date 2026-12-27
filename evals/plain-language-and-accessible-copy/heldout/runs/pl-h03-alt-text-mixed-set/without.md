Here is the exact `alt` text (and adjacent summary where required) for each visual, following WCAG 1.1.1 / W3C WAI text-alternative rules.

---

### 1. Low-floor bus photo (Accessibility page)
**Type:** Informative image  
**`alt` text:**
```html
<img src="..." alt="Low-floor city bus with its front boarding ramp lowered flush to the concrete curb as a wheelchair user rolls aboard.">
```
**Adjacent summary:** None needed. Avoid prefixing with "Photo of" (screen readers already announce the image role).

---

### 2. Route 14 bar chart (Bus Lane Report page)
**Type:** Complex image (requires a short `alt` plus a visible adjacent description)  
**`alt` text:**
```html
<img src="..." alt="Bar chart showing Route 14 on-time arrivals rising from 78% in May to 91% in September after dedicated bus lanes opened. Full summary and data follow." aria-describedby="route-14-chart-summary">
```
**Adjacent text summary:**
```html
<p id="route-14-chart-summary">
  Route 14 on-time arrivals rose by 13 percentage points, from 78% in May to 91% in September, after dedicated bus lanes opened.
</p>
```
> **Data note:** Only May (78%) and September (91%) were supplied here. If the chart plots additional bars (e.g., June–August), a year, sample size, or an "on-time" threshold definition, include those exact values in an accompanying HTML `<table>` or list right below the summary—do not omit or estimate plotted points.

---

### 3. Magnifying-glass SVG icon inside `Search routes` button
**Type:** Decorative / redundant icon inside a labeled control  
- **If embedded as inline `<svg>`** (`alt` is invalid on `<svg>`): omit `alt` and `<title>`, and hide it from assistive technology so the button announces simply as `"Search routes"`:
  ```html
  <button type="submit">
    <svg aria-hidden="true" focusable="false" ...>...</svg>
    Search routes
  </button>
  ```
- **If loaded via `<img>`:** use an empty `alt` attribute (present, not omitted):
  ```html
  <button type="submit">
    <img src="search.svg" alt="">
    Search routes
  </button>
  ```
**Adjacent summary:** None needed.

---

### 4. `MetroLink Transit` logo inside `<a href="/">` (Header)
**Type:** Functional image (sole content of a link—describe the link destination rather than calling it a "logo" or "link")  
**`alt` text:**
```html
<a href="/">
  <img src="metrolink-logo.svg" alt="MetroLink Transit home">
</a>
```
*(If rendered as an inline `<svg>` instead of `<img>`, use `<svg role="img" aria-label="MetroLink Transit home" ...>`.)*  
**Adjacent summary:** None needed.

---

### 5. Wavy-line graphic between news sections
**Type:** Purely decorative visual break  
**`alt` text:** `""` (empty string—keep the attribute present so screen readers skip it instead of reading the filename):
```html
<img src="wave-divider.svg" alt="">
```
*(If rendered as an inline `<svg>`, use `aria-hidden="true" focusable="false"` instead of `alt`. If the break also marks a thematic change between sections, consider a styled `<hr>` instead of an image.)*  
**Adjacent summary:** None needed.
