**Rebuild it as a 600px, single-column email.** A 960px canvas with a sidebar and three-column grid won't survive phone widths, and a single column needs no media query to reflow.

## Section order

```
[preheader, hidden]
1. Logo                      left-aligned, 160×40
2. Hero image                600×240, no text in it
3. Headline + 2-line intro   live text
4. [ See what's new ]        the one primary button
5. Feature 1                 icon | title, description, text link
6. Feature 2
7. Feature 3
8. Upcoming webinars         3 rows + "See all webinars →"
9. Footer                    4–6 links, address, unsubscribe
```

## Layout

| Item | Spec |
|---|---|
| Container | `width:100%; max-width:600px`, centered, with a 600px Outlook-only "ghost table" |
| Padding | 24px sides (552px content), 32px between sections |
| Type | Arial/Helvetica stack; headline 28/34, titles 20/26, body 16/24, footer 13/20 |
| Structure | `role="presentation"` tables, critical styles inline |
| Size | HTML under about 100KB, or Gmail clips it |

- **Hero:** stack image, headline, then button. Overlaid text needs VML workarounds in classic Outlook, and the crop and contrast are hard to control on phones. Export at 1200×480.
- **Features:** a 48px icon column beside a text column, which still fits on a phone. Cut descriptions to about two lines and turn the three buttons into text links.
- **Webinars:** date, title and a "Register" link per row. If marketing needs all five, keep them as compact rows in the same place.
- **Footer:** stacked or wrapping centered links, not four columns. Include a postal address and a visible unsubscribe link.

## Images off

- The headline, button and all information are live HTML, so nothing essential disappears.
- Logo: `alt="Fieldnote"`, styled at 20px bold.
- Hero: short descriptive `alt`, with a background color on its cell.
- Icons: `alt=""`, since they're decorative.
- Put `width` and `height` attributes on every image. Classic Outlook may show its own blocked-image notice instead of your alt text.

## Logo and dark mode

**Don't ship the black transparent PNG as is**, because it can vanish on a dark background. Ask for a version on a white rounded plate baked into the PNG (about 184×56 displayed). A thin white outline around the letters also works and looks lighter, but needs testing at small size.

| Token | Light | Dark |
|---|---|---|
| Page background | `#F3F4F6` | `#111315` |
| Content background | `#FFFFFF` | `#1B1E22` |
| Text | `#1F2937` | `#E5E7EB` |
| Links | `#1D4ED8` | `#93C5FD` |
| Button / button text | `#1D4ED8` / `#FFFFFF` | same |

These are placeholders; swap in brand colors and recheck contrast.

```html
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<style>
  @media (prefers-color-scheme: dark) {
    .page { background:#111315 !important; }
    .card { background:#1B1E22 !important; }
    .text { color:#E5E7EB !important; }
    .link { color:#93C5FD !important; }
  }
</style>
```

You won't get identical dark mode everywhere:
- **Apple Mail** honors this CSS.
- **Gmail iOS/Android** can recolor the email themselves and ignore it.
- **Outlook** varies by version. New Outlook and Outlook.com may need extra `[data-ogsc]` / `[data-ogsb]` rules, while classic Outlook applies its own recoloring.

So the light design also has to hold up when force-inverted.

## Button

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td bgcolor="#1D4ED8" style="border-radius:6px; mso-padding-alt:14px 24px;">
      <a href="https://example.com" style="display:inline-block; padding:14px 24px;
         font:bold 16px/20px Arial,sans-serif; color:#FFFFFF; text-decoration:none;">
        See what's new</a>
    </td>
  </tr>
</table>
```

Classic Outlook will show square corners, which I'd accept.

## What to tell your designer

"We're keeping the look but going to one 600px column. The headline moves below the photo, card buttons become links, the sidebar moves under the features, the footer gets shorter, and we need a dark-safe logo." Ask for a 375px mobile mockup in light and dark.

Before sending, test real inboxes or use Litmus or Email on Acid: classic and new Outlook, Gmail web, iOS and Android (including a non-Google account in the app), and Apple Mail, each with dark mode and images off where available.
