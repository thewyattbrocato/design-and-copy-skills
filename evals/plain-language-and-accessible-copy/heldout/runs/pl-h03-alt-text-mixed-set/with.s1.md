**1. Bus ramp photo**

```html
alt="Wheelchair user rolling aboard a low-floor city bus on a front ramp that sits flush with the curb"
```

**2. Route 14 bar chart**

```html
alt="Bar chart: Route 14 on-time arrivals rose from May to September after dedicated bus lanes opened"
```

Adjacent visible text:

> Route 14 on-time arrivals rose from 78% in May to 91% in September, after dedicated bus lanes opened. That is an increase of 13 percentage points.

If the chart also shows June, July or August, add those figures to the text.

**3. Magnifying-glass icon in the "Search routes" button**

Inline SVG doesn't use `alt`, so hide the icon from screen readers instead:

```html
<button type="submit">
  <svg aria-hidden="true" focusable="false"><!-- paths --></svg>
  Search routes
</button>
```

Remove any `<title>` inside the SVG. If you load the icon with `<img>`, use `alt=""`.

**4. Linked header logo**

```html
<a href="/"><img src="[logo file]" alt="MetroLink Transit home"></a>
```

**5. Wavy-line divider**

```html
<img src="[divider file]" alt="">
```

No adjacent text is needed for this or for items 1, 3 and 4.
