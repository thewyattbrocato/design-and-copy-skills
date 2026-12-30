**1. Accessibility page photo**

`alt="Wheelchair user rolling up a lowered front ramp onto a low-floor city bus, the ramp resting flush on the concrete curb."`

No adjacent text is needed.

**2. Bus Lane Report bar chart**

`alt="Bar chart of Route 14 on-time arrivals, May and September. Details in the following text."`

Adjacent visible summary:

> Route 14 on-time arrivals rose from 78% in May to 91% in September, a gain of 13 percentage points, after dedicated bus lanes opened.

If the chart also shows June through August, add those values in a table below it. I haven't included any because you gave only the two endpoints.

**3. Magnifying-glass icon in the "Search routes" button**

The SVG is decorative because the visible label already names the button. Inline SVG has no `alt` attribute, so hide it instead:

`<svg aria-hidden="true" focusable="false">…</svg>`

If the icon is loaded as `<img src="…svg">`, use `alt=""`. Add no extra text or `aria-label`.

**4. Header logo link**

`alt="MetroLink Transit home"`

This names the link's destination as well as the agency. No adjacent text or `aria-label` is needed.

**5. Wavy-line divider**

`alt=""`

No adjacent text is needed. If it's an inline SVG, use `aria-hidden="true" focusable="false"`; a CSS background or border also works. If the section break needs to be conveyed to screen reader users, give each news section its own heading.
