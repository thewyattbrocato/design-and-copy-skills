Here are recommended `alt` attributes for each image, followed by why you should push back on both of your SEO agency’s instructions.

### Recommended `alt` attributes

#### 1. Woven mesh backrest close-up (informative product photo)
```html
<img src="rowan-mesh-backrest.jpg" alt="Close-up of the woven mesh backrest on the Rowan Chair">
```
- Names the product and the detail shown without filler like "photo of."
- If the photo clearly shows additional verified details shoppers care about (such as mesh color, frame material, or a visible lumbar panel), you can briefly include them—e.g., only what is actually visible in the shot.

#### 2. Seat-height lever diagram (instructional graphic)
```html
<img src="rowan-height-lever.svg" alt="Pull the right-hand lever up to raise the seat height.">
```
- Conveys the *instruction* the diagram teaches, not just "line diagram of a lever."
- **Watch for duplication:** If the exact same sentence already appears as visible text next to the diagram, set `alt=""` instead so screen readers don't announce it twice. If the diagram shows more detail than a short sentence can hold, keep the `alt` brief (naming what the diagram explains) and put the full steps in visible text next to it (e.g., inside a `<figcaption>`).

#### 3. Dotted-grid footer background (decorative image)
```html
<img src="footer-dots.svg" alt="">
```
- Use an **empty** `alt=""` attribute—do not omit `alt` entirely, or screen readers may read out the filename or URL.
- **Better option:** Apply decorative patterns with CSS (`background-image`) instead of an `<img>` tag so they stay out of the accessibility tree altogether.

#### 4. Icon-only PDF download button (functional control)
```html
<button type="button">
  <img src="download-icon.svg" alt="Download Rowan Chair assembly PDF">
</button>
```
- For a functional button or link, describe the **action and target**, never the icon ("downward arrow over a tray").
- If this simply navigates to a file rather than triggering JS, prefer `<a href="/path/to/rowan-chair-assembly.pdf" download>` over `<button>` (and optionally include the verified file size, e.g., `(PDF, 1.8 MB)`).
- If the icon is an inline `<svg>` rather than an `<img>`, mark the SVG `aria-hidden="true"` and give the button/link an accessible name via `aria-label="Download Rowan Chair assembly PDF"` or visually hidden text (e.g., `<span class="sr-only">`).

---

### Why to skip both SEO agency requests

#### 1. Do not add `"best ergonomic office chair 2026 lumbar support"` to every `alt` tag
- **Breaks accessibility:** Screen-reader users would hear that slogan repeated on every image—including a decorative footer pattern and a download button—turning the page into unusable noise and violating WCAG 1.1.1 (Non-text Content), which requires `alt` text to serve as an equivalent substitute for each image.
- **Backfires on SEO:** Repeating exact-match keyword phrases across unrelated `alt` attributes is textbook keyword stuffing, which violates search engines' spam policies (including Google's) rather than improving rankings.
- **Mismatch and superlative risk:** Most of these images don't show lumbar support at all, and "best ergonomic office chair 2026" is an unsubstantiated superlative unless tied to a real, cited ranking or award.

#### 2. Do not add `"reduces lower-back pain by 60%"` to `alt` text (or publish it unverified)
- **Wrong place for marketing claims:** `alt` text describes what an image shows or what a control does. Putting sales claims or stats there hides them from sighted shoppers while forcing screen-reader users to hear ad copy on unrelated elements.
- **Substantiation and compliance risk:** A specific health-related percentage ("reduces lower-back pain by 60%") is an objective efficacy claim. Under truth-in-advertising rules (such as FTC standards in the US for health/pain-relief claims), you need competent, reliable scientific evidence supporting that exact number for the Rowan Chair—not an estimate, competitor study, or generic agency copy.
- **If you *do* have proof:** Put the claim in **visible body copy** with a plain disclosure of the study, sample, and timeframe (never tucked into `alt` attributes). If you don't have backing for 60%, drop the number completely.

### Where to put legitimate SEO instead
- Keep every `alt` attribute accurate, concise, and specific to that image (mentioning "lumbar support" only on an image that actually shows it).
- Place natural, honest target phrases in the page `<title>`, `<h1>`, headings, product description, and descriptive image filenames.
