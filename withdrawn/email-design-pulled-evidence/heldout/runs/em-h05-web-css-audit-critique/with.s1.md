The contractor built this like a web page. Email clients, especially classic Outlook for Windows (which renders with Word's engine), drop much of that CSS. This is from reading the code; I haven't run it through real clients.

The live-text headline, real link and real headings are worth keeping. The size is also well under Gmail's clipping limit.

## Problems, by severity

| # | Severity | Problem | What you see | Fix |
|---|---|---|---|---|
| 1 | **Critical** | White hero text relies on a CSS `background-image` on a `div` | Classic Outlook drops the image, leaving a **white headline on white**. The same happens wherever the image or styles don't load. | Put a solid `bgcolor` behind the text |
| 2 | **Critical** | Styles live in an external file and `<head>` | Gmail ignores the external CSS. Some Gmail setups, such as non-Google accounts in the Gmail app, also drop `<style>`, so all your styling disappears. | Inline everything essential |
| 3 | **Critical** | `flex`, `gap`, `grid` and `max-width` for layout | Columns stack or stretch and spacing vanishes. Where flex does work, the columns never stack on phones. | Tables, with an Outlook-only fixed width |
| 4 | **High** | Images have no `width` | Outlook shows them at their native size, which can blow out the layout. | Set a `width` attribute and responsive CSS |
| 5 | **High** | CTA is a padded `<a>` | Outlook drops the padding and rounding, so the button shrinks to a highlight around the text. | Put the color and padding on a `<td>` |
| 6 | **High** | Images have no `alt` | With images blocked, or for screen reader users, the images carry no information. | Add `alt`, or `alt=""` if decorative |
| 7 | **High** | No unsubscribe link | A product announcement is usually commercial email, so this is a legal risk (e.g. CAN-SPAM). | Add your email platform's unsubscribe tag |
| 8 | Medium | `'Inter'` has no fallback | Outlook may show Times New Roman. | `Arial, Helvetica, sans-serif` |
| 9 | Low | No `lang`, charset, viewport, title, preheader or `role="presentation"` | Weaker accessibility, mobile scaling and inbox preview | Included below |

## Fixed version

I made two design changes: the width goes from 840px to 600px, and the hero photo sits below the button instead of behind the text. If it has to stay a background, that needs Outlook-specific VML, which I can add.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="supported-color-schemes" content="light dark">
  <title>Introducing Automated Schedules</title>
</head>
<body style="margin:0; padding:0; background-color:#f4f5f7;">
  <div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">
    Match crew availability automatically and notify staff of changes.
    &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  </div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f5f7">
    <tr><td align="center" style="padding:24px 12px;">
      <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="max-width:600px; font-family:Arial,Helvetica,sans-serif; color:#1f2328;">

        <tr><td align="center" bgcolor="#14213d" style="padding:40px 24px;">
          <h1 style="margin:0 0 24px; font-size:28px; line-height:1.25; color:#ffffff;">Introducing Automated Schedules</h1>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0">
            <tr><td bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
              <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none;">Try it now</a>
            </td></tr>
          </table>
        </td></tr>

        <tr><td>
          <img src="https://cdn.northstar.example/hero.jpg" width="600" alt="" style="display:block; width:100%; height:auto; border:0;">
        </td></tr>

        <tr><td align="center" style="padding:24px; font-size:0;">
          <!--[if mso]><table role="presentation" width="552" cellpadding="0" cellspacing="0" border="0"><tr><td width="276" valign="top"><![endif]-->
          <div style="display:inline-block; width:100%; max-width:276px; vertical-align:top;">
            <div style="padding:0 12px 24px; font-size:16px; line-height:1.5; text-align:left;">
              <img src="https://cdn.northstar.example/feat1.png" width="252" alt="" style="display:block; width:100%; max-width:252px; height:auto; border:0;">
              <h2 style="margin:16px 0 8px; font-size:18px;">Auto-assign shifts</h2>
              <p style="margin:0;">Match crew availability automatically.</p>
            </div>
          </div>
          <!--[if mso]></td><td width="276" valign="top"><![endif]-->
          <div style="display:inline-block; width:100%; max-width:276px; vertical-align:top;">
            <div style="padding:0 12px 24px; font-size:16px; line-height:1.5; text-align:left;">
              <img src="https://cdn.northstar.example/feat2.png" width="252" alt="" style="display:block; width:100%; max-width:252px; height:auto; border:0;">
              <h2 style="margin:16px 0 8px; font-size:18px;">Live alerts</h2>
              <p style="margin:0;">Notify staff when changes go live.</p>
            </div>
          </div>
          <!--[if mso]></td></tr></table><![endif]-->
        </td></tr>

        <tr><td align="center" style="padding:24px; font-size:13px; line-height:1.5; color:#59636e;">
          Northstar Ops, 512 Market St, Austin, TX<br>
          <a href="[unsubscribe URL]" style="color:#59636e;">Unsubscribe</a>
        </td></tr>
      </table>
      <!--[if mso]></td></tr></table><![endif]-->
    </td></tr>
  </table>
</body>
</html>
```

## Before you send
- **Check `email.css`.** I haven't seen it, so move any rules you still need inline.
- **Fill in the unsubscribe URL.** Also send a plain-text version alongside the HTML.
- **Check the images.** I treated them as decorative; if any show text or product UI, give them descriptive `alt` text.
- **Retest** in classic Outlook, new Outlook, Gmail on the web and the Gmail app, in both light and dark mode. If you note which clients failed before, you can confirm each one is fixed.
