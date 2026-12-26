All three are most likely problems in how the email is built, not in your copy. I haven't seen your template, so these are the usual causes; the checks at the end will confirm them.

## 1. "[Message clipped]"

**Why:** Gmail clips a message when its HTML exceeds about **102 KB**. Images don't count, but markup, CSS, comments and long tracking URLs do. Whatever falls past the cutoff is hidden, here your CTA and unsubscribe link. An open-tracking pixel at the bottom gets hidden too, so opens may be undercounted.

**Fix:**
- Aim for **under 80 KB**, measured on the delivered email, since your email platform's link rewriting adds weight.
- Remove unused CSS, HTML comments (keep the Outlook `<!--[if mso]>` ones), editor classes and `data-*` attributes, empty wrappers and nested tables.
- Remove any base64 images or inline SVG and use hosted image files.
- Keep styles inline where they matter, but don't repeat them on every nested `span`. Watch for pasted Word or Docs markup.
- If it's still too big, shorten the lower sections and link to the web version.

## 2. Preview shows "Logo | View online | Update preferences"

**Why:** The inbox preview takes the first text in the HTML, and yours is the header: logo alt text and utility links.

**Fix:** Make this the first thing inside `<body>`, using your existing opening summary:

```html
<div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all;">
  [Opening summary]
  &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;<!-- repeat about 100 times -->
</div>
```

The trailing spacers stop header text from filling the rest of the preview line. Moving "View online" and "Update preferences" to the footer also helps.

## 3. Blank or full of raw URLs

**Why:** These views often use the `text/plain` part or a stripped-down rendering. A missing or empty text part, or an image-only layout, can show as blank. An auto-generated text part tends to dump every tracking URL inline.

**Fix:**
- Send `multipart/alternative` with a **hand-checked text part** instead of the automatic one:

```text
[Opening summary]

[Main CTA label]:
[one URL, on its own line]

[Update heading]
[Same copy as the HTML]

---
[Company name, address]
Unsubscribe: [URL]
```

- Drop logo, social and spacer-image links from the text version, and include each destination once.
- In the HTML, keep headlines and the CTA as live text, and give meaningful images `alt` text (`alt=""` for decorative ones).
- Tracked URLs may stay long. Check whether your platform offers shorter branded tracking links.

## Also worth doing
Confirm your platform sends the `List-Unsubscribe` and `List-Unsubscribe-Post` headers. They let supporting inboxes offer unsubscribe even if the footer isn't visible.

## Check before sending
Send a test to Gmail, open **Show original**, download the `.eml`, and run:

```bash
python3 -I -c '
import sys, email
from email import policy
m = email.message_from_binary_file(open(sys.argv[1], "rb"), policy=policy.default)
for p in m.walk():
    if p.get_content_type() in ("text/html", "text/plain"):
        print(p.get_content_type(), len(p.get_content().encode()), "bytes")
' path/to/test.eml
```

You want both parts listed, HTML under about 80,000 bytes and a text part with real content. Then check that Gmail shows no clipping, the preview shows your summary, and the text part reads well.

If you share that `.eml` or the template HTML, I can pinpoint what's adding the weight and make the edits. Remove any recipient details and personal tracking links first.
