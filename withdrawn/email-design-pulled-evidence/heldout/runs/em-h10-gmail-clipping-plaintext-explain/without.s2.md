All three are build problems you can fix without touching the marketing copy. I haven't seen your template or raw message, so these are the standard causes, each with a way to confirm it.

## 1. "[Message clipped]"

**Why:** Gmail truncates messages whose HTML exceeds about **102 KB**. Images don't count, but markup, CSS, comments, whitespace and long tracking URLs do. Your CTA and unsubscribe link sit at the bottom, so they're cut first. If your open-tracking pixel is down there too, Gmail opens are probably undercounted.

**Fixes:**
- **Set a build limit of 80–90 KB**, measured on a test send *after* your email platform adds tracking. In Gmail, use "Show original", download the message, and check the size of the decoded HTML part.
- **Cut bloat:**
  - Remove unused CSS and repeated inline styles.
  - Flatten nested tables.
  - Delete empty spacer rows and editor or Word paste residue (`mso-*` spans, classes, data attributes).
  - Strip `data:` base64 images and inline SVG.
- **Minify**, but keep the `<!--[if mso]>` Outlook conditionals and don't collapse everything into one huge line.
- **If it's still too big,** show summaries and link to the full update on the web.

## 2. Preview shows "Logo | View online | Update preferences"

**Why:** Gmail and most other inboxes build the preview from the first text in the HTML body, including image `alt` text. Your header comes first.

**Fix:** make a hidden preheader the first thing inside `<body>`, using your existing opening summary:

```html
<div style="display:none; max-height:0; max-width:0; overflow:hidden; opacity:0; mso-hide:all; font-size:1px; line-height:1px;">
  {{opening_summary}}
  &#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;<!-- repeat ~50–100x -->
</div>
```

The padding stops the header links from trailing after a short summary. It counts toward the size limit, so don't overdo it. Give the logo meaningful alt text such as `alt="Ridgeway Analytics"`.

## 3. Blank or URL-filled plain-text and wearable views

**Why:** these clients often use the `text/plain` part instead of the HTML. A blank message suggests that part is missing or empty. Raw URLs suggest it was auto-generated from the HTML, with every long tracking link written out.

**Fixes:**
- Send `multipart/alternative`, with `text/plain` first and `text/html` last.
- Maintain a real text template using the same copy: summary first, short headings, the main CTA near the top, and only essential links.
- Turn off click tracking for the text part if your platform allows it, or use short branded links. Keep a working unsubscribe URL.
- Turn off any "auto-generate text version" setting that overwrites your template.
- Make sure key content is live text, not only images.

## Also check unsubscribe headers
Your message should carry these, which most email platforms can add for you:

```
List-Unsubscribe: <https://…>, <mailto:…>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

Gmail and Yahoo require one-click unsubscribe from bulk senders of promotional mail. It also gives readers a way out that doesn't depend on the footer. Keep the footer link too.

## Before next month's send
- [ ] HTML is under your size limit after tracking is added
- [ ] No clipping in Gmail on web, iOS and Android
- [ ] Preview line shows the summary in Gmail, Apple Mail and Outlook
- [ ] Raw message has a non-empty, readable `text/plain` part
- [ ] Watch or plain-text view checked
- [ ] CTA and unsubscribe links work in both versions

If you share last month's raw `.eml` file or the HTML template, I can pinpoint what's taking up the space and confirm which of these apply.
