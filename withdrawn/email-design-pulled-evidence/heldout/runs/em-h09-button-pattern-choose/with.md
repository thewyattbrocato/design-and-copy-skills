**Pick Option C.** It's the only one of the three that stays a recognizable, readable button in Classic Outlook for Windows and when images are blocked.

| Option | Outlook for Windows (classic) | Images blocked | Verdict |
|---|---|---|---|
| **A: styled link** | Word-based rendering ignores or mangles the padding and radius, so it tends to collapse to a tight highlight around the text | Fine | Good in Gmail and Apple Mail, weak for much of your 40% |
| **B: PNG** | Displays once images load, but external images are often blocked at first | Alt text in an empty or broken box | Your main action shouldn't depend on an image. A 240x48 export also looks soft on high-DPI screens |
| **C: table cell** | Solid, full-size green button, with square corners unless you add VML | Fine | **Use this** |

The new Outlook for Windows renders much like webmail, so the Word problem applies only to the classic desktop app. Check your split if you can, though I'd choose C either way.

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td align="center" bgcolor="#0f766e" style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="[approval URL]" style="display:inline-block; padding:14px 28px; mso-padding-alt:0; font-family:Arial,sans-serif; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="font-family:Arial,sans-serif; font-size:14px; line-height:21px; color:#1f2328;">
  Button not working? Open this link:<br>
  <a href="[approval URL]" style="color:#0f766e; word-break:break-all;">[approval URL]</a>
</p>
```

- **Outlook tradeoff:** in this lightweight version, only the text may be clickable in classic Outlook, even though the whole green block shows. If the whole button must be clickable there, or you need rounded corners, add a VML `v:roundrect`. The cost is a second copy of the label and link to maintain.
- **Don't approve on click:** email security scanners can open links automatically. The link should lead to a signed-in or otherwise verified confirmation page, where the approval requires a deliberate button press (a POST request). This matters more than which button you choose.
- **Plain-text version:** include the same URL, with the amount, requester and what's being approved.

Before rollout, send a test to classic Outlook, Gmail and Apple Mail, including dark mode and images off. I haven't rendered this snippet in any of them.
