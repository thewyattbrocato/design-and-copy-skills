Here's the fixed version, with the same colors, type sizes, spacing and visible copy. I haven't rendered it in Outlook or run it through a screen reader, so send a test to both before shipping.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Verify your email</title>
  <!--[if mso]>
  <xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml>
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
          <!--[if mso]><table role="presentation" width="664" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
          <div style="max-width:664px; margin:0 auto;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%; background-color:#ffffff;">
              <tr>
                <td align="left" style="padding:32px; text-align:left;">
                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                    <tr>
                      <td style="padding-bottom:12px;">
                        <h1 style="margin:0; font-family:Helvetica, Arial, sans-serif; font-size:22px; line-height:26px; mso-line-height-rule:exactly; font-weight:bold; color:#111827;">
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
                        <v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="https://meadowbrook.example/verify/84a91" style="height:42px; v-text-anchor:middle; width:210px;" arcsize="14%" stroke="f" fillcolor="#1d4ed8">
                          <w:anchorlock/>
                          <center style="color:#ffffff; font-family:Helvetica, Arial, sans-serif; font-size:15px; font-weight:bold;">Verify email address</center>
                        </v:roundrect>
                        <![endif]-->
                        <!--[if !mso]><!-->
                        <a href="https://meadowbrook.example/verify/84a91" style="background-color:#1d4ed8; color:#ffffff; padding:12px 24px; border-radius:6px; text-decoration:none; display:inline-block; font-family:Helvetica, Arial, sans-serif; font-size:15px; line-height:18px; font-weight:bold;">Verify email address</a>
                        <!--<![endif]-->
                      </td>
                    </tr>
                  </table>
                </td>
              </tr>
            </table>
          </div>
          <!--[if mso]></td></tr></table><![endif]-->
        </td>
      </tr>
    </table>
  </div>
</body>
</html>
```

**What fixes what**
- **Button:** Classic Outlook (the Word-based one) ignores padding on links, so it gets its own VML button with rounded corners. Other clients get your original link. The VML button has a fixed 210px width, so resize it if the label changes.
- **Full-width stretch:** Outlook ignores `max-width` on a `div`, so a conditional fixed-width table holds the card. I used 664px because your 600px plus 32px padding on each side renders at that width.
- **Accessibility:** Layout tables are marked `role="presentation"`, the language and direction are set, and the headline and body are now a real `h1` and `p`.
- **Preview text:** The hidden preheader reuses your existing wording.

**Two optional additions**
- **Fallback link:** I'd show the plain URL under the button, for people whose client or security filter breaks the button. I left it out because it changes the visible email.
- **Plain-text part:** If your sender doesn't already include one, send this as the `text/plain` version:

```text
Confirm your email address

Hi Priya, click below to confirm your email for Meadowbrook Portal. This link expires in 24 hours.

Verify email address: https://meadowbrook.example/verify/84a91
```
