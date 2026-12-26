**Pick Option C.** It's the only one of the three that still looks and reads like a button in Outlook for Windows with images blocked.

| Option | Outlook for Windows (classic) | Images blocked | Verdict |
|---|---|---|---|
| **A:** styled link | Its Word rendering engine largely ignores padding and `border-radius` on `<a>`, so you get a tight green highlight around the text | Fine | Fine in Gmail and Apple Mail, but weak for a big share of your 40% |
| **B:** PNG | Looks right once images load | You get alt text in an empty or broken image box, not a reliable button | Risky for an action people need to take |
| **C:** table cell | Solid, full-size green button, with square corners | Fine, since it's live text and background color | **Use this** |

The newer Outlook for Windows is web-based and much more forgiving. The case against A rests on recipients still using classic Outlook, which is common in business settings.

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td align="center" bgcolor="#0f766e"
        style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="[approval URL]"
         style="display:inline-block; padding:14px 28px; font-family:Arial,sans-serif; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="margin:12px 0 0; font-family:Arial,sans-serif; font-size:14px; line-height:20px;">
  Button not working? Open this link:<br>
  <a href="[approval URL]" style="word-break:break-all;">[approval URL]</a>
</p>
```

- **Click area:** in classic Outlook, this version may make only the text clickable, not the whole green cell. If the full area must be clickable, or you need rounded corners there, use a VML `v:roundrect` fallback. It's more code to maintain, so I'd skip it unless brand or usability testing calls for it.
- **Approval safety:** make sure opening the link doesn't approve anything by itself. Corporate mail security scanners can visit links automatically, so send people to a sign-in or confirmation page where approval takes a deliberate click.

Include the URL in the plain-text version of the email too, and send a test to classic Outlook before rolling it out.
