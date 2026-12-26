Both problems come from content that only works if the client shows your images on a white background.

## iOS Dark Mode

| Problem | Why | Fix |
|---|---|---|
| Logo can disappear | It's black on transparent, so it vanishes if the client darkens the background | Export it with a light outline or on a solid light plate |
| Colors change unpredictably | You declare no dark-mode support or dark colors, so the client decides | Declare `color-scheme` and supply your own dark styles |
| Gray text is faint | `#999999` on white is about 2.8:1, and `#777777` about 4.5:1, borderline even in light mode | Use darker grays in light mode and lighter ones in dark mode |

The outlined logo is the most dependable fix. "iOS users" may be reading in the Gmail or Outlook apps, which can recolor mail without honoring your `prefers-color-scheme` CSS.

## Outlook with images blocked

- **Both images have `alt=""`.** That marks them as decorative, so there's no meaningful fallback.
- **The headline and call to action appear to be baked into the banner** (going by `banner-spring-update-cta.png`). With it blocked, readers get a large empty or placeholder box and no visible button.
- **"Read the full notes on our site" isn't a link.** The only visible link is likely "View in browser".

Alt text alone isn't enough, because desktop Outlook may bury or replace it with its own security notice. Put the message and button in live HTML.

## The fixes

Add to `<head>`:

```html
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<style>
  :root { color-scheme: light dark; supported-color-schemes: light dark; }
  @media (prefers-color-scheme: dark) {
    body, .bg { background:#121212 !important; }
    .text, .logo { color:#e6e6e6 !important; }
    .muted, .muted a { color:#b3b3b3 !important; }
  }
</style>
```

Add `class="bg"` to the outer table, and replace the rows of the inner table with:

```html
<tr>
  <td class="muted" style="font-size:12px; color:#666666; text-align:right; padding-bottom:12px;">
    <a href="https://harborline.example/web" style="color:#666666;">View in browser</a>
  </td>
</tr>
<tr>
  <td style="padding-bottom:16px;">
    <!-- new file: logo with a light outline -->
    <img class="logo" src="https://harborline.example/logo-outlined.png" width="160" height="36" alt="Harborline"
         style="display:block; border:0; font-size:20px; font-weight:bold; color:#000000;">
  </td>
</tr>
<tr>
  <td class="text" style="font-size:24px; line-height:30px; font-weight:bold; color:#111111; padding-bottom:12px;">
    Spring update: [your headline]
  </td>
</tr>
<tr>
  <td class="text" style="font-size:15px; line-height:22px; color:#444444; padding-bottom:16px;">
    [One or two sentences on the main April improvements.]
  </td>
</tr>
<tr>
  <td style="padding-bottom:20px;">
    <table role="presentation" cellpadding="0" cellspacing="0" border="0">
      <tr>
        <td bgcolor="#0b5cad" style="background:#0b5cad; padding:12px 24px;">
          <a href="https://harborline.example/release"
             style="color:#ffffff; font-size:16px; font-weight:bold; text-decoration:none;">Read the April release notes</a>
        </td>
      </tr>
    </table>
  </td>
</tr>
```

If you keep a banner, make it artwork only, with no words or button in it, and place it below the button. `alt=""` is then correct.

Before sending, test on a real iPhone (Apple Mail, plus Gmail and Outlook if your readers use them) and in desktop Outlook with images blocked. I haven't rendered this, and I haven't seen your image files.

Separately, the fixed `width="600"` layout may shrink to tiny text on phones. It's worth making fluid while you're in the template.
