Both problems come from the same design choice: the important content lives in images, and nothing tells mail clients how to handle dark mode.

## iOS Dark Mode

| Problem | Why | Fix |
|---|---|---|
| Logo can vanish | It's black on transparent. If the client darkens your white background, the image stays black. | Bake a thin light outline into the PNG, and swap in a white logo where CSS allows. |
| Colors change unpredictably | You declare no dark mode support, so the client decides what to invert. | Add the `color-scheme` meta tags and explicit `prefers-color-scheme` styles. |
| Grey text is weak | On white, `#999999` is about 2.8:1 and `#777777` about 4.48:1, both below the 4.5:1 minimum (in light mode too). | Use darker greys in light mode and lighter ones in dark mode. |

## Outlook with images blocked

| Problem | Why | Fix |
|---|---|---|
| No branding or message | Every image has `alt=""`, which marks it as decorative. | Write meaningful alt text. |
| No visible call to action | The CTA is baked into the banner, which is also the only link to the release. | Use a live-text headline and an HTML button. |
| "Read the full notes on our site" leads nowhere | That sentence isn't linked. | Link it. |

## Corrected markup

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="color-scheme" content="light dark">
  <meta name="supported-color-schemes" content="light dark">
  <title>Harborline Monthly</title>
  <style>
    :root { color-scheme: light dark; supported-color-schemes: light dark; }
    @media (prefers-color-scheme: dark) {
      .bg    { background:#121212 !important; }
      .text  { color:#e6e6e6 !important; }
      .muted, .muted a { color:#b3b3b3 !important; }
      .link  { color:#8ab4f8 !important; }
      .logo-light { display:none !important; }
      .logo-dark  { display:block !important; }
    }
  </style>
</head>
<body class="bg" style="margin:0; padding:0; background:#ffffff; color:#000000; font-family:Arial, sans-serif;">
  <table role="presentation" class="bg" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ffffff;">
    <tr>
      <td align="center" style="padding:20px;">
        <table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0">
          <tr>
            <td class="muted" style="font-size:12px; color:#666666; text-align:right; padding-bottom:12px;">
              <a href="https://harborline.example/web" style="color:#666666;">View in browser</a>
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:16px;">
              <img class="logo-light" src="https://harborline.example/logo-black-outlined.png" width="160" height="36" alt="Harborline" style="display:block; border:0; font-size:20px; font-weight:bold;">
              <!--[if !mso]><!-->
              <img class="logo-dark" src="https://harborline.example/logo-white-transparent.png" width="160" height="36" alt="Harborline" style="display:none; border:0; font-size:20px; font-weight:bold;">
              <!--<![endif]-->
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:20px;">
              <img src="https://harborline.example/banner-spring-update-art.png" width="600" height="260" alt="" style="display:block; border:0;">
            </td>
          </tr>
          <tr>
            <td class="text" style="font-size:24px; line-height:30px; font-weight:bold; color:#000000; padding-bottom:12px;">
              Our spring update is here
            </td>
          </tr>
          <tr>
            <td class="text" style="font-size:15px; line-height:22px; color:#444444; padding-bottom:20px;">
              <a class="link" href="https://harborline.example/release" style="color:#0b57d0;">Read the full notes on our site</a> for all April improvements.
            </td>
          </tr>
          <tr>
            <td>
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td bgcolor="#0b57d0" style="background:#0b57d0;">
                    <a href="https://harborline.example/release" style="display:inline-block; border:12px solid #0b57d0; border-left-width:24px; border-right-width:24px; color:#ffffff; font-size:16px; font-weight:bold; text-decoration:none;">See what's new</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
```

## Before you send
- **Create three assets:** the outlined black logo, the white logo, and banner art with no text or button in it. The filenames above are placeholders.
- **Check the copy:** I made up the headline and button label, so use the wording from your real banner. Also confirm "April" is right for a spring edition going out now.
- **Test on real clients:** I haven't rendered this. Dark mode varies between Apple Mail, Gmail and Outlook on iOS, and some ignore your CSS, which is why the logo outline matters. In desktop Outlook, check with images both blocked and downloaded.

The banner now has empty alt text on purpose, since the headline and button carry the message. With images blocked, Outlook will still show an empty box where it sits. If that bothers your corporate readers, shorten the banner or move it below the button.
