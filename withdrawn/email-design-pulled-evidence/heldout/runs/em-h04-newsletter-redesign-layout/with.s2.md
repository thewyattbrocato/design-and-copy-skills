**Rebuild it as a single 600px column.** Don't scale the 960px mockup down. The design can keep its look, but the side-by-side and overlaid elements should become a stack.

## Changes to agree with your designer

| Mockup | Email |
|---|---|
| 960px canvas | 600px max, fluid below that |
| Text and button over a 400px photo | Live headline and button, with the photo below |
| 3-column feature cards | 3 stacked rows, icon left and text right |
| Right sidebar | "Upcoming webinars" section after the features |
| Button on every card | One primary button, plus a text link per feature |
| 4-column footer, 18 links | Centered footer with about 5 links |

## Shell

- Outer background `#f4f5f7`, content card `#ffffff`.
- `width:100%; max-width:600px`, plus a fixed 600px wrapper table for classic Outlook.
- 24px side padding, giving 552px of content.
- Tables with `role="presentation"` and inline styles. No flex, grid or background images.
- The layout must work without media queries, because some Gmail app setups ignore them.
- System sans stack (`Arial, Helvetica, sans-serif` is fine). Headline 28/34, section titles 20/26, body 16/24, footer 13/20.

## Section order

1. **Hidden preheader:** one sentence, padded so later text doesn't leak into the inbox preview.
2. **Logo:** left-aligned, about 140×32, linked, `alt="Fieldnote"`.
3. **Intro:** live `<h1>`, one or two sentences, then **See what's new**. All of this comes before the photo so it shows without scrolling.
4. **Hero photo:** 600×250, full card width.
5. **Features:** 3 rows, each with a 48px icon, 16px gap and 488px text column. Title, 2–3 lines of description, then a descriptive link such as "Explore route planning". Use 32px between rows.
6. **Webinars:** 5 rows of date and time (with time zone), then the linked title. Separate rows with 1px rules. If length is a concern, show 3 and add "See all webinars".
7. **Footer:** why they're getting this, then Help, Preferences, Unsubscribe, Privacy and Web version, then `[company address]`.

## Hero

Stacking is the reliable choice. Overlaid text needs a background image with VML for classic Outlook, and white text can disappear if the image doesn't load.

- Export at 1200×500, ideally under 200KB.
- Set `width="600"` and `style="display:block;width:100%;max-width:600px;height:auto"`.
- Keep all words out of the image.
- Use `alt=""` if the photo is decorative, or describe it if it shows a product change.

## Logo and dark mode

The black transparent PNG can **vanish on a dark background**. Ask the designer for one version with a thin light outline around the letterforms, or on a deliberate light pill with padding. An image swap can be added for Apple Mail, but the default logo still has to work alone because Gmail won't reliably swap it.

Declare `color-scheme` and `supported-color-schemes` as `light dark`, then add overrides:

| Role | Light | Dark |
|---|---|---|
| Canvas | `#f4f5f7` | `#121417` |
| Card | `#ffffff` | `#1c1f24` |
| Text | `#1f2328` | `#e6e8eb` |
| Muted text | `#59636e` | `#a8b0b9` |
| Links | `#1f5fd1` | `#8ab4f8` |
| Button (white text) | `#1f5fd1` | `#1f5fd1` |

The blue is a placeholder for your brand color. Treat the dark column as a preference rather than a guarantee: Gmail's mobile apps and Outlook may apply their own color changes. Icons need to read on both white and near-black.

## Images off

- The headline, button, features and webinar dates are all live text.
- Every `<img>` has explicit dimensions.
- Icons get `alt=""`, since the title beside them says the same thing.
- Style the logo's alt text (`font-size`, `color`, `font-weight`).

## Button

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td bgcolor="#1f5fd1" style="border-radius:6px;">
      <a href="[release notes URL]" style="display:inline-block;padding:12px 24px;border:1px solid #1f5fd1;border-radius:6px;font:bold 16px/20px Arial,sans-serif;color:#ffffff;text-decoration:none;">See what's new</a>
    </td>
  </tr>
</table>
```

Classic Outlook will show square corners and may tighten the padding. Put matching padding on the `<td>` for Outlook through an MSO conditional style, and check it in a test send.

## Before sending

- Keep the HTML under about 80KB; Gmail clips at about 102KB.
- Include a plain-text version with the same content and links.
- Test real sends in Gmail web, iOS and Android, Apple Mail, and both classic and new Outlook for Windows, with dark mode and images off.

I can turn this into the full HTML template next, using placeholder copy if you don't have the final text.
