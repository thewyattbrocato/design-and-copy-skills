**1. Accessibility page photo**

```html
alt="A wheelchair user rolls up the lowered front ramp of a low-floor city bus, boarding from the curb. The ramp sits flush with the concrete curb."
```

No adjacent summary is needed.

**2. Bus Lane Report bar chart**

```html
alt="Bar chart: Route 14 on-time arrivals rose from 78% in May to 91% in September, after dedicated bus lanes opened."
```

Adjacent visible text:

> Route 14 on-time arrivals rose from 78% in May to 91% in September, an increase of 13 percentage points, after dedicated bus lanes opened.

If the chart also has bars for June through August, add those values in a small table below it, so screen reader users get the same data as sighted readers.

**3. Magnifying-glass icon in the "Search routes" button**

An inline `<svg>` doesn't take `alt`, so hide it from assistive technology:

```html
<button type="submit">
  <svg aria-hidden="true" focusable="false"><!-- paths --></svg>
  Search routes
</button>
```

If the SVG is loaded through `<img>`, use `alt=""`. Either way, the button is announced as "Search routes". Remove any `<title>` inside the SVG to avoid a redundant tooltip.

**4. Header logo link**

```html
<a href="/">
  <img src="logo.svg" alt="MetroLink Transit home">
</a>
```

This gives both the agency name and the link's destination. Don't add "logo" or "link".

**5. Wavy-line divider**

```html
<img src="wave.svg" alt="">
```

Keep the empty `alt` attribute, because omitting it can cause screen readers to announce the filename. A CSS background or border is also a good option. If the break between news sections matters structurally, give each section its own heading rather than describing the line.
