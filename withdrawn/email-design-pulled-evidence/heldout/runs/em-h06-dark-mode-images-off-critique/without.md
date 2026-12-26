Both groups lose content because the email's logo and main call to action exist only as images, with empty `alt` text.

## Corporate Outlook (images blocked)

| Problem | Effect | Fix |
|---|---|---|
| Banner holds the message and CTA, with `alt=""` | Readers get a large 600×260 placeholder and no headline or button | Put the headline and button in live HTML |
| Logo has `alt=""` | Nothing identifies the sender in the body | `alt="Harborline"` |
| "Read the full notes on our site" isn't a link | The only visible link may be "View in browser" | Link that text |

Alt text alone isn't enough: desktop Outlook can bury it behind its security notice and styles it unreliably.

## iOS Dark Mode

| Problem | Effect | Fix |
|---|---|---|
| Black logo on a transparent background | It vanishes when the client darkens the background | Supply a light version, and ideally add a thin light outline to the default logo |
| No `color-scheme` declaration or dark styles | Each mail app decides for itself how to recolor | Declare support and set the dark colors yourself |

The outline matters because some clients, notably Gmail's app, recolor the email but ignore your dark-mode CSS, so an image swap won't happen there.

**Contrast, in any mode:** `#999999` on white is about 2.8:1 and `#777777` about 4.48:1, both under the 4.5:1 accessibility minimum for text this size. The markup below uses darker grays.

## Revised markup

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="supported-color-schemes" content="light dark">
  <title>Harborline Monthly</title>
  <style>
    :root { color-scheme: light dark; supported-color-schemes: light dark; }
    @media (prefers-color-scheme: dark) {
      .bg   { background:#121212 !important; }
      .text { color:#e8e8e8 !important; }
      .muted, .muted a { color:#b0b0b0 !important; }
      .link { color:#8ab4f8 !important; }
      .logo-light { display:none !important; }
      .logo-dark  { display:block !important; max-height:none !important; }
    }
  </style>
</head>
<body class="bg text" style="margin:0; padding:0; background:#ffffff; color:#000000; font-family:Arial, sans-serif;">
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
              <img class="logo-light text" src="https://harborline.example/logo-black-transparent.png" width="160" height="36" alt="Harborline" style="display:block; border:0; font-size:20px; font-weight:bold; color:#000000;">
              <!--[if !mso]><!-->
              <img class="logo-dark text" src="https://harborline.example/logo-white-transparent.png" width="160" height="36" alt="Harborline" style="display:none; max-height:0; overflow:hidden; border:0; font-size:20px; font-weight:bold; color:#ffffff;">
              <!--<![endif]-->
            </td>
          </tr>
          <tr>
            <td class="text" style="font-size:26px; line-height:32px; font-weight:bold; color:#000000; padding-bottom:16px;">
              Harborline spring update
            </td>
          </tr>
          <tr>
            <td style="padding-bottom:20px;">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td bgcolor="#0b5cad" style="background:#0b5cad; padding:12px 24px;">
                    <a href="https://harborline.example/release" style="display:inline-block; color:#ffffff; font-size:16px; font-weight:bold; text-decoration:none;">See what's new</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
          <tr>
            <td class="muted" style="font-size:15px; line-height:22px; color:#555555; padding-bottom:16px;">
              <a class="link" href="https://harborline.example/release" style="color:#0b5cad;">Read the full notes</a> on our site for all April improvements.
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
```

## Before sending

- **Copy:** I haven't seen the banner, so replace my headline and button text with its actual wording. If you keep it as decoration, remove any baked-in text and CTA and leave `alt=""`.
- **Dates:** the banner filename says "spring" and the body says "April". Check that this is current for the issue you're sending.
- **New asset:** `logo-white-transparent.png` is a placeholder URL, so you'll need to create and host it.
- **Testing:** check real devices or a tool like Litmus or Email on Acid, including Apple Mail, Gmail and Outlook on iOS in dark mode, and desktop Outlook with images off. I haven't rendered this.
