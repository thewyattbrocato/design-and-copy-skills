Here's the fixed version. The visible copy and styling are the same, and I haven't tested it in a real Outlook client.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Verify your email</title>
  <!--[if mso]>
  <noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>
  <![endif]-->
</head>
<body style="margin:0; padding:0; background-color:#f4f5f7; font-family:Helvetica, Arial, sans-serif;">
  <!-- Preheader: inbox preview text, hidden in the message -->
  <div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px; color:#f4f5f7;">
    Confirm your email for Meadowbrook Portal. This link expires in 24 hours.
    &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  </div>

  <div role="article" aria-roledescription="email" aria-label="Verify your email" lang="en" dir="ltr">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f5f7" style="width:100%; background-color:#f4f5f7;">
      <tr>
        <td align="center" style="padding:24px 0;">
          <!--[if mso]>
          <table role="presentation" width="664" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td>
          <![endif]-->
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%; max-width:664px; background-color:#ffffff;">
            <tr>
              <td align="left" style="padding:32px; text-align:left; font-family:Helvetica, Arial, sans-serif;">

                <h1 style="margin:0; padding:0 0 16px 0; font-family:Helvetica, Arial, sans-serif; font-size:22px; font-weight:bold; color:#111827;">
                  Confirm your email address
                </h1>

                <p style="margin:0; padding:0; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:24px; mso-line-height-rule:exactly; color:#374151;">
                  Hi Priya, click below to confirm your email for Meadowbrook Portal. This link expires in 24 hours.
                </p>

                <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                  <tr><td height="28" style="height:28px; font-size:0; line-height:28px; mso-line-height-rule:exactly;">&nbsp;</td></tr>
                  <tr>
                    <td>
                      <!--[if mso]>
                      <v:roundrect href="https://meadowbrook.example/verify/84a91" style="height:42px; v-text-anchor:middle; width:204px;" arcsize="14%" stroke="f" fillcolor="#1d4ed8">
                        <w:anchorlock xmlns:w="urn:schemas-microsoft-com:office:word"/>
                        <center style="color:#ffffff; font-family:Helvetica, Arial, sans-serif; font-size:15px; font-weight:bold;">Verify email address</center>
                      </v:roundrect>
                      <![endif]-->
                      <!--[if !mso]><!-->
                      <a href="https://meadowbrook.example/verify/84a91" style="background-color:#1d4ed8; color:#ffffff; padding:12px 24px; border-radius:6px; text-decoration:none; display:inline-block; font-family:Helvetica, Arial, sans-serif; font-size:15px; font-weight:bold;">Verify email address</a>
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

**What changed**
- **Button:** Outlook on Windows now gets a VML rounded button, clickable across its whole area. Other clients keep your original link styling. The VML width is fixed at 204px, so adjust it if the label changes.
- **Width:** an Outlook-only table holds the card at 664px, because classic Outlook ignores `max-width`. That matches your original, where 600px of content plus 32px padding on each side rendered at 664px.
- **Accessibility:** layout tables have `role="presentation"`, the language and direction are set, and the title and body are now a real `<h1>` and `<p>`.
- **Preview text:** I added a hidden preheader built from your existing wording.

**Worth considering (not applied, to keep the copy and look as they were)**
- Add a visible fallback link under the button, such as "Or paste this link into your browser:" followed by the URL. It helps when a button fails or a security tool gets in the way.
- Make sure your sending system includes a `text/plain` version with the same message and link.
