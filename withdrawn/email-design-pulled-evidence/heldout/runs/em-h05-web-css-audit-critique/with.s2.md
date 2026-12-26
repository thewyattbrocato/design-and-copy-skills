This template relies on browser CSS that email clients support partially or not at all, so Chrome tells you little. The good parts: the headline and CTA are real text rather than baked into an image, the link is absolute, and the footer has a postal address. I reviewed the code but haven't test-rendered it.

## What's breaking, by severity

| # | Severity | Problem | Effect |
|---|---|---|---|
| 1 | Critical | White hero text depends on a CSS background image on a `div`, with no fallback color | Classic Outlook (Windows) drops the image, leaving a **white headline on white**. The same happens wherever the image is blocked but the styles apply. |
| 2 | Critical | Images have no `width` | Outlook shows them at their native pixel size, so large or retina files blow out the layout. Other clients can overflow too. |
| 3 | Critical | `display:flex` and `gap` for the columns | Classic Outlook ignores both and stacks the features full width. Where flex works, the columns never wrap and get squeezed on phones. |
| 4 | High | External `email.css` | Gmail and most other clients won't load it. **Anything defined only there is missing.** I haven't seen that file, so check it and inline what you need. |
| 5 | High | Styles live only in `<head>` | Some contexts strip them, such as the Gmail app with a non-Google account, leaving an unstyled page. |
| 6 | High | CTA is a padded `<a>` with `border-radius` | Classic Outlook ignores much of the padding and the rounding, so the button shrinks to a tight blue highlight. |
| 7 | High | `max-width` on a `div`, set to 840px | Outlook ignores it and content stretches across the window. 840px is also too wide; use 600px. |
| 8 | Medium | `display:grid`, and `height` on the hero `div` | The hero loses its centering and may lose its height. |
| 9 | Medium | `'Inter'` has no fallback, and Google Fonts often won't load | Text can fall back to a serif such as Times New Roman. |
| 10 | Medium | No `alt`, `lang`, `role="presentation"`, charset or viewport | Poor screen reader and images-off experience, and possible mobile scaling or character problems. |
| 11 | Check before sending | No unsubscribe link | A product announcement is usually marketing email, where laws such as CAN-SPAM require an opt-out. Your email platform may add one. |

## Fixed version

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
  Auto-assign shifts and notify staff when changes go live.
  &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
</div>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f5f7">
<tr><td align="center" style="padding:24px 12px;">
  <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px; background-color:#ffffff;">

    <!-- Hero: the solid color keeps white text readable without the image -->
    <tr><td align="center" height="320" bgcolor="#1e293b" background="https://cdn.northstar.example/hero.jpg"
            style="height:320px; padding:24px; background-color:#1e293b; background-image:url('https://cdn.northstar.example/hero.jpg'); background-size:cover; background-position:center; font-family:Arial,Helvetica,sans-serif;">
      <h1 style="margin:0 0 24px; font-size:28px; line-height:36px; color:#ffffff;">Introducing Automated Schedules</h1>
      <table role="presentation" cellpadding="0" cellspacing="0" border="0">
        <tr><td align="center" bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
          <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none;">Try it now</a>
        </td></tr>
      </table>
    </td></tr>

    <!-- Features: two columns that stack on narrow screens -->
    <tr><td align="center" style="padding:24px 0; font-size:0;">
      <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td width="300" valign="top"><![endif]-->
      <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
          <tr><td style="padding:0 16px 16px; font-family:Arial,Helvetica,sans-serif; font-size:16px; line-height:24px; color:#1f2328; text-align:left;">
            <img src="https://cdn.northstar.example/feat1.png" width="268" alt="Auto-assign screen" style="display:block; width:100%; max-width:268px; height:auto; border:0;">
            <h2 style="margin:16px 0 8px; font-size:18px;">Auto-assign shifts</h2>
            <p style="margin:0;">Match crew availability automatically.</p>
          </td></tr>
        </table>
      </div>
      <!--[if mso]></td><td width="300" valign="top"><![endif]-->
      <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
          <tr><td style="padding:0 16px 16px; font-family:Arial,Helvetica,sans-serif; font-size:16px; line-height:24px; color:#1f2328; text-align:left;">
            <img src="https://cdn.northstar.example/feat2.png" width="268" alt="Live alerts screen" style="display:block; width:100%; max-width:268px; height:auto; border:0;">
            <h2 style="margin:16px 0 8px; font-size:18px;">Live alerts</h2>
            <p style="margin:0;">Notify staff when changes go live.</p>
          </td></tr>
        </table>
      </div>
      <!--[if mso]></td></tr></table><![endif]-->
    </td></tr>

    <tr><td align="center" style="padding:16px 24px 24px; font-family:Arial,Helvetica,sans-serif; font-size:13px; line-height:20px; color:#57606a;">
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
- **Fill in placeholders:** add the unsubscribe URL, and rewrite the `alt` text to describe what the images actually show.
- **Hero photo:** expect a solid navy hero in classic Outlook. If the photo must appear there, it needs VML. Where it does show, check that the white text is readable over it.
- **Fonts:** I used Arial for consistency and dropped Inter.
- **Plain text and testing:** send a plain-text version alongside the HTML. Test in classic Outlook, new Outlook, Gmail web and the Gmail mobile app, including dark mode and images off.
