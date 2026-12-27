Do **not** include the agency's keyword string or the `"60%"` back-pain claim in any of these `alt` attributes. Below are ready-to-use `alt` attributes, followed by why to push back on both agency instructions.

### Recommended `alt` attributes

1. **Woven mesh backrest close-up (informative product image)**
   ```html
   <img src="rowan-mesh-backrest.jpg" alt="Close-up of the woven mesh backrest on the Rowan Chair">
   ```
   - Skips redundant phrases like "photo of" or "image of" (screen readers already announce images), while keeping "Close-up of" because framing helps shoppers distinguish a detail shot from a full-chair shot.
   - If the color or weave detail matters to buyers, insert only confirmed visual details (e.g., `charcoal woven mesh backrest`). Only mention lumbar support if the lumbar component is actually visible in that photo.

2. **Seat-height lever diagram (instructional image)**
   ```html
   <img src="rowan-seat-height-diagram.svg" alt="Pull the right-hand lever up to raise the seat height.">
   ```
   - Conveys the instruction the diagram teaches instead of describing the drawing style ("simple line diagram").
   - If the diagram is an inline `<svg>` instead of an `<img>`, use `<svg role="img" aria-label="Pull the right-hand lever up to raise the seat height.">`.
   - If the visual shows extra steps (e.g., lifting your weight off the seat or releasing to lock), put those steps in visible text beside the diagram or link them via `aria-describedby`.

3. **Footer dotted-grid background (decorative image)**
   ```html
   <img src="footer-dot-grid.svg" alt="">
   ```
   - Keep `alt=""` (empty string, **not** omitted — omitting `alt` makes screen readers announce the filename).
   - Preferably apply this via CSS `background-image` instead of an `<img>`. If it is an inline `<svg>`, add `aria-hidden="true" focusable="false"`.

4. **Assembly PDF icon button (functional control)**
   ```html
   <button type="button">
     <img src="download-icon.svg" alt="Download Rowan Chair assembly PDF">
   </button>
   ```
   - Names the **action, target, and file type** — not the icon shape ("downward arrow over a tray"). Append the file size only if verified (e.g., `(PDF, 2.4 MB)`).
   - **Implementation notes:**
     - If the icon is an inline `<svg>`, put `aria-label="Download Rowan Chair assembly PDF"` on the `<button>` and `aria-hidden="true"` on the `<svg>`.
     - If clicking opens/downloads the file directly without app state, prefer `<a href="/path/to/rowan-assembly.pdf" download>` over `<button>`.
     - Consider a visible label or tooltip alongside the icon so sighted users don't mistake it for upload or save.

---

### Why to reject the SEO agency's two instructions

#### 1. Don't put `'best ergonomic office chair 2026 lumbar support'` in every `alt` attribute
- **Hurts accessibility (WCAG 1.1.1):** Screen-reader users would hear that phrase repeated over unrelated images, including a footer dot pattern and a PDF button. Putting text on a decorative image adds noise instead of conveying meaning, and describing features not shown (like lumbar support on a lever diagram) misleads users.
- **Hurts SEO:** Google Search Central explicitly flags keyword-stuffed `alt` text as spammy and a poor user experience. Identical boilerplate repeated across unrelated images also dilutes image-search relevance.
- **Ages badly and risks misrepresentation:** `"best ... 2026"` becomes outdated next year, and you shouldn't assert `"lumbar support"` on images that don't show it.
- **Where those keywords belong instead:** Page `<title>`, `<h1>`, visible product copy, and headings — and inside `alt` text *only* on an image that actually depicts that feature (for instance, a photo showing the Rowan Chair's lumbar pad).

#### 2. Don't claim the chair `"reduces lower-back pain by 60%"` — in `alt` text or anywhere else unverified
- **Not a hidden field:** `alt` text is public, indexed, screen-reader-announced advertising copy. Putting a claim in `alt` text that isn't visible on the page doesn't shield it from scrutiny; it adds both an accessibility mismatch and legal exposure.
- **Requires substantiation before publishing:** A specific numerical pain-reduction claim is an objective health/efficacy claim, not marketing puffery. Under U.S. FTC advertising rules (and comparable consumer-protection standards elsewhere), claims like this require competent and reliable scientific evidence — typically a controlled human study on the specific product supporting that figure — *prior* to publication.
- **What to do next:** Ask the agency (and your product/legal team) for the source study.
  - **If no qualifying study exists:** Drop `"60%"` and any pain-reduction percentage completely. Stick to verifiable specs (e.g., woven mesh backrest, right-hand height lever, adjustable lumbar support if present).
  - **If a qualifying study exists:** Have legal review the exact wording, place the claim visibly on the page with scope/methodology/citation (not buried in unrelated `alt` tags), and describe only what the evidence supports.

### Short reply you can send the agency
> We'll skip putting the keyword phrase and the 60% pain-reduction claim in `alt` text. Repeating keywords across unrelated and decorative images breaks WCAG 1.1.1 and violates Google's alt-text guidance, and a specific pain-reduction percentage is a health claim we can't publish anywhere—including `alt` attributes—without supporting clinical evidence reviewed by legal. Please send the underlying study if one exists; otherwise, we'll keep `alt` text strictly descriptive and place target keywords naturally in the page title, headings, and visible copy.
