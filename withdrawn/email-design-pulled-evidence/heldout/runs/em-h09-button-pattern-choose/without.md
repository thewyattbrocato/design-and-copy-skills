**Pick Option C.** It's the only one of the three that should still look and work like a button for your Outlook for Windows segment without depending on images.

- **A (styled link):** Classic Outlook for Windows renders with Word's engine, which ignores or mangles padding and `display:inline-block` on links and ignores `border-radius`. You'd likely get bold white text on a tight teal highlight. It's fine in Gmail and Apple Mail, and the new Outlook renders much more like a browser, but you can't assume your 40% have switched.
- **B (PNG):** Outlook and some corporate mail setups block remote images until the recipient allows them. The main action then becomes a placeholder with alt text. Images also don't reflow with the reader's text size and can look soft or odd under display scaling or dark mode.
- **C (table cell):** The background color and label are real HTML, so they show with images off, and the fallback URL covers clients or security tools that break the button.

A version of C to start from:

```html
<table role="presentation" border="0" cellpadding="0" cellspacing="0">
  <tr>
    <td align="center" bgcolor="#0f766e"
        style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="https://..." style="display:inline-block; padding:14px 28px; font-family:Arial,sans-serif; font-size:16px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px; mso-padding-alt:0;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="font-family:Arial,sans-serif; font-size:13px;">
  Or paste this link into your browser:<br>https://...
</p>
```

This version has two compromises in classic Outlook: corners are square, and only the label is clickable, not the padding around it. If either matters, add a VML `roundrect` inside `<!--[if mso]>` conditional comments. That means maintaining the label and URL twice and setting a fixed width and height. I'd skip it unless design insists. Either way, test in classic Outlook, new Outlook, Gmail and Apple Mail, including dark mode.

**Check what the link does.** Corporate security scanners can open links in email before a person clicks them. The button should land on an authenticated confirmation page where the approval requires a further click (a POST). A link that approves on page load could approve expenses nobody reviewed.
