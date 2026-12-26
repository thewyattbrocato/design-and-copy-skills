The shared problem is that **your message lives inside images**. In dark mode the black logo can vanish, and with images blocked the logo, headline and call to action all disappear.

What already works: presentation tables, inline styles, `lang`, and explicit image dimensions.

## iOS Dark Mode

| Problem | Fix |
|---|---|
| The black transparent logo disappears if the client darkens the background. | Re-export it with a thin light outline, and swap to a white version where media queries work. |
| No `color-scheme` or dark styles, so each mail app decides how to recolor. | Declare `light dark` and supply your own dark colors. |
| The banner can't adapt, so any light area in it stays a bright block. | Move the headline and button into live HTML. |
| Grey text is faint. On white, `#999999` is about 2.8:1 and `#777777` just under the 4.5:1 minimum. | Use `#57606a` for secondary text and `#1f2328` for body text. |

## Outlook with images blocked

| Problem | Fix |
|---|---|
| Both images have `alt=""`, which marks them as decorative. | Give the logo alt text. |
| The only prominent link is the banner, so readers see a large empty box. | Use an HTML button. |
| "Read the full notes on our site" has no link. | Link it. |

## Corrected markup

Replace the bracketed text with your real content.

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
      body, .bg { background:#121417 !important; }
      .text { color:#e6e8eb !important; }
      .muted, .muted a { color:#b0b7c0 !important; }
      .logo-light { display:none !important; }
      .logo-dark { display:block !important; max-height:none !important; }
    }
  </style>
</head>
<body style="margin:0; padding:0; background:#ffffff; color:#1f2328; font-family:Arial, sans-serif;">
  <div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">
    [One-sentence summary of this month's update]
    &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  </div>
  <table role="presentation" class="bg" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ffffff;">
    <tr>
      <td align="center" style="padding:20px;">
        <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px; text-align:left;">
          <tr>
            <td class="muted" style="font-size:12px; color:#57606a; text-align:right; padding-bottom:12px;">
              <a href="https://harborline.example/web" style="color:#57606a;">View in browser</a>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:16px;">
              <img class="logo-light" src="https://harborline.example/logo-black-outlined.png" width="160" height="36" alt="Harborline" style="display:block; border:0; font-size:20px; font-weight:bold; color:#1f2328;">
              <!--[if !mso]><!-->
              <img class="logo-dark" src="https://harborline.example/logo-white.png" width="160" height="36" alt="Harborline" style="display:none; max-height:0; overflow:hidden; border:0; font-size:20px; font-weight:bold; color:#e6e8eb;">
              <!--<![endif]-->
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:20px;">
              <h1 class="text" style="margin:0 0 12px; font-size:24px; line-height:30px; color:#1f2328;">[Banner headline: spring update]</h1>
              <p class="text" style="margin:0 0 20px; font-size:16px; line-height:24px; color:#1f2328;">[The key message from the banner]</p>
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td bgcolor="#1f5fbf" style="border-radius:6px; mso-padding-alt:14px 24px;">
                    <a href="https://harborline.example/release" style="display:inline-block; padding:14px 24px; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none;">[Button label from the banner]</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
          <tr>
            <td class="text" style="font-size:16px; line-height:24px; color:#1f2328; padding-bottom:24px;">
              <a href="https://harborline.example/release" class="text" style="color:#1f2328;">Read the full notes for all April improvements</a>.
            </td>
          </tr>
          <tr>
            <td class="muted" style="font-size:12px; line-height:18px; color:#57606a;">
              You're receiving this because [reason]. Harborline, [company address].
              <a href="[unsubscribe URL]" style="color:#57606a;">Unsubscribe</a>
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

- **Create the two logo files.** `logo-black-outlined.png` and `logo-white.png` are names I made up. The outline matters because some apps, including Gmail on iOS, recolor the email without applying your dark styles.
- **Test on real clients.** I haven't rendered this. Check Apple Mail, Gmail and Outlook on iOS in dark mode, and your corporate Outlook with images off.
- **Check the month and season.** The copy says "spring" and "April", so update them if this template goes out again now.
- **Match the plain-text version** to the new headline, links and footer.
