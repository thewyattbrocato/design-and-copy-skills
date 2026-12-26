**Pick Option C.** It's the only one that still looks and works like a button in classic Outlook for Windows with images blocked.

| | Classic Outlook for Windows | Gmail / Apple Mail | Main risk |
|---|---|---|---|
| **A: styled link** | Renders with Word's engine, which largely ignores padding and `inline-block` on links and ignores `border-radius`. Expect highlighted text, not a button. | Looks good | Broken-looking primary CTA |
| **B: PNG** | Images are often blocked until the recipient allows them, leaving an empty box with alt text | Fine when images load | The CTA can effectively disappear; text in the image doesn't scale and dark mode can't adapt it |
| **C: table cell** | Solid, clickable button | Looks good | More markup to maintain |

Your 40% "Outlook for Windows" may include new Outlook, which is web-based and handles CSS much better. Unless your analytics separate the two, design for classic.

**Which variant of C:** I'd start without VML:

```html
<table role="presentation" border="0" cellspacing="0" cellpadding="0">
  <tr>
    <td align="center" bgcolor="#0f766e" style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="https://..." style="display:inline-block; padding:14px 28px; font-family:Arial,sans-serif; font-size:16px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="font-family:Arial,sans-serif; font-size:13px;">
  Button not working? Copy this link:<br>https://...
</p>
```

The tradeoff is that classic Outlook shows square corners, and only the text is clickable, not the padding around it. If you need the whole button clickable or rounded corners there, use VML, at the cost of keeping the label and URL in two places.

**Check before shipping:** the link must not approve the expense just by being opened. Corporate mail scanners can visit links automatically, so send the recipient to a signed-in review page where approval takes an explicit click (a POST request). This applies to all three options and to the fallback URL.

Then send test renders to classic Outlook, new Outlook, Gmail (web and mobile) and Apple Mail, including dark mode.
