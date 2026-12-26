**Rebuild it as a single 600px column.** Don't try to shrink the 960px desktop layout. One column needs no media queries to reflow, so it holds up even where Gmail ignores them.

## Canvas

| Setting | Value |
|---|---|
| Width | `width:100%; max-width:600px`, plus a fixed 600px MSO "ghost table" for classic Outlook |
| Side padding | 24px (552px content) |
| Structure | Nested `role="presentation"` tables, inline CSS, padding on `td` |
| Type | Arial/Helvetica; headline 28/34, section titles 20/26, body 16/24, footer 13/20 |
| Buttons | HTML, at least 44px tall, padded table cell (add VML only if Outlook must show rounded corners) |
| HTML size | Under ~100KB, because Gmail clips at about 102KB |

## Section order

1. **Preheader:** hidden text, 40–90 characters.
2. **Logo:** left-aligned, about 140px wide.
3. **Hero image:** 600×300 displayed, exported at 1200×600, with no text or button in it.
4. **Headline, 1–2 lines of intro, "See what's new" button:** all live HTML below the image. This is the only filled button in the email.
5. **Three features, stacked:** each is a two-cell row with a 48px icon on the left and the title, description (about 2 lines in the design) and a "Learn more about X →" text link on the right. The icon can stay beside the text on phones.
6. **Divider, then "Upcoming webinars":** 3 entries, each with date/time and time zone, then a linked title. Follow with "See all webinars →".
7. **Footer:** one centered column with 4–6 links, email preferences, unsubscribe, and your postal address.

Showing 3 webinars and trimming 18 links are content decisions for marketing. If they want all 5 and all 18, stack them in the same column; don't restore the sidebar or four columns.

## Hero

Text over an image needs a background image plus VML for classic Outlook, is hard to keep legible on narrow screens, and behaves unpredictably in dark mode. Image first, text underneath avoids all of that.

## Logo

A black transparent PNG can disappear on a dark background. Ask the designer for a **2x PNG with a thin white outline around the mark and lettering**. It is invisible on white and keeps the logo readable on dark. If the outline looks poor, bake a white rounded plate into the image.

Swapping in a white logo with CSS is an optional extra for Apple Mail, not the fallback, since Gmail won't do it.

## Images off

- Give every `img` explicit `width`, `alt` and `display:block`. Don't rely on a fixed height to hold the layout.
- Logo: `alt="Fieldnote"`, with font size and color styled on the `img`.
- Hero: short descriptive alt text. Icons: `alt=""`.
- The message, dates and all actions must be live text, so nothing important is lost.

## Dark mode

| Token | Light | Dark |
|---|---|---|
| Outer background | `#F2F4F7` | `#121212` |
| Content background | `#FFFFFF` | `#1E1E1E` |
| Text | `#1F2328` | `#E6E6E6` |
| Links | `#1D5FD1` | `#8AB4F8` |
| Button | `#1D5FD1`, white text | same |

Swap in your brand colors and recheck contrast.

- **Apple Mail:** add `color-scheme` and `supported-color-schemes` meta tags and a `prefers-color-scheme: dark` block.
- **Outlook.com and some Outlook apps:** repeat key overrides with `[data-ogsc]` and `[data-ogsb]` selectors.
- **Gmail apps and classic Outlook:** they may recolor on their own, and you can't fully control it. Design so that forced inversion still reads well: solid backgrounds, no text in images, and mid-tone icons.

## Shell

```html
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"
       style="max-width:600px; margin:0 auto;">
  <!-- one <tr> per section -->
</table>
<!--[if mso]></td></tr></table><![endif]-->
```

## Before sending

Test real sends (or Litmus / Email on Acid) in classic and new Outlook, Gmail web, iOS and Android, and Apple Mail, each in light and dark, plus images off. In Gmail on iOS, check the button text and logo especially. Also confirm your sending platform adds one-click `List-Unsubscribe` headers.

**Note for your designer:** "Email can't reliably do the desktop layout across our clients. I need a 600px single-column mockup, a text-free hero at 1200×600, an outlined logo, PNG icons, and shorter card copy."
