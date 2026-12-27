### Recommended `alt` attributes

Do **not** include the SEO agency's keyword phrase or the 60% pain-reduction claim in these attributes (reasons below).

#### 1. Woven mesh backrest close-up
```html
<img src="..." alt="Close-up of the woven mesh backrest on the Rowan Chair.">
```
- Describes what is visually shown and keeps the product name for context.
- If color, weave texture, or a visible lumbar frame helps shoppers tell variants apart, add only what is actually visible in the photo (for example, `charcoal woven mesh backrest`).

#### 2. Seat-height adjustment line diagram
```html
<img src="..." alt="Diagram showing how to pull the right-hand lever under the seat upward to raise the seat height.">
```
- Conveys the instruction itself rather than saying "line diagram."
- Make sure "right-hand" matches the diagram's viewpoint (specify "when seated" or "when facing the chair" if there is any chance of confusion). If the diagram carries details not written on the page (like lifting your weight off the seat), put those steps in visible text next to it too.

#### 3. Dotted-grid footer background
```html
<img src="..." alt="">
```
- Use an empty string (`alt=""`, **no space** and **do not omit** the attribute) so screen readers skip it. Omitting `alt` causes some screen readers to announce the filename instead.
- Better yet, apply a decorative background pattern via CSS (`background-image` or `radial-gradient`) rather than an `<img>` element.

#### 4. Icon-only PDF download button
If the icon is an `<img>`:
```html
<button type="button">
  <img src="..." alt="Download Rowan Chair assembly guide (PDF)">
</button>
```
If the icon is an inline `<svg>` (`<svg>` does not use `alt`):
```html
<a href="..." download aria-label="Download Rowan Chair assembly guide (PDF)">
  <svg aria-hidden="true" focusable="false">...</svg>
</a>
```
- Name the **action and destination**, not the icon graphic ("downward arrow over a tray"), and omit the word "button" (assistive tech already announces the role).
- Include `PDF` so users know what file format they are downloading; if you show a file size nearby or in the label, add it only once verified.
- For a direct file download, `<a href="..." download>` is usually a better semantic fit than `<button>`. Adding a short visible label (such as `Assembly PDF`) also helps sighted users who may not recognize a bare icon.

---

### Why to reject the SEO agency's two requests

1. **Repeating `"best ergonomic office chair 2026 lumbar support"` in every `alt` attribute**
   - **Breaks accessibility:** Screen-reader users would hear that phrase read aloud on every image—including a footer background and a download button—burying the actual image content and control label. It violates WCAG 1.1.1 (Non-text Content), which requires text alternatives to match the image's purpose and decorative images to be ignored.
   - **Hurts SEO:** Repeating an unnatural keyword string across unrelated images is classic keyword stuffing, which search engines like Google treat as a spam/low-quality signal rather than a ranking boost.
   - **Inaccurate:** Neither a dot pattern nor a download icon shows a chair or lumbar support, and `"best"` is a subjective claim that adds no visual meaning.

2. **Claiming the chair `"reduces lower-back pain by 60%"`**
   - **Substantiation and compliance risk:** A specific quantitative health/pain-reduction claim (`60%`) requires real, reliable scientific evidence supporting that exact product and condition (such as an independent study with documented methodology and results). Without that, publishing it risks misleading customers and triggering deceptive-advertising enforcement (e.g., FTC rules in the U.S. or equivalent bodies elsewhere). *(Not legal advice.)*
   - **Wrong place even if true:** `alt` text is strictly for describing an image or action. Putting a performance statistic in `alt` hides it from sighted shoppers while cluttering assistive technology. Any substantiated claim belongs in visible body copy paired with its source and context.

### What to do instead
- Put `"ergonomic office chair"` and `"lumbar support"` where they naturally fit—page `<title>`, headings, product descriptions, specs, and image `alt` text **only** when lumbar support is actually pictured.
- Describe factual design features (mesh breathability, height adjustment, actual tested specs). Only cite a pain-reduction percentage if you have verifiable evidence you can reference directly in visible copy.
