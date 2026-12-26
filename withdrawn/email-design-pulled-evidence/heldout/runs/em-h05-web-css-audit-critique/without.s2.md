I audited this from the code alone, without rendering it in any client. The main problem is that it's built like a web page. Classic Outlook for Windows renders with Word's engine, and Gmail strips or ignores parts of your CSS.

## Critical: breaks layout or hides content

| # | Problem | What happens | Fix |
|---|---|---|---|
| 1 | External `email.css` | Gmail and many other clients discard it, so anything it styles is lost | Delete the link and inline the rules you need. I haven't seen this file, so check what's in it |
| 2 | White hero text relies on a CSS background image on a `div` | Classic Outlook drops the image, leaving a **white headline on white**. The same can happen when images are blocked | Add a solid `bgcolor` fallback, plus VML for Outlook |
| 3 | `display:flex`, `gap`, `display:grid` | Classic Outlook ignores all three, and Gmail support is partial. Columns stack with no spacing and hero centering is lost | Tables for layout |
| 4 | `max-width` and `margin:auto` on a `div` | Classic Outlook ignores them, so content runs full width | Fixed-width table, 600px by convention (840px is too wide for many preview panes) |
| 5 | Images have no `width` | Outlook shows them at native pixel size, which can blow out the layout | Set the `width` attribute and fluid CSS |

## High: visibly wrong

6. **CTA padding and radius:** classic Outlook ignores the padding on `<a>` and the rounded corners, so the button shrinks to highlighted text. Put the color and padding on a table cell.
7. **`font-family:'Inter'` with no fallback:** clients that don't load web fonts will likely show Times New Roman. Use `Inter, Arial, sans-serif` and force Arial for Outlook.
8. **Styles only in `<style>`:** some Gmail setups (such as non-Google accounts in the Gmail app) drop the block entirely. Gmail has also been known to drop a whole block containing a background `url()`, as yours does. Inline everything essential.

## Medium: accessibility, mobile, compliance

9. No `alt` text, so blocked images leave nothing meaningful.
10. No viewport meta, charset or `lang`.
11. The footer table lacks `role="presentation"`.
12. There's no unsubscribe link. If this is marketing mail, laws such as CAN-SPAM require an opt-out, unless your sending platform appends one.

## Corrected version

```html
<!DOCTYPE html>
<html lang="en" xmlns:v="urn:schemas-microsoft-com:vml">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Introducing Automated Schedules</title>
  <!--[if !mso]><!-->
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap" rel="stylesheet">
  <!--<![endif]-->
  <!--[if mso]><style>body,table,td,h1,h3,p,a { font-family: Arial, sans-serif !important; }</style><![endif]-->
</head>
<body style="margin:0; padding:0; font-family:Inter,Arial,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td align="center">

  <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">

    <!-- Hero -->
    <tr>
      <td align="center" valign="middle" height="320" bgcolor="#1e293b"
          background="https://cdn.northstar.example/hero.jpg"
          style="height:320px; background-color:#1e293b; background-image:url('https://cdn.northstar.example/hero.jpg'); background-size:cover; background-position:center;">
        <!--[if mso]>
        <v:rect fill="true" stroke="false" style="width:600px;height:320px;">
        <v:fill type="frame" src="https://cdn.northstar.example/hero.jpg" color="#1e293b" />
        <v:textbox inset="0,0,0,0">
        <![endif]-->
        <div style="text-align:center;">
          <h1 style="margin:0 0 24px; padding:0 24px; color:#ffffff; font-size:32px; line-height:40px;">Introducing Automated Schedules</h1>
          <table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0">
            <tr><td bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
              <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; color:#ffffff; font-size:16px; font-weight:bold; text-decoration:none;">Try it now</a>
            </td></tr>
          </table>
        </div>
        <!--[if mso]></v:textbox></v:rect><![endif]-->
      </td>
    </tr>

    <!-- Features: side by side on desktop, stacked on narrow screens -->
    <tr>
      <td align="center" style="font-size:0; padding:24px 0;">
        <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td width="300" valign="top"><![endif]-->
        <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
          <div style="padding:12px; text-align:left; font-size:16px; line-height:24px;">
            <img src="https://cdn.northstar.example/feat1.png" width="276" alt="Auto-assign shifts feature" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
            <h3 style="margin:16px 0 8px; font-size:18px;">Auto-assign shifts</h3>
            <p style="margin:0;">Match crew availability automatically.</p>
          </div>
        </div>
        <!--[if mso]></td><td width="300" valign="top"><![endif]-->
        <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
          <div style="padding:12px; text-align:left; font-size:16px; line-height:24px;">
            <img src="https://cdn.northstar.example/feat2.png" width="276" alt="Live alerts feature" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
            <h3 style="margin:16px 0 8px; font-size:18px;">Live alerts</h3>
            <p style="margin:0;">Notify staff when changes go live.</p>
          </div>
        </div>
        <!--[if mso]></td></tr></table><![endif]-->
      </td>
    </tr>

    <!-- Footer -->
    <tr>
      <td align="center" style="padding:24px; font-size:12px; line-height:18px; color:#64748b;">
        Northstar Ops, 512 Market St, Austin, TX<br>
        <a href="https://northstar.example/unsubscribe" style="color:#64748b;">Unsubscribe</a>
      </td>
    </tr>
  </table>
  <!--[if mso]></td></tr></table><![endif]-->

</td></tr>
</table>
</body>
</html>
```

Before sending:
- **Unsubscribe link:** the URL is a placeholder. Use your sending platform's merge tag.
- **Outlook differences:** the button will have square corners in classic Outlook.
- **Images:** check that the hero crops acceptably at 600×320, and write more descriptive `alt` text if the images convey information.
- **Testing:** send to classic Outlook, new Outlook, Gmail web and the Gmail mobile app, or use a preview tool such as Litmus or Email on Acid.
