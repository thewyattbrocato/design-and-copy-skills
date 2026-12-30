**1. Accessibility page photo**

```html
<img src="…" alt="A wheelchair user rolls aboard a low-floor city bus on a front ramp lowered flush to the concrete curb.">
```

No adjacent text is needed.

**2. Bus Lane Report chart**

```html
<img src="…" alt="Bar chart: Route 14 on-time arrivals rose from 78% in May to 91% in September. Details follow.">
<p>Route 14 on-time arrivals rose from 78% in May to 91% in September, an increase of 13 percentage points, after dedicated bus lanes opened.</p>
```

If the chart also has bars for June, July or August, add those values in a data table below it. A summary of only the endpoints would leave screen reader users with less information than sighted users.

**3. Search button icon**

```html
<button type="submit">
  <svg aria-hidden="true" focusable="false">…</svg>
  Search routes
</button>
```

An inline SVG takes no `alt` attribute. Hiding it lets the button be announced once, as "Search routes". Remove any `<title>` inside the SVG so it doesn't show a redundant tooltip.

**4. Header logo link**

```html
<a href="/">
  <img src="…" alt="MetroLink Transit home">
</a>
```

The `alt` names the link and says where it goes. The word "logo" isn't needed.

**5. Wavy divider**

```html
<img src="…" alt="">
```

Keep the empty `alt` attribute, because omitting it can make screen readers announce the filename. If the break between news sections matters structurally, convey it with headings on each section. A CSS background or border would also work for the line.
