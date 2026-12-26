The core problem is that this is a web page, not an email. Classic Outlook for Windows renders HTML with Microsoft Word's engine, and Gmail strips or rewrites much of your CSS. This is from reading the code; I haven't rendered it in any client.

## Issues by severity

### Critical: content disappears or the design collapses

| # | Problem | What breaks | Fix |
|---|---|---|---|
| 1 | White hero text with no `background-color` | If the background image is blocked or unsupported (classic Outlook ignores it on a `div`), the **headline is white on white** | Add a dark `bgcolor` fallback, plus VML for Outlook |
| 2 | External `email.css` | Gmail and classic Outlook don't reliably load it, and often drop it entirely | Inline those rules. I haven't seen the file, so merge anything important from it |
| 3 | Styling depends on the `<style>` block | Some Gmail contexts drop it (notably non-Google accounts in the Gmail app). Gmail is also known to discard the whole block over a `background-image: url()` | Put essential styles inline on each element |
| 4 | `flex`, `gap`, `grid` | Classic Outlook ignores them and Gmail support is partial, so columns stack and centering is lost | Use tables, with "ghost tables" for columns |

### High: visibly broken

| # | Problem | What breaks | Fix |
|---|---|---|---|
| 5 | `max-width` on a `div` | Classic Outlook stretches content to the window width. 840px is also too wide for most preview panes | Use 600px, with a fixed-width table for Outlook |
| 6 | Images have no `width` | Outlook shows them at natural size, which can blow out the layout | Set the `width` attribute and responsive inline CSS |
| 7 | CTA relies on padding on an `<a>` | Classic Outlook drops the padding and rounded corners, leaving a cramped highlight | Put the color and padding on a table cell |
| 8 | `'Inter'` with no fallback | Falls back to a serif such as Times New Roman | `Inter, Arial, sans-serif`, inline |

### Medium: accessibility and compliance

9. **No `alt` text**, so blocked images leave nothing meaningful.
10. **No unsubscribe link.** Marketing email generally requires one (CAN-SPAM in the US), and bulk senders to Gmail also need one-click unsubscribe headers.
11. **Missing charset, viewport and `lang`**, and layout tables need `role="presentation"`.

## Fixed version

```html
<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Introducing Automated Schedules</title>
  <!--[if mso]>
  <xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml>
  <style>body, table, td, h1, h3, p, a { font-family: Arial, sans-serif !important; }</style>
  <![endif]-->
</head>
<body style="margin:0; padding:0; font-family:Inter,Arial,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td align="center">
  <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">

    <!-- Hero -->
    <tr><td align="center" valign="middle" height="320" bgcolor="#1e293b" background="https://cdn.northstar.example/hero.jpg" style="background-color:#1e293b; background-image:url('https://cdn.northstar.example/hero.jpg'); background-size:cover; background-position:center;">
      <!--[if gte mso 9]>
      <v:rect fill="true" stroke="false" style="width:600px;height:320px;">
        <v:fill type="frame" src="https://cdn.northstar.example/hero.jpg" color="#1e293b" />
        <v:textbox inset="0,0,0,0">
      <![endif]-->
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
        <tr><td align="center" valign="middle" height="320" style="padding:0 24px;">
          <h1 style="margin:0 0 24px; font-family:Inter,Arial,sans-serif; font-size:30px; line-height:38px; color:#ffffff;">Introducing Automated Schedules</h1>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0">
            <tr><td align="center" bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
              <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; font-family:Inter,Arial,sans-serif; font-size:16px; color:#ffffff; text-decoration:none;">Try it now</a>
            </td></tr>
          </table>
        </td></tr>
      </table>
      <!--[if gte mso 9]></v:textbox></v:rect><![endif]-->
    </td></tr>

    <!-- Features: side by side on desktop, stacked on narrow screens -->
    <tr><td align="center" style="font-size:0; padding:24px 0;">
      <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td width="300" valign="top"><![endif]-->
      <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
        <div style="padding:12px; font-family:Inter,Arial,sans-serif; font-size:16px; line-height:24px; text-align:left;">
          <img src="https://cdn.northstar.example/feat1.png" width="276" alt="Auto-assign shifts feature" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
          <h3 style="margin:16px 0 8px; font-size:18px;">Auto-assign shifts</h3>
          <p style="margin:0;">Match crew availability automatically.</p>
        </div>
      </div>
      <!--[if mso]></td><td width="300" valign="top"><![endif]-->
      <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
        <div style="padding:12px; font-family:Inter,Arial,sans-serif; font-size:16px; line-height:24px; text-align:left;">
          <img src="https://cdn.northstar.example/feat2.png" width="276" alt="Live alerts feature" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
          <h3 style="margin:16px 0 8px; font-size:18px;">Live alerts</h3>
          <p style="margin:0;">Notify staff when changes go live.</p>
        </div>
      </div>
      <!--[if mso]></td></tr></table><![endif]-->
    </td></tr>

    <!-- Footer -->
    <tr><td align="center" style="padding:24px; font-family:Inter,Arial,sans-serif; font-size:12px; line-height:18px; color:#64748b;">
      Northstar Ops, 512 Market St, Austin, TX<br>
      <a href="{{unsubscribe_url}}" style="color:#64748b;">Unsubscribe</a>
    </td></tr>
  </table>
  <!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
```

## Before you send
- **Unsubscribe:** replace `{{unsubscribe_url}}` with your email platform's merge tag.
- **Images:** crop the hero to a 600×320 ratio (ideally 1200×640), or Outlook will stretch it. Check the alt text against what the images actually show.
- **Expected differences:** classic Outlook will show Arial and a square-cornered button.
- **Testing:** check classic Outlook, new Outlook, Gmail web and the Gmail mobile apps separately, either on real devices or with Litmus or Email on Acid.
