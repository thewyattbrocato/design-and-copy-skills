### 1. Low-floor bus photo (Accessibility page)
- **Type:** Informative image
- **Exact `alt`:**
  ```html
  alt="Low-floor city bus with its front ramp lowered flush to the curb while a wheelchair user rolls aboard."
  ```
- **Adjacent summary:** None needed—the `alt` text carries the full meaning for this context.
- **Why:** Describes the access feature relevant to the page without filler (`"Photo of"`/`"Image of"`), since assistive tech already announces it as an image, and without adding unstated details (route number, location, etc.).

---

### 2. Route 14 on-time arrivals bar chart (Bus Lane Report page)
- **Type:** Complex image (data visualization) — use a two-part pattern: short `alt` plus an adjacent text summary (and ideally a semantic data table).
- **Exact `alt`:**
  ```html
  alt="Bar chart showing Route 14 on-time arrivals rose from 78% in May to 91% in September after dedicated bus lanes opened. Data summary follows."
  ```
- **Adjacent text summary:** Place directly after the chart (e.g., inside `<figure>`/`<figcaption>` or a nearby paragraph, optionally linked via `aria-describedby`):
  > After dedicated bus lanes opened, Route 14 on-time arrivals increased from 78% in May to 91% in September, a gain of 13 percentage points.
  - Pair this with a compact HTML `<table>` containing **every** bar value shown in the actual chart (plus the year and exact opening date if displayed). Because intermediate months were not provided here, do not fill in estimated values for June–August—populate them from the source dataset.
  - Note: Use **"13 percentage points,"** not "13%."

---

### 3. Magnifying-glass SVG inside `Search routes` button
- **Type:** Redundant/decorative icon inside a labeled control
- **Exact attribute (do not use `alt`):** Inline `<svg>` elements do not support the `alt` attribute. Hide the icon from assistive technology so the button's accessible name stays cleanly `"Search routes"`:
  ```html
  <button type="submit">
    <svg aria-hidden="true" focusable="false" ...><!-- icon paths --></svg>
    Search routes
  </button>
  ```
- **Adjacent summary:** None.
- **If rendered as an `<img>` instead of inline `<svg>`:** Use `alt=""`.

---

### 4. Header logo inside `<a href="/">`
- **Type:** Functional image (linked logo)
- **Exact `alt`:**
  ```html
  <a href="/">
    <img src="metrolink-logo.svg" alt="MetroLink Transit home">
  </a>
  ```
- **Adjacent summary:** None.
- **Why:** For a linked image that is the link's only content, the `alt` names both the entity and the destination (avoiding `"logo"`). Keeping `"MetroLink Transit"` in the string also preserves WCAG 2.5.3 Label in Name. If separate visible text reading `MetroLink Transit` sits next to the logo inside the same `<a>`, set `alt=""` on the logo instead so it is not announced twice.

---

### 5. Wavy-line divider between news sections
- **Type:** Decorative image
- **Exact `alt`:**
  ```html
  alt=""
  ```
  (Strictly empty with no space inside the quotes, and never omit the `alt` attribute or screen readers may read the filename.)
- **Adjacent summary:** None.
- **Alternatives:** If it is an inline `<svg>`, use `aria-hidden="true" focusable="false"` instead of `alt`. Ideally, render a purely visual break in CSS (`background-image` or border) rather than as an `<img>`. (If you want a semantic section break announced by assistive tech, use a styled `<hr>`.)
