The contractor built this like a web page, but email needs tables and inline styles. Classic Outlook for Windows renders with Microsoft Word's engine, and Gmail keeps only part of your CSS, so Chrome tells you very little.

## Findings by severity

### Critical: broken layout or unreadable content

| # | Problem | What happens | Fix |
|---|---|---|---|
| 1 | White hero text relies on a CSS background image with no fallback color | Classic Outlook drops a `div` background image, and blocked images do the same elsewhere. **The headline becomes white on white.** | `bgcolor` on a table cell, plus VML for Outlook |
| 2 | `display:flex`, `gap`, `display:grid` | Outlook ignores all of them, so columns stack and hero centering is lost. Gmail support is partial. | Tables with `align` and `valign` |
| 3 | External stylesheet `<link>` | Gmail and many other clients don't load it, so everything in `email.css` is lost | Inline those rules. I haven't seen that file, so check it. |
| 4 | Essential styles live only in `<style>` | Some contexts drop it, including the Gmail app with a non-Google account. The button becomes a plain link. | Put critical styles inline |
| 5 | `max-width` and `margin:0 auto` on a `div`; images have no `width` | Outlook stretches the content and shows images at their natural pixel size | 600px table, `width` attribute on every image |

### High: visibly wrong

6. **`font-family:'Inter'` has no fallback.** Clients that don't load web fonts use their default, often Times New Roman. Use `Inter, Arial, Helvetica, sans-serif`.
7. **The CTA is a padded `<a>`.** Outlook ignores much of that padding and the rounded corners, leaving a cramped blue highlight. Put the color and padding on a table cell.
8. **840px is too wide.** Preview panes and phones will scroll or shrink it. 600px is the convention.

### Medium: compliance, accessibility, polish

9. **No unsubscribe link.** A product announcement is probably commercial email, which needs one under CAN-SPAM.
10. **No `alt` text.** With images blocked, readers get empty boxes.
11. **Missing charset and viewport tags, `lang`, `role="presentation"` and preheader text.**

## Corrected version

```html
<!DOCTYPE html>
<html lang="en" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Introducing Automated Schedules</title>
  <!--[if mso]>
  <style>body,table,td,h1,h3,p,a { font-family: Arial, sans-serif !important; }</style>
  <![endif]-->
</head>
<body style="margin:0; padding:0; font-family:Inter,Arial,Helvetica,sans-serif;">
  <div style="display:none; max-height:0; overflow:hidden; mso-hide:all;">Auto-assign shifts and send live alerts.</div>

  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
  <tr><td align="center">
    <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">

      <!-- Hero -->
      <tr>
        <td background="https://cdn.northstar.example/hero.jpg" bgcolor="#1e293b" height="320" align="center" valign="middle"
            style="background-image:url('https://cdn.northstar.example/hero.jpg'); background-size:cover; background-position:center;">
          <!--[if gte mso 9]>
          <v:rect fill="true" stroke="false" style="width:600px; height:320px; v-text-anchor:middle;">
          <v:fill type="frame" src="https://cdn.northstar.example/hero.jpg" color="#1e293b" />
          <v:textbox inset="0,0,0,0">
          <![endif]-->
          <div style="text-align:center;">
            <h1 style="margin:0 0 24px; padding:0 24px; color:#ffffff; font-size:30px; line-height:36px;">Introducing Automated Schedules</h1>
            <table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;">
              <tr><td bgcolor="#2563eb" style="border-radius:8px; mso-padding-alt:14px 28px;">
                <a href="https://northstar.example/schedules" style="display:inline-block; padding:14px 28px; mso-padding-alt:0; color:#ffffff; font-size:16px; font-weight:bold; text-decoration:none;">Try it now</a>
              </td></tr>
            </table>
          </div>
          <!--[if gte mso 9]></v:textbox></v:rect><![endif]-->
        </td>
      </tr>

      <!-- Features: side by side on desktop, stacked on narrow screens -->
      <tr>
        <td align="center" style="font-size:0; padding:24px 0;">
          <!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td width="300" valign="top"><![endif]-->
          <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
            <div style="padding:12px; font-size:16px; line-height:24px; text-align:left;">
              <img src="https://cdn.northstar.example/feat1.png" width="276" alt="Auto-assign shifts screenshot" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
              <h3 style="margin:16px 0 8px; font-size:18px;">Auto-assign shifts</h3>
              <p style="margin:0;">Match crew availability automatically.</p>
            </div>
          </div>
          <!--[if mso]></td><td width="300" valign="top"><![endif]-->
          <div style="display:inline-block; width:100%; max-width:300px; vertical-align:top;">
            <div style="padding:12px; font-size:16px; line-height:24px; text-align:left;">
              <img src="https://cdn.northstar.example/feat2.png" width="276" alt="Live alerts screenshot" style="display:block; width:100%; max-width:276px; height:auto; border:0;">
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
          <a href="{{unsubscribe_url}}" style="color:#64748b;">Unsubscribe</a>
        </td>
      </tr>
    </table>
    <!--[if mso]></td></tr></table><![endif]-->
  </td></tr>
  </table>
</body>
</html>
```

## Before you send
- **Unsubscribe tag:** replace `{{unsubscribe_url}}` with your email platform's merge tag.
- **Images:** export the hero at 1200×640 and the feature images at 552px wide so they stay sharp. Write `alt` text that matches what they show.
- **Outlook corners:** the button will be square in classic Outlook. If it must be rounded, that takes a separate VML button.
- **Testing:** I haven't render-tested this. Check classic and new Outlook, Gmail web, iOS and Android, and dark mode, using real sends or a tool like Litmus or Email on Acid.
