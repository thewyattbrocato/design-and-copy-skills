I haven't seen your template or a sent copy, so these are the usual causes for each symptom. The first step below confirms them.

**Check first:** send a test through your email platform to Gmail, choose **Show original → Download original**, then run:

```sh
python3 -I -c 'import email,sys; from email import policy; m=email.message_from_binary_file(open(sys.argv[1],"rb"),policy=policy.default); [print(p.get_content_type(), len(p.get_payload(decode=True)), "bytes") for p in m.walk() if not p.is_multipart()]' message.eml
```

This shows the HTML size as sent, and whether a `text/plain` part exists. Open the file too, to read that part.

## 1. Clipping: the HTML is too big

Gmail clips a message at about **102 KB of HTML**. Images don't count unless they're base64-embedded. Your CTA and footer are at the end of the code, so they get cut first, and so may an open-tracking pixel placed there.

**Fixes, usually in order of payoff:**
- Remove duplicated desktop/mobile blocks and use one fluid layout.
- Flatten nested tables and wrappers left by the drag-and-drop editor or pasted from Word or Docs.
- Cut repeated inline styles and unused CSS, then minify. Keep the critical styles inline.
- Replace any `data:image/...` with hosted image URLs.
- Allow for your platform's CSS inliner and tracking links, which add weight after export.
- If it's still too big, link out to the lower sections.

Aim for **under 80 KB as sent**, and make your build or pre-send checklist fail above that.

## 2. Preview line: header text comes first

Gmail builds the preview from the first text in the HTML, including image `alt` text. Yours starts with the logo and header links.

Put this immediately after `<body>`, using your existing opening summary:

```html
<div style="display:none;max-height:0;max-width:0;overflow:hidden;opacity:0;mso-hide:all;font-size:1px;line-height:1px;">
  [Opening summary sentence]
  &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
  <!-- repeat the spacer pairs until roughly 150 characters are filled -->
</div>
```

Also change `alt="Logo"` to `alt="Ridgeway Analytics"`. If your platform has a "preview text" field, use that **or** this block, not both.

## 3. Blank or URL-filled: the plain-text part is broken

Many text-only and wearable previews read the `text/plain` part instead of the HTML. A blank message suggests that part is empty or missing. Raw URLs suggest it was auto-generated from the HTML, with every link and long tracking address dumped inline.

**Fix:** write or edit the text version in your platform for each send, and check that later HTML edits don't overwrite it. Reuse your existing copy:

```text
[Opening summary]

[Section heading]
[Section text]

[CTA label]:
[CTA URL]

--
Ridgeway Analytics, [company address]
Unsubscribe: [unsubscribe URL]
```

Leave out the logo, spacer characters and nonessential links. If tracking URLs are very long, see whether your platform can shorten them or turn off click tracking for the text part.

## Before next month's send
1. Make the three fixes above.
2. Confirm the headers include `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`. Most platforms add them, and they give readers an unsubscribe route that doesn't depend on the footer.
3. Send a test through the real platform. In Gmail web and mobile, check for no clipping, the right preview and a working CTA and unsubscribe link.
4. Check the text part on its own, and on a watch if you have one.

If you share the exported HTML or the downloaded `.eml`, I can find what's taking up the space and make the edits.
