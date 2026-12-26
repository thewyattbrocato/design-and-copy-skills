This version uses a fixed-width "ghost table" to stop Outlook stretching the layout and a VML button to keep the padding and rounded corners. I haven't rendered it in any email client, so test it before shipping.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Verify your email</title>
  <!--[if mso]>
  <noscript>
    <xml>
      <o:OfficeDocumentSettings>
        <o:PixelsPerInch>96</o:PixelsPerInch>
      </o:OfficeDocumentSettings>
    </xml>
  </noscript>
  <![endif]-->
</head>
<body style="margin:0; padding:0; background-color:#f4f5f7; font-family:Helvetica, Arial, sans-serif;">
  <!-- Inbox preview text -->
  <div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; font-size:1px; line-height:1px; color:#f4f5f7; mso-hide:all;">
    Confirm your email for Meadowbrook Portal. This link expires in 24 hours.
    <span aria-hidden="true">&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</span>
  </div>

  <div role="article" aria-roledescription="email" aria-label="Verify your email" lang="en" dir="ltr">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%; background-color:#f4f5f7;">
      <tr>
        <td align="center" style="padding:24px 0;">
          <!--[if mso]>
          <table role="presentation" width="664" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td>
          <![endif]-->
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%; max-width:664px; margin:0 auto; background-color:#ffffff;">
            <tr>
              <td align="left" style="padding:32px; text-align:left; font-family:Helvetica, Arial, sans-serif;">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;">
                  <tr>
                    <td style="padding-bottom:12px;">
                      <h1 style="margin:0; font-family:Helvetica, Arial, sans-serif; font-size:22px; font-weight:bold; color:#111827;">
                        Confirm your email address
                      </h1>
                    </td>
                  </tr>
                  <tr>
                    <td style="padding-bottom:24px;">
                      <p style="margin:0; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:24px; mso-line-height-rule:exactly; color:#374151;">
                        Hi Priya, click below to confirm your email for Meadowbrook Portal. This link expires in 24 hours.
                      </p>
                    </td>
                  </tr>
                  <tr>
                    <td align="left">
                      <!--[if mso]>
                      <v:roundrect href="https://meadowbrook.example/verify/84a91" style="height:42px; v-text-anchor:middle; width:212px;" arcsize="14%" stroke="f" fillcolor="#1d4ed8">
                        <w:anchorlock xmlns:w="urn:schemas-microsoft-com:office:word"/>
                        <center style="color:#ffffff; font-family:Helvetica, Arial, sans-serif; font-size:15px; font-weight:bold;">Verify email address</center>
                      </v:roundrect>
                      <![endif]-->
                      <!--[if !mso]><!-->
                      <a href="https://meadowbrook.example/verify/84a91" style="display:inline-block; background-color:#1d4ed8; color:#ffffff; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:18px; font-weight:bold; text-decoration:none; padding:12px 24px; border-radius:6px;">Verify email address</a>
                      <!--<![endif]-->
                    </td>
                  </tr>
                </table>
              </td>
            </tr>
          </table>
          <!--[if mso]>
          </td></tr></table>
          <![endif]-->
        </td>
      </tr>
    </table>
  </div>
</body>
</html>
```

**Outlook fixes**
- **Width:** Outlook on Windows ignores `max-width` on a `div`, so the conditional table fixes it at 664px. That is your original rendered width (600px plus 32px padding on each side). If you meant 600px in total, change both `664` values.
- **Button:** Outlook gets a VML rounded rectangle, and other clients get your styled link. The VML size is fixed at 212×42px, so **if the button label or URL changes, update both copies** and resize if needed.

**Accessibility fixes**
- Layout tables have `role="presentation"`.
- Language is set on `<html>` and repeated on the wrapper, since some webmail clients drop the `<html>` tag.
- The headline is now a real `<h1>`.
- Preview text is added. It's the only new wording, condensed from your body copy.

Spacing may differ by a few pixels because I removed the browser's default table cell spacing. For testing, check classic Outlook for Windows at 100% and 150% display scaling, plus Gmail and Apple Mail.
