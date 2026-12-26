Here is the fixed version. The copy and link are unchanged.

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
  <style>
    table, td, h1, p, a { font-family: Arial, sans-serif !important; }
  </style>
  <![endif]-->
</head>
<body style="margin:0; padding:0; background-color:#f4f5f7; font-family:Helvetica, Arial, sans-serif;">

  <!-- Inbox preview text (hidden in the opened email) -->
  <div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px; color:#f4f5f7;">
    Click below to confirm your email for Meadowbrook Portal. This link expires in 24 hours.
    &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;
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
              <td align="left" style="padding:32px; text-align:left;">

                <h1 style="margin:0 0 12px 0; font-family:Helvetica, Arial, sans-serif; font-size:22px; line-height:26px; mso-line-height-rule:exactly; font-weight:bold; color:#111827;">
                  Confirm your email address
                </h1>

                <p style="margin:0 0 24px 0; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:24px; mso-line-height-rule:exactly; color:#374151;">
                  Hi Priya, click below to confirm your email for Meadowbrook Portal. This link expires in 24 hours.
                </p>

                <!--[if mso]>
                <v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="https://meadowbrook.example/verify/84a91" style="height:42px; v-text-anchor:middle; width:210px;" arcsize="15%" stroke="f" fillcolor="#1d4ed8">
                  <w:anchorlock/>
                  <center style="color:#ffffff; font-family:Arial, sans-serif; font-size:15px; font-weight:bold;">Verify email address</center>
                </v:roundrect>
                <![endif]-->
                <!--[if !mso]><!-->
                <a href="https://meadowbrook.example/verify/84a91" style="display:inline-block; background-color:#1d4ed8; color:#ffffff; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:18px; font-weight:bold; text-decoration:none; padding:12px 24px; border-radius:6px;">Verify email address</a>
                <!--<![endif]-->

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
- **Button:** classic Outlook gets a VML rounded rectangle, so it keeps the padding and corners and is clickable across its whole area. Other clients get your original styled link. The VML size is fixed at 210×42, so resize it if the label changes.
- **Width:** a conditional table holds the card at a fixed width, because classic Outlook ignores `max-width`. It's 664px because your original `div` rendered at 600px plus 32px padding on each side. If you meant 600px in total, change both `664` values.
- **Font and scaling:** Arial is forced to avoid a Times New Roman fallback, and the DPI setting keeps sizing consistent on high-DPI screens.

**Accessibility fixes**
- All layout tables have `role="presentation"`.
- The language is declared, and the message is wrapped in a labelled article.
- The heading is now a real `<h1>` and the body text a `<p>`.
- The inbox preview text reuses your body copy without the greeting.

Spacing may differ by a few pixels because I removed the browser's default table spacing. I haven't rendered this in any client, so send a test to classic Outlook for Windows, Gmail and Apple Mail (or use Litmus or Email on Acid) and rerun the screen-reader audit before shipping.
