These are three separate problems. I haven't seen your template or raw message, so the causes below are the usual ones for these symptoms, with a check at the end to confirm them.

## 1. "[Message clipped]"

**Why:** Gmail truncates a message when its HTML passes about **102 KB**. Images loaded by URL don't count, but markup, CSS, comments and long tracking URLs do. Your CTA and unsubscribe link are near the bottom, so they're cut first. An open-tracking pixel placed there is also lost, so open rates may be understated.

**Fix**, targeting under about 90 KB *after* your email platform adds tracking:
- Strip builder and Word-paste markup: empty wrappers, unused classes, excess nested tables.
- Remove duplicate desktop and mobile blocks. Use one responsive block.
- Reduce repeated inline styles, and delete unused CSS.
- Minify and remove comments, but **keep the Outlook conditionals** (`<!--[if mso]>`).
- Replace any base64 or inline SVG images with hosted images.
- If it's still too big, shorten each section and link to the rest on the web.
- Make the build fail if the HTML exceeds your budget.

## 2. Preview shows "Logo | View online | Update preferences"

**Why:** Inboxes build the preview from the first text in the HTML, including image `alt` text. Your header comes before your summary.

**Fix:** make this the first thing inside `<body>`:

```html
<div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px;">
  {{opening_summary}}
  &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;<!-- repeat until header text is pushed out of the preview -->
</div>
```

Use your existing summary, roughly 40–100 characters. If your platform has a "preview text" field, use that instead, not both. Where the design allows, also move "View online" and "Update preferences" to the footer.

## 3. Blank or URL-filled plain text

**Why:** The `text/plain` part is probably missing, empty, or auto-generated from the HTML. Auto-conversion dumps every tracking URL, and image-based content converts to almost nothing.

**Fix:**
- Send `multipart/alternative` with `text/plain` first and `text/html` second.
- Maintain the text version as its own template, generated from the same content source.
- Put the summary first, then headlines, with few links, each on its own line after a label.
- Use short branded URLs, or turn off click tracking for the text part if your platform allows it.
- Make sure nothing essential exists only in an image, in either version.

## Unsubscribe (do this too)

Check that the message has these headers. Gmail and Yahoo require one-click unsubscribe for bulk marketing mail, and it works even if the body is clipped:

```
List-Unsubscribe: <https://example.com/unsub/TOKEN>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

The URL must accept a POST without login or confirmation, and both headers should be covered by DKIM. Keep the visible footer link as well.

## Confirm before next send

Send a test through the real campaign pipeline, then in Gmail choose **Show original → Download original**. Save this script outside your downloads folder:

```python
import sys, email
from email import policy

with open(sys.argv[1], "rb") as f:
    msg = email.message_from_binary_file(f, policy=policy.default)

print("List-Unsubscribe:", msg["List-Unsubscribe"])
print("One-click:", msg["List-Unsubscribe-Post"])
for part in msg.walk():
    if part.get_content_type() in ("text/plain", "text/html"):
        body = part.get_payload(decode=True)
        print(part.get_content_type(), f"{len(body)/1024:.1f} KB")
```

Run it with `python3 -I check_email.py /path/to/message.eml`.

Then check the test in Gmail on web and mobile (no clipping, correct preview), in Outlook desktop, and in a plain-text view and on a watch. If you share the `.eml` or template, I can pinpoint what's taking up the space.
