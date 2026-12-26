Rebuild it as a **single-column, 600px email** with live text on solid backgrounds. The mockup's floating hero, three-column grid and sidebar are the parts most likely to break, especially in classic Outlook for Windows and on phones.

## Layout spec

**Canvas:** `width:100%; max-width:600px`, centered, with an MSO 600px wrapper table. Use 32px side padding on desktop and 24px on phones. If you keep 24px everywhere, you need no media query for layout.

**Section order**

| # | Section | Spec |
|---|---|---|
| 0 | Preheader | Hidden text, padded with `&zwnj;&nbsp;` |
| 1 | Logo row | Logo about 32px tall, left-aligned, links to the site |
| 2 | Intro | `<h1>` 28/34px, 1–2 sentences at 16/24px, **"See what's new"** button |
| 3 | Hero image | Below the button, 600×240 display (export 1200×480) |
| 4 | Features | Three stacked rows: 40px icon left, `<h2>` 18px, about 2 lines of text, text link |
| 5 | Webinars | The next 3 as date, title and register link, then "See all webinars" |
| 6 | Footer | 4–6 links in one centered, wrapping block, then why they're receiving this, `[company address]`, unsubscribe |

**What changes from the mockup**

- **Hero:** text and button come off the photo. Background images with overlaid text need VML for Outlook and are hard to keep readable as the screen and colors change.
- **Feature buttons:** they become descriptive links ("Explore route planning"), leaving one clear primary button.
- **Sidebar:** it moves below the features.
- **Footer:** 18 links in four columns becomes 4–6. Point the rest to the website.

## Hero and images off

- All headlines, dates and button labels are HTML text. Ask the designer for a photo with **no text baked in**.
- Set `width="600"` on the image, with `style="display:block;width:100%;height:auto;border:0;"`.
- Use `alt=""` if the photo is decorative. If it shows a product feature, describe it and style the alt text.
- Icons get `alt=""` and are PNG, not SVG (80×80 for a 40px display).
- The logo gets `alt="Fieldnote"`, styled with font, size 20px, bold and a mid-to-dark color.

The button is a table cell, so it survives blocked images and Outlook:

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td bgcolor="#1d5fa8" style="border-radius:6px;">
      <a href="[release URL]" style="display:inline-block;padding:12px 24px;border:1px solid #1d5fa8;border-radius:6px;font:600 16px/20px Arial,sans-serif;color:#ffffff;text-decoration:none;">See what's new</a>
    </td>
  </tr>
</table>
```

## Logo and dark mode

**The black transparent logo will nearly disappear on a dark background.** Ask the designer for one PNG with a thin white outline, or the logo on a small off-white rounded badge baked into the image. Either works without CSS, which matters because Gmail's mobile apps generally ignore your dark-mode styles.

| Role | Light | Dark override |
|---|---|---|
| Outer background | `#f4f5f7` | `#121417` |
| Card | `#ffffff` | `#1c1f24` |
| Body text | `#1f2328` | `#e6e8eb` |
| Muted text | `#57606a` | `#a8b0ba` |
| Links | `#1d5fa8` | `#8ab4f8` |
| Button | `#1d5fa8`, white text | unchanged |

The blue is a placeholder; swap in your brand color and recheck contrast (4.5:1 minimum).

- Add `<meta name="color-scheme" content="light dark">` and `supported-color-schemes`.
- Put the overrides in `@media (prefers-color-scheme: dark)` with `!important`. Apple Mail will honor them.
- Gmail apps and Outlook may apply their own color inversion, so you can't guarantee exact dark colors there.

## Build rules

- Use nested tables with `role="presentation"`, inline styles and padding on `<td>`. No flexbox or grid.
- Set `lang="en"`, use real headings and keep footer text at least 13px.
- Keep the HTML under about 80KB, since Gmail clips at about 102KB.
- Send a plain-text version with the same order and URLs.

## Before sending

Send real tests to Gmail web, Gmail on iOS and Android, Apple Mail and classic Outlook for Windows. Check each in dark mode, and with images blocked where the client allows it.

**Note for your designer:** "For email we need one 600px column, a hero photo without text, a dark-safe logo, three upcoming webinars and a much shorter footer. Could you mock that up at 600px and 375px?"
