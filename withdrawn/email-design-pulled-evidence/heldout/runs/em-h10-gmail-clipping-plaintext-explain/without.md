All three are most likely build problems in the template or your email platform (ESP) settings, not copy problems. I haven't seen your source, so the checks below will confirm each one.

## 1. "[Message clipped]"

**Why:** Gmail clips a message when its HTML exceeds about **102 KB**. Images don't count, but markup, inline CSS, comments and rewritten tracking links do. Everything past the cut is hidden, including your CTA, unsubscribe link, and often the open-tracking pixel (so opens may be undercounted).

Typical bloat comes from CSS inliners repeating long style strings on every cell, deeply nested builder tables, pasted Word or Docs markup, long tracking URLs and embedded base64 images.

**Changes:**
- Set a build limit of **90 KB**, measured on the final ESP output, to leave headroom.
- Remove unused CSS before inlining, and flatten redundant tables and wrappers.
- Strip comments and extra whitespace, but **keep the Outlook `<!--[if mso]>` conditionals**.
- Host all images instead of using base64.
- Strip pasted `mso-*` styles, classes and empty spans.
- If it's still too big, cut the number of modules and link to the web version.
- Move the main CTA higher as a safeguard.

## 2. Wrong preview line

**Why:** Gmail builds the snippet from the first text in the HTML body, including image `alt` text. Yours starts with the logo, "View online" and "Update preferences".

**Change:** add this immediately after `<body>`, before anything else:

```html
<div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px;">
  {{opening_summary}}
  &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;<!-- repeat ~50-100 times -->
</div>
```

The trailing characters keep "Logo | View online" from filling leftover preview space. Use your ESP's preheader field instead if it produces this, but check that you don't end up with both. Also set the logo to `alt="Ridgeway Analytics"`, and move the utility links below the header or into the footer if you can.

## 3. Blank or URL-filled plain text

**Why:** a proper send is `multipart/alternative`, with a `text/plain` part alongside the HTML. A blank message suggests that part is missing or empty. Raw URLs suggest it's auto-generated from the HTML, dumping every tracking link. Image-only sections also contribute nothing to a text version.

**Changes:**
- Maintain a real plain-text template using the same content, in the same order.
- Include only essential links, each labelled on its own line: CTA, web version, unsubscribe.
- Turn off "auto-generate plain text" if it overwrites your version.
- Use short branded links, or disable click tracking for the text part if your ESP allows it.
- Make sure all key content exists as live text in the HTML, not only inside images.

## Before the next send
1. Send through the real ESP to a Gmail seed address, with tracking and personalization on.
2. In Gmail, use **Show original → Download original**, then run this on the file:
   ```bash
   python3 -I -c 'import sys,email
   from email import policy
   m=email.message_from_binary_file(open(sys.argv[1],"rb"),policy=policy.default)
   for p in m.walk():
       if not p.is_multipart(): print(p.get_content_type(), len(p.get_payload(decode=True)), "bytes")' message.eml
   ```
   You want `text/html` under your limit and a non-empty `text/plain`.
3. Check the inbox preview, the bottom of the message, and a wearable or text-only client.
4. In the same file, confirm there are `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` headers. They won't fix clipping, but they give recipients a way out that doesn't depend on the footer, and Gmail requires one-click unsubscribe for bulk marketing senders.

If you share the exported HTML and name your ESP, I can pinpoint what's taking up the space and make the edits.
