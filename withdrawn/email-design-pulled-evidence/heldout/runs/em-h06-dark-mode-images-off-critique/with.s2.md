The biggest problem is that your message and call to action exist **only inside the banner image**, which has `alt=""`.

## Corporate Outlook (images blocked)

| What readers get | Cause | Fix |
|---|---|---|
| No headline and no call to action | Both are baked into the banner, which has no alt text | Put the headline and button in live HTML |
| "Read the full notes on our site" with nothing to click there | The only release link wraps the image | Add a real button and descriptive link text |
| No sender branding | The logo has `alt=""` | Use `alt="Harborline"` and style the alt text |

The empty `alt` on a linked image also leaves screen reader users with an unnamed link.

## iOS Dark Mode

| What readers get | Cause | Fix |
|---|---|---|
| Logo can disappear | Black ink on transparency, over a darkened background | Export the logo on its own light pill, or with a light outline |
| Unpredictable colors | No `color-scheme` declaration or dark styles | Declare `light dark` and add overrides |
| Faint text | `#999999` (about 2.8:1 on white) and `#777777` (just under 4.5:1) are already weak in light mode | Use darker grays, with light equivalents for dark mode |

How colors get inverted differs between Apple Mail, Gmail and Outlook on iOS. Gmail in particular may ignore your dark styles, so the logo file itself needs to be safe on dark.

## Revised markup

Replace the bracketed text with the wording from your banner. You'll also need to export two new images: `logo-on-pill.png` and a text-free `banner-spring-art.png`.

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
      .bg    { background:#121417 !important; }
      .text  { color:#e6e8eb !important; }
      .muted { color:#b3b9c1 !important; }
    }
  </style>
</head>
<body class="bg" style="margin:0; padding:0; background:#ffffff; color:#1f2328; font-family:Arial, sans-serif;">
  <div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">
    [One-line summary of this month's update]
    &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  </div>
  <table role="presentation" class="bg" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ffffff;">
    <tr>
      <td align="center" style="padding:20px;">
        <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">
          <tr>
            <td class="muted" style="font-size:12px; color:#595959; text-align:right; padding-bottom:12px;">
              <a class="muted" href="https://harborline.example/web" style="color:#595959;">View in browser</a>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:16px;">
              <img class="text" src="https://harborline.example/logo-on-pill.png" width="160" height="36" alt="Harborline" style="display:block; border:0; font-size:20px; font-weight:bold; color:#1f2328;">
            </td>
          </tr>
          <tr>
            <td>
              <h1 class="text" style="margin:0 0 12px; font-size:24px; line-height:30px; color:#1f2328;">[Headline from the banner]</h1>
              <p class="text" style="margin:0 0 20px; font-size:16px; line-height:24px; color:#1f2328;">[Short summary of the April improvements.]</p>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:24px;">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td bgcolor="#1a4fa0" style="border-radius:6px;">
                    <a href="https://harborline.example/release" style="display:inline-block; padding:12px 24px; border:1px solid #1a4fa0; border-radius:6px; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none;">Read the April release notes</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:20px;">
              <img src="https://harborline.example/banner-spring-art.png" width="600" height="260" alt="" style="display:block; border:0; width:100%; max-width:600px; height:auto;">
            </td>
          </tr>
          <tr>
            <td class="muted" style="font-size:12px; line-height:18px; color:#595959;">
              [Why you're receiving this] · [Company address] ·
              <a class="muted" href="[unsubscribe URL]" style="color:#595959;">Unsubscribe</a>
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

I also made the layout shrink to fit phones, added a preview line so "View in browser" doesn't lead your inbox snippet, and added a footer.

I haven't render-tested this. Before sending, check it in Outlook with images blocked and in each iOS mail app your readers use, in dark mode. Also update the plain-text version with the same headline and link.
