**The main problem is that the layout and much of the styling rely on browser features that email clients ignore or support unevenly.** Chrome handles all of it, so it hides the problem. What already works: the headline, button and body copy are live text rather than baked into images, and the file is nowhere near Gmail's ~102 KB clipping limit.

"Outlook" below means classic Outlook for Windows, which renders with Word. New Outlook and Outlook.com behave more like browsers.

## Findings, by severity

| # | Severity | Problem | What readers see | Fix |
|---|---|---|---|---|
| 1 | Critical | White hero text with only a `background-image` and no background color | **The headline is white on white** in Outlook, and whenever images are blocked | Add `bgcolor` and `background-color` behind the text |
| 2 | Critical | `flex`, `grid` and `gap` used for layout | Feature columns stack without spacing and the hero loses its centering in Outlook; Gmail support is inconsistent | Use tables with `align` and `padding` |
| 3 | Critical | Images have no `width` | Outlook shows them at native size, which can blow the email far off-screen | Set a `width` attribute and responsive inline CSS |
| 4 | High | `max-width: 840px` on a `div` | Outlook ignores it and text runs the full window width | 600px table, with a fixed-width wrapper for Outlook |
| 5 | High | External `email.css` | Gmail and many other clients drop it, so anything defined only there is lost | Delete the link and inline the rules you need. I haven't seen that file, so check it |
| 6 | High | Button is a padded `<a>` | Outlook drops most of the padding and the rounded corners, leaving a cramped blue strip | Table-cell button |
| 7 | High | `font-family: 'Inter'` with no fallback | Where Inter doesn't load, you can get Times New Roman | `Inter, Arial, sans-serif`, inline |
| 8 | Medium | No `alt` text | Blocked images leave the features unexplained; screen readers get nothing useful | Descriptive `alt` |
| 9 | Medium | No unsubscribe link | A compliance risk for a promotional email (CAN-SPAM requires an opt-out) | Add your email platform's unsubscribe link |
| 10 | Low | No `lang`, charset, viewport, `role="presentation"`, preheader or color-scheme | Weaker accessibility, mobile display, inbox preview and dark mode | Add them |

## Corrected version

```html
<!DOCTYPE html>
<html lang="en" dir="ltr" xmlns="http://www.w3.org/1999/xhtml">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="supported-color-schemes" content="light dark">
  <title>Introducing Automated Schedules</title>
</head>
<body style="margin:0; padding:0; background-color:#f4f5f7;">
<div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">
  Match crew availability and notify staff automatically.&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f5f7">
<tr><td align="center">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px; background-color:#ffffff; font-family:Inter,Arial,sans-serif; color:#1f2328;">

  <!-- Hero: the solid color shows in Outlook and with images off -->
  <tr><td align="center" bgcolor="#1e293b" style="padding:64px 24px; background-color:#1e293b; background-image:url('https://cdn.northstar.example/hero.jpg'); background-size:cover; background-position:center;">
    <h1 style="margin:0 0 24px; font-family:Inter,Arial,sans-serif; font-size:28px; line-height:36px; color:#ffffff;">Introducing Automated Schedules</h1>
    <table role="presentation" cellpadding="0" cellspacing="0" border="0">
      <tr><td align="center" bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
        <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; font-family:Inter,Arial,sans-serif; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none;">Try it now</a>
      </td></tr>
    </table>
  </td></tr>

  <!-- Features: side by side on desktop, stacked on narrow screens -->
  <tr><td align="center" style="padding:24px 0; font-size:0;">
    <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td width="300" valign="top"><![endif]-->
    <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
      <div style="padding:12px; text-align:left; font-size:16px; line-height:24px;">
        <img src="https://cdn.northstar.example/feat1.png" width="276" alt="Shifts assigned automatically" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
        <h2 style="margin:16px 0 8px; font-family:Inter,Arial,sans-serif; font-size:18px;">Auto-assign shifts</h2>
        <p style="margin:0; font-family:Inter,Arial,sans-serif;">Match crew availability automatically.</p>
      </div>
    </div>
    <!--[if mso]></td><td width="300" valign="top"><![endif]-->
    <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
      <div style="padding:12px; text-align:left; font-size:16px; line-height:24px;">
        <img src="https://cdn.northstar.example/feat2.png" width="276" alt="Live schedule change alert" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
        <h2 style="margin:16px 0 8px; font-family:Inter,Arial,sans-serif; font-size:18px;">Live alerts</h2>
        <p style="margin:0; font-family:Inter,Arial,sans-serif;">Notify staff when changes go live.</p>
      </div>
    </div>
    <!--[if mso]></td></tr></table><![endif]-->
  </td></tr>

  <tr><td align="center" style="padding:24px; font-size:13px; line-height:20px; color:#57606a;">
    Northstar Ops, 512 Market St, Austin, TX<br>
    <a href="[unsubscribe URL]" style="color:#57606a; text-decoration:underline;">Unsubscribe</a>
  </td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
```

## Before you send
- **Placeholders:** fill in the unsubscribe URL, and check the `alt` text against what the images actually show. Export the feature images at 552px wide so they stay sharp.
- **Hero photo:** Outlook will show the solid navy instead. If the photo must appear there, it needs extra Outlook-only (VML) code.
- **Plain text:** send a `text/plain` version alongside the HTML.
- **Testing:** I haven't rendered this code. Send it to classic Outlook, Gmail web and the Gmail mobile app, with images both on and off and in dark mode.
