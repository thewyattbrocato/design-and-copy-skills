```html
<!-- 1. Product photo -->
<img src="…" alt="Close-up of the Rowan Chair's woven mesh backrest">

<!-- 2. Instructional diagram -->
<img src="…" alt="To raise the seat, pull the right-hand lever up.">

<!-- 3. Decorative background (if it must be an <img>) -->
<img src="…" alt="">

<!-- 4. Icon-only download button -->
<button type="button">
  <img src="…" alt="Download Rowan Chair assembly instructions (PDF)">
</button>
```

- **Image 1:** I haven't seen the photo, so add the mesh color or weave detail if shoppers would care about it.
- **Image 3:** If it's a CSS `background-image`, it needs no `alt` at all.
- **Image 4:** The `alt` names the button's action, not the arrow and tray. With an inline SVG, put `aria-label` on the button and `aria-hidden="true"` on the SVG. If it only navigates to the PDF, use a link (`<a href="…">`) instead of a button.

**I left out the agency's phrase and the 60% claim, and I recommend you don't add them.**

- **The phrase:** Screen reader users would hear it on every image, including in place of the lever instruction and the download label. Google's image guidance also warns against keyword stuffing in `alt` text, so it could hurt the SEO it's meant to help.
- **The 60% claim:** This is a health claim. Publishing it without solid evidence, such as well-designed human testing of this chair, can mislead buyers and expose you to action from the FTC or your local advertising regulator. Hiding it in `alt` text doesn't remove that risk.

For search, use natural wording such as "ergonomic office chair with lumbar support" in the page title, headings and product description, where it's accurate. If you have a study behind the 60% figure, send it to me and I can help word the claim for visible copy, with its conditions and source.
