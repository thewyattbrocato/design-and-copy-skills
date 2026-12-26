The core problem is that **your headline and main call to action exist only inside images**, and those images have `alt=""`. The live structure is fine: simple tables with `role="presentation"`, inline styles, `lang="en"` and set image dimensions.

## Corporate Outlook (images blocked)

| What readers get | Cause | Fix |
|---|---|---|
| No headline or CTA, just a large blank or placeholder box | The banner carries them, with `alt=""` | Make the headline and button live HTML |
| No sender branding | Logo has `alt=""` | `alt="Harborline"` |
| "Read the full notes on our site" with nothing to click | That sentence isn't linked | Add a real link |

Adding alt text to the banner isn't enough on its own, because Classic Outlook can bury or truncate it behind its "download pictures" notice.

## iOS Dark Mode

| What readers get | Cause | Fix |
|---|---|---|
| Logo can disappear | Black ink on transparency, over a background the app may darken | Re-export with a light outline or a built-in light plate |
| Unpredictable recoloring | No `color-scheme` declaration or dark styles | Add both |
| Faint text | `#999999` is about 2.8:1 on white and `#777777` just under 4.5:1 | Use darker grays, with light overrides for dark mode |

Apple Mail, Gmail and Outlook on iOS treat dark mode differently. Gmail and Outlook may ignore your dark styles, so the logo file itself needs to work on both light and dark.

## Corrected markup

```html
<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="supported-color-schemes" content="light dark">
  <title>Harborline Monthly</title>
  <style>
    :root { color-scheme: light dark; supported-color-schemes: light dark; }
    @media (prefers-color-scheme: dark) {
      .bg { background:#121212 !important; }
      .text { color:#e6e6e6 !important; }
      .muted, .muted a { color:#b3b3b3 !important; }
    }
  </style>
</head>
<body class="bg" style="margin:0; padding:0; background:#ffffff;">
  <div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">
    [One-line summary of this month's update]
    &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  </div>
  <table role="presentation" class="bg" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ffffff;">
    <tr>
      <td align="center" style="padding:20px;">
        <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px; font-family:Arial, sans-serif; text-align:left;">
          <tr>
            <td class="muted" style="font-family:Arial, sans-serif; font-size:12px; color:#57606a; text-align:right; padding-bottom:12px;">
              <a href="https://harborline.example/web" style="color:#57606a;">View in browser</a>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:16px;">
              <img src="https://harborline.example/logo-halo.png" width="160" height="36" alt="Harborline" class="text" style="display:block; border:0; font-family:Arial, sans-serif; font-size:20px; color:#1f2328;">
            </td>
          </tr>
          <tr>
            <td style="font-family:Arial, sans-serif;">
              <h1 class="text" style="margin:0 0 12px; font-size:24px; line-height:30px; color:#1f2328;">[Spring update headline]</h1>
              <p class="text" style="margin:0 0 20px; font-size:16px; line-height:24px; color:#1f2328;">[One or two sentences on the April improvements.]</p>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:24px;">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td bgcolor="#0b5cad" style="border-radius:4px;">
                    <a href="https://harborline.example/release" style="display:inline-block; padding:12px 24px; border:1px solid #0b5cad; font-family:Arial, sans-serif; font-size:16px; line-height:20px; color:#ffffff; text-decoration:none;">Read the full release notes</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
          <tr>
            <td>
              <img src="https://harborline.example/banner-spring-update.png" width="600" alt="" style="display:block; border:0; width:100%; max-width:600px; height:auto;">
            </td>
          </tr>
          <tr>
            <td class="muted" style="font-family:Arial, sans-serif; font-size:13px; line-height:20px; color:#57606a; padding-top:24px;">
              [Why you're receiving this] · [Company address] · <a href="[unsubscribe URL]" style="color:#57606a;">Unsubscribe</a>
            </td>
          </tr>
        </table>
        <!--[if mso]></td></tr></table><![endif]-->
      </td>
    </tr>
  </table>
</body>
</html>
```

## Before sending
- **Create two image files:** `logo-halo.png`, and `banner-spring-update.png` with no text or button baked in. Both names are placeholders.
- **Fill in the bracketed text,** and send a matching plain-text version.
- **Test on real clients:** check Outlook with images blocked, plus Apple Mail, Gmail and Outlook on iOS in dark mode. I haven't rendered this.

The rewrite also adds mobile resizing, a hidden preview line (so the inbox snippet doesn't start with "View in browser") and fonts set on the cells for Outlook.
