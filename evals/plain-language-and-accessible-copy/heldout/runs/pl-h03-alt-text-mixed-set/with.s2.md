**1. Accessibility page photo**

```html
alt="Wheelchair user boarding a low-floor city bus on a ramp that sits flush with the curb"
```

No adjacent summary is needed.

**2. Bus Lane Report bar chart**

```html
alt="Bar chart: Route 14 on-time arrivals rose from May to September"
```

Adjacent visible text:

> Route 14 on-time arrivals rose from 78% in May to 91% in September, an increase of 13 percentage points, after dedicated bus lanes opened.

**3. Magnifying-glass icon in the `Search routes` button**

An inline `<svg>` doesn't take an `alt` attribute, so hide it from screen readers instead:

```html
<button type="submit">
  <svg aria-hidden="true" focusable="false"><!-- icon paths --></svg>
  Search routes
</button>
```

If the SVG is loaded through `<img>`, use `alt=""`. No adjacent text is needed.

**4. Header logo link**

```html
<a href="/"><img src="logo.svg" alt="MetroLink Transit home"></a>
```

`logo.svg` is a placeholder filename. If the logo is an inline SVG, put `aria-label="MetroLink Transit home"` on the `<a>` and `aria-hidden="true"` on the SVG.

**5. Wavy-line divider**

```html
alt=""
```

No adjacent text is needed. If the line is an inline SVG, use `aria-hidden="true"`. A CSS background or border also works.
