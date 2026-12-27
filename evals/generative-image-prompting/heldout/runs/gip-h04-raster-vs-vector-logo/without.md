**Have a designer craft it as flat vector SVG.**

For a B2B payroll product—and especially when you need both a primary company logo and a 16px browser favicon—shipping an AI-generated raster image creates technical, legal, and trust problems that cost more to fix later than doing it right up front.

### Why flat vector SVG wins

1. **The 16px favicon test**
   AI generators (FLUX, GPT Image) output pixels, not clean geometry. Fine details, gradients, and uneven edges blur into an unreadable smudge at 16×16. A designer builds exact Bézier paths on a pixel grid and can create a simplified optical version specifically for 16px tabs—while the exact same system scales cleanly up to slide decks, investor docs, invoices, and trade-show banners.
2. **A usable brand kit, not one image**
   You don't just need a single picture. CedarPay will immediately need matching variants:
   - Horizontal lockup (icon + wordmark)
   - Standalone icon / favicon (light and dark tab modes)
   - Pure 1-color black and 1-color white versions (pay stubs, PDFs, partner logo walls, legal docs)
   - Exact kerning and consistent stroke weights in the "CedarPay" wordmark
   
   Image generators struggle to keep geometry identical across variants and frequently introduce uneven lettering, off-center symmetry, or fake shading that breaks when converted to single-color. Auto-tracing the PNG afterward produces bloated, wobbly paths that take almost as long to repair as drawing cleanly from scratch.
3. **Production web performance & theming**
   A hand-built flat SVG is typically under 1–2 KB, razor-sharp on high-DPI screens, and trivial to recolor via CSS (`currentColor`) for light/dark themes.
4. **Ownership and trademark safety**
   For fintech/payroll, brand IP matters. Purely AI-generated artwork generally lacks copyright protection in the US without substantial human authorship, and gives you weaker clarity on accidental similarity to existing marks. Working with a designer gives you a clean IP assignment, proper font licensing for the wordmark, and a safer path to trademarking.
5. **High-trust category signaling**
   B2B payroll buyers look for rigor and reliability. AI-generated logos often have subtle tells (generic glowing icons, awkward spacing, over-rendered shapes) that make a product handling people's money look unfinished.

### Where AI tools *are* fine
You can use FLUX or GPT Image strictly for **early moodboarding** to explore visual directions before hiring a designer—just don't ship the output as your final mark.

### What to ask the designer to deliver
- Clean master SVGs (no embedded rasters, outlined strokes, minimal anchor points, tight `viewBox`)
- Primary horizontal lockup, standalone mark, and 1-color black + reversed white versions
- Optically tuned favicon set (`favicon.svg`, `favicon.ico`, plus standard PNG / Apple touch icon sizes), checked at actual 16×16 size on both light and dark browser tabs
- Wordmark font license confirmation and full IP assignment in writing
