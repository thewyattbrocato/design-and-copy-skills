**Use Option C.** It's the only one that holds up in classic Outlook for Windows and still works when images are blocked.

| | Outlook for Windows (classic) | Images blocked | Main risk |
|---|---|---|---|
| **A: styled link** | Breaks: Word-based rendering largely ignores padding on links, so you get a thin highlight around the text | Fine | Looks broken to many of your Outlook recipients |
| **B: PNG** | Fine once images load | Button disappears into a placeholder, and alt text is unreliable there | The main action can be invisible. A 1x 240x48 export also looks soft on high-DPI screens |
| **C: table cell** | Works, with square corners unless you add VML | Fine | A bit more markup |

The newer Outlook for Windows renders like a browser, so A's problem is specific to classic Outlook. Check your client data if you can separate the two.

Here is a version of C to standardize on:

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0">
  <tr>
    <td align="center" bgcolor="#0f766e"
        style="border-radius:6px; mso-padding-alt:14px 28px;">
      <a href="{{approval_url}}"
         style="display:inline-block; padding:14px 28px; font-family:Arial,sans-serif; font-size:16px; line-height:20px; font-weight:bold; color:#ffffff; text-decoration:none; border-radius:6px;">Approve expense</a>
    </td>
  </tr>
</table>
<p style="margin:12px 0 0; font-family:Arial,sans-serif; font-size:14px; line-height:20px;">
  Or paste this link into your browser:<br>
  <a href="{{approval_url}}" style="word-break:break-all;">{{approval_url}}</a>
</p>
```

- **Outlook trade-off:** `mso-padding-alt` keeps the button full size, but in classic Outlook only the text is clickable, not the whole green area. If you need the whole button clickable or rounded corners there, add a VML `v:roundrect` fallback. I wouldn't by default, because it duplicates the label and link.
- **Approval links:** corporate mail scanners can open links automatically. The URL should land on a page that requires a confirming click or sign-in, so that opening it never approves an expense by itself.

Include the same URL in the plain-text version of the email, and send a test to classic Outlook, Gmail and Apple Mail (including dark mode) before rolling it out. I haven't render-tested this snippet.
