**Rebuild it as a 600px, single-column email.** The 960px canvas, text over a photo, 3-column grid and sidebar are web page patterns that break or get cramped in email, especially in Outlook for Windows and on phones.

## Layout

- **Width:** `width:100%; max-width:600px`, centered, with a fixed 600px wrapper table for Outlook (`<!--[if mso]>`).
- **Padding:** 24px at the sides (552px content width), 32px between sections.
- **Construction:** nested `role="presentation"` tables with inline styles. No flex or grid, and no layout that depends on media queries.
- **Type:** system sans stack; headline 28/34, section headings 20/26, body 16/24, footer no smaller than 13/20.

## Section order

| # | Section | Spec |
|---|---|---|
| 0 | Hidden preheader | One-line summary, padded so header text doesn't leak into the inbox preview |
| 1 | Logo | About 32px tall, left-aligned |
| 2 | Headline and intro | Live text, 2–3 lines of intro |
| 3 | Primary button | "See what's new", at least 44px tall |
| 4 | Hero photo | Displayed at 552×220, exported at 1104×440 |
| 5 | Features 1–3 | Stacked rows: 48px icon cell, then title, 2–3 lines of text and a text link |
| 6 | Webinars | The next 3, each with date, time zone, title and "Register" link, then "See all webinars" |
| 7 | Footer | One column: 4–6 links, reason for receiving, company address, unsubscribe |

## Changes to agree with your designer

- **Hero:** put the headline and button above the photo, not on it. Overlaid text needs a background image plus VML for Outlook, and contrast gets hard to control.
- **Feature cards:** rows replace the grid and need no stacking logic. Text links replace the three buttons, leaving one clear primary action.
- **Sidebar:** it becomes section 6.
- **Footer:** 18 links in 4 columns are hard to tap. Move the rest to a web page.

## Buttons

Use a table cell with `bgcolor`, containing an `inline-block` link with its own padding and a same-color border. Outlook may show square corners; add VML only if rounding is mandatory.

## Images off

- All headlines, dates and button labels are live text.
- Logo: `alt="Fieldnote"`, with the alt text styled.
- Hero: short descriptive `alt`, or `alt=""` if purely decorative.
- Icons: `alt=""`.
- Give every image a `width` attribute. Set `height:auto` for scaling, and check that blocked images don't leave large gaps.

## Dark mode

**Logo:** ask for a new PNG, since black on transparent can vanish on a dark background. The most dependable option is a version with a thin light outline, or one on a deliberate light pill. Swapping in a white logo with CSS won't work everywhere, including the Gmail apps.

**Colors** (placeholders until you have brand values):

| Role | Light | Dark |
|---|---|---|
| Outer background | `#f4f5f7` | `#121417` |
| Content background | `#ffffff` | `#1c1f24` |
| Body text | `#1f2328` | `#e6e8eb` |
| Links | `#1d4ed8` | `#8ab4f8` |
| Button, with white text | `#1d4ed8` | `#1d4ed8` |

Declare `color-scheme: light dark` and put the dark values in `@media (prefers-color-scheme: dark)`. Apple Mail honors this. Gmail apps and some Outlook versions apply their own color changes, so you can't fully control those. Check that the icons also read on dark.

## Before sending

- Keep the HTML under about 80 KB, as Gmail clips at around 102 KB.
- Include a plain-text version in the same order.
- Test real sends in Gmail web, iOS and Android, Apple Mail, and Outlook for Windows, each in dark mode and with images blocked where the client allows it.

I've assumed three features, English, and that the webinar list can be trimmed. If all five webinars must appear, list them as compact one- or two-line rows. I can turn this spec into the HTML next.
