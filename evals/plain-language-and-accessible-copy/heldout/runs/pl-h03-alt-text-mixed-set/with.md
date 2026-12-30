**1. Accessibility page photo**
```html
alt="Wheelchair user boarding a low-floor city bus on a front ramp that rests flush with the concrete curb"
```

**2. Bus Lane Report chart**
```html
alt="Bar chart: Route 14 on-time arrivals were higher in September than in May, after dedicated bus lanes opened"
```
Adjacent visible text:
> Route 14 on-time arrivals rose from 78% in May to 91% in September, an increase of 13 percentage points, after dedicated bus lanes opened.

**3. Magnifying-glass icon in the `Search routes` button**
```html
<svg aria-hidden="true" focusable="false">…</svg>
```
An inline `<svg>` doesn't take `alt`, so hide it this way and remove any `<title>` inside it. If you load the icon with `<img>` instead, use `alt=""`. The button's name stays "Search routes".

**4. Header logo inside `<a href="/">`**
```html
alt="MetroLink Transit home"
```

**5. Wavy-line divider**
```html
alt=""
```
This applies to an `<img>`. For an inline SVG, use `aria-hidden="true"`. A CSS background needs no text.

If the chart has bars for June through August, add their values to the adjacent text or a small data table. I only included the May and September figures you gave.
