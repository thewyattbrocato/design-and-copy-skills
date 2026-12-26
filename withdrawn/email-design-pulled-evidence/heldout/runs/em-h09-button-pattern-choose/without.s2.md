**Pick Option C.** It's the only one of the three that stays a recognizable, readable button in classic Outlook for Windows while also working in Gmail and Apple Mail.

- **Option A** breaks in classic Outlook, which renders email with Microsoft Word's engine. It handles padding and `inline-block` on links unreliably and ignores `border-radius`, so your button can shrink to a tight green highlight around the text. The link still works, but it doesn't look like a primary CTA.
- **Option B** depends on images loading. Where they're blocked, the approver gets an empty box or alt text in place of the main action. The image can also blur when scaled, won't resize with the reader's text settings, and needs a new export for every label change or translation.
- **Option C** uses live text on a table-cell background, so it needs no images and Word handles it predictably.

The newer Outlook for Windows is web-based and more forgiving, but unless you know your recipients have moved to it, design for classic.

I'd start without VML:

```html
<table role="presentation" border="0" cellpadding="0" cellspacing="0">
  <tr>
    <td align="center" bgcolor="#0f766e" style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="https://example.com/approve/ID"
         style="display:inline-block; padding:14px 28px; font-family:Arial,sans-serif; font-size:16px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="font-family:Arial,sans-serif; font-size:13px;">
  Or paste this link into your browser:<br>
  https://example.com/approve/ID
</p>
```

The tradeoff is that classic Outlook will show square corners, and only the text will be clickable, not the padding around it. If the whole button must be clickable or rounded there, add a VML `roundrect` in conditional comments. That means maintaining the label and URL twice, with a fixed width and height.

**Check the approval link itself.** Mail security scanners such as Microsoft Safe Links may open URLs before the recipient does. The link should lead to a page where a signed-in user confirms, and opening it should never approve the expense on its own. This also matters for the printed fallback URL, which is easy to forward.

Before rollout, send a test to classic Outlook, new Outlook, Gmail (web and mobile) and Apple Mail, including dark mode.
