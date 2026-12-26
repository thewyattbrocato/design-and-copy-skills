These are most likely three separate problems in the template and how it's sent. I haven't seen your HTML, so check each against the actual sent message.

## Why it's happening

| Symptom | Cause |
|---|---|
| "[Message clipped]" | Gmail clips HTML over about **102 KB**. Images don't count, but markup, inline CSS, comments and your email platform's long tracking URLs do. |
| "Logo \| View online \| …" preview | The preview is built from the **first text in the HTML**, including image `alt` text and header links. |
| Blank or URL-filled previews | The `text/plain` part is probably missing, empty or auto-generated from the HTML. Some text-only and wearable clients rely on it. |

## Measure first

Send a test through your real email platform to Gmail, then choose **⋮ → Show original → Download original**. This prints the decoded size of each part and shows the plain text:

```bash
python3 -I -c '
import sys, email
from email import policy
m = email.message_from_binary_file(open(sys.argv[1], "rb"), policy=policy.default)
for p in m.walk():
    if p.get_content_maintype() == "text":
        body = p.get_content()
        print(p.get_content_type(), len(body.encode()), "bytes")
        if p.get_content_subtype() == "plain": print(body)
' ~/Downloads/original_msg.eml
```

## Changes before the next send

**1. Get the HTML under 80 KB**, measured after the platform adds tracking. In order:
- Remove any base64 images and host them instead.
- Strip pasted Word or Docs markup, empty wrappers, unused CSS and ordinary comments. Keep the `<!--[if mso]>` comments, which Outlook needs.
- Replace duplicated desktop and mobile blocks with one responsive block.
- Minify the HTML.
- If it's still too big, show fewer items in full and link to the rest online.

Moving the CTA higher helps readers, but only the size reduction stops clipping. Clipping can also cut off the open-tracking pixel, so your open rates may be undercounted.

**2. Add a preheader as the very first thing inside `<body>`**, above the logo and header links:

```html
<div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px; color:#ffffff;">
  [Your existing opening summary, about 90 characters]
  &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;
  <!-- repeat the spacer group about 20–30 times -->
</div>
```

Also change the logo to `alt="Ridgeway Analytics"`.

**3. Send `multipart/alternative` with a hand-checked text part.** Put your existing copy in this structure, using your platform's plain-text editor and turning off auto-generation:

```text
RIDGEWAY ANALYTICS: [month] product update

[Opening summary]

[Main CTA label]:
[short URL]

[UPDATE HEADING]
[Existing copy]

--
[Reason for receiving this]
Unsubscribe: [unsubscribe merge tag]
[Company address]
```

Keep URLs few and on their own lines. Your platform may still rewrite them into long tracking links, so check the test output and disable plain-text click tracking if it does. In the HTML, keep the summary and CTA as live text, not images.

**Also check the headers.** In "Show original", look for `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`. They let Gmail offer unsubscribe even if the footer is hidden, and Gmail requires one-click unsubscribe from bulk senders.

## Before you send
- The HTML is under 80 KB and Gmail shows no clipping notice.
- The inbox preview starts with your summary.
- The text part reads sensibly on its own.
- A watch or text-only client shows content.

If you share the template or the `.eml` file, I can find what's taking up the space and make the edits.
